package core

import (
	"slices"
	"time"
)

// The rules of the bosses of the last act of the fifth saga. The price tags of the first place
// are in tags.go, the hat of the second one in hat.go.

const (
	caratShines  = 67 // percent of the damage of costly skills while he shines
	caratTags    = 5 * time.Second
	caratNeeds   = 2 // tagged skills make him dull
	caratDull    = 8 * time.Second
	caratSore    = 25 // percent more damage while he is dull
	caratStumble = 2 * time.Second

	changeSlower = 40 // percent, for both towers
	changeBack   = 12 // a hit of the basic attack heals this part of its damage
	changeDry    = 4 * time.Second
	changeFalls  = 1500 * time.Millisecond
	changeOffset = 3 * time.Second // half a round of the right tower
	changeSmalls = 2               // small hits before a big one

	magpieSecond = 66 // percent of her HP
	magpieLast   = 33
	magpieWrites = 2 * time.Second
	magpieSore   = 25 // percent more damage while she writes
	magpieHits   = 2  // costly ones bring a gift
	magpieFaster = 20 // percent
	magpieWeaker = 20 // percent
)

// RealCarat shines like the one of Nestborough, but only two used price tags make him dull.
type RealCarat struct {
	noTrick
	Tags    int   // used towards dull, while he shines
	Dull    Pause // left in which everything hits him harder
	Stumble Pause // its bar stands after a dance step

	stumbled bool
}

func newRealCarat() Trick { return &RealCarat{} }

// Shines reports whether costly skills do less.
func (c *RealCarat) Shines() bool { return c.Dull == 0 }

func (c *RealCarat) Pass(b *Bout) bool {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(hurrier); ok {
			t.hurry(caratTags)
		}
	}
	c.Dull.Pass(b.Dt)
	if b.Halved() && !c.stumbled {
		c.stumbled, c.Stumble = true, Pause(caratStumble)
		b.Say(textDanceStep)
		return true
	}
	return c.Stumble.Pass(b.Dt)
}

func (c *RealCarat) Weigh(_ *Bout, m Blow) int {
	if c.Shines() && !m.Theirs && m.Pressed && m.Costly() {
		return m.Damage * caratShines / 100
	}
	return m.Damage
}

func (c *RealCarat) Feel(b *Bout, m Blow) {
	if c.Shines() && m.Pressed && m.Costly() && m.Damage > 0 {
		b.Say(textFreshlyPolished)
	}
}

func (c *RealCarat) redeemed() {
	if c.Dull > 0 {
		return
	}
	if c.Tags++; c.Tags >= caratNeeds {
		c.Tags, c.Dull = 0, Pause(caratDull)
	}
}

func (c *RealCarat) Edges() Edges {
	if c.Dull > 0 {
		return Edges{Taken: caratSore}
	}
	return Edges{}
}

// ExactChange is two towers that share their HP. The left one is the bar of the foe, the right
// one has a clock of its own here: nothing steals or interrupts it, only a move of both holds it.
type ExactChange struct {
	noTrick
	Charged time.Duration // of the move that the right tower loads
	Smalls  int           // small hits since its last big one
	Toppled Pause         // left in which both bars stand
	Dry     Pause         // left in which nothing heals them

	rest  Pause // before the right one loads again
	owed  int   // damage that has not made a whole HP of change yet
	right [2]*Move
}

func newExactChange() Trick { return &ExactChange{} }

func (x *ExactChange) Begin(b *Bout) {
	x.rest = Pause(changeOffset)
	x.right = [2]*Move{&b.Foe.Chains[0].Skill.Stages[0], &b.Foe.Chains[1].Skill.Stages[0]}
}

// BigNext reports whether the next hit of the right tower is the big one.
func (x *ExactChange) BigNext() bool { return x.Smalls >= changeSmalls }

func (x *ExactChange) next() *Move {
	if x.BigNext() {
		return x.right[1]
	}
	return x.right[0]
}

// Progress is how far the bar of the right tower is, from 0 to 1.
func (x *ExactChange) Progress() float64 {
	if x.right[0] == nil {
		return 0
	}
	return min(float64(x.Charged)/float64(x.next().Time), 1)
}

func (x *ExactChange) Pass(b *Bout) bool {
	x.Dry.Pass(b.Dt)
	if b.Halved() {
		b.Say(textTwoBack)
	}
	if x.Toppled > 0 {
		x.Toppled.Pass(b.Dt)
		return true
	}
	if x.rest > 0 {
		x.rest.Pass(b.Dt)
		return false
	}
	m := x.next()
	if x.Charged += b.Dt * b.Foe.speed(m) / 100; x.Charged >= m.Time {
		if x.BigNext() {
			x.Smalls = 0
		} else {
			x.Smalls++
		}
		x.Charged, x.rest = 0, Pause(b.Foe.pause)
		b.Strike(m.Effects[0].Amount)
	}
	return false
}

func (x *ExactChange) Feel(b *Bout, m Blow) {
	switch {
	case m.Pressed:
		if m.Costly() && m.Damage > 0 {
			x.Dry = Pause(changeDry)
		}
	case x.Dry == 0 && b.Foe.Alive():
		x.owed += m.Damage
		b.Foe.change(Hit{HP: x.owed / changeBack})
		x.owed %= changeBack
	}
}

func (x *ExactChange) pulled(*Bout) { x.Toppled = Pause(changeFalls) }

func (x *ExactChange) Edges() Edges { return Edges{FoeSpeed: -changeSlower} }

// Grandmother takes what is good for the heroes, writes down the gifts of the friends and
// loses her treasure at last. Nothing topples her.
type Grandmother struct {
	noTrick
	Part    int      // 1 to 3
	Held    []Status // that she has taken and that still work on her, the youngest last
	Writing Pause    // left in which she writes a gift down
	Waiting bool     // one more gift lies there
	Gifts   int      // thrown so far

	young []Status // that work on the heroes, the youngest last
	hits  int      // costly ones towards the next gift
}

func newGrandmother() Trick { return &Grandmother{Part: 1} }

func (g *Grandmother) Begin(b *Bout) { b.Keep(magpieSecond) }

// note keeps the order in which the good statuses of the heroes came.
func (g *Grandmother) note(b *Bout) {
	g.young = slices.DeleteFunc(g.young, func(s Status) bool { return !b.Heroes.states[s].on() })
	for s := noStatus + 1; s < statusCount; s++ {
		if statusRules[s].buff && b.Heroes.states[s].on() && !slices.Contains(g.young, s) {
			g.young = append(g.young, s)
		}
	}
}

// hand gives a status with all that is left of it from one to the other.
func hand(s Status, from, to *Fighter) {
	have, more := &to.states[s], from.states[s]
	if have.on() {
		more.n, more.left = max(have.n, more.n), max(have.left, more.left)
		if len(have.stacks) > len(more.stacks) {
			more.stacks = have.stacks
		}
	}
	*have = more
	from.drop(s)
}

func (g *Grandmother) forget(b *Bout) {
	g.Held = slices.DeleteFunc(g.Held, func(s Status) bool { return !b.Foe.states[s].on() })
}

func (g *Grandmother) turn(b *Bout) {
	switch {
	case g.Part == 1 && b.Foe.HP <= b.Foe.MaxHP*magpieSecond/100:
		g.Part = 2
		b.Keep(magpieLast)
		b.Say(textNotElevenCoins)
		g.gift(b)
	case g.Part == 2 && b.Foe.HP <= b.Foe.MaxHP*magpieLast/100:
		g.Part = 3
		b.Keep(0)
	}
}

// gift is one that the friends throw. While she writes, one more waits, never two.
func (g *Grandmother) gift(b *Bout) {
	g.Gifts++
	if g.Writing > 0 {
		g.Waiting = true
		return
	}
	g.write(b)
}

func (g *Grandmother) write(b *Bout) {
	g.Writing = Pause(magpieWrites)
	if g.Part == 2 {
		b.Say(textWhoSentThis, textItsForYou)
	}
}

func (g *Grandmother) Pass(b *Bout) bool {
	g.note(b)
	g.forget(b)
	g.turn(b)
	if g.Writing > 0 && !g.Writing.Pass(b.Dt) && g.Waiting {
		g.Waiting = false
		g.write(b)
	}
	return g.Writing > 0
}

func (g *Grandmother) Feel(b *Bout, m Blow) {
	if m.Pressed && m.Costly() && m.Damage > 0 {
		g.forget(b)
		if n := len(g.Held); n > 0 {
			hand(g.Held[n-1], &b.Foe.Fighter, b.Heroes)
			g.Held = g.Held[:n-1]
		}
		// A move of both brings its gift in pulled, and is not counted twice.
		if g.Part > 1 && !knotted(b, m) {
			if g.hits++; g.hits >= magpieHits {
				g.hits = 0
				g.gift(b)
			}
		}
	}
	g.turn(b)
}

// knotted reports whether the move is one that the two make together. It must be asked before
// the knot hears of it, which it does after the boss.
func knotted(b *Bout, m Blow) bool {
	return slices.ContainsFunc(b.Foe.Tricks, func(t Trick) bool {
		k, ok := t.(*Knot)
		return ok && k.shares(m)
	})
}

func (g *Grandmother) pulled(b *Bout) {
	if g.Part > 1 {
		g.gift(b)
	}
}

func (g *Grandmother) Struck(b *Bout, m Blow) {
	if !m.Move.Big {
		return
	}
	g.note(b)
	n := len(g.young)
	if n == 0 {
		return
	}
	s := g.young[n-1]
	g.young = g.young[:n-1]
	hand(s, b.Heroes, &b.Foe.Fighter)
	g.Held = append(slices.DeleteFunc(g.Held, func(h Status) bool { return h == s }), s)
	if g.Part < 3 {
		b.Say(textSuitsMeBetter)
	}
}

func (g *Grandmother) Won(*Bout) { g.Writing, g.Waiting = 0, false }

func (g *Grandmother) Edges() Edges {
	e := Edges{}
	if g.Writing > 0 {
		e.Taken = magpieSore
	}
	if g.Part == 3 {
		e.FoeSpeed, e.FoeForce = magpieFaster, -magpieWeaker
	}
	return e
}
