package core

import (
	"slices"
	"time"
)

// The rules of the jail: stolen moves go behind bars, the Warden keeps to his order, and
// Tumbler collects locks. The numbers are in content_jail.go.

// Cell holds one stolen big move of one kind of foe.
type Cell struct {
	Foe  string // the name of the kind
	Move *Move  // for its sign
}

// Cells is the rule of the place: what is stolen is locked up, and no foe of that kind uses
// it until the run ends, or until two other moves have pushed it out.
type Cells struct {
	noTrick
	Held []Cell // at most CellsMost, the oldest first
}

func newCells() Trick { return &Cells{} }

// jail sets whether the foe of the fight may use a move.
func (c *Cells) jail(b *Bout, m *Move, locked bool) {
	for i := 1; i < len(b.Foe.Chains); i++ { // the basic attack always stays
		if b.Foe.Chains[i].Skill.ID == m.Skill.ID {
			b.Foe.Chains[i].Rests = locked
		}
	}
}

func (c *Cells) Begin(b *Bout) {
	for _, cell := range c.Held {
		if cell.Foe == b.Foe.Name {
			c.jail(b, cell.Move, true)
		}
	}
}

func (c *Cells) robbed(b *Bout, m *Move) {
	if m.Skill == b.Foe.Chains[0].Skill || slices.ContainsFunc(c.Held, func(x Cell) bool {
		return x.Foe == b.Foe.Name && x.Move.Skill.ID == m.Skill.ID
	}) {
		return
	}
	if len(c.Held) == CellsMost {
		if old := c.Held[0]; old.Foe == b.Foe.Name {
			c.jail(b, old.Move, false)
		}
		c.Held = slices.Delete(c.Held, 0, 1)
	}
	c.Held = append(c.Held, Cell{b.Foe.Name, m})
	c.jail(b, m, true)
	if loads := b.Loads(); loads != nil && loads.Skill.ID == m.Skill.ID {
		b.Empty()
	}
	b.Count(jailedKey)
	if b.Once(jailSeen, textInACell) {
		b.Foe.silent = TwistShown // the question waits for the first line
		b.Say(textHowManyCells, textTwoCells)
	}
}

func (c *Cells) Won(b *Bout) {
	if b.Boss() && len(c.Held) == CellsMost {
		b.Count(bothKey)
	}
}

// emptier is a rule that a boss can ask to let everybody go.
type emptier interface{ empty() }

func (c *Cells) empty() { c.Held = nil }

// Wicket is the warden: four moves in a fixed order. What is locked up is left out, and with
// both big ones gone he only slams, and faster.
type Wicket struct {
	noTrick
	Ahead [2]*Move // the next two that he will begin
	Fast  bool     // both big moves are locked up

	at      int   // in wicketOrder, the next one
	loading *Move // that he was seen to load
}

// wicketOrder are places in wicketSkills: Slam, Closing Time, Roll Call, Lights Out.
var wicketOrder = [...]int{0, 2, 1, 3}

func newWicket() Trick { return &Wicket{} }

func (w *Wicket) Begin(b *Bout) {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(emptier); ok {
			t.empty()
		}
	}
	w.plan(b)
}

// chain is where a skill of wicketSkills is among his.
func (w *Wicket) chain(b *Bout, skill int) int {
	return slices.IndexFunc(b.Foe.Chains, func(c Chain) bool { return c.Skill.ID == wicketSkills[skill].ID })
}

// after is the first place from at on whose move he can use.
func (w *Wicket) after(b *Bout, at int) int {
	for {
		i := w.chain(b, wicketOrder[at%len(wicketOrder)])
		if i == 0 || !w.Fast && !b.Foe.Chains[i].Rests {
			return at % len(wicketOrder)
		}
		at++
	}
}

// plan works out what comes next and lets him choose nothing else.
func (w *Wicket) plan(b *Bout) {
	w.Fast = b.Foe.Chains[w.chain(b, 2)].Rests && b.Foe.Chains[w.chain(b, 3)].Rests
	w.at = w.after(b, w.at)
	second := w.after(b, w.at+1)
	for n, at := range [...]int{w.at, second} {
		w.Ahead[n] = &b.Foe.Chains[w.chain(b, wicketOrder[at])].Skill.Stages[0]
	}
	next := w.chain(b, wicketOrder[w.at])
	for i := 1; i < len(b.Foe.Chains); i++ {
		c := &b.Foe.Chains[i]
		c.Empty = i != next
		if i == next { // neither cooldown nor energy disturbs the order
			c.Cooldown, b.Foe.shy = 0, 0
			b.Foe.Energy = max(b.Foe.Energy, b.Foe.cost(c.Skill))
		}
	}
	b.Foe.plan = next
}

func (w *Wicket) Pass(b *Bout) bool {
	if m := b.Loads(); m != w.loading {
		if w.loading = m; m != nil {
			w.at++
		}
	}
	w.plan(b) // while he loads as well, for what is shown
	if b.Halved() {
		b.Say(textRudeToAGate)
	}
	return false
}

func (w *Wicket) Edges() Edges {
	if w.Fast {
		return Edges{FoeSpeed: slapsFaster}
	}
	return Edges{}
}

// Tumbler hangs locks on her ball: each makes her big move stronger and slower.
type Tumbler struct {
	noTrick
	Locks int           // on the ball, at most LocksMost
	Clock time.Duration // toward the next one, every LockEvery
	big   bool          // she loads her big move
}

func newTumbler() Trick { return &Tumbler{} }

func (u *Tumbler) Pass(b *Bout) bool {
	if u.Clock += b.Dt; u.Clock >= LockEvery {
		u.Clock -= LockEvery
		u.Locks = min(u.Locks+1, LocksMost)
	}
	m := b.Loads()
	u.big = m != nil && m.Big
	if b.Halved() {
		b.Say(textOnPurpose)
	}
	return false
}

func (u *Tumbler) Weigh(_ *Bout, m Blow) int {
	if m.Theirs && m.Move.Big {
		return m.Damage * (100 + lockForce*u.Locks) / 100
	}
	return m.Damage
}

func (u *Tumbler) Edges() Edges {
	if u.big {
		return Edges{FoeSpeed: -lockSlower * u.Locks}
	}
	return Edges{}
}

func (u *Tumbler) Feel(b *Bout, m Blow) {
	if u.Locks == 0 || !m.Pressed || !m.Costly() || m.Damage == 0 {
		return
	}
	for _, t := range b.Foe.Tricks {
		if k, ok := t.(*Knot); ok && k.shares(m) {
			return // that blows up all of them, see pulled
		}
	}
	u.Locks--
	b.Count(brokenKey)
}

func (u *Tumbler) pulled(b *Bout) {
	for range u.Locks {
		b.Count(brokenKey)
	}
	b.Harm(lockBursts * u.Locks)
	u.Locks = 0
}
