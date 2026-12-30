package core

import (
	"slices"
	"testing"
	"time"
)

// onBeak is a fight of the two with the beak.
func onBeak(t *testing.T) (*Run, *Beak) {
	r, k := ring[*Beak](t, newBeak)
	r.Hero.Duo = true
	// The loadout of the fight has no skill of Riva that costs energy and does damage.
	i := slices.IndexFunc(Skills, func(s *Skill) bool {
		m := s.Stages[0]
		return s.Slot != Auto && s.Passive == nil && heroOf(s) == Riva && m.Energy < 0 && slices.ContainsFunc(m.Effects, func(e Effect) bool { return e.Do == doDamage })
	})
	r.Hero.Chains[1] = Chain{Skill: Skills[i]}
	return r, k
}

// skillOf is a skill of one of the two that does damage.
func skillOf(t *testing.T, r *Run, who Hero) int {
	t.Helper()
	i := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool {
		return heroOf(c.Skill) == who && slices.ContainsFunc(c.Next().Effects, func(e Effect) bool { return e.Do == doDamage })
	})
	if i < 1 {
		t.Fatalf("no skill of %v that does damage", who)
	}
	return i
}

// beakHit is what one use of a skill takes from the foe, with nothing left over from before.
func beakHit(r *Run, i int) int {
	r.Enemy.HP = r.Enemy.MaxHP
	r.Hero.Waiting, r.Enemy.states = nil, [statusCount]state{}
	r.Hero.Chains[i].Stage, r.Hero.Chains[i].Cooldown = 0, 0
	paid(r, i, false)
	return r.Enemy.MaxHP - r.Enemy.HP
}

// beakNear allows for rounding.
func beakNear(n, want int) bool { return n >= want-2 && n <= want+2 }

func TestTheBeakGulpsInTurns(t *testing.T) {
	r, k := onBeak(t)
	letPass(r, gulpFirst-gulpShows-2*frame)
	if k.Next != Nobody || k.In != Nobody {
		t.Fatalf("too early: %+v", k)
	}
	if letPass(r, 4*frame); k.Next != Tau || k.In != Nobody {
		t.Fatalf("the beak does not point at Tau: %+v", k)
	}
	if letPass(r, gulpShows); k.In != Tau || r.Hero.Inside != Tau || k.Next != Nobody {
		t.Fatalf("Tau is not in: %+v", k)
	}
	if r.Twist.Text != textQuiteRoomy {
		t.Errorf("said %q", r.Twist.Text)
	}
	if e := k.Edges(); e.Tau != -insideSlow || e.Riva != 0 {
		t.Errorf("%+v", e)
	}
	if letPass(r, GulpKeeps); k.In != Nobody || r.Hero.Inside != Nobody {
		t.Fatalf("Tau stays in: %+v", k)
	}
	if letPass(r, gulpEvery-GulpKeeps); k.In != Riva || r.Hero.Inside != Riva {
		t.Fatalf("Riva is not next: %+v", k)
	}
	if e := k.Edges(); e.Riva != -insideSlow || e.Tau != 0 {
		t.Errorf("%+v", e)
	}
	if !slices.Contains(r.Enemy.said, textQueueAtTheKiosk) {
		t.Errorf("said %v", r.Enemy.said)
	}
	if letPass(r, gulpEvery); k.In != Tau {
		t.Errorf("then not Tau again: %+v", k)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	if letPass(r, 2*frame); !slices.Contains(r.Enemy.said, textWhereWaffI) {
		t.Errorf("said %v", r.Enemy.said)
	}
}

func TestHitsFromInside(t *testing.T) {
	r, k := onBeak(t)
	tau, riva := skillOf(t, r, Tau), skillOf(t, r, Riva)
	outTau, outRiva := beakHit(r, tau), beakHit(r, riva)
	letPass(r, gulpFirst+frame)
	if k.In != Tau {
		t.Fatalf("%+v", k)
	}
	n := r.Hero.Deeds.Counts[insideKey]
	if got := beakHit(r, tau); !beakNear(got, outTau*InsideHits/100) || r.Hero.Deeds.Counts[insideKey] != n+1 {
		t.Errorf("from inside %d, outside %d", got, outTau)
	}
	if got := beakHit(r, riva); !beakNear(got, outRiva) || r.Hero.Deeds.Counts[insideKey] != n+1 {
		t.Errorf("from outside %d, want %d", got, outRiva)
	}
}

// The basic attack alone does nothing with the rule, however it ends.
func TestTheBasicAttackIsNeverInside(t *testing.T) {
	r, k := onBeak(t)
	usual := beakHit(r, 0)
	for range 2 {
		letPass(r, gulpFirst+frame)
		if k.In == Nobody {
			t.Fatal("nobody is in")
		}
		press(r, 0, false)
		press(r, 0, true)
		r.Hero.second = false
		if got := beakHit(r, 0); !beakNear(got, usual) {
			t.Errorf("%d, want %d", got, usual)
		}
		letPass(r, gulpEvery-gulpFirst-frame)
	}
	if r.Hero.Deeds.Counts[insideKey] != 0 {
		t.Error("the basic attack counts")
	}
}

// A move that loads while its hero is swallowed counts if it lands in there.
func TestAMoveThatLandsInside(t *testing.T) {
	r, k := onBeak(t)
	i := skillOf(t, r, Tau)
	letPass(r, gulpFirst-frame*3)
	r.Hero.Energy, r.Hero.Bar.Move = MaxEnergy, nil
	r.Hero.Chains[i].Cooldown = 0
	m := r.Hero.Chains[i].Next()
	r.Hero.charging = i
	r.Hero.Bar.start(m, 500*time.Millisecond)
	if k.In != Nobody {
		t.Fatal("already in")
	}
	for range 200 {
		r.Update(Input{}, frame)
		if r.Hero.Deeds.Counts[insideKey] > 0 {
			break
		}
	}
	if k.In != Tau || r.Hero.Deeds.Counts[insideKey] != 1 {
		t.Errorf("%+v, %d counted", k, r.Hero.Deeds.Counts[insideKey])
	}
}

func TestSkillsOfOneOnly(t *testing.T) {
	r, k := onBeak(t)
	tau := skillOf(t, r, Tau)
	for i := 1; i < len(r.Hero.Chains); i++ {
		if heroOf(r.Hero.Chains[i].Skill) != Tau {
			r.Hero.Chains[i] = r.Hero.Chains[tau]
		}
	}
	out := beakHit(r, tau)
	letPass(r, gulpFirst+frame)
	if got := beakHit(r, tau); !beakNear(got, out*InsideHits/100) {
		t.Errorf("inside %d, outside %d", got, out)
	}
	letPass(r, gulpEvery)
	if k.In != Riva || r.Hero.Inside != Riva {
		t.Fatalf("Riva is swallowed all the same: %+v", k)
	}
	if got := beakHit(r, tau); !beakNear(got, out) || r.Hero.Deeds.Counts[insideKey] != 1 {
		t.Errorf("with Riva in %d, want %d", got, out)
	}
}

func TestBothHalvesOfASharedMove(t *testing.T) {
	for _, who := range []Hero{Tau, Riva} { // who sits in the beak
		for _, maker := range []Hero{Tau, Riva} {
			r, k := onBeak(t)
			knot := newKnot().(*Knot)
			r.Enemy.Tricks = append(r.Enemy.Tricks, knot)
			r.Hero.against = r.Enemy.Tricks
			i := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool { return heroOf(c.Skill) == maker && c.Next().Energy < 0 })
			if i < 1 {
				t.Fatalf("no costly skill of %v", maker)
			}
			knot.Tied = true
			alone := beakHit(r, i)
			k.In, r.Hero.Inside = who, who
			knot.Turns = KnotTurns
			want := 100 + knotDoes*InsideHits/100
			if who == maker {
				want = InsideHits + knotDoes
			}
			if got := beakHit(r, i); !beakNear(got, alone*want/100) || r.Hero.Deeds.Counts[insideKey] != 1 {
				t.Errorf("%v in, %v makes it: %d, alone %d, want %d percent", who, maker, got, alone, want)
			}
		}
	}
}

func TestTheSneezeBringsEverybodyOut(t *testing.T) {
	r, k := onBeak(t)
	letPass(r, gulpFirst+frame)
	if r.Hero.Inside != Tau {
		t.Fatalf("%+v", k)
	}
	r.Enemy.HP = 1
	press(r, 0, false)
	letPass(r, 2*frame)
	if r.Hero.Inside != Nobody || k.In != Nobody || !k.Sneezed {
		t.Errorf("after the win %+v", k)
	}
}

// A boss that leaves in the middle of the fight has not lost, see feud: nobody stays in its beak.
func TestNobodyStaysInTheBeakOfABossThatLeft(t *testing.T) {
	_, _, r := arena(t, 1)
	if r.Enemy.Boss {
		t.Fatal("the boss is there too early")
	}
	r.Hero.Inside = Riva // as the boss left it
	if r.nextStage(); r.Hero.Inside != Nobody {
		t.Errorf("%v is still away from the ring", r.Hero.Inside)
	}
}
