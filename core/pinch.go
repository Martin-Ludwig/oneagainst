package core

import "time"

// Pinch lets the heroes take a big move of a foe while they hit it in the last part of its bar.
// The weapon carries it like a card until the next pressed skill that does damage. From the
// first act of the fifth saga on it is there in every fight. Its numbers are in content_bill.go.
type Pinch struct {
	noTrick
	Card  *Move         // what the weapon carries, nil if that is nothing
	Gold  bool          // a hit takes the move that the foe loads now
	Age   time.Duration // since the last one was taken
	taken bool          // the one in the bar is gone already
	last  time.Duration // how far it was in the last frame
}

func newPinch() Trick { return &Pinch{Age: time.Hour} }

// robbed is a rule that wants to know which big move was taken.
type robbed interface{ robbed(b *Bout, m *Move) }

// canPinch reports whether the heroes know how that works.
func (r *Run) canPinch() bool {
	return r.game.Profile.has(billDropOpening.Key) || ActOf(r.Area.ID) >= ActOf(billAreas[0].ID)
}

// pinchOf is the one of the running fight, nil if there is none.
func pinchOf(b *Bout) *Pinch {
	for _, t := range b.Foe.Tricks {
		if p, ok := t.(*Pinch); ok {
			return p
		}
	}
	return nil
}

func (p *Pinch) Begin(*Bout) { p.Gold, p.taken, p.last = false, false, 0 }

func (p *Pinch) Pass(b *Bout) bool {
	p.Age += b.Dt
	bar := &b.Foe.Bar
	if bar.Move == nil || bar.Charged < p.last {
		p.taken = false
	}
	p.last = bar.Charged
	p.Gold = !p.taken && bar.Move != nil && bar.Move.Big && int64(bar.Charged)*100 >= int64(bar.Time)*GoldFrom
	return false
}

// Open reports whether the big move in the bar can still be taken.
func (p *Pinch) Open() bool { return !p.taken }

// spends reports whether a move uses the card up.
func (p *Pinch) spends(m Blow) bool {
	return p.Card != nil && !m.Theirs && m.Pressed && m.Damage > 0
}

func (p *Pinch) Weigh(_ *Bout, m Blow) int {
	if p.spends(m) {
		return m.Damage + CardHits
	}
	return m.Damage
}

func (p *Pinch) Feel(b *Bout, m Blow) {
	if p.spends(m) {
		p.Card = nil
	}
	if !m.Pressed || p.taken {
		return
	}
	got := b.Loads()
	switch lost := b.Foe.Lost.Move; {
	case m.Stopped && lost != nil && lost.Big:
		got = lost
	case !p.Gold || m.Damage <= 0 || got == nil:
		return
	}
	p.Card, p.Age, p.Gold, p.taken = got, 0, false, true
	b.Count(stolenKey)
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(robbed); ok && b.Foe.Alive() {
			t.robbed(b, got)
		}
	}
	b.Once(pinchSeen, textNotNoticed)
}
