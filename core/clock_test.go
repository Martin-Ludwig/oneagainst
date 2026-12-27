package core

import (
	"testing"
	"time"
)

const quick = 2 // the gloves

// The clock of the basic attack finishes whatever is in the bar, once per move.
func TestClockFinishesEarly(t *testing.T) {
	g := NewGame(Options{})
	for name, in := range map[string]Input{"A": {Confirm: true}, "a tap": {Tap: &Point{clockArea.X + 5, clockArea.Y + 5}}} {
		g.startRun(Areas[0])
		r := g.Screen.(*Run)
		h := &r.Hero
		ready := func(share time.Duration) {
			r.Enemy.HP = r.Enemy.MaxHP
			r.Intro = 0
			h.goOn(&r.Enemy.Fighter)
			h.Bar.Charged = h.Bar.Time * share / 100
		}
		wait(g, frame)
		ready(95)
		g.Update(in, frame)
		if h.Bar.Counter != 2 || h.Bar.Progress() > 0.5 {
			t.Errorf("%s: the basic attack does not land early: %+v", name, h.Bar)
		}
		g.Update(in, frame)
		if h.Bar.Missed {
			t.Errorf("%s: a double tap spends the try", name)
		}

		ready(50)
		g.Update(in, frame)
		if h.Bar.Move == nil || !h.Bar.Missed || h.Chains[0].Refused == 0 || h.Bar.Counter != 2 {
			t.Errorf("%s: too early must only spend the try: %+v", name, h.Bar)
		}
		h.Bar.Charged = h.Bar.Time * 95 / 100
		g.Update(in, frame)
		if h.Bar.Counter != 2 {
			t.Errorf("%s: there is a second try", name)
		}

		h.Energy = MaxEnergy
		h.press(quick, &r.Enemy.Fighter)
		if !h.Charging(quick) {
			continue // one that works at once
		}
		h.Bar.Charged = h.Bar.Time * 95 / 100
		h.strike(&r.Enemy.Fighter)
		if h.Charging(quick) || h.Last.Move == nil || h.Last.Move.Skill != h.Chains[quick].Skill {
			t.Errorf("%s: it does not finish a skill", name)
		}
	}
}

// The d-pad selects nothing in a fight, so A is always the clock.
func TestDpadDoesNothingInAFight(t *testing.T) {
	g := NewGame(Options{})
	g.startRun(Areas[0])
	r := g.Screen.(*Run)
	wait(g, frame)
	before := r.Selected
	g.Update(Input{Right: true}, frame)
	if r.Selected != before {
		t.Error("the d-pad moves the selection")
	}
}
