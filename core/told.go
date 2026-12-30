package core

import "time"

const (
	toldHalf     = 50 // percent of its HP at which the uncle trips over his ring
	toldStumbles = 2 * time.Second
)

// Telling is the rule of the plan, see tale.go for the rest of what a tale is: both sides are
// fast, the hero hits hard, whoever sits at the table says how it goes, and the uncle of the
// Baron trips over his ring. It stays for the whole run.
type Telling struct {
	noTrick
	Fight   int   // which of the fights is told, 0 to 3, the last one is against the uncle
	Winning bool  // the Baron has said that the heroes are winning
	Stumble Pause // left in which the uncle lies over his ring
	Fell    bool  // he has tripped, which he does once

	begun bool
}

func newTelling() Trick { return &Telling{} }

func (t *Telling) Begin(b *Bout) {
	if t.begun {
		t.Fight++
	}
	t.begun = true
	t.Stumble, t.Fell = 0, false
	if b.Boss() {
		b.Keep(toldHalf - 1) // no hit is so strong that he does not trip
	}
	if t.Fight < len(toldAsides) {
		b.Say(toldAsides[t.Fight]...)
	}
}

func (t *Telling) Pass(b *Bout) (idle bool) {
	if !t.Winning && b.Heroes.HP <= 1 {
		t.Winning = true
		b.Say(TextPlanWinning)
	}
	if b.Boss() && !t.Fell && b.Halved() {
		t.Fell, t.Stumble = true, Pause(toldStumbles)
		b.Keep(0)
		b.Say(textThereHeGoes)
		return true
	}
	return t.Stumble.Pass(b.Dt)
}

func (t *Telling) Edges() Edges {
	const more = (toldSpeed - 1) * 100 // percent
	return Edges{FoeSpeed: more, HeroSpeed: more, HeroForce: more}
}
