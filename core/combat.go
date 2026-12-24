package core

import (
	"math/rand/v2"
	"time"
)

// Fighter is anyone who takes part in a fight: the hero or an enemy.
type Fighter struct {
	Name      string
	HP        int
	MaxHP     int
	DamageMin int
	DamageMax int
	Energy    int
	Times     Times

	Action  Action // what is being charged
	Charged time.Duration
	LastHit int // last change of HP: negative is damage

	poisonLeft int // ticks still to come
	poisonWait time.Duration
}

// Alive reports whether the fighter can still fight.
func (f *Fighter) Alive() bool {
	return f.HP > 0
}

// Progress is how far the current action is charged, from 0 to 1.
func (f *Fighter) Progress() float32 {
	if f.Action == Idle {
		return 0
	}
	return min(float32(f.Charged)/float32(f.Times[f.Action]), 1)
}

// Poisoned reports whether poison is still working on the fighter.
func (f *Fighter) Poisoned() bool {
	return f.poisonLeft > 0
}

// start begins charging a. Switching to another action loses the progress.
func (f *Fighter) start(a Action) {
	if f.Action == a || (a != Attack && f.Energy < abilityCost) {
		return
	}
	f.Action, f.Charged = a, 0
}

// rest drops everything that does not carry over to the next stage.
func (f *Fighter) rest() {
	f.Action, f.Charged, f.LastHit, f.poisonLeft = Idle, 0, 0, 0
}

func (f *Fighter) change(hp int) {
	f.HP = max(min(f.HP+hp, f.MaxHP), 0)
	f.LastHit = hp
}

func (f *Fighter) roll(rng *rand.Rand) int {
	return f.DamageMin + rng.IntN(f.DamageMax-f.DamageMin+1)
}

// charge advances the current action and performs it against foe when full.
func (f *Fighter) charge(foe *Fighter, dt time.Duration, rng *rand.Rand) {
	if f.Action == Idle {
		return
	}
	f.Charged += dt
	if f.Charged < f.Times[f.Action] {
		return
	}
	switch f.Action {
	case Attack:
		foe.change(-f.roll(rng))
		f.Energy = min(f.Energy+1, MaxEnergy)
	case Heal:
		f.change(f.MaxHP * heroHealShare / 100)
		f.Energy -= abilityCost
	case Drain:
		dmg := f.roll(rng)
		foe.change(-dmg * 3 / 2)
		f.change(dmg * 2)
		f.Energy -= abilityCost
	case Poison:
		foe.change(-f.roll(rng))
		foe.poisonLeft, foe.poisonWait = poisonTicks, 0
		f.Energy -= abilityCost
	}
	f.Action, f.Charged = Idle, 0
}

// suffer lets poison from foe take its course.
func (f *Fighter) suffer(foe *Fighter, dt time.Duration, rng *rand.Rand) {
	if f.poisonLeft == 0 {
		return
	}
	f.poisonWait += dt
	if f.poisonWait >= poisonInterval {
		f.poisonWait -= poisonInterval
		f.poisonLeft--
		f.change(-foe.roll(rng))
	}
}

// choose picks the next action of an enemy: a special when it has the energy,
// poison when it is ahead and drain when it is behind.
func choose(e, hero *Fighter) Action {
	if e.Energy < abilityCost {
		return Attack
	}
	behind := e.HP*hero.MaxHP < hero.HP*e.MaxHP
	switch {
	case behind:
		return Drain
	case !hero.Poisoned():
		return Poison
	}
	return Attack
}
