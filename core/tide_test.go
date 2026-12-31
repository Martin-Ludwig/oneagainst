package core

import (
	"testing"
	"time"
)

// tidal gives both fighters the same tide.
func tidal(low bool, left time.Duration, fighters ...*Fighter) *Tide {
	t := &Tide{Low: low, Left: left}
	for _, f := range fighters {
		f.Tide = t
	}
	return t
}

func TestTheTideTurns(t *testing.T) {
	tide := newTide()
	tide.pass(tideLasts - tideWarns/2)
	if tide.Low || !tide.Turns() {
		t.Errorf("%+v just before it turns", tide)
	}
	tide.pass(tideWarns)
	if !tide.Low || tide.Left != tideLasts-tideWarns/2 {
		t.Errorf("%+v after it turned", tide)
	}
	tide.flood()
	if tide.Low || tide.Left != tideLasts {
		t.Errorf("%+v after a flood", tide)
	}
}

// The tide stands still between two foes and goes on with the next one.
func TestTheTideRunsOnlyInFights(t *testing.T) {
	g := NewGame(Options{})
	a := lowAreas[0]
	a.Hails = nil
	g.Profile.Supplies = a.Supplies
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Hero.HP, r.Hero.MaxHP = 9999, 9999
	wait(g, 2*time.Second)
	left := r.Tide.Left
	if left >= tideLasts {
		t.Fatal("it does not run in a fight")
	}
	r.Enemy.HP = 0
	wait(g, frame)
	left = r.Tide.Left
	for r.Between() {
		if wait(g, frame); r.Between() && r.Tide.Left != left {
			t.Fatal("it runs between two fights")
		}
	}
	if r.Enemy.Tide != r.Tide || r.Hero.Tide != r.Tide {
		t.Error("the next foe has another tide")
	}
	r.togglePause()
	left = r.Tide.Left
	if wait(g, time.Second); r.Tide.Left != left {
		t.Error("it runs in the pause")
	}
}

func TestOtherWorldsHaveNoTide(t *testing.T) {
	for _, a := range Areas {
		g := NewGame(Options{})
		g.startRun(a)
		if r := g.Screen.(*Run); (r.Tide != nil) != (WorldOf(a).Tides && !a.Pulls) {
			t.Errorf("%s: tide %v", a.Place, r.Tide)
		}
	}
}

func TestTheTideMovesBarsAndHits(t *testing.T) {
	hero, foe := duel(10)
	skill := &Skill{ID: "test", Slot: Free, Stages: []Move{{Time: time.Second, Big: true, Effects: []Effect{hit(20)}}}}
	big := &skill.Stages[0]
	big.Skill = skill
	for _, c := range []struct {
		low    bool
		speed  time.Duration
		damage int
	}{{false, 100 + tideFast, 20}, {true, 100, 20 * (100 + tideHeavy) / 100}} {
		tidal(c.low, tideLasts, hero, foe)
		if got := hero.speed(big); got != c.speed {
			t.Errorf("low %v: speed %d, want %d", c.low, got, c.speed)
		}
		before := foe.HP
		i := hero.with(skill)
		hero.land(i, foe, false)
		if got := before - foe.HP; got != c.damage {
			t.Errorf("low %v: damage %d, want %d", c.low, got, c.damage)
		}
	}
}

// The mark in the bar says when the tide will change, and with it whether the move
// lands at low tide.
func TestTheBarShowsTheTurn(t *testing.T) {
	hero, foe := duel(10)
	tidal(false, time.Second, hero, foe)
	hero.Bar = Bar{Move: &Move{Time: 2500 * time.Millisecond, Big: true}, Time: 2500 * time.Millisecond}
	if share, ok := hero.TurnsAt(); !ok || share != 0.5 || !hero.LandsLow() {
		t.Errorf("turns at %v, %v, lands low %v", share, ok, hero.LandsLow())
	}
	hero.Tide.Left = 3 * time.Second
	if _, ok := hero.TurnsAt(); ok || hero.LandsLow() {
		t.Error("a move that lands before the turn has a mark")
	}
}

// Under half of his HP the stag keeps his tree until it falls at low tide.
func TestTheStagWaitsForLowTide(t *testing.T) {
	g, r := atBoss(t, "forest")
	r.Hero.HP, r.Hero.MaxHP = 9999, 9999
	r.Enemy.HP = r.Enemy.MaxHP / 3 // before the first move, a tree raised above half may fall at any time
	trees := 0
	for range 60 * 60 {
		if g.Update(Input{}, frame); r.Outcome != Fighting {
			t.Fatal("the fight is over")
		}
		r.Enemy.HP = r.Enemy.MaxHP / 3
		if l := r.Enemy.Last; l.Move != nil && l.Move.Skill.ID == "forest_oak" && l.Age <= frame {
			if trees++; !l.Heavy {
				t.Error("a tree falls at high tide")
			}
		}
	}
	if trees == 0 {
		t.Error("no tree falls")
	}
}

func TestTheKingDriftsAtHighTide(t *testing.T) {
	_, r := atBoss(t, "earth")
	e := &r.Enemy.Fighter
	e.give(Shield, 20, e)
	for _, low := range []bool{true, false} {
		r.Tide.Low = low
		before := e.HP
		e.hurt(5, 1)
		if through := e.HP < before; through == low {
			t.Errorf("low tide %v: hurt %v", low, through)
		}
	}
}

// The kite answers big moves, but never while the captain loads his lightning.
func TestTheKiteAnswersBigMoves(t *testing.T) {
	big := &Move{Time: 3 * time.Second, Big: true, Effects: []Effect{hit(20)}, Skill: SkillByID("basic_heavy")}
	for _, busy := range []bool{false, true} {
		_, r := atBoss(t, "storm")
		e, hero := &r.Enemy, &r.Hero
		hero.Bar = Bar{Move: big, Time: big.Time}
		if hero.charging = 0; e.replies(hero) {
			t.Error("answers the basic attack, which goes on by itself")
		}
		hero.charging = shoes
		if busy {
			e.Bar = Bar{Move: &SkillByID("storm_bolt").Stages[0], Time: time.Second}
		}
		if got := e.replies(hero); got == busy {
			t.Errorf("loading %v: answers %v", busy, got)
		}
	}
}

// The admiral brings the water back with every big move that hits.
func TestHighWaterFloods(t *testing.T) {
	hero, foe := duel(10)
	tide := tidal(true, time.Second, hero, foe)
	i := foe.with(puddleSkills[3])
	foe.land(i, hero, false)
	if tide.Low || tide.Left != tideLasts {
		t.Errorf("%+v after high water", tide)
	}
}

func TestFinaleOfTheTidesIsWinnable(t *testing.T) {
	const runs = 40
	for i, least := range []int{40, 80, 95} {
		wins, buckets, hp := 0, 0, 0
		var took time.Duration
		for seed := range uint64(runs) {
			r := bots[i].run(bathTime, defaultLoadout, seed)
			if r.won() {
				wins++
			}
			buckets += r.Buckets()
			hp += r.Hero.HP * 100 / r.Hero.MaxHP
			took += r.Time
		}
		t.Logf("%-8s won %d of %d, %.1f s, %.1f buckets, %d%% HP", bots[i].name, wins, runs, took.Seconds()/runs, float64(buckets)/runs, hp/runs)
		if wins*100 < least*runs {
			t.Errorf("%s: want at least %d%%", bots[i].name, least)
		}
	}
}

// A story waits for what the player has to do, and skipping stops there.
func TestAStoryWaitsForADeed(t *testing.T) {
	g := NewGame(Options{})
	over := false
	g.showStory([]Slide{{Key: "a"}, {Key: "b", Button: "Do it"}, {Key: "c"}}, func() { over = true })
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
	s := g.Screen.(*Story)
	if over || s.Slide().Key != "b" || len(s.Buttons) != 1 || s.Buttons[0].Label != "Do it" {
		t.Fatalf("over %v, slide %+v", over, s.Slide())
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
	if over || s.Slide().Key != "b" {
		t.Error("the deed can be skipped")
	}
	g.Update(Input{Confirm: true}, 0)
	if s.Slide().Key != "c" {
		t.Error("the deed does not lead on")
	}
}

func TestWordsWaitForADeed(t *testing.T) {
	g := NewGame(Options{})
	a := lowAreas[3]
	a.Stages, a.Hails = 1, nil
	g.startRun(a)
	r := g.Screen.(*Run)
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
	if !r.Speaking() || r.Words.Button() == "" || len(r.Buttons) != 1 {
		t.Fatalf("%+v", r.Words)
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Confirm: true}, 0)
	if !r.Speaking() || r.Words.Button() != "" {
		t.Errorf("%+v", r.Words)
	}
}

func TestTheTideSaysWhatItDoes(t *testing.T) {
	tide := newTide()
	if name, does := tide.Says(); name != "High tide" || does != "Speed +25%" {
		t.Errorf("high tide says %q, %q", name, does)
	}
	tide.pass(tideLasts)
	if name, does := tide.Says(); name != "Low tide" || does != "Big moves +50%" {
		t.Errorf("low tide says %q, %q", name, does)
	}
}
