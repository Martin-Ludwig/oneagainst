package core

import "time"

// The rules of the night train: three who sleep behind the ring, a door that opens and shuts,
// and a conductor who steps aside. The numbers are in content_carriage.go.

// Glimpse is the small picture of the next move of the foe.
type Glimpse int

const (
	NoGlimpse Glimpse = iota
	GlimpseBlow
	GlimpseBig
	GlimpseShield
)

const listenFirstKey = "listen_first"

// Passengers are the rule of the whole train. Every costly move that lands wakes one of three
// sleepers, and the third makes all of them hiss. It stays for a whole run.
type Passengers struct {
	noTrick
	Awake int     // of InTheCar
	Hiss  Pause   // left in which they hiss and neither side gets anywhere
	Sees  Glimpse // what the foe does next, only while all of them sleep
	Gone  bool    // in the tunnel: nobody is to be seen and none of the rules holds
}

func newPassengers() Trick { return &Passengers{} }

// carer is a boss who looks after the sleepers himself: his own moves wake nobody, and nobody
// hisses near him.
type carer interface {
	dark(b *Bout) bool // none of the rules holds any more
	care(b *Bout)      // all three are awake
}

func (p *Passengers) carer(b *Bout) carer {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(carer); ok {
			return t
		}
	}
	return nil
}

func (p *Passengers) off(b *Bout) bool {
	c := p.carer(b)
	return c != nil && c.dark(b)
}

func (p *Passengers) Begin(b *Bout) {
	if p.Awake >= InTheCar { // whoever was hissing has gone back to sleep
		p.settle()
	}
	p.Hiss, p.Sees, p.Gone = 0, NoGlimpse, false
}

func (p *Passengers) Pass(b *Bout) bool {
	p.Sees = NoGlimpse
	if p.off(b) {
		p.Awake, p.Hiss, p.Gone = 0, 0, true
		return false
	}
	if p.Hiss > 0 {
		if p.Hiss.Pass(b.Dt) {
			return true
		}
		p.settle()
	}
	if p.Awake == 0 {
		p.Sees = glimpse(b.Next())
	}
	return false
}

func glimpse(m *Move) Glimpse {
	if m.Big {
		return GlimpseBig
	}
	for _, e := range m.Effects {
		if e.Do == doApply && e.Status == Shield && e.To != byFoe {
			return GlimpseShield
		}
	}
	return GlimpseBlow
}

func (p *Passengers) Weigh(b *Bout, m Blow) int {
	if !m.Theirs && m.Pressed && m.Costly() && p.Awake == 0 && !p.off(b) {
		return m.Damage * (100 + sleepForce) / 100
	}
	return m.Damage
}

func (p *Passengers) Feel(b *Bout, m Blow) {
	if m.Costly() {
		p.wake(b)
	}
}

func (p *Passengers) Struck(b *Bout, m Blow) {
	if m.Costly() && p.carer(b) == nil {
		p.wake(b)
	}
}

func (p *Passengers) wake(b *Bout) {
	if p.Awake >= InTheCar || p.off(b) {
		return
	}
	p.Awake, p.Sees = min(p.Awake+sleepCosts, InTheCar), NoGlimpse
	b.Once(listenFirstKey, textListenFirst)
	if p.Awake < InTheCar {
		return
	}
	if c := p.carer(b); c != nil {
		c.care(b)
		return
	}
	p.Hiss = Pause(hissStops)
	b.Halt(hissStops) // the foe stands as long as Pass says so
	b.Once(sleepSeen, textEverybodyShh)
}

func (p *Passengers) allAwake() bool { return p.Awake >= InTheCar }

func (p *Passengers) settle() { p.Awake = 0 }

func (p *Passengers) Won(b *Bout) {
	if !p.Gone && !p.off(b) && (p.Awake == 0 || p.Hiss > 0) {
		b.Count(asleepKey)
	}
}

// SqueakyDoor is shut and open in turns. While it stands open it is only hit half.
type SqueakyDoor struct {
	noTrick
	Side Turns // Other is open
}

func newSqueakyDoor() Trick { return &SqueakyDoor{Side: Turns{Every: doorShutFor}} }

// Shakes reports whether it is about to change.
func (d *SqueakyDoor) Shakes() bool { return d.Side.Left() <= doorShakes }

func (d *SqueakyDoor) Pass(b *Bout) bool {
	if d.Side.Pass(b.Dt) {
		d.Side.Every = doorShutFor
		if d.Side.Other {
			d.Side.Every = doorOpenFor
		}
	}
	if b.Halved() {
		b.Say(textThatWasMe)
	}
	return false
}

func (d *SqueakyDoor) Weigh(_ *Bout, m Blow) int {
	if !m.Theirs && d.Side.Other {
		return m.Damage * doorOpenHurt / 100
	}
	return m.Damage
}

// Conductor steps aside from every costly skill until all three are awake. Then he has to look
// after them for a while. In the tunnel, below a third of his HP, all of that ends.
type Conductor struct {
	noTrick
	Busy   Pause         // left in which he looks after the three
	Tunnel bool          // it is dark
	Dodged time.Duration // since he stepped aside the last time

	used []int // uses of the skills of the heroes that he knows of
}

func newConductor() Trick { return &Conductor{Dodged: time.Hour} }

// riders are the sleepers as the Conductor sees them.
type riders interface {
	allAwake() bool
	wake(b *Bout)
	settle()
}

func (c *Conductor) riders(b *Bout) riders {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(riders); ok {
			return t
		}
	}
	return nil
}

func (c *Conductor) dark(b *Bout) bool {
	return c.Tunnel || b.Foe.Alive() && b.Foe.HP*3 < b.Foe.MaxHP
}

func (c *Conductor) care(b *Bout) {
	c.Busy = Pause(BusyFor)
	b.Count(awakeKey)
}

func (c *Conductor) Begin(b *Bout) {
	c.used = make([]int, len(b.Heroes.Chains))
	for i, chain := range b.Heroes.Chains {
		c.used[i] = chain.uses
	}
}

func (c *Conductor) Misses(b *Bout, m Blow) bool {
	r := c.riders(b)
	return !m.Theirs && m.Pressed && m.Costly() && r != nil && !r.allAwake() && !c.dark(b)
}

// enter begins the tunnel as soon as it is due.
func (c *Conductor) enter(b *Bout) {
	if !c.Tunnel && c.dark(b) {
		c.Tunnel, c.Busy = true, 0
		b.Say(textTunnel)
	}
}

// Pass also finds the skills that he has stepped aside from: a trick is not told of a move that
// missed, but its skill has been used.
func (c *Conductor) Pass(b *Bout) bool {
	c.Dodged += b.Dt
	if b.Halved() {
		b.Say(textSinceTuesday)
	}
	c.enter(b)
	r := c.riders(b)
	if c.Busy > 0 && !c.Busy.Pass(b.Dt) && r != nil {
		r.settle()
	}
	for i := 1; i < len(c.used); i++ {
		for chain := b.Skill(i); c.used[i] < chain.uses; c.used[i]++ {
			if chain.Skill.Stages[0].Energy < 0 && r != nil && !c.Tunnel {
				c.Dodged = 0
				b.Say(textDodges)
				r.wake(b)
			}
		}
	}
	return false
}

func (c *Conductor) Feel(b *Bout, m Blow) {
	if m.Index > 0 && m.Index < len(c.used) {
		c.used[m.Index]++
	}
	c.enter(b)
}

func (c *Conductor) Weigh(b *Bout, m Blow) int {
	if !m.Theirs && c.Busy > 0 && !c.dark(b) {
		return m.Damage * (100 + busyHurt) / 100
	}
	return m.Damage
}
