package core

import "time"

// The rules of the act at the sink: the drain of both places and the two bosses. Their numbers
// are in content_sink.go.

// plugSeenKey marks in the saved game that the Plug has stood up before. Never rename it.
const plugSeenKey = "plug_stood"

// upright is a boss who keeps the good current away and the drain busy while he stands.
type upright interface{ stands() bool }

// Drain is the rule of both places: every few seconds it takes energy from both sides, and
// after that the next costly hit of the heroes is stronger.
type Drain struct {
	noTrick
	Left   time.Duration // until it pulls
	Swirls bool          // the water turns, it pulls soon
	Flows  bool          // the current is with the heroes, until a costly hit uses it
}

func newDrain() Trick { return &Drain{Left: drainFirst} }

func (d *Drain) Begin(*Bout) { *d = Drain{Left: drainFirst} }

func (d *Drain) Pass(b *Bout) bool {
	every, up := DrainEvery, false
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(upright); ok && t.stands() {
			every, up = PlugDrains, true
		}
	}
	if up {
		d.Flows = false
	}
	if d.Left = min(d.Left, every) - b.Dt; d.Left <= 0 {
		d.Left += every
		for _, f := range []*Fighter{b.Heroes, &b.Foe.Fighter} {
			if f.Energy > drainTakes {
				f.Energy -= drainTakes
			}
		}
		d.Flows = !up
		if b.Once(drainSeen, textThatsTheDrain) {
			b.Foe.silent = TwistShown // the second line waits until the first is read
			b.Say(textNowItPushes)
		}
	}
	d.Swirls = d.Left <= drainShows
	return false
}

// rides reports whether a move goes with the current.
func (d *Drain) rides(m Blow) bool {
	return d.Flows && !m.Theirs && m.Pressed && m.Costly() && m.Raw > 0
}

func (d *Drain) Weigh(_ *Bout, m Blow) int {
	if d.rides(m) {
		return m.Damage * (100 + flowMore) / 100
	}
	return m.Damage
}

func (d *Drain) Feel(b *Bout, m Blow) {
	if d.rides(m) {
		d.Flows = false
		b.Count(currentKey)
	}
}

// Sponge is the rule of the Sponge: he swallows two of three basic hits and gets slower with
// each. When he is full he wrings himself out, and a costly hit in that time hurts him.
type Sponge struct {
	noTrick
	Gulps    int   // hits that he has soaked up, 0 to 4: how thick he is
	Wringing Pause // how much longer he wrings himself out
	hits     int   // of the basic attack since he was thin
}

func newSponge() Trick { return &Sponge{} }

func (s *Sponge) Begin(*Bout) { *s = Sponge{} }

// soaks reports whether a move is a hit of the basic attack that he counts.
func (s *Sponge) soaks(m Blow) bool { return s.Wringing == 0 && !m.Theirs && !m.Pressed && m.Raw > 0 }

// swallows reports whether the next such hit is gone.
func (s *Sponge) swallows() bool { return s.hits%gulpAt != 0 }

func (s *Sponge) Weigh(_ *Bout, m Blow) int {
	if s.soaks(m) && s.swallows() {
		return 0
	}
	return m.Damage
}

func (s *Sponge) Feel(b *Bout, m Blow) {
	switch {
	case s.soaks(m):
		if s.swallows() {
			b.Say(textSoaksIn)
			if s.Gulps++; s.Gulps == GulpsToSpill {
				s.Wringing = Pause(SpillLoads)
			}
		}
		s.hits++
	case s.Wringing > 0 && !m.Theirs && m.Pressed && m.Costly() && m.Raw > 0:
		s.Begin(b)
		b.Harm(spillBack)
	}
}

func (s *Sponge) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textFryingPan)
	}
	if s.Wringing == 0 {
		return false
	}
	if !s.Wringing.Pass(b.Dt) {
		s.Begin(b)
		b.Strike(spongeSkills[1].Stages[0].Effects[0].Amount) // as hard as his big move
		return false
	}
	return true
}

func (s *Sponge) Won(b *Bout) { s.Begin(b) }

func (s *Sponge) Edges() Edges { return Edges{FoeSpeed: -gulpSlower * s.Gulps} }

// Plug is the rule of the Plug: he stands up now and then. While he stands everything hits
// harder and the drain pulls more often, until two costly hits sit him down again.
type Plug struct {
	noTrick
	Up     bool
	Rising bool          // he is about to stand up
	Left   time.Duration // until he stands up, or sits down by himself
	Hits   int           // costly hits since he stood up
}

func newPlug() Trick { return &Plug{Left: plugFirst} }

func (p *Plug) Begin(*Bout) { *p = Plug{Left: plugFirst} }

func (p *Plug) stands() bool { return p.Up }

func (p *Plug) sit() { *p = Plug{Left: PlugSits} }

func (p *Plug) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textMissingMeYet)
	}
	switch p.Left -= b.Dt; {
	case p.Left > 0:
		p.Rising = !p.Up && p.Left <= plugShows
	case p.Up:
		p.sit()
	default:
		*p = Plug{Up: true, Left: PlugStands}
		b.Once(plugSeenKey, textMakeHimSit)
	}
	return false
}

func (p *Plug) Weigh(_ *Bout, m Blow) int {
	if p.Up {
		return m.Damage * (100 + plugMore) / 100
	}
	return m.Damage
}

// Feel counts the hits that sit him down. A hit that beats him leaves him standing.
func (p *Plug) Feel(b *Bout, m Blow) {
	if !p.Up || !m.Pressed || !m.Costly() || m.Raw == 0 {
		return
	}
	if p.Hits++; p.Hits >= PlugNeeds && b.Foe.Alive() {
		p.sit()
	}
}

func (p *Plug) Won(b *Bout) {
	if p.Up {
		b.Count(standingKey)
	}
}
