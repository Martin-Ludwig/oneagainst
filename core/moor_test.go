package core

import (
	"slices"
	"testing"
	"time"
)

// roped is a fight against the rope with both heroes, and the buttons of a skill of each.
func roped(t *testing.T) (r *Run, rope *Rope, tau, riva int) {
	t.Helper()
	r, rope = ring[*Rope](t, newRope)
	r.Hero.Duo = true
	r.Enemy.Chains = []Chain{{Skill: ropeSkills[0]}, {Skill: ropeSkills[1]}} // its own moves
	of := func(h Hero) int {
		i := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool { return c.Skill.Slot != Auto && heroOf(c.Skill) == h })
		if i < 0 {
			t.Fatalf("no skill of hero %d", h)
		}
		return i
	}
	return r, rope, of(Tau), of(Riva)
}

// pull lets time go by for the rope alone.
func pull(r *Run, rope *Rope, d time.Duration) bool {
	return rope.Pass(&Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: d})
}

// begun lets the fight go on until the foe may move.
func begun(r *Run) {
	for r.Intro > 0 {
		r.Update(Input{}, frame)
	}
}

func TestRopeIsTheBossOfTheGangway(t *testing.T) {
	i := slices.IndexFunc(Places(), func(a Area) bool { return a.Set.ID == "gangway" })
	if i < 0 || Places()[i].Boss.trick == nil {
		t.Fatal("the boss has no rule")
	}
	if _, ok := Places()[i].Boss.trick().(*Rope); !ok {
		t.Error("its rule is not the rope")
	}
}

func TestRopeIgnoresTheBasicAttack(t *testing.T) {
	r, rope, _, _ := roped(t)
	hers := 0
	for i := range 20 {
		hers += one(r.Hero.Hers(r.Hero.Chains[0].Next()))
		press(r, 0, i%2 == 0)
	}
	if hers == 0 || hers == 20 {
		t.Fatalf("Riva made %d of 20 basic moves", hers)
	}
	if rope.Left || rope.Right || rope.Rest != 0 || r.Hero.Deeds.Counts[heldKey] != 0 {
		t.Errorf("%+v", rope)
	}
}

func TestRopeHeldByOneDoesNotRest(t *testing.T) {
	r, rope, tau, _ := roped(t)
	press(r, tau, false)
	press(r, tau, true)
	if !rope.Left || rope.Right || rope.Rest != 0 || r.Hero.Deeds.Counts[heldKey] != 0 {
		t.Errorf("%+v", rope)
	}
}

func TestRopeRestsWithBothEndsHeld(t *testing.T) {
	r, rope, tau, riva := roped(t)
	press(r, tau, false)
	pull(r, rope, ropeTurns)
	if !rope.Turn.Other || !rope.Left {
		t.Fatalf("an end does not stay held over the turn: %+v", rope)
	}
	press(r, riva, false) // a heal counts as well
	if rope.Rest != Pause(RopeRests) || r.Hero.Deeds.Counts[heldKey] != 1 || rope.Pulling() {
		t.Fatalf("%+v", rope)
	}
	clock := rope.Turn.Clock
	if !pull(r, rope, RopeRests-time.Millisecond) || !rope.Left || !rope.Right {
		t.Error("the rest ends too early")
	}
	if pull(r, rope, time.Millisecond) || rope.Rest != 0 || rope.Left || rope.Right {
		t.Errorf("the rest does not end: %+v", rope)
	}
	if rope.Turn.Clock != clock || !rope.Turn.Other {
		t.Error("the clock of the turns does not go on where it was")
	}
}

func TestRopeKeepsWhatItLoadsWhileItRests(t *testing.T) {
	r, rope, tau, riva := roped(t)
	begun(r)
	jerk := &ropeSkills[1].Stages[0]
	r.Enemy.charging = 0
	r.Enemy.Bar.start(jerk, jerk.Time)
	r.Enemy.Bar.Charged = jerk.Time / 2
	press(r, tau, false)
	press(r, riva, false)
	hp := r.Hero.HP
	letPass(r, RopeRests-2*frame)
	if r.Enemy.Bar.Move != jerk || r.Enemy.Bar.Charged != jerk.Time/2 || r.Hero.HP != hp {
		t.Fatalf("the bar went on to %v, HP %d of %d", r.Enemy.Bar.Charged, r.Hero.HP, hp)
	}
	// half of it is left, and the rope is taut again
	left := jerk.Time / 2 * 100 / (100 + ropeFast)
	letPass(r, 2*frame+left-4*frame)
	if r.Enemy.Bar.Move != jerk || rope.Rest != 0 {
		t.Fatalf("it lands too early: %+v", rope)
	}
	if letPass(r, 8*frame); r.Enemy.Bar.Move == jerk {
		t.Error("it does not land with the time that was left")
	}
}

// lost is what button i of the heroes and the tug of the rope do in a fresh fight, with much
// power on both sides so that rounding does not matter. Without set the rope has no say.
func lost(t *testing.T, i int, set func(*Rope)) (ours, theirs int) {
	t.Helper()
	r, rope, _, _ := roped(t)
	if set == nil {
		r.Enemy.Tricks, r.Hero.against = nil, nil
	} else {
		set(rope)
	}
	r.Hero.Power, r.Enemy.Power = 1000, 1000
	r.Enemy.HP, r.Enemy.MaxHP, r.Hero.HP, r.Hero.MaxHP = 99999, 99999, 99999, 99999
	strike(r, i, false)
	ours = 99999 - r.Enemy.HP
	r.Hero.states, r.Hero.HP = [statusCount]state{}, 99999
	r.Enemy.land(0, &r.Hero, false)
	return ours, 99999 - r.Hero.HP
}

func near(got, base, percent int) bool {
	want := base * percent / 100
	return got >= want-2 && got <= want+2
}

func TestRopeTautAndSlack(t *testing.T) {
	_, _, tau, _ := roped(t)
	for _, c := range []struct {
		when       string
		slack      bool
		fast, hard int
	}{{"taut", false, 120, 80}, {"slack", true, 80, 120}} {
		set := func(rope *Rope) { rope.Turn.Other = c.slack }
		for _, i := range []int{0, tau} {
			ours, theirs := lost(t, i, nil)
			a, b := lost(t, i, set)
			if ours == 0 || theirs == 0 || !near(a, ours, c.hard) || !near(b, theirs, c.hard) {
				t.Errorf("%s, button %d: %d and %d, want %d%% of %d and %d", c.when, i, a, b, c.hard, ours, theirs)
			}
		}
		r, rope, _, _ := roped(t)
		set(rope)
		move, tug := r.Hero.Chains[tau].Next(), r.Enemy.Chains[0].Next()
		speed, foeSpeed := r.Hero.speed(move), r.Enemy.speed(tug)
		r.Enemy.Tricks, r.Hero.against = nil, nil
		usual, foeUsual := r.Hero.speed(move), r.Enemy.speed(tug)
		if speed != usual*time.Duration(c.fast)/100 || foeSpeed != foeUsual*time.Duration(c.fast)/100 {
			t.Errorf("%s: the bars run at %d and %d, usually %d and %d", c.when, speed, foeSpeed, usual, foeUsual)
		}
	}
}

func TestRopeTurnsEverySixSeconds(t *testing.T) {
	r, rope, _, _ := roped(t)
	for _, slack := range []bool{true, false} { // at 6 and at 12 s
		if pull(r, rope, ropeTurns-time.Millisecond); rope.Turn.Other == slack {
			t.Errorf("slack %v: it turns too early", slack)
		}
		if pull(r, rope, time.Millisecond); rope.Turn.Other != slack {
			t.Errorf("slack %v: it does not turn", slack)
		}
	}
}

func TestRopeShowsWhichShipPulls(t *testing.T) {
	r, rope, _, _ := roped(t)
	if !rope.Pulling() || rope.Ours {
		t.Fatal("the Agreeable does not pull first")
	}
	pull(r, rope, ropeTurns)
	if rope.Pulling() || !rope.Ours {
		t.Error("somebody pulls while it is slack")
	}
	if pull(r, rope, ropeTurns-ropeWarns); !rope.Pulling() || !rope.Turn.Other || !rope.Ours {
		t.Error("our ship does not warn")
	}
	pull(r, rope, ropeWarns)
	pull(r, rope, ropeTurns)
	if rope.Ours {
		t.Error("the ships do not take turns")
	}
}

func TestRopeTakesMoreWhileItRests(t *testing.T) {
	_, _, tau, _ := roped(t)
	base, _ := lost(t, tau, nil)
	for _, slack := range []bool{false, true} {
		got, _ := lost(t, tau, func(rope *Rope) {
			rope.Turn.Other = slack
			rope.Left, rope.Right, rope.Rest = true, true, Pause(RopeRests)
		})
		if !near(got, base, 100+ropeOpen) {
			t.Errorf("slack %v: %d, want 125%% of %d", slack, got, base)
		}
	}
}

func TestRopeHoldsNothingWhileItRests(t *testing.T) {
	r, rope, tau, riva := roped(t)
	press(r, tau, false)
	press(r, riva, false)
	press(r, tau, false)
	press(r, riva, false)
	if rope.Rest != Pause(RopeRests) || r.Hero.Deeds.Counts[heldKey] != 1 {
		t.Fatalf("%+v", rope)
	}
	pull(r, rope, RopeRests)
	if rope.Left || rope.Right {
		t.Errorf("an end is held afterwards: %+v", rope)
	}
}

func TestRopeStartsAfreshWithEveryFight(t *testing.T) {
	r, rope, tau, riva := roped(t)
	press(r, tau, false)
	pull(r, rope, ropeTurns)
	press(r, riva, false)
	rope.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if *rope != (Rope{Turn: Turns{Every: ropeTurns}}) {
		t.Errorf("%+v", rope)
	}
}

func TestRopeSaysEachLineOnce(t *testing.T) {
	r, rope, tau, riva := roped(t)
	said := func(want string) {
		t.Helper()
		if r.Twist.Text != want {
			t.Errorf("%q is said, want %q", r.Twist.Text, want)
		}
		r.Twist.Text = ""
	}
	pull(r, rope, ropeTurns)
	said(textGoneSlack)
	press(r, riva, false)
	said(textRivaHolds)
	press(r, tau, false)
	said(textNobodyPull)
	pull(r, rope, RopeRests)
	press(r, tau, false)
	press(r, riva, false)
	pull(r, rope, RopeRests)
	pull(r, rope, ropeTurns)
	pull(r, rope, ropeTurns)
	said("")
	r.Enemy.HP = r.Enemy.MaxHP / 2
	pull(r, rope, frame)
	said(textAskTheRope)
	pull(r, rope, frame)
	said("")
}

func TestRopeFallsToOneHeroAlone(t *testing.T) {
	for _, h := range []Hero{Tau, Riva} {
		r, rope, tau, riva := roped(t)
		i := tau
		if h == Riva {
			i = riva
		}
		r.Enemy.HP, r.Enemy.MaxHP = 340, 340
		for n := 0; n < 300 && r.Enemy.HP > 0; n++ {
			press(r, i, false)
			press(r, 0, false)
			letPass(r, frame)
		}
		if r.Enemy.HP > 0 || rope.Rest != 0 || r.Hero.Deeds.Counts[heldKey] != 0 {
			t.Errorf("hero %d alone: %d HP left, %+v", h, r.Enemy.HP, rope)
		}
	}
}
