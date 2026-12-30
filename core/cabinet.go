package core

import (
	"slices"
	"time"
)

// Bells hang over the ring in the three areas of the cabinet. A big move of the foe that gets
// through rings one, a stolen move stops one, and two that ring call a guard after the fight.
type Bells struct {
	noTrick
	Rung    int           // bells that ring, 0 to BellsMost
	Stopped bool          // the last thing that happened is that a stolen move stopped one
	Since   time.Duration // since a bell last rang or was stopped
	Guard   bool          // the foe in the ring is a guard that the bells have called
	rang    bool          // in this fight
	due     bool          // a guard is called and comes next
	first   bool          // it is the first one ever, and something is said about it
}

const (
	firstGuardAfter = 2 // fights of the first run
	firstGuardSeen  = "first_guard"
	bellStopSeen    = "bell_stopped"
)

func newBells() Trick { return &Bells{Since: time.Hour} }

func (l *Bells) Begin(*Bout) {
	if l.Rung >= BellsMost { // also if nobody could follow that fight
		l.Rung = 0
	}
	l.Stopped, l.rang = false, false
	l.Guard, l.due = l.due, false
}

func (l *Bells) Pass(b *Bout) bool {
	l.Since += b.Dt
	if l.Guard && l.first {
		b.Say(textTwoGuards, textHeWasAsleep)
		l.first = false
	}
	return false
}

func (l *Bells) Struck(b *Bout, m Blow) {
	// Foe.Last is this move: what a shield has swallowed rings nothing.
	if !m.Move.Big || m.Parried || m.Damage <= b.Foe.Last.Blocked {
		return
	}
	l.Rung, l.Stopped, l.Since, l.rang = min(l.Rung+1, BellsMost), false, 0, true
	b.Once(bellSeen, textOneBell)
}

func (l *Bells) robbed(b *Bout, _ *Move) {
	if !l.rang {
		b.Count(quietKey)
	}
	if l.Rung > 0 {
		l.Rung, l.Stopped, l.Since = l.Rung-1, true, 0
		b.Once(bellStopSeen, textItStopped)
	}
}

func (l *Bells) Won(b *Bout) {
	if !l.rang {
		b.Count(silentKey)
	}
	if l.Guard {
		b.Count(guardKey)
	}
}

// calls brings the first guard ever at a fixed time, every other one with the second bell.
func (l *Bells) calls(r *Run) bool {
	if p := &r.game.Profile; !p.has(firstGuardSeen) {
		if r.Stage != firstGuardAfter {
			return false
		}
		p.Seen = append(p.Seen, firstGuardSeen)
		l.first = true
	} else if l.Rung < BellsMost {
		return false
	}
	l.due = true
	return true
}

// Attendant takes a skill now and then and hangs a number in its place. A costly hit brings
// it back at once.
type Attendant struct {
	noTrick
	Taken int   // the button that she has chosen, 0 if none
	Hung  bool  // the number hangs there; before that the skill still loads
	Left  Pause // until it comes back by itself
	clock time.Duration
	times int // that it was her turn while the heroes had only one skill
}

func newAttendant() Trick { return &Attendant{} }

func (a *Attendant) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textNumberNine)
	}
	if a.Hung && !a.Left.Pass(b.Dt) {
		a.back(b)
	}
	if a.clock += b.Dt; a.clock >= handsInEvery {
		a.clock -= handsInEvery
		a.take(b)
	}
	if a.Taken > 0 && !a.Hung && !b.Heroes.Charging(a.Taken) {
		a.Hung, a.Left = true, Pause(HandsInFor)
		b.Skill(a.Taken).Rests = true
	}
	return false
}

// take chooses a skill. The weapon is button 0 and stays.
func (a *Attendant) take(b *Bout) {
	if a.Taken > 0 {
		return
	}
	owned, free := 0, []int{}
	for i := 1; i < len(b.Heroes.Chains); i++ {
		if c := b.Skill(i); !c.Empty {
			owned++
			if !c.Rests {
				free = append(free, i)
			}
		}
	}
	if len(free) == 0 {
		return
	}
	if owned == 1 {
		if a.times++; a.times%2 == 0 {
			return
		}
	}
	a.Taken = free[b.Rng.IntN(len(free))]
}

// back gives the skill back, ready to be used.
func (a *Attendant) back(b *Bout) {
	if a.Hung {
		c := b.Skill(a.Taken)
		c.Rests, c.Cooldown = false, 0
	}
	a.Taken, a.Hung, a.Left = 0, false, 0
}

func (a *Attendant) Feel(b *Bout, m Blow) {
	if a.Hung && m.Pressed && m.Costly() && m.Damage > 0 {
		a.back(b)
	}
}

func (a *Attendant) Won(b *Bout) { a.back(b) }

// Clause has a rule for every third of his HP, and every rule has an exception. Whoever
// uses that one hits harder.
type Clause struct {
	noTrick
	Rule   int    // 0 to 2, see Sign
	Golden []bool // for every button: its skill would be an exception now
	last   Hero   // whose skill was pressed last
	free   bool   // and it cost no energy
}

func newClause() Trick { return &Clause{} }

// Sign is the rule that stands above the ring.
func (c *Clause) Sign() string {
	return [...]string{textNoBigMoves, textNoSmallMoves, textNobodyTwice}[c.Rule]
}

func (c *Clause) excepts(costly bool, who Hero) bool {
	switch c.Rule {
	case 0:
		return costly && c.free
	case 1:
		return !costly && c.last == Riva
	}
	return who != Nobody && c.last != Nobody && who != c.last
}

func (c *Clause) Pass(b *Bout) bool {
	switch hp := 3 * b.Foe.HP; {
	case hp > 2*b.Foe.MaxHP:
		c.Rule = 0
	case hp > b.Foe.MaxHP:
		c.Rule = 1
	default:
		c.Rule = 2
	}
	if b.Halved() {
		b.Say(textExceptTonight)
	}
	c.light(b)
	return false
}

func (c *Clause) light(b *Bout) {
	c.Golden = make([]bool, len(b.Heroes.Chains))
	for i := 1; i < len(c.Golden); i++ {
		if s := b.Skill(i); !s.Empty {
			m := s.Next()
			c.Golden[i] = slices.ContainsFunc(m.Effects, func(e Effect) bool { return e.Do == doDamage }) &&
				c.excepts(m.Energy < 0, heroOf(s.Skill))
		}
	}
}

func (c *Clause) Weigh(_ *Bout, m Blow) int {
	if !m.Theirs && m.Pressed && c.excepts(m.Costly(), m.Of()) {
		return m.Damage * (100 + exceptionMore) / 100
	}
	return m.Damage
}

func (c *Clause) Feel(b *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	if m.Damage > 0 && c.excepts(m.Costly(), m.Of()) {
		b.Count(exceptionKey)
	}
	c.last, c.free = m.Of(), !m.Costly()
	c.light(b)
}

// Tare has a pair of scales. Hits put weights on them, and the heavier side takes more.
type Tare struct {
	noTrick
	His, Ours int   // weights in his pan and in that of the heroes
	Turning   Pause // until he swaps the pans, a costly hit stops it
	Reached   bool  // he has tried it
	Fast      bool  // below a third
}

func newTare() Trick { return &Tare{} }

// more is how much harder the side with so many weights is hit than the other one.
func more(own, other int) int { return min(max(own-other, 0)*weightForce, weightMost) }

func (t *Tare) Pass(b *Bout) bool {
	t.Fast = 3*b.Foe.HP < b.Foe.MaxHP
	switch {
	case !t.Reached && 3*b.Foe.HP <= 2*b.Foe.MaxHP:
		t.Reached, t.Turning = true, Pause(SwapShows)
		b.Say(textTurnItRound)
	case t.Turning > 0 && !t.Turning.Pass(b.Dt):
		t.His, t.Ours = t.Ours, t.His
	}
	return false
}

func (t *Tare) Weigh(_ *Bout, m Blow) int {
	if m.Theirs {
		return m.Damage * (100 + more(t.Ours, t.His)) / 100
	}
	return m.Damage * (100 + more(t.His, t.Ours)) / 100
}

func (t *Tare) Feel(_ *Bout, m Blow) {
	if m.Pressed && m.Costly() && m.Damage > 0 {
		t.His += weightHits
		t.Turning = 0
	}
}

func (t *Tare) Struck(_ *Bout, m Blow) {
	if m.Move.Big && m.Damage > 0 && !m.Parried {
		t.Ours++
	}
}

func (t *Tare) Edges() Edges {
	if t.Fast {
		return Edges{FoeSpeed: tareFaster}
	}
	return Edges{}
}
