package core

import (
	"fmt"
	"time"
)

// The rules of the long night. After every fight that is won the two say one more line through
// their doors, and the Pillow leaves feathers on whoever takes a big move. The numbers and the
// lines are in content_night.go.

// doorKey marks in a saved game that line i was heard: never rename it.
func doorKey(i int) string { return fmt.Sprintf("night_door_%d", i+1) }

// DoorLines is how many of the lines through the doors are known. The two stand so much
// closer together.
func (p *Profile) DoorLines() (n int) {
	for i := range doorLines {
		if p.has(doorKey(i)) {
			n++
		}
	}
	return n
}

// DoorTalk is the rule of the corridor. A line does not hold up the run.
type DoorTalk struct{ noTrick }

func newDoorTalk() Trick { return &DoorTalk{} }

func (*DoorTalk) Won(b *Bout) {
	if b.Boss() { // there are as many lines as fights before it
		return
	}
	for i, line := range doorLines {
		if b.Once(doorKey(i), line) {
			return
		}
	}
}

// Feathers are on one of the two sides.
type Feathers struct {
	On   bool          // they lie there until the next move that is loaded with them has landed
	busy bool          // the move that was in the bar when they came down, which they do not slow
	seen time.Duration // how far that one was
}

// land is told of a move of this side that has landed.
func (f *Feathers) land() {
	if f.busy {
		f.busy = false
	} else {
		f.On = false
	}
}

// fall puts feathers on a side whose bar is bar.
func (f *Feathers) fall(bar *Bar) {
	if !f.On {
		*f = Feathers{On: true, busy: bar.Move != nil, seen: bar.Charged}
	}
}

// watch sees the old move being thrown away: the one after it is the next.
func (f *Feathers) watch(bar *Bar) {
	if f.busy {
		f.busy = bar.Move != nil && bar.Charged >= f.seen
		f.seen = bar.Charged
	}
}

func (f Feathers) slow() int {
	if f.On && !f.busy {
		return -featherSlow
	}
	return 0
}

// SleeplessPillow is the rule of the boss of the corridor.
type SleeplessPillow struct {
	noTrick
	Ours, Theirs Feathers // on the heroes and on the Pillow
	Thin         bool     // it has lost half of its HP: faster and weaker
}

func newPillow() Trick { return &SleeplessPillow{} }

func (p *SleeplessPillow) Begin(*Bout) { *p = SleeplessPillow{} }

func (p *SleeplessPillow) Pass(b *Bout) bool {
	p.Ours.watch(&b.Heroes.Bar)
	p.Theirs.watch(&b.Foe.Bar)
	if !p.Thin && b.Halved() {
		p.Thin = true
		b.Say(textBothSnore)
	}
	return false
}

// stirs reports whether a move whirls up feathers.
func stirs(m Blow) bool { return m.Move.Big && m.Damage > 0 && !m.Parried }

func (p *SleeplessPillow) Feel(b *Bout, m Blow) {
	p.Ours.land()
	if stirs(m) {
		p.Theirs.fall(&b.Foe.Bar)
	}
}

func (p *SleeplessPillow) Struck(b *Bout, m Blow) {
	p.Theirs.land()
	if stirs(m) {
		p.Ours.fall(&b.Heroes.Bar)
	}
}

func (p *SleeplessPillow) Edges() Edges {
	e := Edges{HeroSpeed: p.Ours.slow(), FoeSpeed: p.Theirs.slow()}
	if p.Thin {
		e.FoeSpeed += thinFast
		e.FoeForce = -thinSoft
	}
	return e
}
