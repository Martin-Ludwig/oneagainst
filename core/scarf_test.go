package core

import (
	"slices"
	"testing"
	"time"
)

// shift is a fight with Overtime, at the moment when her clock begins to run.
func shift(t *testing.T) (*Run, *Overtime) {
	t.Helper()
	r, o := ring[*Overtime](t, newOvertime)
	for o.Shovel.Clock == 0 {
		letPass(r, frame)
	}
	return r, o
}

// shovelled lets time pass until she has so many shovels.
func shovelled(t *testing.T, r *Run, o *Overtime, n int) {
	t.Helper()
	for range 2000 {
		if o.Shovels == n {
			return
		}
		letPass(r, frame)
	}
	t.Fatalf("%d shovels, want %d", o.Shovels, n)
}

func TestOvertimeShovels(t *testing.T) {
	r, o := shift(t)
	if letPass(r, shovelEvery-3*frame); o.Shovels != 0 || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Errorf("%d shovels too early", o.Shovels)
	}
	if letPass(r, 4*frame); o.Shovels != 1 || r.Enemy.edge(foeSpeed, heroSpeed) != shovelFast {
		t.Errorf("%d shovels after %v", o.Shovels, shovelEvery)
	}
	if !slices.Contains(r.Enemy.said, textOneMoreThing) {
		t.Error("she does not say that there is one more thing")
	}
	if letPass(r, shovelEvery); o.Shovels != 2 || r.Enemy.edge(foeSpeed, heroSpeed) != 2*shovelFast {
		t.Errorf("%d shovels after twice the time", o.Shovels)
	}
}

func TestACostlyHitPutsOffTheShovel(t *testing.T) {
	r, o := shift(t)
	left := o.Shovel.Left()
	press(r, 0, false)
	if press(r, 0, true); o.Shovel.Left() != left {
		t.Error("the basic attack puts it off")
	}
	// none shovelled yet
	if press(r, r.Hero.chain("basic_heavy"), false); o.Shovel.Left() != left+shovelLater || o.Shovels != 0 {
		t.Errorf("%v are left, want %v", o.Shovel.Left(), left+shovelLater)
	}
	if letPass(r, left+shovelLater/2); o.Shovels != 0 {
		t.Error("she shovels on time")
	}
	if letPass(r, shovelLater); o.Shovels != 1 {
		t.Error("she does not shovel afterwards")
	}
}

func TestOvertimeWhistlesByAccident(t *testing.T) {
	r, o := shift(t)
	shovelled(t, r, o, ShovelsMost-1)
	// the whistle in the middle of her big move
	big := &overtimeSkills[1].Stages[0]
	o.Shovel.Clock = o.Shovel.Every - frame
	r.Enemy.Bar.start(big, time.Minute)
	letPass(r, 2*frame)
	if o.Still == 0 || r.Enemy.Bar.Move != nil {
		t.Fatal("the big move goes on")
	}
	if !slices.Contains(r.Enemy.said, textEndOfTheShift) || r.Hero.Deeds.Counts[whistleKey] != 1 {
		t.Error("the whistle is neither said nor counted")
	}
	left := o.Shovel.Left()
	if press(r, r.Hero.chain("basic_heavy"), false); o.Shovel.Left() != left {
		t.Error("a hit counts during the whistle")
	}
	for range int(WhistleStops/frame) - 4 { // her fire may still burn meanwhile, she herself does nothing
		if letPass(r, frame); r.Enemy.Bar.Move != nil || o.Shovels != ShovelsMost {
			t.Fatal("she does not stand still")
		}
	}
	if letPass(r, 5*frame); o.Still != 0 || o.Shovels != 0 || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Errorf("%d shovels after the whistle", o.Shovels)
	}
	// without a single pressed skill she whistles again
	for range 2000 {
		if r.Hero.Deeds.Counts[whistleKey] == 2 {
			break
		}
		letPass(r, frame)
	}
	r.tally()
	if n := r.game.Profile.Counts[whistleKey]; n != 2 {
		t.Errorf("%d whistles are kept, want 2", n)
	}
}

func TestOvertimeIsTheBossOfTheShifts(t *testing.T) {
	if _, ok := scarfAct.Bosses["shifts"].Trick().(*Overtime); !ok {
		t.Error("the boss has no rule")
	}
}
