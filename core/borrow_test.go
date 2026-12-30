package core

import (
	"testing"
	"time"
)

// costlySkill gives the hero a skill of one second in the place i, and returns i.
func costlySkill(r *Run, i int) int {
	s := &Skill{ID: "test", Name: "Test", Slot: Free, Stages: []Move{{Name: "Test", Time: time.Second, Energy: -1, Effects: []Effect{{Do: doDamage, Amount: 10}}}}}
	s.link()
	r.Hero.Chains[i] = Chain{Skill: s, pace: r.Hero.Pace}
	r.Hero.Energy = MaxEnergy
	return i
}

func onceMore(r *Run, i int) {
	r.Hero.Energy, r.Hero.Chains[i].Cooldown = MaxEnergy, 0
	r.Hero.press(i, &r.Enemy.Fighter)
}

func TestTheThirdCostlyMoveIsBorrowed(t *testing.T) {
	r, x := ring[*Borrow](t, newBorrow)
	i, usual := costlySkill(r, 1), r.Hero.takes(time.Second)
	press(r, 0, false)
	if press(r, 0, true); x.Ours != (Glass{}) {
		t.Fatalf("the basic attack counts: %+v", x.Ours)
	}
	press(r, i, false)
	if press(r, i, false); !x.Ours.Full() || x.Ours.Twice {
		t.Fatalf("%+v after two costly moves", x.Ours)
	}
	r.Hero.Deeds.Streak = 3
	hp, perfects := r.Enemy.HP, r.Hero.Deeds.Perfects
	onceMore(r, i)
	r.Update(Input{}, frame)
	if r.Enemy.HP >= hp || r.Hero.Last.Early || r.Hero.Deeds.Perfects != perfects || r.Hero.Deeds.Streak != 3 {
		t.Errorf("the third one does %d at once: %+v", hp-r.Enemy.HP, r.Hero.Last)
	}
	if x.Ours != (Glass{Twice: true}) || r.Hero.Chains[i].uses != 3 || r.Hero.Deeds.Counts[borrowKey] != 1 || !r.game.Profile.has(borrowSeen) {
		t.Errorf("%+v after it", x.Ours)
	}
	if onceMore(r, i); r.Hero.Bar.Time != 2*usual || !r.Hero.Bar.Twice || x.Ours.Twice {
		t.Errorf("the next one takes %v, want %v", r.Hero.Bar.Time, 2*usual)
	}
	was := r.Hero.Bar.Move
	if r.Hero.press(2, &r.Enemy.Fighter); r.Hero.Bar.Move != was || r.Hero.CanPress(2) || r.Hero.Chains[2].Refused == 0 {
		t.Error("another skill takes its place")
	}
	r.Hero.Bar.Charged = r.Hero.Bar.Time - frame
	if r.Hero.press(2, &r.Enemy.Fighter); r.Hero.Last.Move != was || !r.Hero.Last.Early {
		t.Error("it cannot be finished early")
	}
	r.Hero.Bar.Move = nil
	if onceMore(r, i); r.Hero.Bar.Time != usual {
		t.Errorf("the one after that takes %v", r.Hero.Bar.Time)
	}
}

// The second one is finished by pressing the third.
func TestAnEarlyFinishFillsTheGlass(t *testing.T) {
	r, x := ring[*Borrow](t, newBorrow)
	i, k := costlySkill(r, 1), costlySkill(r, 2)
	press(r, i, false)
	onceMore(r, i)
	r.Hero.Bar.Charged = r.Hero.Bar.Time - frame
	onceMore(r, k)
	if r.Update(Input{}, frame); !x.Ours.Twice || r.Hero.Chains[k].uses != 1 {
		t.Errorf("%+v, the third one landed %d times", x.Ours, r.Hero.Chains[k].uses)
	}
}

func TestABorrowedMoveBeatsAFoe(t *testing.T) {
	for _, lent := range []bool{false, true} {
		r, x := ring[*Borrow](t, newBorrow)
		i := costlySkill(r, 1)
		if lent {
			x.Ours.Moves = borrowEvery - 1
		}
		r.Enemy.HP = 1
		onceMore(r, i)
		if !lent {
			r.Hero.Bar.Charged = r.Hero.Bar.Time
		}
		r.Update(Input{}, frame)
		p := &r.game.Profile
		if n := p.Counts[byBorrow]; r.Enemy.Alive() || n != one(lent) || p.Counts[borrowKey] != one(lent) {
			t.Errorf("lent %v: %d foes, %d moves, alive %v", lent, n, p.Counts[borrowKey], r.Enemy.Alive())
		}
		if x.Ours.Twice != lent {
			t.Errorf("lent %v: %+v goes on to the next foe", lent, x.Ours)
		}
		if x.Begin(nil); x.beat || x.Ours.Twice != lent {
			t.Error("the next foe begins with the wrong glass")
		}
	}
}

func TestAMoveOfBothCountsOnce(t *testing.T) {
	r, x := ring[*Borrow](t, newBorrow)
	k := &Knot{Tied: true, Turns: KnotTurns}
	r.Enemy.Tricks = append(r.Enemy.Tricks, k)
	r.Hero.against = r.Enemy.Tricks
	i := costlySkill(r, 1)
	x.Ours.Moves = borrowEvery - 1
	onceMore(r, i)
	r.Update(Input{}, frame)
	if k.Turns != 0 || x.Ours != (Glass{Twice: true}) || r.Hero.Deeds.Counts[borrowKey] != 1 {
		t.Errorf("the knot has %d turns, %+v", k.Turns, x.Ours)
	}
}

func TestTheFoeBorrowsToo(t *testing.T) {
	r, x := ring[*Borrow](t, newBorrow)
	e := &r.Enemy
	big := &Skill{ID: "big", Name: "Big", Slot: Free, Stages: []Move{{Name: "Big", Time: 2 * time.Second, Big: true, Effects: []Effect{{Do: doDamage, Amount: 5}}}}}
	big.link()
	e.Chains = append(e.Chains[:1:1], Chain{Skill: big})
	if e.land(0, &r.Hero, false); x.Theirs.Moves != 0 {
		t.Error("its basic attack counts")
	}
	e.land(1, &r.Hero, false)
	if e.land(1, &r.Hero, false); !x.Theirs.Full() || x.Ours.Moves != 0 {
		t.Fatalf("%+v after two big ones", x.Theirs)
	}
	hp, uses := r.Hero.HP, e.Chains[1].uses
	e.Chains[1].Cooldown = 0
	e.press(1, &r.Hero)
	if e.advance(frame, &r.Hero); r.Hero.HP >= hp || e.Chains[1].uses != uses+1 || !x.Theirs.Twice {
		t.Errorf("the third one does not land at once: %+v", x.Theirs)
	}
	e.press(0, &r.Hero)
	if e.Bar.Twice || !x.Theirs.Twice {
		t.Error("its basic attack pays")
	}
	e.Bar.Move, e.Chains[1].Cooldown = nil, 0
	if e.press(1, &r.Hero); e.Bar.Time != 4*time.Second || x.Theirs.Twice {
		t.Errorf("the next big one takes %v", e.Bar.Time)
	}
}
