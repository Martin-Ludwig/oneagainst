package core

import (
	"slices"
	"testing"
	"time"
)

// peacefulRun is a run in which a foe who never attacks has just come in.
func peacefulRun(t *testing.T, area, id string) *Run {
	t.Helper()
	r := tenFights(area)
	r.Enemy = newEnemy(kindOf("oneroom", id), 1, false)
	r.greet(id)
	r.meet()
	r.Intro = 0
	r.layout()
	return r
}

// tenFights is a run with all its fights.
func tenFights(area string) *Run {
	g := NewGame(Options{Store: &memStore{}})
	a := areaByID(area)
	a.Words, a.Midway = nil, Midway{}
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	return r
}

func leave(r *Run) { r.Update(Input{Key: KeySelect}, time.Second/60) }

func TestLeavingInPeace(t *testing.T) {
	r := peacefulRun(t, "oneroom", "metronome")
	for range 600 {
		r.Update(Input{}, time.Second/60)
	}
	if r.Hero.Bar.Move != nil || r.Enemy.HP < r.Enemy.MaxHP || r.Enemy.Bar.Move != nil || r.Hero.HP < r.Hero.MaxHP {
		t.Fatal("somebody has begun a fight by himself")
	}
	r.Hero.Energy = 6
	r.Update(Input{Key: KeyX}, time.Second/60)
	energy := r.Hero.Energy
	leave(r)
	if !r.Enemy.Parted || !r.Between() || r.gold != r.Area.Gold || r.Hero.Bar.Move != nil || r.Hero.Energy != energy {
		t.Errorf("the goodbye did not end the fight: %+v, gold %d", r.Enemy.Parted, r.gold)
	}
	if n := r.game.Profile.Tallies["quietside"].Foes; n != 0 || r.flawless != 0 {
		t.Errorf("a goodbye counts as a victory: %d, %d", n, r.flawless)
	}
	if r.game.Profile.Counts[peaceKey] != 1 {
		t.Error("the goodbye was not counted")
	}
}

func TestTheLastHitCountsMore(t *testing.T) {
	r := peacefulRun(t, "oneroom", "metronome")
	r.Enemy.HP = 0
	leave(r)
	if r.Enemy.Parted || r.game.Profile.Tallies["quietside"].Foes != 1 {
		t.Error("the goodbye took the victory away")
	}
}

func TestOthersHaveStartedIt(t *testing.T) {
	r := peacefulRun(t, "oneroom", "metronome")
	r.Enemy.Peaceful = false
	r.layout()
	if b := r.Buttons[len(r.Buttons)-3]; b.Label != TextLeavePeace || !b.Disabled || b.Why != textThisOneStarted {
		t.Errorf("button %+v", b)
	}
	if leave(r); r.Enemy.Parted {
		t.Error("it was left in peace anyway")
	}
}

func TestNotTooManyPeacefulFoes(t *testing.T) {
	for range 40 {
		r := tenFights("oneroom")
		calm := 0
		for s := 1; s < r.Area.Stages; s++ {
			if r.Enemy.Peaceful {
				calm++
			}
			r.Road = nil
			r.nextStage()
		}
		if r.Enemy.Boss != r.Enemy.Peaceful {
			t.Fatal("the last one is Philippa, who never attacks")
		}
		if calm > peacefulMost {
			t.Fatalf("%d peaceful foes in one run", calm)
		}
	}
}

// What only some players see has a picture to look at, and no key of its own in a saved game.
func TestTheHintCanBeLookedAt(t *testing.T) {
	d := detours()
	if len(d) != 1 || d[0].Key != "nothing_is_wrong_detour" || d[0].Slides[0].Key != "alone_empty_boat_talk" {
		t.Fatalf("detours %v", d)
	}
	if slices.ContainsFunc(everyScene(), func(s Scene) bool { return s.Key == d[0].Key }) {
		t.Error("it is among the scenes that are saved")
	}
	if !slices.Contains(Shots("ringboats"), "scene/nothing_is_wrong_detour/0") {
		t.Error("nobody looks at it")
	}
}

// Whoever fights her hears about the friend outside, whoever leaves hears it from her.
func TestTheHintIsNeverLost(t *testing.T) {
	for _, left := range []bool{false, true} {
		p := &NewGame(Options{Store: &memStore{}}).Profile
		p.Challenges = append(p.Challenges, "oneroom/"+bossKey)
		if left {
			p.Counts[philippaKey] = 1
		}
		s := sequelTo("oneroom")
		hint := len(s.end(p).Slides) > len(s.Home.Slides)
		if v := p.runVisits(); len(v) != 1 || (v[0].Key == "right_length") != left || hint == left {
			t.Errorf("left %t: visits %v, hint outside %t", left, v, hint)
		}
		if p.occasion() != nil {
			t.Error("Thursday comes before the end of the act")
		}
		p.Seen = append(p.Seen, ending.Key, s.Home.Key)
		if o := p.occasion(); o == nil || o.Key != "this_thursday" {
			t.Error("no Thursday")
		}
	}
}
