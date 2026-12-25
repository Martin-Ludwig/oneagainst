package core

import (
	"testing"
	"time"
)

func TestPauseStopsTheFight(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	wait(g, introShown)
	tap(t, g, r.Buttons[0].Label)
	g.Update(Input{Right: true}, frame)
	chosen, bar, spent := r.Selected, r.Hero.Bar.Time, r.Time

	g.Update(Input{Pause: true}, frame)
	if !r.Paused || !g.Keys {
		t.Fatal("start does not pause")
	}
	wait(g, 5*time.Second)
	g.Update(Input{Key: KeyL}, frame) // a skill must not work now
	if r.Hero.Bar.Time != bar || r.Time != spent {
		t.Error("the fight goes on during the pause")
	}
	g.Update(Input{Down: true}, frame)
	g.Update(Input{Pause: true}, frame)
	if r.Paused || r.Selected != chosen {
		t.Errorf("paused %v with button %d, want to go on with %d", r.Paused, r.Selected, chosen)
	}
	wait(g, 2*frame)
	if r.Time == spent {
		t.Error("the fight does not go on")
	}
}

func TestWaysOutOfThePause(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	for name, out := range map[string]func(){
		"continue": func() { tap(t, g, textContinue) },
		"back":     func() { g.Update(Input{Back: true}, frame) },
	} {
		tap(t, g, textPause)
		if !r.Paused {
			t.Fatal("the button does not pause")
		}
		out()
		if r.Paused || r.Fleeing() || g.Screen != Screen(r) {
			t.Errorf("%s does not lead back to the fight", name)
		}
	}
	tap(t, g, textPause)
	tap(t, g, textGiveUp)
	if g.Screen == Screen(r) {
		t.Error("giving up does not end the run")
	}
}

func TestNoPauseAfterTheFight(t *testing.T) {
	g := NewGame(Options{})
	r := beat(t, g, 0)
	g.Update(Input{Pause: true}, frame)
	if r.Paused {
		t.Error("a run that is over can be paused")
	}
}
