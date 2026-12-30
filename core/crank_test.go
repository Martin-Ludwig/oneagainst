package core

import (
	"slices"
	"testing"
	"time"
)

// ofHero gives the hero a costly skill with damage of this one of the two and returns its button.
func ofHero(t *testing.T, r *Run, who Hero) int {
	t.Helper()
	for _, s := range Skills {
		if heroOf(s) != who || len(s.Stages) != 1 {
			continue
		}
		if m := s.Stages[0]; m.Energy < 0 {
			// only its damage, so that nothing else changes what it does
			c := *s
			m.Effects, m.Follow, m.Link = []Effect{{Do: doDamage, Amount: 40}}, nil, nil
			c.Stages, c.Lasting = []Move{m}, nil
			c.link()
			r.Hero.Chains[int(who)] = Chain{Skill: &c}
			return int(who)
		}
	}
	t.Fatal("no such skill")
	return 0
}

// deals presses a button and returns what the foe lost.
func deals(r *Run, i int) int {
	hp := r.Enemy.HP
	r.Hero.Energy = MaxEnergy
	r.Hero.Chains[i].Cooldown = 0
	press(r, i, false)
	return hp - r.Enemy.HP
}

// muzzle keeps the foe from moving, so that only the rules hurt anybody.
func muzzle(r *Run) {
	for i := range r.Enemy.Chains {
		r.Enemy.Chains[i].Rests = true
	}
}

// still lets the time pass for the rules only.
func still(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		r.Enemy.play(frame, &r.Hero, r.game.rng)
	}
}

func TestABandSnapsAtWhoeverWasHitLast(t *testing.T) {
	r, b := ring[*Bands](t, newBands)
	i := r.Hero.chain("basic_heavy")
	press(r, 0, false)
	if press(r, 0, true); b.Left != 0 {
		t.Fatal("the basic attack stretches a band")
	}
	done := deals(r, i)
	if b.Left != bandWaits || b.Shakes() {
		t.Fatalf("%v left", b.Left)
	}
	still(r, time.Second)
	if deals(r, i); b.Left > bandWaits-time.Second {
		t.Error("a second one is stretched")
	}
	hp := r.Enemy.HP
	still(r, bandWaits)
	if lost := hp - r.Enemy.HP; lost != done*bandFoe/100 || b.Left != 0 || r.Hero.Deeds.Counts[snapKey] != 1 {
		t.Errorf("the foe lost %d of %d", lost, done)
	}

	deals(r, i)
	r.Enemy.land(0, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
	ours, theirs := r.Hero.HP, r.Enemy.HP
	still(r, bandWaits+frame)
	if ours-r.Hero.HP != bandHero || r.Enemy.HP != theirs || r.Hero.Deeds.Counts[snapKey] != 1 {
		t.Errorf("we lost %d and the foe %d", ours-r.Hero.HP, theirs-r.Enemy.HP)
	}
	if !r.game.Profile.has(bandSeen) || r.Twist.Text != textThatWasMine {
		t.Errorf("%q is said", r.Twist.Text)
	}

	deals(r, i)
	r.Enemy.land(0, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
	press(r, 0, false)
	hp = r.Enemy.HP
	if still(r, bandWaits+frame); r.Enemy.HP >= hp {
		t.Error("the basic attack does not turn it")
	}
}

func TestABandBeatsNoHero(t *testing.T) {
	r, b := ring[*Bands](t, newBands)
	deals(r, r.Hero.chain("basic_heavy"))
	r.Hero.HP, b.AtUs = 1, true
	if still(r, bandWaits+frame); r.Hero.HP != 1 {
		t.Errorf("%d HP", r.Hero.HP)
	}
}

func TestABandEndsWithTheFoeAndCanEndIt(t *testing.T) {
	r, b := ring[*Bands](t, newBands)
	i := r.Hero.chain("basic_heavy")
	deals(r, i)
	r.Enemy.HP = 1
	muzzle(r)
	letPass(r, bandWaits+stagePause+10*frame)
	if r.Outcome != Won {
		t.Errorf("the band does not win: %v with %d HP", r.Outcome, r.Enemy.HP)
	}
	r, b = ring[*Bands](t, newBands)
	deals(r, i)
	r.Enemy.HP = 0
	if letPass(r, 2*frame); b.Left != 0 {
		t.Error("the band stays")
	}
}

func TestTheKnotOfBandsGetsThinAndLetsGo(t *testing.T) {
	r, k := ring[*KnotOfBands](t, newKnotOfBands)
	i := r.Hero.chain("basic_heavy")
	muzzle(r)
	still(r, knotEvery-2*frame)
	if deals(r, i); k.Open != 0 || k.Thin != 0 {
		t.Fatal("it is thin too early")
	}
	still(r, 3*frame)
	press(r, 0, false)
	if press(r, 0, true); k.Thin == 0 || k.Open != 0 {
		t.Fatal("the basic attack opens it")
	}
	hp := r.Hero.HP
	if still(r, knotThin); r.Hero.HP >= hp {
		t.Error("it does not let go")
	}
	usual := deals(r, i)
	still(r, knotEvery-knotThin)
	if deals(r, i); k.Open == 0 || k.Thin != 0 {
		t.Fatal("a costly hit does not open it")
	}
	if more := deals(r, i); more <= usual {
		t.Errorf("open it takes %d, else %d", more, usual)
	}
	if !r.Enemy.play(frame, &r.Hero, r.game.rng) {
		t.Error("its bar goes on")
	}
	hp = r.Hero.HP
	if still(r, knotThin+frame); r.Hero.HP != hp || k.Open != 0 {
		t.Error("it lets go although it was opened")
	}
}

func TestTheBitHoldsOneOfTheTwo(t *testing.T) {
	plain, _ := ring[*Avalanche](t, func() Trick { return &Avalanche{} })
	r, s := ring[*SpareKey](t, newSpareKey)
	muzzle(r)
	tau, riva := ofHero(t, r, Tau), ofHero(t, r, Riva)
	ofHero(t, plain, Tau)
	ofHero(t, plain, Riva)
	usualTau, usualRiva := deals(plain, tau), deals(plain, riva)
	if got := deals(r, tau); got != usualTau*bitHolds/100 || r.Hero.Deeds.Counts[bitKey] != 0 {
		t.Errorf("Tau does %d of %d", got, usualTau)
	}
	if got := deals(r, riva); got != usualRiva*(100+bitMore)/100 || r.Hero.Deeds.Counts[bitKey] != 1 {
		t.Errorf("Riva does %d of %d", got, usualRiva)
	}
	if still(r, bitTurns-bitShows-2*frame); s.Turning() {
		t.Error("it shows too early")
	}
	if still(r, 3*frame); !s.Turning() || s.Bit() != Tau || !slices.Contains(r.Enemy.said, textThreeOfThese) {
		t.Errorf("turning %v, %v", s.Turning(), r.Enemy.said)
	}
	// a skill that loads while it turns counts when it hits
	r.Hero.Bar.Move = r.Hero.Chains[riva].Next()
	still(r, bitShows)
	if got := deals(r, riva); s.Bit() != Riva || got != usualRiva*bitHolds/100 {
		t.Errorf("after the turn Riva does %d of %d", got, usualRiva)
	}
}

func TestASharedMoveHasBothHalves(t *testing.T) {
	var usual [2]int
	for n, trick := range []func() Trick{func() Trick { return &Avalanche{} }, newSpareKey} {
		a := Areas[0]
		a.Trick, a.Also = trick, []func() Trick{newKnot}
		r := started(NewGame(Options{Store: &memStore{}}), a)
		r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999
		var knot *Knot
		for _, x := range r.Enemy.Tricks {
			if x, ok := x.(*Knot); ok {
				knot = x
			}
		}
		i := ofHero(t, r, Tau)
		knot.Tied, knot.Turns = true, knot.Needs()
		usual[n] = deals(r, i)
		if n == 1 && r.Hero.Deeds.Counts[bitKey] != 1 {
			t.Error("it does not count")
		}
	}
	if want := usual[0] * (bitHolds + 100 + bitMore) / 200; usual[1] < want-1 || usual[1] > want+1 {
		t.Errorf("together %d, want %d", usual[1], want)
	}
}

func TestOnlyOneOfTheTwoStillGetsThrough(t *testing.T) {
	r, s := ring[*SpareKey](t, newSpareKey)
	muzzle(r)
	i := ofHero(t, r, Tau)
	low := deals(r, i)
	still(r, bitTurns)
	if high := deals(r, i); s.Bit() != Riva || low <= 0 || high <= low {
		t.Errorf("%d and %d", low, high)
	}
}

func TestTheLastBitBreaksOff(t *testing.T) {
	r, s := ring[*SpareKey](t, newSpareKey)
	i := ofHero(t, r, Tau)
	full := deals(r, i)
	r.Enemy.HP = r.Enemy.MaxHP/3 - 1
	if still(r, frame); !s.Broken || s.Turning() || r.Enemy.edge(foeSpeed, heroSpeed) != bitless {
		t.Fatalf("%+v", s)
	}
	if got := deals(r, i); got <= full {
		t.Errorf("%d, held it was %d", got, full)
	}
}

func TestTheSugarCoach(t *testing.T) {
	r, s := ring[*SugarCoach](t, newSugarCoach)
	r.Enemy.Chains = append(r.Enemy.Chains[:0:0], Chain{Skill: sugarcoachSkills[0]}, Chain{Skill: sugarcoachSkills[1]})
	i := r.Hero.chain("basic_heavy")
	press(r, 0, false)
	if press(r, 0, true); s.Clips != clips {
		t.Fatal("the basic attack knocks a clip off")
	}
	for n := 1; n <= clips+1; n++ {
		deals(r, i)
		if want := -clipSlows * min(n, clips); r.Enemy.edge(foeSpeed, heroSpeed) != want {
			t.Errorf("speed %d after %d hits", r.Enemy.edge(foeSpeed, heroSpeed), n)
		}
	}
	r.Enemy.HP = r.Enemy.MaxHP*2/3 - 1
	if still(r, frame); !s.Sweet || s.Stands || r.Hero.edge(foeSpeed, heroSpeed) != sugarFast {
		t.Fatalf("%+v", s)
	}
	r.Enemy.HP = r.Enemy.MaxHP/3 - 1
	still(r, frame)
	if !s.Stands || r.Enemy.edge(foeForce, heroForce) != lidHarder || r.Enemy.edge(foeSpeed, heroSpeed) != -clips*clipSlows-lidSlower {
		t.Fatalf("%+v", s)
	}
	r.Enemy.Energy, r.Enemy.Bar.Move = 0, nil
	moves := 0
	for range 1200 {
		letPass(r, frame)
		if m := r.Enemy.Bar.Move; m != nil {
			moves++
			if !m.Big {
				t.Fatalf("it makes %s", m.Name)
			}
		}
	}
	if moves == 0 {
		t.Error("it does nothing at all")
	}
}

func TestTheBasicAttackAloneStartsNoRuleBehindTheStove(t *testing.T) {
	for _, make := range []func() Trick{newBands, newKnotOfBands, newSpareKey, newSugarCoach} {
		r, x := ring[Trick](t, make)
		hp := r.Enemy.HP
		press(r, 0, false)
		press(r, 0, true)
		switch x := x.(type) {
		case *Bands:
			if x.Left != 0 {
				t.Error("a band")
			}
		case *KnotOfBands:
			if x.Open != 0 {
				t.Error("open")
			}
		case *SugarCoach:
			if x.Clips != clips {
				t.Error("a clip is off")
			}
		}
		if len(r.Hero.Deeds.Counts) != 0 || r.Enemy.HP >= hp {
			t.Errorf("%T: %v", x, r.Hero.Deeds.Counts)
		}
	}
}
