package core

import (
	"testing"
	"time"
)

func fluff(t *testing.T) (*Run, *OldFluff) {
	t.Helper()
	return ring[*OldFluff](t, newOldFluff)
}

// Two hits of the basic attack grow him, however they end, and nothing else happens.
func TestTheBasicAttackGrowsOldFluff(t *testing.T) {
	for _, early := range []bool{false, true} {
		r, o := fluff(t)
		if press(r, 0, early); o.Size != fluffStart || len(r.Enemy.said) != 0 {
			t.Errorf("one hit makes size %d", o.Size)
		}
		if press(r, 0, early); o.Size != fluffStart+1 || len(r.Enemy.said) != 1 {
			t.Errorf("two hits make size %d with %d lines", o.Size, len(r.Enemy.said))
		}
		for range 10 {
			press(r, 0, early)
		}
		if o.Size != fluffSizes || r.Hero.Deeds.Counts[biggestKey] != 0 {
			t.Errorf("size %d, want %d", o.Size, fluffSizes)
		}
	}
}

func TestABasicMoveOfSeveralHitsCountsOnce(t *testing.T) {
	r, o := fluff(t)
	r.Hero.Chains[0].Skill = &Skill{ID: "thrice", Name: "Thrice", Slot: Auto, Stages: []Move{
		{Name: "Thrice", Time: time.Second, Effects: []Effect{{Do: doDamage, Amount: 3, Hits: 3}}},
	}}
	r.Hero.Chains[0].Skill.link()
	if press(r, 0, false); o.Hits != 1 || o.Size != fluffStart {
		t.Errorf("%d hits and size %d", o.Hits, o.Size)
	}
}

func TestACostlyHitShrinksOldFluff(t *testing.T) {
	r, o := fluff(t)
	costly := r.Hero.chain("basic_heavy")
	o.Size = fluffSizes
	before := r.Enemy.HP
	press(r, costly, false)
	giant := before - r.Enemy.HP
	if o.Size != fluffSizes-1 {
		t.Errorf("size %d", o.Size)
	}
	o.Size, r.Hero.Energy = fluffStart, MaxEnergy
	before = r.Enemy.HP
	press(r, costly, false)
	if usual := before - r.Enemy.HP; giant <= usual {
		t.Errorf("the hit on the giant does %d, on the usual one %d: it keeps the bonus of the old size", giant, usual)
	}
	press(r, costly, false)
	if o.Size != 1 {
		t.Errorf("size %d, want 1", o.Size)
	}
}

func TestAPressedFreeSkillLeavesOldFluff(t *testing.T) {
	r, o := fluff(t)
	free := -1
	for i, c := range r.Hero.Chains[1:] {
		if m := c.Next(); m.Energy >= 0 {
			free = i + 1
		}
	}
	if free < 0 {
		free = 1
		r.Hero.Chains[1].Skill = &Skill{ID: "free", Name: "Free", Stages: []Move{{Name: "Free", Time: time.Second, Effects: []Effect{{Do: doDamage, Amount: 5}}}}}
		r.Hero.Chains[1].Skill.link()
	}
	for range 4 {
		press(r, free, true)
	}
	if o.Size != fluffStart || o.Hits != 0 {
		t.Errorf("size %d after %d hits", o.Size, o.Hits)
	}
}

func TestStrikingTogetherMakesOldFluffTiny(t *testing.T) {
	for _, first := range []bool{false, true} {
		r, o := fluff(t)
		k := &Knot{Tied: true, Turns: KnotTurns}
		if first {
			r.Enemy.Tricks = []Trick{k, o}
		} else {
			r.Enemy.Tricks = []Trick{o, k}
		}
		o.Size = fluffSizes
		i := r.Hero.chain("basic_heavy")
		if heroOf(r.Hero.Chains[i].Skill) == Nobody {
			t.Fatal("the skill belongs to neither of the two")
		}
		if press(r, i, false); o.Size != 1 || k.Turns != 0 {
			t.Errorf("size %d with %d turns", o.Size, k.Turns)
		}
	}
}

func TestTheSizesOfOldFluff(t *testing.T) {
	for _, want := range []struct{ size, speed, force, taken int }{
		{1, 20, -20, 0}, {2, 0, 0, 0}, {3, -10, 10, 12}, {4, -20, 25, 25},
	} {
		e := (&OldFluff{Size: want.size}).Edges()
		if e != (Edges{FoeSpeed: want.speed, FoeForce: want.force, Taken: want.taken}) {
			t.Errorf("size %d: %+v", want.size, e)
		}
	}
}

// The speed is taken frame by frame, so what is loaded already stays.
func TestOldFluffKeepsHisBarWhenHeChangesSize(t *testing.T) {
	r, o := fluff(t)
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	r.Enemy.Bar.Charged = 500 * time.Millisecond
	usual := r.Enemy.speed(r.Enemy.Bar.Move)
	o.Size = fluffSizes
	if r.Enemy.speed(r.Enemy.Bar.Move) >= usual || r.Enemy.Bar.Progress() != .5 {
		t.Errorf("the bar is at %v", r.Enemy.Bar.Progress())
	}
}

func TestOldFluffSaysThatHeIsBusy(t *testing.T) {
	r, _ := fluff(t)
	if letPass(r, 2*frame); len(r.Enemy.said) != 0 {
		t.Error("he says it too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if letPass(r, 2*frame); len(r.Enemy.said) != 1 {
		t.Error("he does not say it at half of his HP")
	}
}

func TestBeatingOldFluffAtHisBiggest(t *testing.T) {
	for size := 1; size <= fluffSizes; size++ {
		r, o := fluff(t)
		o.Size, r.Enemy.HP = size, 1
		press(r, r.Hero.chain("basic_heavy"), false)
		letPass(r, 2*frame)
		want := 0
		if size == fluffSizes {
			want = 1
		}
		if n := r.game.Profile.Counts[biggestKey]; n != want {
			t.Errorf("size %d counts %d, want %d", size, n, want)
		}
	}
}
