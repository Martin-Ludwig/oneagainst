package core

import (
	"slices"
	"testing"
	"time"
)

// visit is a fight with the trick against a foe who only stands there.
func visit[T Trick](t *testing.T, make func() Trick) (*Run, T) {
	t.Helper()
	r, x := ring[T](t, make)
	r.Enemy.Peaceful, r.Intro = true, 0
	return r, x
}

func TestTheGoosePatsAndCooks(t *testing.T) {
	r, g := visit[*Goose](t, newGoose)
	r.Hero.HP = 100
	if letPass(r, pokesEvery-100*time.Millisecond); r.Hero.HP != 100 {
		t.Fatal("she pats too early")
	}
	if letPass(r, 200*time.Millisecond); r.Hero.HP != 100+pokesHeal || g.Pots != 0 {
		t.Errorf("after a pat: %d HP, %d pots", r.Hero.HP, g.Pots)
	}
	r.Hero.HP = r.Hero.MaxHP
	if letPass(r, pokesEvery); g.Pots != 1 || g.Potted > time.Second {
		t.Errorf("%d pots for a duo that is well", g.Pots)
	}
	press(r, 0, false)
	if press(r, 0, true); g.Pots != 1 {
		t.Error("the basic attack pushes a pot out")
	}
	r.Hero.Energy = MaxEnergy
	if press(r, r.Hero.chain("basic_heavy"), false); g.Pots != 0 || r.Hero.Deeds.Counts[potsKey] != 1 {
		t.Errorf("%d pots, %d pushed", g.Pots, r.Hero.Deeds.Counts[potsKey])
	}
	if press(r, r.Hero.chain("basic_heavy"), false); r.Hero.Deeds.Counts[potsKey] != 1 {
		t.Error("an empty ring counts")
	}
}

func TestTheThirdCasseroleSitsThemDown(t *testing.T) {
	r, g := visit[*Goose](t, newGoose)
	if letPass(r, 2*pokesEvery+100*time.Millisecond); g.Pots != 2 || g.Sits != 0 {
		t.Fatalf("%d pots", g.Pots)
	}
	r.Hero.HP = r.Hero.MaxHP
	letPass(r, pokesEvery)
	if g.Pots != 0 || g.Sits == 0 || r.Hero.Halt == 0 {
		t.Fatalf("%d pots, sits %v, halt %v", g.Pots, g.Sits, r.Hero.Halt)
	}
	r.Enemy.Peaceful = false
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	if letPass(r, PotsHold/2); r.Enemy.Bar.Charged != 0 {
		t.Errorf("her bar goes on to %v", r.Enemy.Bar.Charged)
	}
	if letPass(r, PotsHold/2); g.Sits != 0 || r.Hero.Halt != 0 {
		t.Error("they stay down")
	}
}

func TestTheGooseAsksAtHalf(t *testing.T) {
	r, _ := visit[*Goose](t, newGoose)
	if letPass(r, time.Second); slices.Contains(r.Enemy.said, textReallyTerrible) {
		t.Error("she asks too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	if letPass(r, 2*frame); !slices.Contains(r.Enemy.said, textReallyTerrible) {
		t.Error("she does not ask")
	}
}

func TestPhilippaAsksNotToClap(t *testing.T) {
	r, _ := visit[*Recital](t, newRecital)
	if letPass(r, ListensAfter-100*time.Millisecond); slices.Contains(r.Enemy.said, textDoNotClap) {
		t.Error("she speaks too early")
	}
	if letPass(r, 200*time.Millisecond); !slices.Contains(r.Enemy.said, textDoNotClap) {
		t.Error("she says nothing")
	}
}

func TestSkillsOnPhilippaHurt(t *testing.T) {
	r, _ := visit[*Recital](t, newRecital)
	costly := r.Hero.chain("basic_heavy")
	hp := r.Hero.HP
	press(r, 0, false)
	if press(r, 0, true); r.Hero.HP != hp {
		t.Error("the basic attack hurts the duo")
	}
	if press(r, costly, false); r.Hero.HP != hp-quillHurts {
		t.Errorf("a skill costs %d HP", hp-r.Hero.HP)
	}
	for _, have := range []int{2, 1} {
		r.Hero.HP, r.Hero.Energy = have, MaxEnergy
		if press(r, costly, false); r.Hero.HP != 1 {
			t.Errorf("from %d HP to %d", have, r.Hero.HP)
		}
	}
}

func TestOnlyNoisyGuestsCount(t *testing.T) {
	for _, c := range []struct {
		peaceful, boss bool
		want           int
	}{{false, false, 1}, {true, false, 0}, {false, true, 0}} {
		r, _ := ring[*Noise](t, newNoise)
		r.Enemy.Peaceful, r.Enemy.Boss = c.peaceful, c.boss
		r.fallen()
		if n := r.Hero.Deeds.Counts[noisyKey]; n != c.want {
			t.Errorf("peaceful %t, boss %t: %d", c.peaceful, c.boss, n)
		}
	}
	r, _ := visit[*Noise](t, newNoise)
	press(r, 0, false)
	if press(r, 0, true); r.Hero.Deeds.Counts[noisyKey] != 0 {
		t.Error("hits alone count")
	}
}

func TestTheActHasItsRules(t *testing.T) {
	for id, want := range map[string]int{"ringboats": 1, "oneroom": 2} {
		if a := areaByID(id); len(a.tricks()) != want || a.Boss.trick == nil {
			t.Errorf("%s has %d rules, its boss %t", id, len(a.tricks()), a.Boss.trick != nil)
		}
	}
}

// Three goodbyes bring the run as far and pay the same as three victories.
func TestGoodbyesBringTheRunOn(t *testing.T) {
	r := tenFights("oneroom")
	for i := range 3 {
		r.Enemy = newEnemy(kindOf("oneroom", "metronome"), 1, false)
		r.greet("metronome")
		r.Intro, r.pause, r.Road = 0, 0, nil
		r.layout()
		leave(r)
		if !r.Enemy.Parted || r.gold != (i+1)*r.Area.Gold {
			t.Fatalf("goodbye %d: %d gold", i+1, r.gold)
		}
		stage := r.Stage
		r.Road = nil
		r.nextStage()
		if r.Stage != stage+1 {
			t.Fatalf("still at stage %d", r.Stage)
		}
	}
}
