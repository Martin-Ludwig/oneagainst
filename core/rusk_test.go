package core

import (
	"slices"
	"testing"
	"time"
)

// antRing is a fight against the rule of King Ant in which the foe itself stands still.
func antRing(t *testing.T) (*Run, *KingAnt) {
	t.Helper()
	r, k := ring[*KingAnt](t, newKingAnt)
	r.Enemy.Halt = time.Hour
	return r, k
}

func TestKingAntLiftsAndThrows(t *testing.T) {
	r, k := antRing(t)
	var clock time.Duration
	until := func(done func() bool) {
		for !done() && clock < time.Minute {
			letPass(r, frame)
			clock += frame
		}
	}
	near := func(want time.Duration) bool { return (clock - want).Abs() <= 2*frame }
	for i, want := range []Hoist{LiftsCrumb, LiftsSugar, LiftsRiva, LiftsCrumb} {
		start := liftFirst + time.Duration(i)*liftEvery
		if until(func() bool { return k.Holds != LiftsNothing }); k.Holds != want || !near(start) {
			t.Fatalf("lift %d is %v at %v, want %v at %v", i, k.Holds, clock, want, start)
		}
		ours, his := r.Hero.HP, r.Enemy.HP
		if until(func() bool { return k.Holds == LiftsNothing }); !near(start + liftHolds) {
			t.Fatalf("lift %d ends at %v", i, clock)
		}
		thrown, landed := int(throwHits*r.Enemy.factor(&r.Hero)+0.5), 0
		if want == LiftsRiva {
			thrown, landed = 0, dropHits
		}
		if ours-r.Hero.HP != thrown || his-r.Enemy.HP != landed {
			t.Errorf("lift %d: we lose %d, want %d, he loses %d, want %d", i, ours-r.Hero.HP, thrown, his-r.Enemy.HP, landed)
		}
	}
	if r.Hero.Deeds.Counts[dropKey] != 0 {
		t.Error("a throw counts as a drop")
	}
}

// damage is what one press of the skill does to him.
func damage(r *Run, i int) int {
	hp := r.Enemy.HP
	r.Hero.Energy = MaxEnergy
	press(r, i, false)
	return hp - r.Enemy.HP
}

func TestACostlyHitDropsItOnce(t *testing.T) {
	r, k := antRing(t)
	i := r.Hero.chain("basic_heavy")
	blows := &Skill{ID: "blows", Name: "Blows", Stages: []Move{{Name: "Blows", Time: time.Second, Energy: -1, Effects: []Effect{{Do: doDamage, Amount: 10, Hits: 3}, {Do: doDamage, Amount: 10}}}}}
	blows.link()
	r.Hero.Chains[i].Skill = blows
	usual := damage(r, i)
	letPass(r, liftFirst+frame)
	if d := damage(r, i); d != usual+dropHits || k.Holds != LiftsNothing {
		t.Errorf("%d damage, want %d, holding %v", d, usual+dropHits, k.Holds)
	}
	if d := damage(r, i); d != usual {
		t.Errorf("it falls twice: %d", d)
	}
	hp := r.Hero.HP
	if letPass(r, liftHolds); r.Hero.HP != hp {
		t.Error("he throws what he has dropped")
	}
	if n := r.Hero.Deeds.Counts[dropKey]; n != 1 {
		t.Errorf("%d drops counted", n)
	}
}

func TestTheBasicAttackDropsNothing(t *testing.T) {
	r, k := antRing(t)
	letPass(r, liftFirst+frame)
	press(r, 0, false)
	press(r, 0, true)
	if k.Holds != LiftsCrumb || r.Hero.Deeds.Counts[dropKey] != 0 {
		t.Errorf("he holds %v after the basic attack", k.Holds)
	}
}

func TestTheyStrikeTogetherWhileRivaIsUp(t *testing.T) {
	a := Areas[0]
	a.Trick, a.Also = newKingAnt, []func() Trick{newKnot}
	g := NewGame(Options{Store: &memStore{}})
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP, r.Enemy.Halt = 9999, 9999, 9999, 9999, time.Hour
	at := func(want func(Trick) bool) Trick { return r.Enemy.Tricks[slices.IndexFunc(r.Enemy.Tricks, want)] }
	k := at(func(x Trick) bool { _, ok := x.(*KingAnt); return ok }).(*KingAnt)
	knot := at(func(x Trick) bool { _, ok := x.(*Knot); return ok }).(*Knot)
	i := r.Hero.chain("basic_heavy")
	usual := damage(r, i)
	letPass(r, liftFirst+2*liftEvery+frame)
	knot.Tied, knot.Turns = true, knot.Needs()
	if d := damage(r, i); d <= usual || knot.Tight() {
		t.Errorf("the joint move does %d, alone %d", d, usual)
	}
	if k.Holds != LiftsRiva || r.Hero.Inside != Nobody || r.Hero.Deeds.Counts[dropKey] != 0 {
		t.Errorf("he holds %v", k.Holds)
	}
}

func TestKingAntFallsWhileHeHoldsRiva(t *testing.T) {
	r, k := antRing(t)
	letPass(r, liftFirst+2*liftEvery+frame)
	if k.Holds != LiftsRiva {
		t.Fatalf("he holds %v", k.Holds)
	}
	r.Enemy.HP = 1
	press(r, r.Hero.chain("basic_heavy"), false)
	letPass(r, 2*frame)
	if k.Holds != LiftsNothing || r.Hero.Inside != Nobody {
		t.Errorf("he still holds %v", k.Holds)
	}
}

func TestRivaLandingCanEndIt(t *testing.T) {
	r, k := antRing(t)
	letPass(r, liftFirst+2*liftEvery+frame)
	r.Enemy.HP = dropHits
	if letPass(r, liftHolds+frame); r.Outcome != Won || k.Holds != LiftsNothing {
		t.Errorf("outcome %v, holding %v", r.Outcome, k.Holds)
	}
}

func TestKingAntSpeaks(t *testing.T) {
	r, _ := antRing(t)
	if letPass(r, frame); len(r.Enemy.said) != 0 {
		t.Fatal("he speaks too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, liftFirst+2*liftEvery+frame)
	if !slices.Equal(r.Enemy.said, []string{textHeavierCheese, textPutMeDown}) {
		t.Errorf("said %q", r.Enemy.said)
	}
}
