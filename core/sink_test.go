package core

import (
	"testing"
	"time"
)

func bout(r *Run, dt time.Duration) *Bout {
	return &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: dt, Rng: r.game.rng}
}

// atTheDrain is a fight with the drain and the Plug.
func atTheDrain(t *testing.T) (*Run, *Drain, *Plug) {
	t.Helper()
	a := Areas[0]
	a.Trick, a.Also = newDrain, []func() Trick{newPlug}
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty = Normal
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	var d *Drain
	var p *Plug
	for _, x := range r.Enemy.Tricks {
		switch x := x.(type) {
		case *Drain:
			d = x
		case *Plug:
			p = x
		}
	}
	return r, d, p
}

func TestTheDrainNeverTakesTheLastEnergy(t *testing.T) {
	for _, c := range []struct{ has, keeps int }{{0, 0}, {1, 1}, {2, 1}, {MaxEnergy, MaxEnergy - 1}} {
		r, d := ring[*Drain](t, newDrain)
		r.Hero.Energy, r.Enemy.Energy = c.has, c.has
		d.Pass(bout(r, drainFirst-drainShows-frame))
		if d.Swirls {
			t.Error("the water turns too early")
		}
		if d.Pass(bout(r, frame)); !d.Swirls || r.Hero.Energy != c.has {
			t.Error("the water does not turn first")
		}
		d.Pass(bout(r, drainShows))
		if r.Hero.Energy != c.keeps || r.Enemy.Energy != c.keeps || !d.Flows {
			t.Errorf("%d energy: %d and %d are left", c.has, r.Hero.Energy, r.Enemy.Energy)
		}
		if d.Left != drainEvery {
			t.Errorf("it pulls again in %v", d.Left)
		}
	}
}

func TestTheCurrentCarriesOneCostlyHit(t *testing.T) {
	r, d := ring[*Drain](t, newDrain)
	costly := r.Hero.chain("basic_heavy")
	press(r, costly, false)
	plain := r.Enemy.MaxHP - r.Enemy.HP
	d.Flows = true
	press(r, 0, false)
	if press(r, 0, true); !d.Flows {
		t.Error("the basic attack uses the current")
	}
	hp := r.Enemy.HP
	press(r, costly, false)
	if got := hp - r.Enemy.HP; got != plain*(100+flowMore)/100 || d.Flows || r.Hero.Deeds.Counts[currentKey] != 1 {
		t.Errorf("%d damage instead of %d more than %d", got, flowMore, plain)
	}
	hp = r.Enemy.HP
	if press(r, costly, false); hp-r.Enemy.HP != plain {
		t.Error("the current lasts")
	}
}

func TestTheCurrentStaysWithItsFoe(t *testing.T) {
	r, d := ring[*Drain](t, newDrain)
	d.Flows = true
	d.Begin(bout(r, 0))
	if d.Flows || d.Left != drainFirst {
		t.Error("the current goes on to the next foe")
	}
}

func TestTheDrainSaysWhatItIs(t *testing.T) {
	r, d := ring[*Drain](t, newDrain)
	d.Pass(bout(r, drainFirst))
	if r.Twist.Text != textThatsTheDrain {
		t.Errorf("%q is said first", r.Twist.Text)
	}
	r.Enemy.speak(TwistShown)
	if r.Enemy.line != textNowItPushes {
		t.Errorf("%q is said afterwards", r.Enemy.line)
	}
}

func TestTheSpongeSwallowsTwoOfThree(t *testing.T) {
	r, s := ring[*Sponge](t, newSponge)
	for i := range 6 {
		hp := r.Enemy.HP
		press(r, 0, i%2 == 0)
		if landed := r.Enemy.HP < hp; landed != (i%3 == 0) {
			t.Errorf("hit %d lands: %v", i+1, landed)
		}
	}
	if s.Gulps != gulpsToSpill || s.Wringing != Pause(spillLoads) || s.Edges().FoeSpeed != -20 {
		t.Errorf("%d gulps, wringing %v, %d%%", s.Gulps, s.Wringing, s.Edges().FoeSpeed)
	}
	hp := r.Enemy.HP
	if press(r, r.Hero.chain("basic_guard"), false); s.Wringing == 0 || r.Enemy.HP != hp {
		t.Error("a skill without damage ends it")
	}
	if !s.Pass(bout(r, 0)) {
		t.Error("he goes on attacking while he wrings")
	}
}

// full is a Sponge that wrings himself out.
func full(t *testing.T) (*Run, *Sponge) {
	t.Helper()
	r, s := ring[*Sponge](t, newSponge)
	for range 6 {
		press(r, 0, false)
	}
	return r, s
}

func TestACostlyHitAtTheLastMomentCounts(t *testing.T) {
	r, s := full(t)
	costly := r.Hero.chain("basic_heavy")
	hp := r.Enemy.HP
	press(r, costly, false)
	plain := hp - r.Enemy.HP - spillBack
	r, s = full(t)
	if !s.Pass(bout(r, spillLoads-frame)) {
		t.Fatal("he does not stand still")
	}
	hp, ours := r.Enemy.HP, r.Hero.HP
	press(r, costly, false)
	s.Pass(bout(r, frame))
	if hp-r.Enemy.HP != plain+spillBack || r.Hero.HP != ours || s.Gulps != 0 || s.Wringing != 0 {
		t.Errorf("he lost %d, we %d, %d gulps", hp-r.Enemy.HP, ours-r.Hero.HP, s.Gulps)
	}
}

func TestASpongeThatIsLeftAlone(t *testing.T) {
	r, s := full(t)
	ours, theirs := r.Hero.HP, r.Enemy.HP
	r.Enemy.hurt(1, 1) // poison and burns are no hits
	if s.Pass(bout(r, spillLoads-frame)); s.Wringing == 0 || r.Enemy.HP != theirs-1 {
		t.Fatal("something else ends it")
	}
	s.Pass(bout(r, frame))
	want := int(22*r.Enemy.factor(&r.Hero) + 0.5)
	if ours-r.Hero.HP != want || s.Gulps != 0 || s.Edges().FoeSpeed != 0 {
		t.Errorf("we lost %d HP, want %d", ours-r.Hero.HP, want)
	}
}

func TestTheBasicAttackAloneMovesNeitherDrainNorPlug(t *testing.T) {
	r, d, p := atTheDrain(t)
	d.Flows, p.Up, p.Left = true, true, plugStands
	for range 9 {
		press(r, 0, true)
	}
	if !d.Flows || !p.Up || p.Hits != 0 || r.Hero.Deeds.Counts[currentKey] != 0 {
		t.Errorf("flows %v, up %v after %d hits", d.Flows, p.Up, p.Hits)
	}
}

func TestThePlugStandsUp(t *testing.T) {
	r, d, p := atTheDrain(t)
	letPass(r, plugFirst-plugShows-2*frame)
	if p.Rising || p.Up {
		t.Error("too early")
	}
	if letPass(r, 4*frame); !p.Rising || p.Up {
		t.Error("nobody sees it coming")
	}
	letPass(r, plugShows)
	if !p.Up || d.Flows || d.Left > plugDrains {
		t.Errorf("up %v, flows %v, drain in %v", p.Up, d.Flows, d.Left)
	}
	r.Hero.Energy = 5
	if letPass(r, plugDrains); r.Hero.Energy != 4 || d.Flows {
		t.Errorf("%d energy, flows %v", r.Hero.Energy, d.Flows)
	}
	if letPass(r, plugStands-plugDrains+frame); p.Up {
		t.Error("he does not sit down by himself")
	}
	if letPass(r, plugSits+frame); !p.Up {
		t.Error("he does not stand up again")
	}
}

func TestTwoCostlyHitsSitThePlugDown(t *testing.T) {
	r, _, p := atTheDrain(t)
	costly := r.Hero.chain("basic_heavy")
	press(r, costly, false)
	sitting := r.Enemy.MaxHP - r.Enemy.HP
	p.Up, p.Left = true, plugStands
	hp := r.Enemy.HP
	if press(r, costly, false); p.Hits != 1 || hp-r.Enemy.HP != sitting*(100+plugMore)/100 {
		t.Errorf("%d hits, %d damage", p.Hits, hp-r.Enemy.HP)
	}
	if press(r, costly, false); p.Up || p.Left != plugSits {
		t.Error("he stands on")
	}
	// The first hit while he stands, the second after he has sat down.
	p.Up, p.Left = true, plugStands
	press(r, costly, false)
	p.Pass(bout(r, plugStands))
	press(r, costly, false)
	if p.Up || p.Hits != 0 {
		t.Errorf("%d hits are kept", p.Hits)
	}
}

func TestBeatingThePlugWhileHeStands(t *testing.T) {
	for _, up := range []bool{true, false} {
		r, _, p := atTheDrain(t)
		if up {
			p.Up, p.Left, p.Hits = true, plugStands, 1
		}
		r.Enemy.HP = 1
		press(r, r.Hero.chain("basic_heavy"), false) // the second hit and the victory at once
		r.fallen()
		r.tally()
		if n := r.game.Profile.Counts[standingKey]; n == 1 != up {
			t.Errorf("standing %v counts %d", up, n)
		}
	}
}
