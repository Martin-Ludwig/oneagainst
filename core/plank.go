package core

import (
	"slices"
	"time"
)

// The rules of the third act of the seventh saga: the tide turns with every foe that falls,
// the Tide Table has its next move written above it, and the Bucket Chain passes every hit
// on before it arrives.

const (
	TurnBack     = 600 * time.Millisecond // a bucket that was thrown back is shown
	passTogether = 300 * time.Millisecond // two hits that arrive closer than this jam the chain
	PassJams     = 2 * time.Second

	highTideKey = "fights_at_high_tide"
	lowTideKey  = "fights_at_low_tide"
)

// Ebb is the rule of all three places: at high tide both sides load faster, at low tide the
// costly moves of the heroes and the big ones of the foe hit harder. It goes on over a whole
// run, which begins at high tide.
type Ebb struct {
	noTrick
	Low   bool
	Stays bool          // it does not turn any more
	Since time.Duration // it turned last, for the wave
	Turns int           // how often it has turned in this run

	high, low int // foes beaten in each
}

func newEbb() Trick { return &Ebb{} }

// ebbing is how a boss gets at the tide of the place.
type ebbing interface {
	turn()
	ebb()
}

func (e *Ebb) turn() {
	if !e.Stays {
		e.Low, e.Since = !e.Low, 0
		e.Turns++
	}
}

// ebb lets the water go, and it does not come back.
func (e *Ebb) ebb() {
	if !e.Low {
		e.turn()
	}
	e.Stays = true
}

func tideOf(b *Bout) (ebbing, bool) {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(ebbing); ok {
			return t, true
		}
	}
	return nil, false
}

func (e *Ebb) Pass(b *Bout) bool {
	e.Since += b.Dt
	if e.Turns > 0 {
		b.Once(turnSeen, textTideTurns)
	}
	return false
}

// Won turns the tide. bothTides goes up whenever the smaller of the two counts does.
func (e *Ebb) Won(b *Bout) {
	before := min(e.high, e.low)
	if e.Low {
		e.low++
		b.Count(lowTideKey)
	} else {
		e.high++
		b.Count(highTideKey)
	}
	if min(e.high, e.low) > before {
		b.Count(bothTides)
	}
	e.turn()
}

func (e *Ebb) Weigh(_ *Bout, m Blow) int {
	switch {
	case !e.Low:
	case m.Theirs && m.Move.Big:
		return m.Damage * (100 + turnFoes) / 100
	case !m.Theirs && m.Pressed && m.Costly():
		return m.Damage * (100 + turnHeros) / 100
	}
	return m.Damage
}

func (e *Ebb) Edges() Edges {
	if e.Low {
		return Edges{}
	}
	return Edges{HeroSpeed: turnHigh, FoeSpeed: turnHigh}
}

// TideTable has its next move written above it. Costly hits and interruptions cross it out.
type TideTable struct {
	noTrick
	Written      *Move // what it does next, or what was just crossed out
	Strength     int   // the damage of it
	OnlyStrength bool  // the name of the move is not written any more
	Crossed      Pause // it is crossed out, and the Table writes anew
	Hits         int   // costly ones since the last third
	Corrections  int   // in this fight

	turned bool
}

func newTideTable() Trick { return &TideTable{} }

func (t *TideTable) Pass(b *Bout) bool {
	if !t.turned && b.Halved() {
		t.turned = true
		if tide, ok := tideOf(b); ok {
			tide.turn()
		}
	}
	if t.Crossed.Pass(b.Dt) {
		return true
	}
	t.Written = b.Next()
	t.Strength = t.force(b, t.Written)
	return false
}

// force is the damage that m of the foe would do, after all tricks and before a shield.
func (*TideTable) force(b *Bout, m *Move) int {
	f := b.Foe.Fighter // a copy, to ask as if m were in its bar
	f.charging = max(slices.IndexFunc(f.Chains, func(c Chain) bool { return c.Next() == m }), 0)
	f.Bar.Move = m
	return f.foresee(b.Heroes)
}

func (t *TideTable) Feel(b *Bout, m Blow) {
	if t.Crossed > 0 || !m.Pressed || !b.Foe.Alive() { // there is nothing to cross out while it writes, or once it has lost
		return
	}
	third := false
	if m.Costly() && m.Damage > 0 {
		if t.Hits++; t.Hits == tableHits {
			t.Hits, third = 0, true
		}
	}
	if !third && !m.Stopped {
		return
	}
	t.Crossed = Pause(TableStops)
	b.Empty()
	b.Count(crossedKey)
	switch t.Corrections++; t.Corrections {
	case 1:
		b.Say(textNotOnMe)
	case tableTwice:
		t.OnlyStrength = true
		b.Say(textHowMuchItHurts)
	}
}

// LoudestGull has no rule of its own: the tide turns once half of its HP is gone.
type LoudestGull struct {
	noTrick
	Turned bool
}

func newLoudestGull() Trick { return &LoudestGull{} }

func (g *LoudestGull) Pass(b *Bout) bool {
	if !g.Turned && b.Halved() {
		g.Turned = true
		if tide, ok := tideOf(b); ok {
			tide.turn()
		}
	}
	return false
}

// Passed is a hit on its way through the row.
type Passed struct {
	HP      int
	Age     time.Duration // it arrives at PassTakes
	Pressed bool          // somebody chose the move
}

// BucketChain passes every hit on before it arrives. Two that arrive together jam it. Below
// two thirds of its HP the water stays low, below one third it throws buckets.
type BucketChain struct {
	noTrick
	Way     []Passed
	Jammed  Pause
	Low     bool          // the water stays low
	Throws  bool          // buckets fly
	Clock   time.Duration // since the last one arrived, one is in the air at the end of BucketEvery
	Flies   bool          // it can be seen
	Full    bool          // the next one is
	Held    Pause         // a full one holds the heroes up
	Back    Pause         // it was just thrown back
	Arrived int           // buckets so far

	caught        int           // that has not set out yet
	delivering    bool          // so it is not caught again
	since         time.Duration // the last arrival
	sincePressed  bool          // somebody chose that one
	arrivedBefore bool          // since means anything
}

func newBucketChain() Trick { return &BucketChain{} }

func (c *BucketChain) Catch(damage int) int {
	if c.delivering {
		return 0
	}
	c.caught += damage
	return damage
}

// send lets so much of what was caught set out.
func (c *BucketChain) send(b *Bout, hp int, pressed bool) {
	if hp = min(hp, c.caught); hp > 0 {
		c.caught -= hp
		c.Way = append(c.Way, Passed{HP: hp, Pressed: pressed})
		b.Say(textPassItOn)
	}
}

func (c *BucketChain) Feel(b *Bout, m Blow) {
	c.send(b, m.Damage, m.Pressed)
	if c.Held > 0 && m.Pressed && m.Costly() {
		c.Held, c.Back = 0, Pause(TurnBack)
		b.Heroes.Halt = 0
	}
}

func (c *BucketChain) Pass(b *Bout) bool {
	c.send(b, c.caught, false) // damage that no move has brought
	c.arrive(b)
	if !b.Foe.Alive() {
		c.Way = nil
		return false
	}
	if !c.Low && b.Foe.HP*3 < b.Foe.MaxHP*2 {
		c.Low = true
		if tide, ok := tideOf(b); ok {
			tide.ebb()
		}
		b.Say(textStayingLow)
	}
	if !c.Throws && b.Foe.HP*3 < b.Foe.MaxHP {
		c.Throws = true
		b.Say(textThrowWhatever)
	} else if c.Throws {
		c.throw(b)
	}
	return c.Jammed.Pass(b.Dt)
}

// arrive lets the hits wander on, and those that are through hurt.
func (c *BucketChain) arrive(b *Bout) {
	c.since += b.Dt
	way := c.Way[:0]
	for _, p := range c.Way {
		if p.Age += b.Dt; p.Age < PassTakes {
			way = append(way, p)
			continue
		}
		if !b.Foe.Alive() {
			continue
		}
		c.delivering = true
		b.Harm(p.HP)
		c.delivering = false
		if c.arrivedBefore && c.since < passTogether && (p.Pressed || c.sincePressed) {
			c.Jammed, c.arrivedBefore = Pause(PassJams), false
			b.Empty()
			continue
		}
		c.since, c.sincePressed, c.arrivedBefore = 0, p.Pressed, true
	}
	c.Way = way
}

func (c *BucketChain) throw(b *Bout) {
	c.Held.Pass(b.Dt)
	c.Back.Pass(b.Dt)
	if c.Clock += b.Dt; c.Clock >= BucketEvery {
		c.Clock = 0
		if c.Full {
			c.Held = Pause(BucketStops)
			b.Halt(BucketStops)
		}
		c.Arrived++
		c.Full = c.Arrived%2 == 1
	}
	c.Flies = c.Clock >= BucketEvery-BucketShows
}
