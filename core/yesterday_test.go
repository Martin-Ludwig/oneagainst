package core

import (
	"slices"
	"testing"
	"time"
)

// inYesterday starts the fight with the boss of an area that nobody has to be told about.
func inYesterday(t *testing.T, id string) (*Game, *Run) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	a := areaByID(id)
	a.Words, a.Stages = nil, 1
	g.Profile.Seen = append(g.Profile.Seen, twiceKey)
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake = Shake{}
	r.Hero.HP, r.Hero.MaxHP, r.Hero.Traits, r.Hero.Tireless = 9999, 9999, nil, false
	r.Hero.Pace, r.Hero.Might = 0, 0 // the numbers of the data
	return g, r
}

// pricey is a move that costs energy and does this much damage, heals and shields.
func pricey(damage, heal, shield int) *Skill {
	s := &Skill{ID: "test_costly", Name: "Costly", Slot: Free, Stages: []Move{{Name: "Costly", Time: time.Second, Energy: -1}}}
	m := &s.Stages[0]
	if damage > 0 {
		m.Effects = append(m.Effects, Effect{Do: doDamage, Amount: damage})
	}
	if heal > 0 {
		m.Effects = append(m.Effects, Effect{Do: doHeal, Amount: heal})
	}
	if shield > 0 {
		m.Effects = append(m.Effects, Effect{Do: doApply, Status: Shield, Amount: shield, To: bySelf})
	}
	s.link()
	return s
}

// lands lets f land such a move at once.
func lands(f, foe *Fighter, s *Skill, early bool) {
	f.Chains = append(f.Chains, Chain{Skill: s})
	f.Energy = MaxEnergy
	f.land(len(f.Chains)-1, foe, early)
	f.Chains = f.Chains[:len(f.Chains)-1]
}

// holdsStill keeps the boss from doing anything of its own.
func holdsStill(e *Enemy) { e.wait = time.Hour }

func passes(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		holdsStill(&r.Enemy)
		r.advance(frame)
	}
}

func TestCostlyMovesLandTwice(t *testing.T) {
	_, r := inYesterday(t, "lane")
	h, e := &r.Hero, &r.Enemy
	e.Sleepy = nil
	h.HP = 5000
	lands(h, &e.Fighter, pricey(20, 10, 12), false)
	lands(h, &e.Fighter, &Skill{ID: "test_free", Slot: Free, Stages: []Move{{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}, Skill: &Skill{}}}}, false)
	if len(h.Post.Open) != 1 {
		t.Fatalf("%d letters, only the costly move lands again", len(h.Post.Open))
	}
	hp, mine, landed := e.HP, h.HP, h.Deeds.Landed
	passes(r, postTakes-100*time.Millisecond)
	if e.HP != hp || h.HP != mine {
		t.Error("the letter is early")
	}
	h.drop(Shield)
	passes(r, 200*time.Millisecond)
	if e.HP != hp-10 || h.HP != mine+5 || h.Has(Shield) != 6 {
		t.Errorf("%d damage, %d healed, %d shield, want 10, 5 and 6", hp-e.HP, h.HP-mine, h.Has(Shield))
	}
	if h.Deeds.Landed != landed || len(h.Post.Open) != 0 || !slices.ContainsFunc(e.Hits, func(h Hit) bool { return h.Mail }) {
		t.Error("it is no move, it does not come a third time, and one sees that it is post")
	}
}

func TestShieldCatchesTheLetter(t *testing.T) {
	_, r := inYesterday(t, "lane")
	h, e := &r.Hero, &r.Enemy
	e.Power = 100
	lands(&e.Fighter, h, pricey(20, 0, 0), false)
	passes(r, postTakes-100*time.Millisecond)
	hp := h.HP
	h.give(Shield, 30, h)
	passes(r, 200*time.Millisecond)
	if h.HP != hp || h.Has(Shield) != 20 {
		t.Errorf("%d HP lost, %d shield left", hp-h.HP, h.Has(Shield))
	}
}

// What is on the way goes on into the next fight, on both sides, and waits in between.
func TestPostGoesOnIntoTheNextFight(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.startRun(areaByID("lane"))
	r := g.Screen.(*Run)
	r.Shake = Shake{}
	h := &r.Hero
	lands(&r.Enemy.Fighter, h, pricey(20, 0, 0), false)
	lands(h, &r.Enemy.Fighter, pricey(20, 0, 0), false)
	due := h.Post.Open[0].Due
	r.Enemy.HP = 1
	lands(h, &r.Enemy.Fighter, &Skill{ID: "test_free", Slot: Free, Stages: []Move{{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}, Skill: &Skill{}}}}, false)
	for r.Stage == 1 {
		r.advance(frame)
	}
	if len(h.Post.Open) != 1 || h.Post.Open[0].Due < due-frame || len(r.Enemy.Post.Open) != 1 {
		t.Errorf("mine %+v, theirs %+v", h.Post.Open, r.Enemy.Post.Open)
	}
}

func TestNowhereElse(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	for _, a := range Places() {
		g.startRun(a)
		r := g.Screen.(*Run)
		if twice := WorldOf(a).ID == "yesterday"; (r.Hero.Post != nil) != twice || (r.Enemy.Post != nil) != twice {
			t.Errorf("%s: hero %v, foe %v", a.Place, r.Hero.Post, r.Enemy.Post)
		}
	}
}

func TestNightMayorFallsAsleep(t *testing.T) {
	_, r := inYesterday(t, "lane")
	h, e := &r.Hero, &r.Enemy
	for i := range YawnsToNap {
		e.Bar.start(&smallMayorSkills[1].Stages[0], 9*time.Second)
		e.Bar.Charged = 5 * time.Second
		lands(h, &e.Fighter, pricey(0, 4, 0), false) // it need not hurt
		h.Post.Open[0].Due = 1
		r.Enemy.act(frame, h, r.game.rng)
		if i < YawnsToNap-1 && (e.Sleepy.Yawns != i+1 || e.Bar.Charged != 4*time.Second || e.line == "") {
			t.Fatalf("yawn %d: %+v, bar at %v, %q", i, e.Sleepy, e.Bar.Charged, e.line)
		}
	}
	if e.Sleepy.Nap == 0 || e.Bar.Move != nil || e.line != textRestingHat || h.Deeds.Naps != 1 {
		t.Fatalf("awake: %+v", e.Sleepy)
	}
	hp := e.HP
	lands(h, &e.Fighter, pricey(20, 0, 0), false)
	if hp-e.HP != 30 {
		t.Errorf("%d damage in his sleep, want 30", hp-e.HP)
	}
	passes(r, mayorNaps+100*time.Millisecond)
	if e.Sleepy.Nap > 0 || e.Sleepy.Yawns != 0 {
		t.Errorf("still asleep: %+v", e.Sleepy)
	}
}

func TestWaveTakesEverything(t *testing.T) {
	_, r := inYesterday(t, "noon")
	h, e := &r.Hero, &r.Enemy
	passes(r, SandWaves-towerStands+frame)
	s := e.Sand
	if s.HP != e.MaxHP*towerHolds/100 {
		t.Fatalf("no tower: %+v", s)
	}
	hp := e.HP
	lands(h, &e.Fighter, pricey(20, 0, 0), false)
	if e.HP != hp || s.HP != s.Whole-20 {
		t.Errorf("%d HP lost, the tower holds %d of %d", hp-e.HP, s.HP, s.Whole)
	}
	passes(r, towerStands-time.Second)
	h.give(Shield, 20, h)
	lands(&e.Fighter, h, pricey(20, 0, 0), false)
	passes(r, time.Second)
	if h.Has(Shield) != 0 || len(h.Post.Open)+len(e.Post.Open) != 0 || h.Deeds.Towers != 1 || s.Stare == 0 {
		t.Errorf("shield %d, mine %v, his %v, %d towers, %+v", h.Has(Shield), h.Post.Open, e.Post.Open, h.Deeds.Towers, s)
	}

	passes(r, SandWaves-towerStands)
	lands(h, &e.Fighter, pricey(900, 0, 0), false)
	if s.HP != 0 {
		t.Error("the tower stands after a great blow")
	}
	passes(r, towerStands)
	if h.Deeds.Towers != 1 || s.Stare > 0 {
		t.Error("he looks after a tower that was broken before")
	}
}

func TestTableclothCoversEverything(t *testing.T) {
	for _, c := range []struct {
		name    string
		perfect bool
		mine    int // damage by all letters of the hero
		his     int
	}{{"perfect", true, 20, 0}, {"with a crash", false, 20, 10}} {
		t.Run(c.name, func(t *testing.T) {
			_, r := inYesterday(t, "supper")
			h, e := &r.Hero, &r.Enemy
			e.Power = 100
			passes(r, clothComes-time.Second)
			h.give(Rage, 2, h)
			e.give(Poison, 3, h)
			lands(&e.Fighter, h, pricey(20, 0, 0), false)
			passes(r, time.Second)
			if !e.Cloth.Lies || h.Has(Rage) != 0 || h.Carries(Rage) != 2 {
				t.Fatalf("%+v, %d rage works", e.Cloth, h.Has(Rage))
			}
			hp, due := e.HP, e.Post.Open[0].Due
			passes(r, 3*time.Second)
			if e.HP != hp || h.Carries(Rage) != 2 || e.Post.Open[0].Due != due {
				t.Error("something goes on under the cloth")
			}
			e.states, h.states = [statusCount]state{}, [statusCount]state{}
			lands(h, &e.Fighter, pricey(40, 0, 0), c.perfect)
			passes(r, frame)
			if e.Cloth.Lies || h.Covered || e.Covered || e.Cloth.Clean != c.perfect || h.Deeds.Glasses != one(c.perfect) {
				t.Fatalf("%+v", e.Cloth)
			}
			hp, mine := e.HP, h.HP
			passes(r, clothSpills+frame)
			if hp-e.HP != c.mine || mine-h.HP != c.his {
				t.Errorf("%d and %d damage, want %d and %d", hp-e.HP, mine-h.HP, c.mine, c.his)
			}
		})
	}
}

func TestTableclothSlipsByItself(t *testing.T) {
	_, r := inYesterday(t, "supper")
	passes(r, clothComes+frame)
	passes(r, clothSlips+frame)
	if r.Enemy.Cloth.Lies || r.Hero.Covered {
		t.Error("it lies there for good")
	}
}

func TestTrailDries(t *testing.T) {
	_, r := inYesterday(t, "closing")
	h, e := &r.Hero, &r.Enemy
	e.Bar.start(&postmasterSkills[0].Stages[0], 9*time.Second)
	if e.interrupted() {
		t.Error("nothing stops him on the wet trail")
	}
	lands(&e.Fighter, h, postmasterSkills[0], false)
	if len(e.Post.Open) != 1 {
		t.Error("on the wet trail everything of his comes twice")
	}
	e.Post.lose()
	lands(h, &e.Fighter, pricey(2, 0, 0), false)
	h.Post.Open[0].Due = 1
	passes(r, frame)
	if e.Trail.Wet() || h.Deeds.Dried != 1 {
		t.Fatalf("still wet: %+v", e.Trail)
	}
	lands(&e.Fighter, h, postmasterSkills[1], false)
	if len(e.Post.Open) != 0 {
		t.Error("on the dry trail nothing comes twice")
	}
	if e.Bar.start(&postmasterSkills[0].Stages[0], 9*time.Second); !e.interrupted() {
		t.Error("on the dry trail he can be stopped")
	}
	passes(r, trailDries)
	if !e.Trail.Wet() {
		t.Error("it never gets wet again")
	}
}

func TestGiftsComeWithHisHP(t *testing.T) {
	_, r := inYesterday(t, "closing")
	h, e := &r.Hero, &r.Enemy
	e.HP = e.MaxHP * 66 / 100
	passes(r, frame)
	if e.Trail.Coming != OneAugust || h.Has(Burn) != 0 {
		t.Fatalf("not announced: %+v", e.Trail)
	}
	passes(r, giftComes)
	if h.Has(Burn) == 0 || e.Has(Burn) == 0 {
		t.Error("one August burns both")
	}
	h.states, e.states = [statusCount]state{}, [statusCount]state{}
	e.HP = e.MaxHP * 55 / 100
	passes(r, giftComes+2*frame)
	hp := h.HP
	passes(r, laughWaits+frame)
	if hp-h.HP != laughCosts {
		t.Errorf("silence costs %d", hp-h.HP)
	}
	h.give(Shield, 10, h)
	lands(h, &e.Fighter, pricey(0, 2, 0), false)
	e.HP = e.MaxHP * 44 / 100
	passes(r, giftComes+2*frame)
	if h.Has(Shield) != 0 || len(h.Post.Open) != 0 || e.Trail.Last != OneBlue {
		t.Errorf("one blue leaves something: %+v", e.Trail)
	}
}

func TestBellEndsTheFight(t *testing.T) {
	g, r := inYesterday(t, "closing")
	h, e := &r.Hero, &r.Enemy
	lands(&e.Fighter, h, pricey(20, 0, 0), false)
	lands(h, &e.Fighter, pricey(9999, 0, 0), false)
	r.Selected = 3
	g.Update(Input{}, frame)
	g.Update(Input{}, frame)
	if e.HP != e.MaxHP/3 || !e.Trail.Closed || len(h.Post.Open)+len(e.Post.Open) != 0 {
		t.Fatalf("%d of %d HP, %+v", e.HP, e.MaxHP, e.Trail)
	}
	hp := h.HP
	g.Update(Input{Confirm: true}, frame)
	if r.Outcome != Fighting || r.Paused || r.Fleeing() {
		t.Fatal("a press that comes too early does something")
	}
	for range 60 * 60 {
		g.Update(Input{}, frame)
	}
	if h.HP != hp || r.Outcome != Fighting || r.Buttons[0].Label != textRing || r.Buttons[0].Area.H < 72 {
		t.Fatalf("it does not wait: outcome %v, %+v", r.Outcome, r.Buttons[0])
	}
	g.Update(Input{Confirm: true}, frame)
	if r.Outcome != Won || !g.Profile.Done(r.Area, Challenge{Key: bossKey}) {
		t.Error("the bell does not end it")
	}
}

// TestYesterday measures the act like [TestPost]:
//
//	go test ./core -run TestYesterday$ -search -v
func TestYesterday(t *testing.T) { measure(t, yesterdayAreas) }
