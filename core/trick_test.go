package core

import (
	"testing"
	"time"
)

// Lantern is the example for a trick, see docs/akte/regeln.md: a light goes from one side to
// the other. Whoever stands in it loads faster. Costly skills that hit in our own light
// count, and the third of them in one fight blinds the foe for a moment.
type Lantern struct {
	noTrick
	Side  Turns // Other is the side of the foe
	Hits  int   // that counted in this fight
	Blind Pause
}

const (
	lanternStays  = 6 * time.Second
	lanternSpeeds = 20 // percent
	lanternHits   = 3
	lanternBlinds = 3 * time.Second
	lanternKey    = "lantern_hits"
)

func newLantern() Trick { return &Lantern{Side: Turns{Every: lanternStays}} }

func (l *Lantern) Pass(b *Bout) (idle bool) {
	l.Side.Pass(b.Dt)
	if b.Halved() {
		b.Say("The light is getting low.")
	}
	return l.Blind.Pass(b.Dt)
}

func (l *Lantern) Feel(b *Bout, m Blow) {
	if l.Side.Other || !m.Pressed || !m.Costly() || m.Damage == 0 {
		return
	}
	b.Count(lanternKey)
	if l.Hits++; l.Hits == lanternHits {
		l.Blind = Pause(lanternBlinds)
		b.Empty()
	}
}

func (l *Lantern) Edges() Edges {
	if l.Side.Other {
		return Edges{FoeSpeed: lanternSpeeds}
	}
	return Edges{HeroSpeed: lanternSpeeds}
}

// ring is a fight with the trick, right before the first move, for the tests of all tricks.
// Neither side can lose it by accident.
func ring[T Trick](t *testing.T, make func() Trick) (*Run, T) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty = Normal
	a := Areas[0]
	a.Trick = make
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(T); ok {
			return r, x
		}
	}
	t.Fatal("the fight does not have the trick")
	return nil, *new(T)
}

// letPass lets the fight go on without a move of the heroes.
func letPass(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		r.Hero.Bar.Move = nil
		r.Update(Input{}, frame)
	}
}

// press lands the skill of a button, 0 is the basic attack, and lets the trick see it.
func press(r *Run, i int, early bool) {
	strike(r, i, early)
	r.Enemy.feel(&r.Hero)
}

func TestATrickRunsAFight(t *testing.T) {
	r, l := ring[*Lantern](t, newLantern)
	if l.Side.Other || r.Hero.edge(foeSpeed, heroSpeed) != lanternSpeeds || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("it does not begin on our side")
	}
	costly := r.Hero.chain("basic_heavy")
	press(r, 0, false)
	if press(r, 0, true); l.Hits != 0 {
		t.Error("the basic attack counts")
	}
	if press(r, costly, false); l.Hits != 1 || r.Hero.Deeds.Counts[lanternKey] != 1 {
		t.Errorf("%d hits after a costly one", l.Hits)
	}
	if letPass(r, lanternStays+frame); !l.Side.Other || r.Enemy.edge(foeSpeed, heroSpeed) != lanternSpeeds {
		t.Error("the light stays with us")
	}
	if press(r, costly, false); l.Hits != 1 {
		t.Error("a hit in their light counts")
	}
	letPass(r, lanternStays)
	press(r, costly, false)
	if press(r, costly, false); l.Blind == 0 || r.Enemy.Bar.Move != nil {
		t.Error("three hits do not blind it")
	}
	if letPass(r, lanternBlinds/2); r.Enemy.Bar.Move != nil {
		t.Error("it moves although it is blind")
	}
	if letPass(r, lanternBlinds/2); l.Blind != 0 {
		t.Error("it stays blind")
	}
	if r.Enemy.HP = r.Enemy.MaxHP / 3; len(r.Enemy.said) != 0 {
		t.Error("it says it too early")
	}
	if letPass(r, 2*frame); len(r.Enemy.said) != 1 {
		t.Error("it does not say how low the light is")
	}
	r.tally()
	if n := r.game.Profile.Counts[lanternKey]; n != 3 {
		t.Errorf("%d hits are kept, want 3", n)
	}
}
