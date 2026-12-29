package core

import (
	"slices"
	"testing"
	"time"
)

// vigil is a fight with Old Tusk at his 380 HP.
func vigil(t *testing.T) (*Run, *Vigil) {
	t.Helper()
	r, v := ring[*Vigil](t, newVigil)
	r.Enemy.HP, r.Enemy.MaxHP = 380, 380
	v.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	r.Intro = 0
	return r, v
}

// clockTo lets the fight go on until the clock of the vigil shows d.
func clockTo(r *Run, v *Vigil, d time.Duration) {
	for v.Clock < d {
		letPass(r, frame)
	}
}

// loss is what one press takes from him.
func loss(r *Run, i int, early bool) int {
	r.Enemy.HP, r.Hero.Energy = r.Enemy.MaxHP, MaxEnergy
	c := &r.Hero.Chains[i]
	c.Stage, c.left = 0, 0
	r.Hero.Waiting, r.Hero.before = nil, nil
	press(r, i, early)
	return r.Enemy.MaxHP - r.Enemy.HP
}

func TestOldTuskLeansByTurns(t *testing.T) {
	r, v := vigil(t)
	for _, c := range []struct {
		at               time.Duration
		flipper, leaning bool
	}{
		{4 * time.Second, false, false},
		{5*time.Second + 100*time.Millisecond, true, false},
		{6*time.Second + 100*time.Millisecond, false, true},
		{9*time.Second + 100*time.Millisecond, false, false},
		{11*time.Second + 100*time.Millisecond, true, false},
		{12*time.Second + 100*time.Millisecond, false, true},
	} {
		if clockTo(r, v, c.at); v.Flipper != c.flipper || v.Leaning != c.leaning {
			t.Errorf("at %v: flipper %v, leaning %v", c.at, v.Flipper, v.Leaning)
		}
	}
}

func TestTheEmptySideHitsHalf(t *testing.T) {
	r, v := vigil(t)
	heavy := r.Hero.chain("basic_heavy")
	full, basic := loss(r, heavy, false), loss(r, 0, false)
	if v.Touched || len(r.Enemy.said) != 0 {
		t.Fatal("he minds too early")
	}
	v.Leaning = true
	if n := loss(r, 0, true); n < basic || v.Touched || len(r.Enemy.said) != 0 {
		t.Errorf("the basic attack does %d of %d", n, basic)
	}
	if n := loss(r, heavy, false); n != full/2 || !v.Touched || !slices.Contains(r.Enemy.said, textMindHisTea) {
		t.Errorf("a skill does %d of %d", n, full)
	}
}

// The hit counts, not when the skill was pressed.
func TestTheMomentOfTheHitCounts(t *testing.T) {
	r, v := vigil(t)
	heavy := r.Hero.chain("basic_heavy")
	full := loss(r, heavy, false)
	r.Hero.Bar.Move = r.Hero.Chains[heavy].Next()
	v.Leaning = true
	if n := loss(r, heavy, false); n != full/2 {
		t.Errorf("he leans while it loads, and it does %d of %d", n, full)
	}
}

func TestOldTuskRestsAtAQuarter(t *testing.T) {
	r, v := vigil(t)
	r.Enemy.HP = 380 * 30 / 100
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	b.Harm(9999)
	if r.Enemy.HP != 95 {
		t.Fatalf("he is at %d HP, want 95", r.Enemy.HP)
	}
	r.Enemy.states[Poison], r.Enemy.states[Burn] = state{n: 20, left: time.Minute}, state{n: 20, left: time.Minute}
	r.Hero.states[Poison] = state{n: 20, left: time.Minute}
	hp := r.Hero.HP
	letPass(r, 5*time.Second)
	if !v.Resting || r.Offered() != 1 || r.Buttons[0].Label != buttonSitDown || r.Skills != 0 {
		t.Fatalf("resting %v, buttons %v", v.Resting, r.Buttons)
	}
	if slices.ContainsFunc(r.Buttons, func(b Button) bool { return b.Label == TextSkip }) {
		t.Error("Skip jumps over the button")
	}
	if r.Enemy.HP != 95 || r.Hero.HP != hp || r.Enemy.Has(Poison)+r.Enemy.Has(Burn) != 0 || r.Hero.Bar.Move != nil || r.Enemy.Bar.Move != nil {
		t.Errorf("the fight goes on: %d and %d HP", r.Enemy.HP, r.Hero.HP)
	}
}

// resting is a fight that has come to rest.
func resting(t *testing.T) (*Run, *Vigil) {
	t.Helper()
	r, v := vigil(t)
	r.Enemy.HP = 380 * 30 / 100
	r.Enemy.hurt(9999, 1)
	letPass(r, frame)
	if !v.Resting || r.Outcome != Fighting {
		t.Fatalf("resting %v, outcome %v", v.Resting, r.Outcome)
	}
	return r, v
}

func TestSittingDownWins(t *testing.T) {
	r, v := resting(t)
	r.Buttons[0].Do()
	if letPass(r, frame); r.Outcome != Won || !v.TauSits || !v.RivaSits {
		t.Errorf("outcome %v", r.Outcome)
	}
}

func TestTheTwoSitDownByThemselves(t *testing.T) {
	r, v := resting(t)
	if letPass(r, sitsAlone-4*frame); v.RivaSits || r.Outcome != Fighting {
		t.Fatal("Riva sits down too early")
	}
	if letPass(r, 8*frame); !v.RivaSits || v.TauSits || r.Outcome != Fighting {
		t.Errorf("Riva %v, Tau %v after ten seconds", v.RivaSits, v.TauSits)
	}
	if letPass(r, tauFollows); !v.TauSits || r.Outcome != Won {
		t.Errorf("outcome %v", r.Outcome)
	}
}

func TestOneWinForButtonAndClock(t *testing.T) {
	r, v := resting(t)
	v.Waited = sitsAlone + tauFollows - frame/2
	r.Buttons[0].Do()
	letPass(r, 3*frame)
	r.tally()
	if n := r.game.Profile.Counts[seatKey]; r.Outcome != Won || n != 1 {
		t.Errorf("outcome %v, counted %d times", r.Outcome, n)
	}
}

func TestATouchedChairDoesNotCount(t *testing.T) {
	r, v := vigil(t)
	v.Leaning = true
	press(r, r.Hero.chain("basic_heavy"), false)
	r.Enemy.HP = 100
	r.Enemy.hurt(9999, 1)
	letPass(r, frame)
	r.Buttons[0].Do()
	letPass(r, frame)
	r.tally()
	if r.Outcome != Won || r.game.Profile.Counts[seatKey] != 0 {
		t.Errorf("outcome %v, counted %d", r.Outcome, r.game.Profile.Counts[seatKey])
	}
}

func TestTheBasicAttackLeavesTheChairAlone(t *testing.T) {
	r, v := vigil(t)
	clockTo(r, v, LeansEvery+frame)
	press(r, 0, false)
	press(r, 0, true)
	if v.Touched || v.Resting || len(r.Enemy.said) != 0 {
		t.Errorf("%+v", v)
	}
}

func TestTheLampsHaveTheKnot(t *testing.T) {
	i := slices.IndexFunc(Places(), func(a Area) bool { return a.ID == "lamps" })
	a := Places()[i]
	if a.Boss.trick == nil || len(a.tricks()) != 1 {
		t.Fatal("a rule is missing")
	}
	if _, ok := a.tricks()[0].(*Knot); !ok {
		t.Error("it is not the knot")
	}
}
