package core

import "time"

// The rules of the bosses of the act in content_slice.go.

// Nibs apologises for every hit and gives back a part of it, and a perfect move startles
// her. A landed free skill calms her at once. A parried hit gets nothing back.
type Nibs struct {
	noTrick
	Startled Pause         // she is startled for as long as this lasts, and loads faster
	Perfects int           // pressed skills that were finished perfectly in this fight
	Gave     int           // HP that she gave back the last time
	Since    time.Duration // since she gave something back
}

func newNibs() Trick { return &Nibs{Since: time.Hour} }

func (n *Nibs) Pass(b *Bout) bool {
	n.Since += b.Dt
	n.Startled.Pass(b.Dt)
	if b.Halved() {
		b.Say(textSorryTowel)
	}
	return false
}

func (n *Nibs) Feel(_ *Bout, m Blow) {
	if !m.Pressed { // the basic attack neither startles nor calms her
		return
	}
	if m.Early {
		n.Perfects++
	}
	switch {
	case !m.Costly():
		n.Startled = 0
	case m.Early:
		n.Startled = Pause(StartledFor)
	}
}

// Struck gives back a part of what the heroes have lost in HP, not of what a shield or
// anything else has held.
func (n *Nibs) Struck(b *Bout, m Blow) {
	lost := b.Foe.Last.Damage - b.Foe.Last.Blocked
	back := lost / sorryGives
	if m.Parried || back <= 0 || !b.Heroes.Alive() { // for whoever has fallen it is too late
		return
	}
	b.Heroes.heal(back, false, &b.Foe.Fighter)
	n.Gave, n.Since = back, 0
}

func (n *Nibs) Won(b *Bout) {
	if n.Perfects <= CalmMost {
		b.Count(calmKey)
	}
}

func (n *Nibs) Edges() Edges {
	if n.Startled > 0 {
		return Edges{FoeSpeed: startledSpeed}
	}
	return Edges{}
}
