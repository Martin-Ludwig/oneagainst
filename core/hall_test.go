package core

import (
	"testing"
	"time"
)

// night is the start of the finale in the opera.
func night(t *testing.T) (*Game, *Run) {
	t.Helper()
	g := NewGame(Options{})
	g.startRun(goodNight)
	return g, g.Screen.(*Run)
}

func TestNoiseWakesTheHall(t *testing.T) {
	g, r := night(t)
	if r.Hero.CanPress(1) || r.Hero.CanPress(3) || !r.Hero.CanPress(0) {
		t.Fatal("her pieces work although she sleeps")
	}
	g.Update(Input{Key: Key(r.Hero.Place(1) + 1)}, frame)
	if r.Twist.Text != textRivaAsleep {
		t.Errorf("a sleeping button answers %q", r.Twist.Text)
	}
	r.Hero.Deeds.Loud++
	g.Update(Input{}, frame)
	if r.Hall.Awake() != 1 || r.Hero.PartnerSleeps {
		t.Errorf("%d awake, she sleeps: %v", r.Hall.Awake(), r.Hero.PartnerSleeps)
	}
	r.Hero.Deeds.Loud += 20
	g.Update(Input{}, frame)
	if r.Hall.Awake() != HallSeats {
		t.Errorf("%d awake", r.Hall.Awake())
	}
	r.Enemy.Deeds.Big += 5 // so many lullabies
	g.Update(Input{}, frame)
	if r.Hall.Awake() != 1 || !r.Hall.Seats[herSeat].Awake {
		t.Errorf("%d awake after the lullabies", r.Hall.Awake())
	}
}

func TestHerPotWakesThePartner(t *testing.T) {
	g, r := night(t)
	r.Hero.HP, r.Hero.MaxHP = 9999, 9999
	wait(g, potFallsAfter+2*frame)
	if r.Hero.PartnerSleeps {
		t.Error("she still sleeps")
	}
}

// She cannot be beaten. Whoever goes on wakes her, whoever waits has won.
func TestDoingNothingWins(t *testing.T) {
	g, r := night(t)
	g.Profile.AutoAttack = true
	r.Enemy.change(Hit{HP: -5000})
	g.Update(Input{}, frame)
	if !r.Enemy.Alive() || !r.Hall.Tired {
		t.Fatal("a hard hit beats her")
	}
	for range 3 {
		wait(g, time.Second)
		g.Update(Input{Key: 1}, frame)
	}
	if r.Outcome != Fighting || r.Hall.Almost != 3 || r.Hero.Bar.Move != nil {
		t.Fatalf("outcome %v after %d presses", r.Outcome, r.Hall.Almost)
	}
	wait(g, stillFor+2*frame)
	if r.Outcome != Won || !g.Profile.beaten(goodNight.ID) {
		t.Error("she does not fall asleep")
	}
}
