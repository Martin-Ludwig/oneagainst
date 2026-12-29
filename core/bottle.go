package core

import "time"

// The rules of the bottle. Its numbers and lines are in content_bottle.go.

// Shipwright is the rule of the boss who only wants to go on building. Every few seconds he
// builds a part of his ship, and his bar stands meanwhile. A costly skill that does something
// to him, begun while he builds, spoils that part and makes him cross. Whoever lets him finish
// all parts has won.
type Shipwright struct {
	noTrick
	Parts    int           // of the ship that are finished, PartsOfShip is all of it
	Wait     time.Duration // until he builds again
	Reaching bool          // he reaches for his tools: it is nearly time
	Building time.Duration // left of the part that he builds now, 0 if he does not build
	Spoiled  bool          // nothing comes of that part
	Cross    bool          // his next move is stronger

	loading *Move         // of the heroes, in the frame before
	charged time.Duration // how far that was
}

func newShipwright() Trick { return &Shipwright{Wait: buildsFirst} }

func (s *Shipwright) Pass(b *Bout) bool {
	if !b.Foe.Alive() || s.Parts >= PartsOfShip {
		return false
	}
	// A move is new if it is another one or has started over.
	m, charged := b.Heroes.Bar.Move, b.Heroes.Bar.Charged
	fresh := m != nil && (m != s.loading || charged < s.charged)
	s.loading, s.charged = m, charged
	if fresh && b.Heroes.charging != 0 {
		s.disturb(b, m)
	}
	if b.Halved() {
		b.Say(textNearlyAlmost)
	}
	switch {
	case s.Building > 0:
		if s.Building -= b.Dt; s.Building <= 0 {
			s.built(b)
		}
	default:
		if s.Wait -= b.Dt; s.Wait <= 0 {
			s.Building, s.Spoiled = BuildsFor, false
		}
	}
	s.Reaching = s.Building == 0 && s.Parts < PartsOfShip && s.Wait <= reachesFor
	return s.Building > 0
}

// built ends a part, and the fight with the last one.
func (s *Shipwright) built(b *Bout) {
	s.Building, s.Wait = 0, buildsEvery
	if s.Spoiled {
		return
	}
	if s.Parts++; s.Parts < PartsOfShip {
		return
	}
	b.Count(finishedKey)
	// Nothing else is read any more, so this line does not wait for another one.
	b.Foe.saying, b.Foe.silent = nil, 0
	b.Say(textItsFinished)
	b.Win()
}

// disturb is told of a move that the heroes begin.
func (s *Shipwright) disturb(b *Bout, m *Move) {
	if s.Building <= 0 || s.Spoiled || m.Energy >= 0 || !m.does(Effect.aims) {
		return
	}
	s.Spoiled, s.Cross = true, true
	b.Say(textHoldingRope)
}

// Feel sees the moves that land at once and never were in the bar.
func (s *Shipwright) Feel(b *Bout, m Blow) {
	if m.Pressed && m.Move.Time == 0 {
		s.disturb(b, m.Move)
	}
}

// ShipDone reports whether the ship that he has once finished stands behind this fight. In his
// own fight he always begins with a new one.
func (r *Run) ShipDone() bool {
	return r.Area.ID == "bottleneck" && !r.Enemy.Boss && r.game.Profile.Counts[finishedKey] > 0
}

func (s *Shipwright) Struck(*Bout, Blow) { s.Cross = false }

func (s *Shipwright) Edges() Edges {
	if s.Cross {
		return Edges{FoeForce: crossForce}
	}
	return Edges{}
}
