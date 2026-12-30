package core

import "time"

// Beak is the rule of Captain Bill: every few seconds he swallows one of the two, Tau and Riva
// in turn. Whoever sits in there is not at the ring, loads slower and hits harder, past any
// shield. Its numbers are in content_beak.go.
type Beak struct {
	noTrick
	In      Hero          // who sits in the beak, Nobody if it is empty
	Next    Hero          // at whom the open beak points, Nobody while it is shut
	Left    time.Duration // until it spits out who is in there
	Until   time.Duration // until the next gulp
	Sneezed bool          // the fight is won and everybody is out again
	last    Hero          // who was swallowed last
}

func newBeak() Trick { return &Beak{Until: gulpFirst} }

// together is a rule that lets both strike with one move, see Knot.
type together interface{ shares(m Blow) bool }

func (k *Beak) Begin(b *Bout) {
	*k = Beak{Until: gulpFirst}
	b.Heroes.Inside = Nobody
}

func (k *Beak) Pass(b *Bout) bool {
	if k.Left = max(k.Left-b.Dt, 0); k.Left == 0 {
		k.In, b.Heroes.Inside = Nobody, Nobody
	}
	next := Tau
	if k.last == Tau {
		next = Riva
	}
	if k.Until -= b.Dt; k.Until <= 0 {
		k.In, k.last, k.Left = next, next, GulpKeeps
		k.Until += gulpEvery
		k.Next, b.Heroes.Inside = Nobody, next
		if next == Tau {
			b.Say(textQuiteRoomy)
		} else {
			b.Say(textQueueAtTheKiosk)
		}
	} else if k.Until <= gulpShows {
		k.Next = next
	}
	if b.Halved() {
		b.Say(textWhereWaffI)
	}
	return false
}

// joint reports whether the two make this move together.
func (k *Beak) joint(b *Bout, m Blow) bool {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(together); ok && t.shares(m) {
			return true
		}
	}
	return false
}

// inside reports whether a move of the heroes hits from in the beak, at least with one half.
func (k *Beak) inside(b *Bout, m Blow) bool {
	return k.In != Nobody && !m.Theirs && m.Pressed && m.Damage > 0 && (m.Of() == k.In || k.joint(b, m))
}

// Weigh makes what comes from in there stronger. Of a shared move only the half of the one who
// sits there: the half of the one who makes it is 100 percent, the other one what the knot adds.
func (k *Beak) Weigh(b *Bout, m Blow) int {
	if !k.inside(b, m) {
		return m.Damage
	}
	if !k.joint(b, m) {
		return m.Damage * InsideHits / 100
	}
	own, other := 100, 100
	if m.Of() == k.In {
		own = InsideHits
	} else {
		other = InsideHits
	}
	return m.Damage * (100*own + knotDoes*other) / (100 * (100 + knotDoes))
}

func (k *Beak) Feel(b *Bout, m Blow) {
	if k.inside(b, m) {
		b.Count(insideKey)
	}
}

func (k *Beak) Edges() Edges {
	switch k.In {
	case Tau:
		return Edges{Tau: -insideSlow}
	case Riva:
		return Edges{Riva: -insideSlow}
	}
	return Edges{}
}

// Won is the sneeze: whoever is in there comes out.
func (k *Beak) Won(b *Bout) {
	k.In, k.Next, k.Left, k.Sneezed = Nobody, Nobody, 0, true
	b.Heroes.Inside = Nobody
}
