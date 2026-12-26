package core

import (
	"math/rand/v2"
	"time"
)

// An auction is a big move that sells a skill of the hero. The skill is called when
// the move starts. Whoever uses it before the hammer falls keeps it, and the one
// who wanted to sell it is dazed. Otherwise it is gone for a while. An auction can
// be interrupted like every big move.

// chainsOf returns a chain for every skill that a foe has for itself.
func chainsOf(skills []*Skill) []Chain {
	var chains []Chain
	for _, s := range skills {
		chains = append(chains, Chain{Skill: s})
	}
	return chains
}

// lots are the skills that can be called: all that can be used now but the auto
// attack, so that there is always an answer.
func (f *Fighter) lots() []int {
	var lots []int
	for i := range f.Chains {
		if i > 0 && f.CanPress(i) && !f.Charging(i) {
			lots = append(lots, i)
		}
	}
	return lots
}

// call puts a tag on a skill of the hero if an auction has just started. It is not
// the same one as the last time if there is a choice.
func (e *Enemy) call(hero *Fighter, rng *rand.Rand) {
	if e.Bar.Move == nil || !e.Bar.Move.Sells() {
		return
	}
	lots := hero.lots()
	if len(lots) == 0 {
		return
	}
	i := rng.IntN(len(lots))
	if lots[i] == e.lot {
		i = (i + 1) % len(lots)
	}
	e.lot = lots[i]
	hero.Chains[e.lot].Called = true
}

// bargain takes the tags away once the auction is over. With half of the HP left the
// foe is in a hurry: it sells the morning itself, and the calls come faster.
func (e *Enemy) bargain(dt time.Duration, hero *Fighter) {
	if e.Bar.Move == nil || !e.Bar.Move.Sells() {
		for i := range hero.Chains {
			hero.Chains[i].Called = false
		}
	}
	for i := range e.Chains {
		c := &e.Chains[i]
		if !c.Skill.Stages[0].Sells() {
			continue
		}
		if e.Boss && !e.Late && e.HP*2 < e.MaxHP {
			e.Late, e.kept, c.Cooldown = true, hero.Deeds.Kept, 0
		}
		if e.Late {
			e.Since += dt
			e.Dawn = min(hero.Deeds.Kept-e.kept, DawnSteps)
			c.Cooldown = max(c.Cooldown-dt, 0) // twice as fast
		}
	}
}

// Morning is how much of its colors the sky has, from 0 to 1.
func (e *Enemy) Morning() float32 {
	if !e.Late || !e.Alive() {
		return 1
	}
	return float32(e.Dawn) / DawnSteps
}

// keep takes the tag off skill i, because it is used. The auction is over.
func (f *Fighter) keep(i int, foe *Fighter) {
	f.Chains[i].Called = false
	if foe.Bar.Move == nil || !foe.Bar.Move.Sells() {
		return
	}
	f.Deeds.Kept++
	foe.forget()
	foe.Lost.Kept = true
	foe.Bar.interrupt()
	foe.Chains[foe.charging].close()
	foe.Interrupted = interruptedShown
	foe.give(Cracked, keptBreaks, f)
}

// sold takes the called skill away. It reports whether there was one.
func (f *Fighter) sold() bool {
	for i := range f.Chains {
		if c := &f.Chains[i]; c.Called {
			c.Called, c.Stage, c.left, c.Sold = false, 0, 0, soldFor
			return true
		}
	}
	return false
}
