package core

import (
	"slices"
	"testing"
	"time"
)

// inWhitecap is a player who has settled everything at home and has just landed there.
func inWhitecap() *Game {
	g := beforeTheDrawer()
	p := &g.Profile
	p.Challenges = append(p.Challenges, depot.Finale.ID+"/"+bossKey)
	p.Seen = append(p.Seen, depot.Ending.Key, augustArrival.Key)
	p.Rank, p.Supplies = august.Rank, 99
	return g
}

// loads lets the enemy begin a move that takes so long.
func loads(e *Enemy, id string, takes time.Duration) *Move {
	i := slices.IndexFunc(e.Chains, func(c Chain) bool { return c.Skill.ID == id })
	m := e.Chains[i].Next()
	e.charging, e.steady = i, 0
	e.Bar.start(m, takes)
	return m
}

// shoes is the place of a skill that is pressed, for the basic attack goes on by itself and
// the rules leave it alone.
const shoes = 4

// striker makes that skill of the hero do what m says.
func striker(r *Run, m Move) {
	s := &Skill{ID: "test", Slot: Free}
	m.Skill = s
	s.Stages = []Move{m}
	r.Hero.Chains[shoes] = Chain{Skill: s}
}

func TestTheHeapFalls(t *testing.T) {
	blow := Move{Time: time.Second, Energy: -4, Big: true, Effects: []Effect{{Do: doDamage, Amount: 1}}}
	jab := Move{Time: time.Second, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 1}}}
	kick := Move{Energy: -2, Effects: []Effect{{Do: doInterrupt}}}
	for _, c := range []struct {
		name string
		move Move
		fell bool
	}{{"a big move", blow, true}, {"a basic attack", jab, false}, {"an interruption", kick, true}} {
		r := started(inWhitecap(), augustAreas[0])
		striker(r, c.move)
		loads(&r.Enemy, "shovel_pile", 2400*time.Millisecond)
		strike(r, shoes, false)
		before := r.Enemy.HP
		r.Enemy.host(&r.Hero)
		if fell := r.Enemy.Bar.Move == nil; fell != c.fell || (before-r.Enemy.HP == heapHurts) != c.fell {
			t.Errorf("%s: fell %v, it cost %d HP", c.name, fell, before-r.Enemy.HP)
		}
	}
}

func TestWhoStopsABiteGetsIt(t *testing.T) {
	r := started(inWhitecap(), augustAreas[1])
	e := &r.Enemy
	striker(r, Move{Energy: -2, Effects: []Effect{{Do: doInterrupt}}})
	r.Hero.HP = 10
	for n := range CarrotsAtFirst {
		if e.Carrots != CarrotsAtFirst-n {
			t.Fatalf("%d carrots after %d", e.Carrots, n)
		}
		loads(e, "dealer_carrot", time.Second)
		strike(r, shoes, false)
		e.host(&r.Hero)
	}
	if r.Hero.HP != 10+CarrotsAtFirst*carrotHeals || r.Hero.Deeds.Bites != CarrotsAtFirst {
		t.Errorf("%d HP, %d bites", r.Hero.HP, r.Hero.Deeds.Bites)
	}
	i := slices.IndexFunc(e.Chains, func(c Chain) bool { return c.Skill.Loose })
	if e.CanPress(i) {
		t.Error("it eats what it does not have")
	}
}

func TestTheWhistleForbidsNothing(t *testing.T) {
	r := started(inWhitecap(), augustAreas[2])
	hero, foe := &r.Hero, &r.Enemy
	if hero.Whistle == nil || hero.Whistle != foe.Whistle {
		t.Fatal("they hear different whistles")
	}
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 100}}})
	foe.MaxHP, foe.HP = 9999, 9999
	hit := func(w Whistle) int {
		*hero.Whistle = w
		before := foe.HP
		strike(r, shoes, false)
		return before - foe.HP
	}
	theirs, cue, mine := hit(Whistle{}), hit(Whistle{Hero: true}), hit(Whistle{Hero: true, Age: whistleCue})
	if !(0 < theirs && theirs < mine && mine < cue) || hero.Deeds.Cued != 1 {
		t.Errorf("damage %d, %d and %d, %d right after the whistle", theirs, cue, mine, hero.Deeds.Cued)
	}
	w := Whistle{}
	for range 3 {
		w.pass(whistleEvery)
	}
	if !w.Hero || w.Turns != 3 || w.Age != 0 {
		t.Errorf("%+v", w)
	}
}

func TestAScarfLetsOneHitMiss(t *testing.T) {
	r := started(inWhitecap(), firstOfAugust)
	hero, foe := &r.Hero, &r.Enemy
	hero.Might = 0
	loads(foe, "nana_knit", 4*time.Second)
	for i := range knitStitches {
		foe.Bar.Charged = time.Duration(i+1) * stitchEvery
		foe.host(hero)
	}
	if foe.Has(Shield) != knitStitches*stitchHolds {
		t.Errorf("shield %d", foe.Has(Shield))
	}
	foe.Bar.Move = nil
	foe.land(foe.charging, hero, false)
	foe.host(hero)
	if !foe.Scarf || foe.Scarves != 1 {
		t.Fatal("there is no scarf")
	}
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 20}}})
	for i, missed := range []bool{true, false} {
		if strike(r, shoes, false); hero.Last.Missed != missed {
			t.Errorf("hit %d missed: %v", i+1, hero.Last.Missed)
		}
	}
	if before := foe.Has(Shield); before == 0 {
		t.Fatal("the shield is gone")
	}
	loads(foe, "nana_knit", 4*time.Second)
	foe.lapse()
	if foe.Has(Shield) > 0 {
		t.Error("the stitches do not come undone")
	}
}

// nanaTurns brings the finale to the moment in which the lid flies open.
func nanaTurns(t *testing.T) (*Game, *Run) {
	t.Helper()
	g := inWhitecap()
	r := started(g, firstOfAugust)
	r.Enemy.lose(9999, noStatus)
	if r.Enemy.HP != r.Enemy.MaxHP/3 {
		t.Fatalf("%d HP left", r.Enemy.HP)
	}
	wait(g, 2*frame)
	if !r.Lid.Open || !r.Speaking() || r.Outcome != Fighting {
		t.Fatalf("%+v, outcome %v", r.Lid, r.Outcome)
	}
	for r.Speaking() {
		g.Update(Input{Confirm: true}, frame)
	}
	return g, r
}

// The basic attack is enough, so it closes with any equipment.
func TestTheBasicAttackShutsTheLid(t *testing.T) {
	g, r := nanaTurns(t)
	hp := r.Enemy.HP
	for range 120 * 60 {
		if r.Outcome != Fighting {
			break
		}
		if r.Enemy.HP != hp {
			t.Fatalf("she lost %d HP while she helps", hp-r.Enemy.HP)
		}
		in := Input{}
		if r.Hero.Bar.Move == nil {
			in.Key = 1
		}
		g.Update(in, frame)
	}
	if r.Outcome != Won || !g.Profile.won(&august) {
		t.Errorf("outcome %v with %d steps", r.Outcome, r.Lid.Steps)
	}
	if g.Profile.saw(august.Ending) {
		t.Error("the end is over before it began")
	}
}

func TestEveryLandedMovePushes(t *testing.T) {
	_, r := nanaTurns(t)
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doGainEnergy, Amount: 1}}})
	before := r.Lid.Steps
	strike(r, shoes, false)
	r.shut(frame)
	strike(r, shoes, true)
	r.shut(frame)
	if got := r.Lid.Steps - before; got != moveCounts*(1+2) {
		t.Errorf("%d steps for a plain and a perfect move", got)
	}
	r.Lid.Steps, r.Lid.Since = 1, summerPushes-frame
	r.Hero.Tireless = false // so that nothing begins by itself
	r.shut(frame)
	if r.Lid.Steps > 1 || r.Lid.Gusts == 0 {
		t.Errorf("%d steps after the summer pushed", r.Lid.Steps)
	}
}

// The words come only once, and a move that is loading goes on after them.
func TestTheBarOutlastsTheLid(t *testing.T) {
	g := inWhitecap()
	g.Profile.Seen = append(g.Profile.Seen, lidKey)
	r := started(g, firstOfAugust)
	i := 1
	r.Hero.Energy = MaxEnergy
	m := r.Hero.Chains[i].Next()
	r.Hero.charging = i
	r.Hero.Bar.start(m, 5*time.Second)
	r.Enemy.lose(9999, noStatus)
	wait(g, 4*frame)
	if !r.Lid.Open || r.Speaking() {
		t.Fatalf("%+v, speaking %v", r.Lid, r.Speaking())
	}
	if r.Hero.Bar.Move != m || r.Hero.Bar.Charged < 3*frame {
		t.Errorf("the bar was emptied: %+v", r.Hero.Bar)
	}
}

func TestLidIsNoShortcutToDefeat(t *testing.T) {
	g := inWhitecap()
	r := started(g, firstOfAugust)
	r.Hero.HP = 1
	r.Lid.Since = gustEvery - frame
	r.blow(frame)
	if r.Hero.HP != 1 || r.Lid.Gusts != 1 {
		t.Errorf("%d HP after %d gusts", r.Hero.HP, r.Lid.Gusts)
	}
}

func TestTheFinaleIsForEverybody(t *testing.T) {
	const runs = 40
	for i := range bots {
		b := &bots[i]
		won, scarves := 0, 0
		var fight, lid time.Duration
		for seed := range uint64(runs) {
			r := b.run(firstOfAugust, defaultLoadout, seed)
			if r.Outcome == Won {
				won++
			}
			fight += r.Time
			lid += r.Lid.Since
			scarves += r.Enemy.Scarves
		}
		t.Logf("%-8s won %d of %d in %.1f s, the lid took %.1f, %d scarves", b.name, won, runs, fight.Seconds()/runs, lid.Seconds()/runs, scarves)
		if won < runs {
			t.Errorf("the %s player lost", b.name)
		}
	}
}

// The drifted roads are for those who want more, not the usual way.
func TestDriftedAreasAreWinnable(t *testing.T) {
	const runs = 60
	for _, a := range slices.Concat(augustAreas, roundsAreas, bayAreas, picnicAreas) {
		for i, least := range []int{10, 45, 57} {
			b := bots[i]
			b.drifts = true
			won := 0
			for seed := range uint64(runs) {
				won += one(b.explore(a, defaultLoadout, seed).won)
			}
			t.Logf("%-14s %-8s won %d of %d", a.Place, b.name, won, runs)
			if won < least {
				t.Errorf("%s: the %s player won only %d", a.Place, b.name, won)
			}
		}
	}
}

// A stamp falls before the hope that every area ends with, and the lid only at the end.
func TestStampsFallOneByOne(t *testing.T) {
	for i, part := range augustFinds {
		if last := i == len(augustFinds)-1; (part.Before.Key == "") != last {
			t.Errorf("%s: %q before it", part.Name, part.Before.Key)
		}
	}
	g := inWhitecap()
	p := &g.Profile
	for _, part := range augustFinds {
		p.Challenges = append(p.Challenges, part.Area+"/"+bossKey)
	}
	if !slices.ContainsFunc(p.visits(), func(s Scene) bool { return s.Key == "stamp3" }) {
		t.Error("the last stamp holds")
	}
}
