package core

import (
	"slices"
	"testing"
)

// riding is a fight with one of the Smalls in the pocket.
func riding(t *testing.T, key string) (*Run, *Pocket) {
	t.Helper()
	r, k := ring[*Pocket](t, func() Trick { return newPocket(&Small{Key: key}) })
	r.place = r.Enemy.Tricks
	r.Enemy.Power = 1
	return r, k
}

func TestEmberBitesOncePerFight(t *testing.T) {
	r, _ := riding(t, smallEmber)
	r.Enemy.give(Shield, 50, &r.Enemy.Fighter)
	press(r, 0, false)
	if got := r.Enemy.states[Burn].left; got != emberBurns {
		t.Fatalf("the foe burns for %v, behind its shield as well", got)
	}
	r.Enemy.drop(Burn)
	press(r, 0, false)
	if r.Enemy.Has(Burn) > 0 {
		t.Error("it bites twice")
	}
	r.meet()
	press(r, 0, false)
	if r.Enemy.Has(Burn) == 0 {
		t.Error("it does not bite the next foe")
	}
}

func TestDotHealsAfterAFight(t *testing.T) {
	r, _ := riding(t, smallDot)
	r.Hero.HP = 50
	r.fallen()
	if r.Hero.HP != 50+dotHeals {
		t.Errorf("%d HP", r.Hero.HP)
	}
}

func TestBobbinSavesAChange(t *testing.T) {
	r, k := riding(t, smallBobbin)
	knot := newKnot().(*Knot)
	r.Enemy.Tricks = append(r.Enemy.Tricks, knot)
	k.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	knot.Tied, knot.Turns = true, KnotTurns-1
	if !knot.Tight() {
		t.Error("the knot is not tight yet")
	}
}

func TestOldTackPricks(t *testing.T) {
	r, _ := riding(t, smallTack)
	hp := r.Enemy.HP
	b := Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	for _, x := range r.Enemy.Tricks {
		x.Struck(&b, Blow{Move: &Move{}, Theirs: true, Damage: 5})
		x.Struck(&b, Blow{Move: &Move{}, Theirs: true})
	}
	if r.Enemy.HP != hp-tackPricks {
		t.Errorf("it lost %d HP", hp-r.Enemy.HP)
	}
}

func TestHushWakesOncePerRun(t *testing.T) {
	r, _ := riding(t, smallHush)
	r.Hero.HP = 0
	letPass(r, frame)
	if r.Outcome != Fighting || r.Hero.HP != hushWakes {
		t.Fatalf("%v with %d HP", r.Outcome, r.Hero.HP)
	}
	r.meet()
	r.Hero.HP = 0
	letPass(r, frame)
	if r.Outcome != Lost {
		t.Error("they got up twice")
	}
}

func TestHushWakesOncePerRush(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile = upTo("")
	smalls = append(smalls, Small{Key: smallHush, Name: "x", After: smalls[0].After})
	defer func() { smalls = smalls[:len(smalls)-1] }()
	g.Profile.Pocket = smallHush
	m := &Rush{World: &Worlds[0], Bosses: Worlds[0].places(), Rule: &RushRules[0], game: g, Trial: true}
	m.start()
	r := g.Screen.(*Run)
	r.Hero.HP = 0
	r.wake()
	if !r.Hero.Alive() {
		t.Fatal("they stay down")
	}
	r.Outcome = Won
	m.over(r)
	r = g.Screen.(*Run)
	r.Hero.HP = 0
	if r.wake(); r.Hero.Alive() {
		t.Error("they got up twice")
	}
	m.start()
	if g.Screen.(*Run).pocket().Done {
		t.Error("a new row does not begin anew")
	}
}

func TestChoosingWhoTravelsAlong(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	if g.Profile.Riding() != nil {
		t.Fatal("somebody is there from the start")
	}
	g.showEquipment(0, func() {})
	if slices.ContainsFunc(g.Screen.(*Equipment).Buttons, func(b Button) bool { return b.Label == TextPocket }) {
		t.Error("the pocket shows too early")
	}
	g.Profile = upTo("")
	n := len(smalls)
	smalls = append(smalls, Small{Key: "a", Name: "A", After: smalls[0].After}, Small{Key: "b", Name: "B", After: smalls[0].After})
	defer func() { smalls = smalls[:n] }()
	if who := g.Profile.Riding(); who.Key != "b" {
		t.Errorf("%s rides, not the last one", who.Key)
	}
	g.showPockets(func() {})
	m := g.Screen.(*Pockets)
	m.Buttons[0].Do()
	if g.Profile.Riding() == m.Smalls[0] {
		t.Error("a look already chooses")
	}
	m.Buttons[len(m.Smalls)].Do()
	if g.Profile.Riding() != m.Smalls[0] {
		t.Error("the button does not choose")
	}
	g.startRun(Areas[0])
	if k := g.Screen.(*Run).pocket(); k == nil || k.Who != m.Smalls[0] {
		t.Error("nobody is in the pocket of an old place")
	}
}
