package core

import "time"

// Stars is the rule of the place of the fifty-ninth act: every pressed skill that is not the
// one before earns a star, and stars make the heroes hit harder. They stay for the whole run.
type Stars struct {
	noTrick
	N    int // stars that are full, up to five
	last int // button of the skill before, 0 before the first one
}

// Critic is the rule of the boss: five stars make him drop his notebook, and his reviews
// take stars away.
type Critic struct {
	noTrick
	Notes  Pause         // as long as it lasts the notebook is down and he takes more
	Review time.Duration // since the last review
	looked bool          // whether the stars of the fights before have been seen
}

// noted is a rule that wants to know when the fifth star comes.
type noted interface{ five(*Bout) }

func newStars() Trick  { return &Stars{} }
func newCritic() Trick { return &Critic{} }

func (s *Stars) bursts(m Blow) bool { return s.N == StarsMost && m.Pressed && m.Costly() }

func (s *Stars) Weigh(_ *Bout, m Blow) int {
	if !m.Theirs && s.bursts(m) {
		return m.Damage * (100 + starsBurst) / 100
	}
	return m.Damage
}

func (s *Stars) Feel(b *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	same := m.Index == s.last
	s.last = m.Index
	switch {
	case s.bursts(m) && m.Raw > 0:
		s.N = starsAfter
	case same:
		if s.N > 1 { // one skill alone keeps its one star
			s.N--
			b.Once(starsLost, textSeenThatOne)
		}
	case s.N < StarsMost:
		if s.N++; s.N == 1 {
			b.Once(starsSeen, textGivingUsMarks)
		}
		if s.N == StarsMost {
			b.Count(starsKey)
			for _, t := range b.Foe.Tricks {
				if t, ok := t.(noted); ok {
					t.five(b)
				}
			}
		}
	}
}

func (s *Stars) Edges() Edges { return Edges{HeroForce: starMore * s.N} }

func (c *Critic) five(b *Bout) {
	c.Notes = Pause(NoteLies)
	b.Say(textMyNotebook)
}

func (c *Critic) Pass(b *Bout) bool {
	var stars *Stars
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(*Stars); ok {
			stars = t
		}
	}
	c.Notes.Pass(b.Dt)
	if !c.looked && stars != nil && stars.N == StarsMost {
		c.five(b)
	}
	c.looked = true
	if b.Halved() {
		b.Say(textOneDrop)
	}
	if c.Review += b.Dt; c.Review >= CriticEvery {
		c.Review -= CriticEvery
		if stars != nil && stars.N > 0 {
			stars.N--
		}
	}
	return false
}

func (c *Critic) Edges() Edges {
	if c.Notes > 0 {
		return Edges{Taken: noteTaken}
	}
	return Edges{}
}
