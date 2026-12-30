package core

import (
	"slices"
	"strings"
	"testing"
)

// candle is the trick in a fight, with the HP of the order.
func candle(t *testing.T) (*Run, *HourCandle) {
	r, c := ring[*HourCandle](t, newHourCandle)
	r.Enemy.MaxHP, r.Enemy.HP = 350, 350
	return r, c
}

// burn lets her make a move and lets the rule see it.
func burn(r *Run, i int) {
	r.Enemy.land(i, &r.Hero, false)
	r.Enemy.play(frame, &r.Hero, r.game.rng)
}

func TestTheCandleBurnsForEveryMoveOfHers(t *testing.T) {
	r, c := candle(t)
	burn(r, 0)
	if c.Burned != 1 || r.Enemy.HP != 347 {
		t.Errorf("%d%% burned, %d HP left", c.Burned, r.Enemy.HP)
	}
	burn(r, 1)
	if c.Burned != 2 || r.Enemy.HP != 343 {
		t.Errorf("%d%% burned after a second move, %d HP left", c.Burned, r.Enemy.HP)
	}
	r.Hero.states[Decoy].n = 1
	burn(r, 0)
	if c.Burned != 3 {
		t.Errorf("%d%% burned, a move that misses is one as well", c.Burned)
	}
}

func TestTheBasicAttackDoesNotBurnTheCandle(t *testing.T) {
	r, c := candle(t)
	press(r, 0, false)
	press(r, 0, true)
	hp := r.Enemy.HP
	r.Enemy.play(frame, &r.Hero, r.game.rng)
	if c.Burned != 0 || c.Harder != 0 || r.Enemy.HP != hp {
		t.Errorf("%+v with %d HP", c, r.Enemy.HP)
	}
}

func TestTheCandleHitsHarderWhenLow(t *testing.T) {
	r, c := candle(t)
	for _, at := range []struct {
		hp, harder int
		line       string
	}{{234, 0, ""}, {233, CandleWarm, textTwoHoursLeft}, {117, CandleWarm, textTwoHoursLeft}, {116, CandleHot, textTenMinutesLeft}} {
		r.Enemy.HP = at.hp
		r.Enemy.play(frame, &r.Hero, r.game.rng)
		if c.Harder != at.harder || r.Enemy.edge(foeForce, heroForce) != at.harder {
			t.Errorf("at %d HP %d%% harder, want %d", at.hp, c.Harder, at.harder)
		}
		if at.line != "" && !slices.Contains(r.Enemy.said, at.line) {
			t.Errorf("at %d HP she does not say %q", at.hp, at.line)
		}
	}
	if len(r.Enemy.said) != 2 {
		t.Errorf("she says %q", r.Enemy.said)
	}
}

func TestAJumpOverBothSaysTheLastLineOnly(t *testing.T) {
	r, _ := candle(t)
	r.Enemy.HP = 50
	r.Enemy.play(frame, &r.Hero, r.game.rng)
	if !slices.Equal(r.Enemy.said, []string{textTenMinutesLeft}) {
		t.Errorf("she says %q", r.Enemy.said)
	}
}

func TestTheCandleGoesOutByItself(t *testing.T) {
	r := started(NewGame(Options{Store: &memStore{}}), shoesAreas[0])
	if !r.Enemy.Boss {
		t.Fatal("no boss")
	}
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP = 9999, 9999, 1
	r.Enemy.land(0, &r.Hero, false)
	r.Enemy.blows = nil
	letPass(r, stagePause)
	if r.Enemy.HP != 0 || r.Outcome != Won {
		t.Errorf("%d HP, outcome %v", r.Enemy.HP, r.Outcome)
	}
}

func TestTheCandleBeforeSheBurnsLow(t *testing.T) {
	for _, moves := range []int{CandleLow, CandleLow + 1} {
		r, _ := candle(t)
		for range moves {
			burn(r, 0)
		}
		r.fallen()
		if got, want := r.Hero.Deeds.Counts[lowKey] == 1, moves <= CandleLow; got != want {
			t.Errorf("%d moves count: %v", moves, got)
		}
	}
}

// The first name of a fork stands on the left.
func TestTheNapkinKnowsLeftFromRight(t *testing.T) {
	forks := shoesAreas[0].Forks
	left, right, _ := strings.Cut(forks.Line, "On the right")
	if !strings.Contains(forks.Names[0], "Quiet") || !strings.Contains(left, "quiet") || !strings.Contains(right, "taps his foot") {
		t.Errorf("%q for %q", forks.Line, forks.Names)
	}
}
