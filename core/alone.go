package core

import "time"

// The rules of the two bosses of the eighth act of the fourth saga and of the room of the
// second one. Their numbers are in content_alone.go, leaving in peace is in peace.go.

// Goose pats the duo because she is worried. Who is still well gets a casserole in the ring
// instead. A pressed skill that costs pushes one out again, and with the last one that fits
// the duo has to sit down.
type Goose struct {
	noTrick
	Pots   int           // casseroles in the ring
	Potted time.Duration // since the last one landed
	Patted time.Duration // since she last patted the duo, or put down a casserole
	Sits   Pause         // left in which the duo sits and both bars stand still
	next   time.Duration // to the next pat
}

func newGoose() Trick { return &Goose{Potted: time.Hour, Patted: time.Hour, next: pokesEvery} }

func (g *Goose) Pass(b *Bout) (idle bool) {
	g.Potted += b.Dt
	g.Patted += b.Dt
	if b.Halved() {
		b.Say(textReallyTerrible)
	}
	sitting := g.Sits.Pass(b.Dt)
	if g.next -= b.Dt; g.next > 0 {
		return sitting
	}
	g.next += pokesEvery
	g.Patted = 0
	if h := b.Heroes; h.HP*100 < h.MaxHP*pokesBelow {
		h.change(Hit{HP: pokesHeal})
		return sitting
	}
	g.Potted = 0
	if g.Pots++; g.Pots < potsMost {
		return sitting
	}
	g.Pots, g.Sits = 0, Pause(PotsHold)
	b.Halt(PotsHold)
	return true
}

func (g *Goose) Feel(b *Bout, m Blow) {
	if g.Pots > 0 && m.Pressed && m.Costly() {
		g.Pots--
		b.Count(potsKey)
	}
}

func (g *Goose) Won(*Bout) { g.Pots, g.Sits = 0, 0 }

// Recital is Philippa at her piano. She never attacks, but whoever uses a skill on her
// pays for it.
type Recital struct {
	noTrick
	Heard time.Duration // since she came in
}

func newRecital() Trick { return &Recital{} }

func (p *Recital) Pass(b *Bout) bool {
	if p.Heard += b.Dt; p.Heard >= ListensAfter {
		b.Say(textDoNotClap)
	}
	return false
}

func (p *Recital) Feel(b *Bout, m Blow) {
	if h := b.Heroes; m.Pressed {
		h.change(Hit{HP: -max(min(quillHurts, h.HP-1), 0)})
	}
}

// Noise counts the guests of the one room who attack and lose. It shows nothing.
type Noise struct{ noTrick }

func newNoise() Trick { return &Noise{} }

func (*Noise) Won(b *Bout) {
	if !b.Foe.Peaceful && !b.Boss() {
		b.Count(noisyKey)
	}
}
