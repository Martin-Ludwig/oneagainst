package core

import (
	"slices"
	"testing"
	"time"
)

func TestTheBasicAttackLightsNoWindow(t *testing.T) {
	r, l := ring[*NightLight](t, newNightLight)
	press(r, 0, false)
	if press(r, 0, true); l.Bright() != 0 {
		t.Error("the basic attack lights a window")
	}
}

func TestCostlyHitsLightWindows(t *testing.T) {
	r, l := ring[*NightLight](t, newNightLight)
	costly := r.Hero.chain("basic_heavy")
	ours, theirs := r.Hero.edge(foeForce, heroForce), r.Enemy.edge(foeForce, heroForce)
	harder := func(n int) bool {
		return r.Hero.edge(foeForce, heroForce) == ours+n*windowMore && r.Enemy.edge(foeForce, heroForce) == theirs+n*windowMore
	}
	press(r, costly, false)
	if l.Bright() != 1 || !harder(1) {
		t.Errorf("%d windows after one hit", l.Bright())
	}
	letPass(r, WindowStays/2)
	if press(r, costly, false); l.Bright() != 2 || !harder(2) {
		t.Errorf("%d windows after two hits", l.Bright())
	}
	if letPass(r, WindowStays/2+frame); l.Bright() != 1 || !harder(1) {
		t.Errorf("%d windows when the first is dark again", l.Bright())
	}
	if letPass(r, WindowStays/2); l.Bright() != 0 || !harder(0) {
		t.Errorf("%d windows stay bright", l.Bright())
	}
	if len(r.Enemy.said) != 1 {
		t.Errorf("%d lines", len(r.Enemy.said))
	}
}

func TestTheThirdWindowStopsEverybody(t *testing.T) {
	r, l := ring[*NightLight](t, newNightLight)
	costly := r.Hero.chain("basic_heavy")
	letPass(r, 2*time.Second)
	big := &r.Enemy.Chains[1].Skill.Stages[0]
	r.Enemy.Bar.start(big, time.Second)
	for range windowsMost {
		press(r, costly, false)
	}
	if l.Turning == 0 || r.Hero.Halt != WindowStops {
		t.Fatalf("turning %v, halted %v", l.Turning, r.Hero.Halt)
	}
	r.Hero.states = [statusCount]state{} // whatever still burns would take HP
	charged, hp := r.Enemy.Bar.Charged, r.Hero.HP
	for d := time.Duration(0); d < WindowStops-2*frame; d += frame {
		r.Update(Input{}, frame)
	}
	if r.Enemy.Bar.Move != big || r.Enemy.Bar.Charged != charged || r.Hero.HP != hp || l.Bright() != windowsMost {
		t.Errorf("the big move does not wait: %v of %v, %d windows", r.Enemy.Bar.Charged, charged, l.Bright())
	}
	letPass(r, 4*frame)
	if l.Turning != 0 || l.Bright() != 0 || r.Enemy.Bar.Move == big && r.Enemy.Bar.Charged == charged {
		t.Errorf("turning %v with %d windows, the foe at %v", l.Turning, l.Bright(), r.Enemy.Bar.Charged)
	}
}

func TestLettingSomebodySleepCounts(t *testing.T) {
	for hits, want := range map[int]int{windowsMost - 1: 1, windowsMost: 0} {
		r, _ := ring[*NightLight](t, newNightLight)
		costly := r.Hero.chain("basic_heavy")
		for i := range hits {
			if i == hits-1 {
				r.Enemy.HP = 1 // the last window and the win in one frame
			}
			press(r, costly, false)
		}
		letPass(r, frame)
		if r.Enemy.HP > 0 {
			t.Fatal("the foe still stands")
		}
		if n := r.game.Profile.Counts[wokeNobodyKey]; n != want {
			t.Errorf("%d windows: counted %d, want %d", hits, n, want)
		}
	}
}

// Riva takes the knock for the pipe only until she has opened the jar.
func TestTheKnockIsNoLongerThePipe(t *testing.T) {
	i := slices.IndexFunc(evenings, func(l lineOfDay) bool { return l.Key == "any_knock" })
	p := upTo("sleepingship")
	p.Seen = slices.DeleteFunc(p.Seen, func(key string) bool { return key == knockArrival.Key })
	if !evenings[i].When(&p) {
		t.Error("the evening is missing before the jar")
	}
	p.Seen = append(p.Seen, knockArrival.Key)
	if evenings[i].When(&p) {
		t.Error("she still thinks that it was the pipe")
	}
}
