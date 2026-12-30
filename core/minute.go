package core

import "time"

// The rules of the bosses behind the narrow door. The Jump of their places is in jump.go,
// the constants are in content_minute.go.

// Millstone turns a notch faster with every move of its own, until it rolls into the wall.
// A costly hit takes a notch away.
type Millstone struct {
	noTrick
	Notches int
	Stopped Pause // it lies at the wall
	told    bool  // that it means to get round
}

func newMillstone() Trick { return &Millstone{} }

func (s *Millstone) Pass(b *Bout) bool {
	if asking(b) {
		return false
	}
	return s.Stopped.Pass(b.Dt)
}

func (s *Millstone) Struck(b *Bout, _ Blow) {
	if s.Notches++; s.Notches == 1 && !s.told {
		s.told = true
		b.Say(textAllTheWayRound)
	}
	if s.Notches < turnsMost {
		return
	}
	s.Notches, s.Stopped = 0, Pause(WallStops)
	b.Count(wallKey)
	b.Say(textWallAgain)
}

func (s *Millstone) Feel(_ *Bout, m Blow) {
	if m.Pressed && m.Costly() && m.Damage > 0 {
		s.Notches = max(s.Notches-1, 0)
	}
}

func (s *Millstone) Edges() Edges { return Edges{FoeSpeed: turnFast * s.Notches} }

// Prompter holds up a card with one of the two. The next skill that is pressed decides:
// if it is theirs, everybody knew, and the heroes hit weaker. If it is the other one's, he
// loses the page: he takes more, and his next move does more.
type Prompter struct {
	noTrick
	Card  Hero          // on the card, Nobody if he holds none up
	Next  time.Duration // until the next card
	Knew  Pause         // the heroes hit weaker
	Lost  Pause         // he has lost the page and takes more
	Sharp bool          // his next move does more

	loading *Move // the skill that was pressed and has not landed
	sharpen bool
}

func newPrompter() Trick { return &Prompter{Next: cardFirst} }

func (p *Prompter) decide(b *Bout, of Hero) {
	if p.Card == Nobody || of == Nobody {
		return
	}
	if of == p.Card {
		p.Knew = Pause(PageStays)
	} else {
		p.Lost, p.sharpen = Pause(PageStays), true
		b.Say(textNotWhatItSays)
	}
	p.Card = Nobody
}

func (p *Prompter) Pass(b *Bout) bool {
	if asking(b) {
		return false
	}
	if b.Halved() {
		b.Say(textAnybodyGotMyLine)
	}
	p.Knew.Pass(b.Dt)
	p.Lost.Pass(b.Dt)
	// A press counts for the card that was up then, so it comes before the next card.
	m := b.Heroes.Bar.Move
	if b.Loading() == Nobody {
		m = nil
	}
	if m != nil && m != p.loading {
		p.decide(b, b.Loading())
	}
	p.loading = m
	p.Sharp, p.sharpen = p.Sharp || p.sharpen, false
	if p.Next -= b.Dt; p.Next <= 0 {
		p.Card, p.Next = Tau+Hero(b.Rng.IntN(2)), cardEvery
	}
	return false
}

// Feel is for a skill that landed at once, any other was seen while it loaded.
func (p *Prompter) Feel(b *Bout, m Blow) {
	if m.Move != p.loading {
		p.decide(b, m.Of())
	}
}

func (p *Prompter) Weigh(_ *Bout, m Blow) int {
	if m.Theirs && p.Sharp {
		return (m.Damage*(100+pageMore) + 50) / 100
	}
	return m.Damage
}

func (p *Prompter) Struck(*Bout, Blow) { p.Sharp = false }

func (p *Prompter) Edges() (e Edges) {
	if p.Knew > 0 {
		e.HeroForce = -pageLess
	}
	if p.Lost > 0 {
		e.Taken = pageMore
	}
	return e
}

// Auntie makes the hand jump sooner. Below two thirds of her HP she forgets the fight with
// every jump, below one third only her own HP jump back.
type Auntie struct {
	noTrick
	Forgets   bool
	HalfEmpty bool
	Greets    Pause // she stands still and takes more

	forgot int
}

func newAuntie() Trick { return &Auntie{} }

func (a *Auntie) every() time.Duration { return glassEvery }
func (a *Auntie) keepsHeroes() bool    { return a.HalfEmpty }

func (a *Auntie) jumped(b *Bout) {
	if !a.Forgets {
		return
	}
	a.Greets = Pause(GreetsFor)
	switch a.forgot++; a.forgot {
	case 1:
		b.Say(textDoNotThinkWeMet)
	case 2:
		b.Say(textYouWereWinning)
	}
}

func (a *Auntie) Pass(b *Bout) bool {
	if asking(b) {
		return false
	}
	a.Forgets = a.Forgets || b.Foe.HP*3 < b.Foe.MaxHP*2
	if !a.HalfEmpty && b.Foe.HP*3 < b.Foe.MaxHP {
		a.HalfEmpty = true
		b.Say(textHalfEmpty)
	}
	return a.Greets.Pass(b.Dt)
}

func (a *Auntie) Edges() Edges {
	if a.Greets > 0 {
		return Edges{Taken: greetsTaken}
	}
	return Edges{}
}
