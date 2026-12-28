package core

import (
	"slices"
	"testing"
	"time"
)

// atTheDoor starts the fight with the Doorman, who waits already.
func atTheDoor(t *testing.T) *Run {
	t.Helper()
	_, r := inEvenfield(t, "pass")
	if m := r.Enemy.Manners; m == nil || m.Waits != mannersWait || r.Enemy.Bar.Move != nil {
		t.Fatalf("he does not wait: %+v", m)
	}
	r.Hero.Might, r.Hero.Pace = 0, 0
	r.Hero.Tireless = true
	return r
}

// untilHe lets time pass until ok, without any skill of the heroes.
func untilHe(t *testing.T, r *Run, ok func() bool) {
	t.Helper()
	for i := 0; !ok(); i++ {
		if r.advance(frame); i > 2000 {
			t.Fatal("that never happens")
		}
	}
}

func (r *Run) presses(i int, s *Skill) {
	r.Hero.Chains[i].Skill = s
	r.Hero.Energy = MaxEnergy
	r.Hero.land(i, &r.Enemy.Fighter, false)
}

func TestTheDoormanLetsOthersGoFirst(t *testing.T) {
	r := atTheDoor(t)
	e := &r.Enemy
	passes(r, mannersWait/2)
	if e.Bar.Move != nil {
		t.Fatal("he does not wait")
	}
	r.presses(1, pricey(5, 0, 0))
	r.advance(frame)
	if e.Manners.Waits != 0 || e.Bar.Move == nil || !e.Bar.Move.Big || e.Manners.Steps != 1 {
		t.Fatalf("a skill does not make him begin: %+v", e.Manners)
	}
	energy := e.Energy
	untilHe(t, r, func() bool { return e.Manners.Waits > 0 })
	if e.Energy != energy-2 || e.Energy != startEnergy || e.Manners.Steps != 0 {
		t.Errorf("the first one cost him something: %d", e.Energy)
	}
	passes(r, mannersWait+2*frame) // the basic attack goes on meanwhile and does not count
	if e.Manners.Waits > 0 || e.Manners.Steps != 1 {
		t.Error("he waits forever")
	}
	if got := e.Manners.extra(); got != 1.25 {
		t.Errorf("his next move is %v times as hard", got)
	}
}

func TestPushingIn(t *testing.T) {
	r := atTheDoor(t)
	h, e := &r.Hero, &r.Enemy
	untilHe(t, r, e.MayPush)
	r.presses(1, pricey(5, 0, 0))
	if r.advance(frame); e.Manners.Outraged() || e.Bar.Move == nil {
		t.Fatal("the gap is open too early")
	}
	untilHe(t, r, func() bool { return e.gapes() })
	h.land(0, &e.Fighter, true)
	if r.advance(frame); e.Manners.Outraged() {
		t.Fatal("the basic attack is no push")
	}
	r.presses(2, pricey(0, 0, 0))
	r.advance(frame)
	if !e.Manners.Outraged() || e.Manners.Whole != shockLasts || e.Bar.Move != nil || h.Deeds.Pushed != 1 || r.game.Profile.Pushes != 1 {
		t.Fatalf("%+v after %d", e.Manners, h.Deeds.Pushed)
	}
	hp := e.HP
	h.Traits, h.Waiting = nil, nil
	r.presses(1, pricey(20, 0, 0))
	if got := hp - e.HP; got != 30 {
		t.Errorf("outraged he takes %d", got)
	}
	e.Chains[insistMove].Cooldown = time.Hour
	untilHe(t, r, func() bool { return e.Bar.Move != nil })
	if e.Manners.Waits > 0 || e.Manners.Steps != 0 {
		t.Error("he waits after a push")
	}
	untilHe(t, r, func() bool { return e.Bar.Progress() > .8 })
	r.presses(1, pricey(5, 0, 0))
	if r.advance(frame); h.Deeds.Pushed != 1 {
		t.Error("a small move can be pushed above half")
	}
	e.HP = e.MaxHP / 3
	untilHe(t, r, func() bool { return e.Bar.Move != nil && !e.Bar.Move.Big && e.Bar.Progress() > .6 })
	r.presses(1, pricey(5, 0, 0))
	if r.advance(frame); h.Deeds.Pushed != 2 || e.Manners.Whole != shockLastsLow {
		t.Error("a small move cannot be pushed below half")
	}
}

func TestEveryForkOfTheQueueSaysSomethingElse(t *testing.T) {
	forks := smoothAreas[0].Forks
	if len(forks.Lines) != len(forks.Before) {
		t.Errorf("%d lines for %d forks", len(forks.Lines), len(forks.Before))
	}
	for i, line := range forks.Lines {
		if slices.Index(forks.Lines, line) != i || len(line) > 70 {
			t.Errorf("%q", line)
		}
	}
}

func TestTheEndOfTheQueue(t *testing.T) {
	p := &Profile{Seen: []string{smoothArrival.Key}, Challenges: []string{"gate/" + bossKey}}
	if p.won(&smooth) || slices.ContainsFunc(p.visits(), func(s Scene) bool { return s.Key == queueEnd.Key }) {
		t.Error("it ends before the boss")
	}
	p.Challenges = append(p.Challenges, "pass/"+bossKey)
	if p.finish(); !slices.Contains(p.Finished, "smooth") || !slices.ContainsFunc(p.untold(p.visits()), func(s Scene) bool { return s.Key == queueEnd.Key }) {
		t.Error("it does not end after the boss")
	}
	if s := p.next(&smooth); s == nil || s.Soon {
		t.Errorf("the road leads to %+v", s)
	}
}

func TestQueue(t *testing.T) { measure(t, smoothAreas) }

func TestPlaceInLine(t *testing.T) {
	for n, want := range map[int]string{1: "1st in line", 2: "2nd in line", 3: "3rd in line", 4: "4th in line", 10: "10th in line"} {
		if got := PlaceInLine(n); got != want {
			t.Errorf("place %d reads %q, want %q", n, got, want)
		}
	}
}
