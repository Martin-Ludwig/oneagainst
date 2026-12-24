package core

import "time"

// Family is the theme of a move. It decides the color of its button.
type Family int

const (
	Steel Family = iota
	Venom
	Blood
)

// Move is something a fighter does to a foe. Skills and finishers are only data:
// a move does everything its fields say, in any combination.
type Move struct {
	Name   string
	Family Family
	Time   time.Duration
	Energy int // gained when it takes effect, negative is what it costs
	Damage int
	Heal   int // for the one who uses it

	VsPoisoned int           // percent more damage against a poisoned foe
	PerPoison  int           // damage for every stack of poison on the foe, which it uses up
	Poison     int           // stacks of poison put on the foe
	Bleed      int           // seconds the foe bleeds
	Slow       time.Duration // how long the bar of the foe is slowed down
	Interrupt  bool          // throws away what the foe is charging
}

// Instant is a skill that works at once, while the own bar goes on charging.
type Instant struct {
	Move     Move // its time does not matter
	Cooldown time.Duration
}

// Skill is a chain of moves behind one button. Every finisher fits every skill.
type Skill struct {
	Stages   [2]Move
	Finisher *Move
}

// Chain is how far a fighter has come with a skill.
type Chain struct {
	Skill   *Skill
	Stage   int           // moves done so far; at len(Skill.Stages) the finisher is next
	Refused time.Duration // time left to show that energy was missing

	left time.Duration // until an open chain starts over
}

// Next is the move that pressing the skill starts.
func (c *Chain) Next() *Move {
	if c.FinisherReady() {
		return c.Skill.Finisher
	}
	return &c.Skill.Stages[c.Stage]
}

// cost is the energy needed to play the whole chain from its start.
func (s *Skill) cost() int {
	sum := s.Finisher.Energy
	for _, m := range s.Stages {
		sum += m.Energy
	}
	return max(-sum, 0)
}

// FinisherReady reports whether the finisher is next.
func (c *Chain) FinisherReady() bool {
	return c.Stage == len(c.Skill.Stages)
}

// Remaining is the share of time left to continue an open chain, from 1 to 0.
func (c *Chain) Remaining() float32 {
	return float32(c.left) / float32(chainWindow)
}

// step moves on after the next move took effect. The finisher closes the chain.
func (c *Chain) step() {
	if c.FinisherReady() {
		c.Stage, c.left = 0, 0
		return
	}
	c.Stage++
	c.left = chainWindow
}

// advance lets time pass. An open chain does not run out while its next move
// is charging.
func (c *Chain) advance(dt time.Duration, charging bool) {
	c.Refused = max(c.Refused-dt, 0)
	if charging || c.Stage == 0 {
		return
	}
	c.left -= dt
	if c.left <= 0 {
		c.Stage, c.left = 0, 0
	}
}
