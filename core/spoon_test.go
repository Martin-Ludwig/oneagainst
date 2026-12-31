package core

import (
	"slices"
	"testing"
	"time"
)

// buttons are a button with a costly skill and two others.
func buttons(t *testing.T, r *Run) (costly, one, two int) {
	t.Helper()
	for i := 1; i < len(r.Hero.Chains); i++ {
		switch {
		case costly == 0 && r.Hero.Chains[i].Next().Energy < 0:
			costly = i
		case one == 0:
			one = i
		case two == 0:
			two = i
		}
	}
	if costly == 0 || two == 0 {
		t.Fatal("not enough skills")
	}
	return
}

// cheap makes every button but one free of cost.
func cheap(r *Run, costly int) {
	for i := 1; i < len(r.Hero.Chains); i++ {
		if i != costly {
			r.Hero.Chains[i].Skill = dockmasterSkills[0]
		}
	}
}

func spoonBasics(r *Run) {
	press(r, 0, false)
	press(r, 0, true)
}

func TestTheStepComesOnceInEveryThirdFight(t *testing.T) {
	r, s := ring[*Steps](t, newSteps)
	if letPass(r, 6*time.Second); s.Passing || s.Stepped {
		t.Error("somebody walks past in the first fight")
	}
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	s.Begin(b)
	s.Begin(b)
	if !s.Passing {
		t.Fatal("nobody in the third")
	}
	spoonBasics(r)
	big := r.Enemy.Chains[1].Next()
	r.Enemy.Bar.start(big, 10*time.Second)
	r.Enemy.Bar.Charged = 6 * time.Second
	r.Hero.Bar.start(r.Hero.Chains[1].Next(), 10*time.Second)
	r.Hero.Bar.Charged = 500 * time.Millisecond // under 10 percent
	r.Hero.Energy = 0
	b.Dt = 2 * time.Second
	if s.Pass(b); !s.Dust || s.Stepped {
		t.Error("the dust does not come first")
	}
	if s.Pass(b); !s.Stepped || r.Enemy.Bar.Charged != 2700*time.Millisecond || r.Hero.Bar.Charged != 0 || r.Hero.Energy != 1 {
		t.Errorf("the step leaves %v, %v and %d energy", r.Enemy.Bar.Charged, r.Hero.Bar.Charged, r.Hero.Energy)
	}
	r.Enemy.Bar.Charged = 9 * time.Second
	if s.Pass(b); r.Enemy.Bar.Charged != 9*time.Second || r.Hero.Deeds.Counts[stepKey] != 1 {
		t.Error("it steps twice")
	}
}

func TestTheStepWaitsForHalfAMove(t *testing.T) {
	r, s := ring[*Steps](t, newSteps)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: 5 * time.Second}
	s.Begin(b)
	s.Begin(b)
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), 10*time.Second)
	r.Enemy.Bar.Charged = 4 * time.Second
	if s.Pass(b); s.Stepped {
		t.Error("too early")
	}
}

func TestLampsComeOn(t *testing.T) {
	r, l := ring[*Lamps](t, newLamps)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	spoonBasics(r)
	if l.Lit != 0 {
		t.Error("the basic attack lights one")
	}
	if l.Won(b); l.Lit != 0 {
		t.Error("the first foe lights one")
	}
	if l.Won(b); l.Lit != 1 || r.Hero.Deeds.Counts[lampKey] != 1 {
		t.Errorf("%d lamps after two", l.Lit)
	}
}

func TestAFoeThatBurnsDownLightsALamp(t *testing.T) {
	r, l := ring[*Lamps](t, newLamps)
	r.Enemy.give(Burn, 3, &r.Hero)
	if r.Enemy.Fighter.Carries(Burn) == 0 {
		t.Fatal("it does not burn")
	}
	r.Enemy.HP = 1
	for range 1000 {
		if r.Outcome != Fighting {
			break
		}
		letPass(r, frame)
	}
	if r.Outcome != Won || l.Lit != 1 {
		t.Errorf("%v with %d lamps", r.Outcome, l.Lit)
	}
}

func TestTheClamp(t *testing.T) {
	r, d := ring[*Dockmaster](t, newDockmaster)
	costly, one, two := buttons(t, r)
	cheap(r, costly)
	spoonBasics(r)
	if letPass(r, clampFirst-clampShows+2*frame); d.Wiggles != costly || d.Held != 0 {
		t.Fatalf("%d wiggles, %d is held", d.Wiggles, d.Held)
	}
	if letPass(r, clampShows); d.Held != costly || r.Hero.CanPress(costly) {
		t.Fatalf("%d is held", d.Held)
	}
	spoonBasics(r)
	if d.Loose != 0 {
		t.Error("the basic attack frees it")
	}
	press(r, one, false)
	if press(r, two, false); d.Held != 0 || d.Doubled != costly || r.Hero.Chains[costly].Rests {
		t.Fatalf("%+v", d)
	}
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	if got := d.Weigh(b, Blow{Index: costly, Pressed: true, Damage: 10}); got != 20 {
		t.Errorf("it does %d of 10", got)
	}
	if press(r, costly, false); d.Doubled != 0 {
		t.Error("it stays strong")
	}
}

func TestTheClampOpensByItself(t *testing.T) {
	r, d := ring[*Dockmaster](t, newDockmaster)
	costly, _, _ := buttons(t, r)
	cheap(r, costly)
	letPass(r, clampFirst+2*frame)
	if d.Held != costly {
		t.Fatal("not held")
	}
	if letPass(r, ClampStays); d.Held != 0 || d.Doubled != 0 || r.Hero.Chains[costly].Rests {
		t.Errorf("%+v", d)
	}
	if letPass(r, clampEvery-ClampStays); d.Held != costly {
		t.Error("it does not come again after ten seconds")
	}
}

func TestTheClampWaitsForWhatLoads(t *testing.T) {
	r, d := ring[*Dockmaster](t, newDockmaster)
	costly, _, _ := buttons(t, r)
	cheap(r, costly)
	letPass(r, clampFirst-clampShows+2*frame)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: clampShows, Rng: r.game.rng}
	r.Hero.Bar.start(r.Hero.Chains[costly].Next(), time.Minute)
	r.Hero.charging = costly
	if d.Pass(b); d.Held != 0 || r.Hero.Chains[costly].Rests {
		t.Fatal("it clamps what loads")
	}
	r.Hero.Bar.Move = nil
	if d.Pass(b); d.Held != costly {
		t.Error("it does not clamp afterwards")
	}
	if letPass(r, clampEvery+2*frame); d.Held != costly {
		t.Error("it leaves the next one out")
	}
}

func TestTheClampIsGoneAfterAVictory(t *testing.T) {
	r, d := ring[*Dockmaster](t, newDockmaster)
	costly, _, _ := buttons(t, r)
	cheap(r, costly)
	letPass(r, clampFirst+2*frame)
	r.fallen()
	if d.Held != 0 || r.Hero.Chains[costly].Rests {
		t.Error("it is still clamped")
	}
}

func TestTheMatchesBurn(t *testing.T) {
	r, l := ring[*LordMatchbox](t, newLordMatchbox)
	spoonBasics(r)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	b.Dt = matchEvery
	if l.Pass(b); l.Matches != matches-1 || !l.Burns {
		t.Fatalf("%+v", l)
	}
	theirs := Blow{Theirs: true, Damage: 100}
	if got := l.Weigh(b, theirs); got != 133 {
		t.Errorf("%d of 100", got)
	}
	if l.Struck(b, theirs); l.Weigh(b, theirs) != 100 {
		t.Error("it burns on")
	}
	for range matches - 1 {
		l.Pass(b)
	}
	if l.Out() || l.Edges() != (Edges{}) {
		t.Error("the last one still burns")
	}
	l.Struck(b, theirs)
	if e := l.Edges(); !l.Out() || e.FoeSpeed != -darkSlower || e.FoeForce != -darkSofter {
		t.Errorf("%+v", e)
	}
	if l.Won(b); l.Windows != windowsLeast {
		t.Errorf("%d windows", l.Windows)
	}
	l.Matches = 5
	if l.Won(b); l.Windows != 5 {
		t.Errorf("%d windows", l.Windows)
	}
}

func TestTheWheelRolls(t *testing.T) {
	r, w := ring[*Wheel](t, newWheel)
	spoonBasics(r)
	if w.Next != RollEvery {
		t.Error("the basic attack delays it")
	}
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: RollEvery - RollShows}
	if w.Pass(b); !w.Shadow() || w.Rolls != 0 {
		t.Error("no shadow")
	}
	hp := r.Hero.HP
	b.Dt = RollShows
	if w.Pass(b); w.Rolls != 1 || r.Hero.HP != hp-rollHits {
		t.Errorf("%d rolls, %d HP lost", w.Rolls, hp-r.Hero.HP)
	}
	costly := r.Hero.chain("basic_heavy")
	if press(r, costly, false); w.Next != RollEvery+rollLater {
		t.Errorf("%v until it rolls", w.Next)
	}
	armor := slices.IndexFunc(Pieces[:], func(p Piece) bool { return p.ID == "dented_armor" })
	w.Feel(b, Blow{Pressed: true, Move: &r.Hero.Chains[armor].Skill.Stages[0]})
	if w.Still != Pause(rollStops) {
		t.Error("the armor does not hold it")
	}
}

func TestTheRopes(t *testing.T) {
	r, w := ring[*Wheel](t, newWheel)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: frame}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if w.Pass(b); !w.Foot || w.Tied {
		t.Fatal("no foot")
	}
	b.Dt = time.Hour
	w.Still = Pause(2 * time.Hour)
	if w.Pass(b); w.Kick >= 1 {
		t.Error("the foot comes down")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 4
	b.Dt = frame
	if w.Pass(b); !w.Tied || w.Foot || w.Ropes != 1 {
		t.Fatalf("%+v", w)
	}
	costly := r.Hero.chain("basic_heavy")
	spoonBasics(r)
	if w.Ropes != 1 {
		t.Error("the basic attack ties a rope")
	}
	press(r, costly, false)
	if press(r, costly, true); w.Ropes != 2 {
		t.Errorf("%d ropes: the perfect second hit is one", w.Ropes)
	}
	for range 8 {
		press(r, costly, false)
	}
	if w.Ropes != ropesMost || w.Edges().FoeSpeed != -ropesMost*ropeSlows {
		t.Errorf("%d ropes", w.Ropes)
	}
}
