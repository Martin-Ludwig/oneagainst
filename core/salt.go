package core

import "time"

// The rules of the third act of the eighth saga: the salt on both sides and the two bosses
// that have a trick of their own. Their numbers are in content_pinch.go.

const lampFlickers = time.Second // before the light of the Catch changes sides

// salted is the rule of the place, as the bosses see it.
type salted interface {
	fill()       // all the grains at once onto the foe
	washes() int // how often the foe has been washed off
}

// Salt is the rule of all three places: every hit leaves a grain on whoever takes it. A full
// load makes its bearer load faster, a costly hit washes the load off and does more for it.
// The basic attack leaves its grain like any other hit, but it washes nothing.
type Salt struct {
	noTrick
	Heroes int // grains on the two, 0 to 5, they stay for the next fight
	Foe    int // grains on the foe, 0 to 5
	washed int // loads washed off this foe
	begun  bool
}

func newSalt() Trick { return &Salt{} }

func (s *Salt) Begin(*Bout) {
	s.Foe, s.washed = 0, 0
	if !s.begun {
		s.begun, s.Foe = true, saltStarts
	}
}

func (s *Salt) fill()       { s.Foe = saltMost }
func (s *Salt) washes() int { return s.washed }

// rinses reports whether a move washes off the grains of whoever takes it.
func rinses(m Blow) bool { return m.Pressed && m.Costly() && m.Damage > 0 }

func (s *Salt) Weigh(_ *Bout, m Blow) int {
	switch {
	case !rinses(m):
		return m.Damage
	case m.Theirs:
		return m.Damage * (100 + washFoe*s.Heroes) / 100
	}
	return m.Damage * (100 + washHero*s.Foe) / 100
}

func (s *Salt) Feel(b *Bout, m Blow) {
	if m.Damage == 0 {
		return
	}
	if rinses(m) && s.Foe > 0 {
		b.Count(rinseKey)
		if s.Foe == saltMost {
			b.Count(rinsedKey)
		}
		s.Foe, s.washed = 0, s.washed+1
	}
	s.Foe = min(s.Foe+1, saltMost)
}

func (s *Salt) Struck(b *Bout, m Blow) {
	if m.Damage == 0 {
		return
	}
	if rinses(m) {
		s.Heroes = 0
	}
	if s.Heroes = min(s.Heroes+1, saltMost); s.Heroes == saltMost {
		b.Once(saltSeen, textSaltHoldsUsUp)
	}
}

func (s *Salt) Edges() (e Edges) {
	if s.Heroes == saltMost {
		e.HeroSpeed = saltHero
	}
	if s.Foe == saltMost {
		e.FoeSpeed = saltFoe
	}
	return e
}

// SaltCellar is the rule of the Salt Cellar: two pressed skills shortly after each other shake
// him. While he trickles he has a full load of salt and takes more damage.
type SaltCellar struct {
	noTrick
	Trickles Pause // how much longer he trickles
	Waits    Pause // how much longer a second skill shakes him
	due      bool  // the grains fall with the next frame, after the hit that shook him
}

func newSaltCellar() Trick { return &SaltCellar{} }

func (c *SaltCellar) Begin(*Bout) { *c = SaltCellar{} }

func (c *SaltCellar) Feel(b *Bout, m Blow) {
	switch {
	case !m.Pressed:
		return
	case c.Waits == 0:
		c.Waits = Pause(shakeIn)
		return
	}
	if c.Trickles == 0 {
		b.Count(shakeKey)
		b.Say(textLosingCount)
	}
	c.Waits, c.Trickles, c.due = 0, Pause(trickles), true
}

func (c *SaltCellar) Pass(b *Bout) bool {
	c.Waits.Pass(b.Dt)
	c.Trickles.Pass(b.Dt)
	if c.due {
		c.due = false
		for _, t := range b.Foe.Tricks {
			if t, ok := t.(salted); ok {
				t.fill()
			}
		}
	}
	if b.Halved() {
		b.Say(textNineHundred)
	}
	return false
}

func (c *SaltCellar) Edges() Edges {
	if c.Trickles > 0 {
		return Edges{Taken: trickleMore}
	}
	return Edges{}
}

func (c *SaltCellar) Won(b *Bout) { c.Begin(b) }

// Catch is the rule of the Catch: his lamp shines on him or on the two. Below two thirds of
// his HP he always floats with a full load of salt, below one third the lamp goes out.
type Catch struct {
	noTrick
	Lamp     Turns // Other: it shines on the heroes, else on him
	Flickers bool  // the lamp changes soon
	Out      bool  // the lamp is out for good
	Floats   bool  // he fills up with salt again and again
	Dry      Pause // how much longer a wash holds
	washes   int   // as many as he has seen
}

func newCatch() Trick { return &Catch{Lamp: Turns{Every: lampEach}} }

func (c *Catch) Begin(*Bout) { *c = Catch{Lamp: Turns{Every: lampEach}} }

func (c *Catch) Pass(b *Bout) bool {
	hp, most := b.Foe.HP, b.Foe.MaxHP
	if !c.Out {
		if c.Lamp.Pass(b.Dt) && c.Lamp.Other {
			b.Say(textThatsMyLight)
		}
		c.Flickers = c.Lamp.Left() <= lampFlickers
	}
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(salted); ok {
			c.float(b, t, hp*3 < most*2)
		}
	}
	if !c.Out && hp*3 < most {
		c.Out, c.Flickers = true, false
		b.Say(textStillWatching, textKeepGoing)
	}
	return false
}

// float keeps him full of salt, except for a short while after a wash.
func (c *Catch) float(b *Bout, s salted, low bool) {
	switch {
	case c.Floats:
		if n := s.washes(); n != c.washes {
			c.washes, c.Dry = n, Pause(washHolds)
		}
	case low:
		c.Floats, c.washes = true, s.washes()
		b.Say(textIDoMatinees)
	default:
		return
	}
	if !c.Dry.Pass(b.Dt) {
		s.fill()
	}
}

func (c *Catch) Edges() Edges {
	switch {
	case c.Out:
		return Edges{}
	case c.Lamp.Other:
		return Edges{HeroForce: lampForce}
	}
	return Edges{FoeForce: lampOwn, Taken: lampTaken}
}
