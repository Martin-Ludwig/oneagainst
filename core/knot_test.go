package core

import "testing"

// The fights of these tests are those of hats_test.go.
func TestTheKnot(t *testing.T) {
	r, m := onHush(t, nil)
	k := m.Knot
	paid(r, onKick, false)
	paid(r, onHeavy, false)
	paid(r, onBreather, false)
	if k.Turns != 1 {
		t.Errorf("Tau, Tau, Riva: %d turns", k.Turns)
	}
	k.Turns, k.By = 0, Nobody
	tighten(r)
	if !k.Tight() {
		t.Fatalf("Tau, Riva, Tau, Riva: %d turns", k.Turns)
	}
	paid(r, onBreather, false)
	paid(r, onKick, false)
	paid(r, onGuard, false)
	paid(r, 0, true)
	r.Hero.give(Blind, 1, &r.Enemy.Fighter)
	paid(r, onHeavy, false)
	if !k.Tight() {
		t.Error("something loosens it that does not strike")
	}

	plain, p := onHush(t, nil)
	p.Knot.Turns = 0
	plain.Enemy.Tricks = plain.Enemy.Tricks[:1]
	plain.Hero.against = plain.Enemy.Tricks
	tighten(plain)
	want := takes(plain, onHeavy)
	r, m = onHush(t, nil)
	tighten(r)
	if n := takes(r, onHeavy); n < 2*want-1 || n > 2*want+1 {
		t.Errorf("together %d, alone %d", n, want)
	}
	if m.Knot.Turns != 0 || m.Knot.Jumped != 0 || r.Hero.Deeds.Counts[knotKey] != 1 {
		t.Errorf("afterwards %+v", m.Knot)
	}

	r, m = onHush(t, nil)
	r.Hero.Chains[onBreather], r.Hero.Chains[onGuard] = r.Hero.Chains[onKick], r.Hero.Chains[onHeavy]
	m.Knot.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	tighten(r)
	if m.Knot.Tied || m.Knot.Tight() || m.Knot.Turns != 0 {
		t.Errorf("a knot for one: %+v", m.Knot)
	}
}
