package core

import (
	"testing"
	"time"
)

// powering returns a skill that hits for 1 and then has a lasting power.
func powering(trigger string, seconds time.Duration, e Effect) *Skill {
	s := moves(hit(1))
	s.Lasting = &Passive{Trigger: trigger, Seconds: seconds, Effects: []Effect{e}, Text: "Test"}
	return s
}

func TestLastingPowerBeginsWithTheSkillAndRunsOut(t *testing.T) {
	hero, foe := duel(0)
	i := hero.with(powering(onAutoHit, 0, hit(4)))
	strike := func(want int) {
		t.Helper()
		before := foe.HP
		hero.Chains[attack].Stage = 0
		hero.land(attack, foe, false)
		if got := before - foe.HP; got != want {
			t.Errorf("damage %d, want %d", got, want)
		}
	}
	strike(5)
	hero.land(i, foe, false)
	if !hero.Chains[i].On() || !hero.Last.TurnedOn {
		t.Error("the power should begin")
	}
	strike(5 + 4)
	hero.land(i, foe, false)
	if hero.Last.TurnedOn {
		t.Error("it had begun before")
	}
	strike(5 + 4) // no more than once
	hero.rest()
	strike(5 + 4) // it goes on with the next foe
	hero.Chains[i].power = time.Second
	hero.land(i, foe, false)
	if hero.Chains[i].power != hero.takes(lastingTime) {
		t.Error("the skill does not start its time over")
	}
	pass(hero, foe, hero.Chains[i].power+20*time.Millisecond)
	strike(5)
}

func TestAMissDoesNotBeginAPower(t *testing.T) {
	hero, foe := duel(0)
	i := hero.with(powering(onAutoHit, 0, hit(4)))
	hero.give(Blind, 1, foe)
	hero.land(i, foe, false)
	if hero.Chains[i].On() || hero.Last.TurnedOn {
		t.Error("it began with a miss")
	}
}

func TestLastingPowerCanChangeTheDamage(t *testing.T) {
	hero, foe := duel(0)
	i := hero.with(powering(onAlways, 0, Effect{Do: doModify, Stat: statDamage, Amount: 100}))
	hero.land(i, foe, false)
	if hero.Last.Damage != 1 {
		t.Errorf("damage %d, want 1: the move itself comes before the power", hero.Last.Damage)
	}
	hero.land(attack, foe, false)
	if hero.Last.Damage != 10 {
		t.Errorf("damage %d, want 10", hero.Last.Damage)
	}
}

func TestLastingPowerOfAnInterval(t *testing.T) {
	hero, foe := duel(0)
	i := hero.with(powering(onInterval, 2*time.Second, hit(4)))
	pass(hero, foe, 5*time.Second)
	hero.land(i, foe, false)
	pass(hero, foe, 1900*time.Millisecond)
	if got := 1000 - foe.HP; got != 1 {
		t.Errorf("damage %d, want 1: the first time comes after the interval", got)
	}
	pass(hero, foe, 2200*time.Millisecond)
	if got := 1000 - foe.HP; got != 1+4+4 {
		t.Errorf("damage %d, want 9", got)
	}
}

// The effects come slowly in the first act. A skill has to be worth its energy
// before it wakes up, so it leaves something behind from the start.
func TestSkillsLeaveSomethingFromTheStart(t *testing.T) {
	l := knowing(teachers, func(string) bool { return false })
	last := 0 // area of the first acts that teaches an effect, everything they need is known after it
	for i, a := range homeAreas {
		if a.Teaches != noStatus {
			last = i
		}
	}
	for _, a := range homeAreas[:last+1] {
		for _, s := range Skills {
			if s.Set != a.ID || s.Slot == Auto || !s.ready(l) {
				continue
			}
			v := s.under(l)
			if v.Lasting == nil && v.Stages[0].Follow == nil && v.Passive == nil {
				t.Errorf("%s is only a number at first", s.ID)
			}
		}
	}
}
