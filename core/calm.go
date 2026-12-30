package core

// The rules of the sixty-first act: the calm spot, where the golden part of the bar is wide
// and haste chills the next skill, and Brain Freeze, who hits rarely and thaws. The numbers
// are in content_lemon.go. The basic attack triggers nothing.

const (
	calmWidest  = 50 // percent of the bar, the golden part never grows beyond it
	freezeDrops = 4  // until Brain Freeze stands open
	freezeBlow  = 1  // the chain of the hard hit
)

// CalmSpot is the rule of the place.
type CalmSpot struct {
	noTrick
	Cold bool // the next skill, or the one that loads now, is slower

	hasty  bool     // the clock was pressed far too early in this fight
	missed [2]*Move // bars that had their try already
	before [2]*Move // skills that loaded already when the fingers got cold
	slowed *Move    // the skill that the cold holds
}

func newCalmSpot() Trick { return &CalmSpot{} }

func (c *CalmSpot) Begin(b *Bout) {
	*c = CalmSpot{}
	c.widen(b)
}

// widen sets the golden part anew from what the heroes have, so it never adds up.
func (c *CalmSpot) widen(b *Bout) {
	f, usual := b.Heroes, 100-earlyFinishAt
	width := usual + f.Gate + f.modifier(statGate, &b.Foe.Fighter)
	f.Bar.Bonus = min(width*(100+calmWider)/100, calmWidest) - usual
	if f.Duet != nil {
		f.Duet.back.bar.Bonus = f.Bar.Bonus
	}
}

// watch looks for a try far too early, and follows the skill that pays for it.
func (c *CalmSpot) watch(b *Bout) {
	f := b.Heroes
	bars := [2]*Bar{&f.Bar}
	if f.Duet != nil {
		bars[1] = &f.Duet.back.bar
	}
	var missed, skills [2]*Move
	hasty := false
	for i, bar := range bars {
		if bar == nil || bar.Move == nil {
			continue
		}
		if bar.Move.Skill != f.Chains[0].Skill {
			skills[i] = bar.Move
		}
		if bar.Missed {
			missed[i] = bar.Move
			// The two bars may have changed places since the last frame.
			if bar.Move != c.missed[0] && bar.Move != c.missed[1] && bar.Charged*2 < bar.Time {
				hasty = true
			}
		}
	}
	c.missed = missed
	for i, m := range c.before {
		if m != skills[0] && m != skills[1] {
			c.before[i] = nil
		}
	}
	if c.slowed != nil && c.slowed != skills[0] && c.slowed != skills[1] {
		c.Cold, c.slowed = false, nil
	}
	if hasty {
		c.hasty = true
		if !c.Cold {
			c.Cold, c.before = true, skills
		}
		c.tell(b, textFingersAreCold)
	}
	if c.Cold && c.slowed == nil {
		for _, m := range skills {
			if m != nil && m != c.before[0] && m != c.before[1] {
				c.slowed = m
			}
		}
	}
}

// tell says a line once in every fight and opens the page of the guide.
func (c *CalmSpot) tell(b *Bout, line string) {
	if b.Once(calmSeen, line) {
		b.Foe.said = append(b.Foe.said, line) // shown already, not again in this fight
	} else {
		b.Say(line)
	}
}

func (c *CalmSpot) Pass(b *Bout) bool {
	c.widen(b)
	c.watch(b)
	return false
}

func calmHit(m Blow) bool { return !m.Theirs && m.Pressed && m.Early && m.Damage > 0 }

func (c *CalmSpot) Weigh(_ *Bout, m Blow) int {
	if calmHit(m) {
		return m.Damage + calmMore
	}
	return m.Damage
}

func (c *CalmSpot) Feel(b *Bout, m Blow) {
	if calmHit(m) {
		c.tell(b, textTookMyTime)
	}
	if !m.Pressed {
		return
	}
	if m.Move == c.slowed {
		c.Cold, c.slowed = false, nil
	}
	for i := range c.before {
		if m.Move == c.before[i] {
			c.before[i] = nil
		}
	}
}

func (c *CalmSpot) Edges() Edges {
	switch {
	case !c.Cold:
	case c.slowed != nil && heroOf(c.slowed.Skill) == Riva:
		return Edges{Riva: -hastySlows}
	case c.slowed != nil:
		return Edges{Tau: -hastySlows}
	case c.before == [2]*Move{}:
		return Edges{Tau: -hastySlows, Riva: -hastySlows}
	}
	return Edges{}
}

func (c *CalmSpot) Won(b *Bout) {
	c.watch(b)
	if !c.hasty {
		b.Count(patienceKey)
	}
}

// BrainFreeze waits, and then hits hard. Every skill thaws him a little, and after enough
// drops he stands open: his bar stands still.
type BrainFreeze struct {
	noTrick
	Drops int   // towards the next time that he stands open
	Open  Pause // left in which he stands open

	clock Turns // only its Clock is used
}

func newBrainFreeze() Trick { return &BrainFreeze{} }

func (z *BrainFreeze) Begin(*Bout) { *z = BrainFreeze{} }

func (z *BrainFreeze) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textDoingSoWell, textCouldNotPutItBetter)
	}
	if z.Open.Pass(b.Dt) {
		return true
	}
	// The move is shown in the bar and lands when the period is over.
	z.clock.Clock += b.Dt
	if e := b.Foe; z.clock.Clock >= freezeEvery-freezeShows && b.Loads() == nil && e.Interrupted == 0 && e.Alive() {
		z.clock.Clock -= freezeEvery
		e.charging, e.plan, e.begun, e.Parried = freezeBlow, 0, false, false
		e.Bar.start(e.Chains[freezeBlow].Next(), freezeShows)
	}
	return b.Loads() == nil
}

func (z *BrainFreeze) Feel(_ *Bout, m Blow) {
	if z.Open > 0 || !m.Pressed {
		return
	}
	z.Drops++
	if m.Early {
		z.Drops++
	}
	if z.Drops >= freezeDrops {
		z.Drops, z.Open = 0, Pause(thawsOpen)
	}
}

func (z *BrainFreeze) Won(*Bout) { z.Drops, z.Open = 0, 0 }
