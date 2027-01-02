package core

import (
	"fmt"
	"slices"
	"time"
)

// Skill is a row of moves behind one button. With several stages it is a
// combo: using it again within the chain window goes on to the next one. Only
// skills that are free have combos. One that costs energy is a single move and
// may leave something behind instead: a follow-up, or a power that works for a while.
type Skill struct {
	ID       string
	Set      string // the id of its set
	Name     string
	Slot     string // Auto, Heal or Free, see Kind
	Text     string
	Color    string        // like #FFA437
	Spark    string        // the second color
	Cooldown time.Duration // starts when the combo closes
	Hold     bool          // the last stage repeats, instead of the first one following it
	Passive  *Passive      // nil if it has none
	Lasting  *Passive      // works for a while once the skill was used, nil if it has none
	Upgrade  *Upgrade      // what the smith can make of it, nil for most, see upgrade.go
	Stages   []Move

	Charges  int  `json:"-"` // so many uses that fill up one after the other, 0 for a usual skill
	Upgraded bool `json:"-"` // the smith has worked on it

	Drawer bool `json:"-"` // of the last foe of the first saga: an interruption empties it for good
	Loose  bool `json:"-"` // a big move that costs energy stops it like an interruption, see august.go
	Knits  bool `json:"-"` // it brings a shield while it loads
	Vents  bool `json:"-"` // it opens the door of the oven, see oven.go
	Coats  bool `json:"-"` // it covers a foe with wet paint, see bay.go
}

// The kinds of skills. The data knows only the first three. Free ones are Elite
// if they have a big move and Support otherwise, and belong into different
// pieces of equipment.
const (
	Auto    = "auto"
	Heal    = "heal"
	Free    = "free"
	Elite   = "elite"
	Attack  = "attack"
	Support = "support"
)

// Kind is Auto, Heal, Elite, Attack or Support.
func (s *Skill) Kind() string {
	switch {
	case s.Slot != Free:
		return s.Slot
	case slices.ContainsFunc(s.Stages, func(m Move) bool { return m.Big }):
		return Elite
	case slices.ContainsFunc(s.Stages, func(m Move) bool { return m.Hits() }):
		return Attack
	}
	return Support
}

// Move is one stage of a skill. It is only data: a move does everything its
// effects say, in this order.
type Move struct {
	Name    string
	Time    time.Duration `json:"chargeMs"` // 0 works at once, while the bar goes on
	Energy  int           // gained when it takes effect, negative is what it costs
	Big     bool          // hits hard and shows long before
	Cast    bool          // comes from the hand and not from the blade
	Effects []Effect
	Bonus   []Bonus
	Link    *Link   // nil if no other skill makes it stronger
	Follow  *Follow // nil if it leaves nothing for the next move

	// Of a follow-up that was poured into it, see Mould: it comes at most so often, 0 for one of
	// its own, and From is the skill that it was taken from.
	Pours time.Duration `json:"-"`
	From  *Skill        `json:"-"`
	Lent  *Skill        `json:"-"` // the one that has the follow-up of this move instead

	Skill *Skill `json:"-"`
	Stage int    `json:"-"`
}

// Bonus is what a move does on top if a condition holds.
type Bonus struct {
	If      Condition
	Effects []Effect
}

// Link is what a move does on top while a status is at work that other skills bring, best
// one from another piece of equipment. It is what makes two skills more than the sum of
// both. A move is good without it, so a link with an effect that the player does not know
// yet is only left out, see Skill.under.
type Link struct {
	If      Condition
	Effects []Effect
	Text    string
}

// Follow is what a move leaves behind for the next move of another skill, which
// does these effects on top of its own. The next skill uses it up even if it does
// not fit, the basic attack leaves it alone. The skill itself only renews it, so that nobody has to repeat it.
type Follow struct {
	On      string
	If      *Condition // nil if there is none
	Effects []Effect
	Text    string
}

// The moves that a follow-up can wait for.
const (
	byAny  = "any"  // every skill but the basic attack
	byHit  = "hit"  // a skill that deals damage
	byAuto = "auto" // the basic attack
	byHeal = "heal" // the healing skill
)

// Effect is one thing that a move or a passive does.
type Effect struct {
	Do      string
	Amount  int
	Hits    int    // splits damage into so many numbers, each of the amount
	Per     *Per   // more for every stack of a status
	Status  Status // for apply and consume
	To      string // for apply: debuffs go to the foe, buffs to oneself
	Who     string // for consume
	Seconds int    // for speed_cooldowns
	Stat    string // for modify
}

// What an effect can do.
const (
	doDamage         = "damage"
	doHeal           = "heal"
	doApply          = "apply"
	doConsume        = "consume" // uses up a status
	doInterrupt      = "interrupt"
	doCleanse        = "cleanse" // removes so many kinds of debuffs
	doStrip          = "strip"   // removes so many kinds of buffs from the foe
	doGainEnergy     = "gain_energy"
	doDrainEnergy    = "drain_energy"
	doLoseHP         = "lose_hp"
	doTake           = "take"   // removes a buff from the foe and makes a shield of it
	doSell           = "sell"   // takes a called skill away and makes a shield of it
	doRewind         = "rewind" // gives both the HP they had some seconds ago
	doHold           = "hold"   // while the move is in the bar, the foe loses so much energy every second
	doFlood          = "flood"  // starts a whole high tide at once
	doLaugh          = "laugh"  // Rage for whoever was perfect last
	doSpeedCooldowns = "speed_cooldowns"
	doModify         = "modify" // only for passives that always work
)

// What modify can change, by percent. The gate is the early finish zone.
const (
	statDamage      = "damage"
	statDamageTaken = "damage_taken"
	statHealing     = "healing"
	statGate        = "gate"
	statCooldown    = "cooldown" // how fast skills are ready again
)

// The two sides of a fight, seen from the one who uses a skill.
const (
	bySelf = "self"
	byFoe  = "foe"
)

// Per adds to an effect for every stack, second or point of a status.
type Per struct {
	Who    string
	Status Status
	Amount int
}

// Condition is a question about the fight.
type Condition struct {
	Is      string
	Who     string
	Status  Status
	Min     int
	Percent int
}

// What a condition can ask for.
const (
	isHas        = "has"      // a status, at least so much of it
	isHPBelow    = "hp_below" // percent
	isFoeBigMove = "foe_big_move"
	isEarly      = "early"  // the move was finished early
	isEnergy     = "energy" // at least so much before paying
)

// Passive is what a skill does just by being equipped, or as its Lasting after it
// was used once.
type Passive struct {
	Trigger string
	Seconds time.Duration // the interval, or the least time between two times
	If      *Condition    // nil if it always works
	Effects []Effect
	Text    string
}

// When a passive works.
const (
	onAlways      = "always"
	onInterval    = "interval"
	onFightStart  = "fight_start"
	onAutoHit     = "auto_hit"
	onEarlyFinish = "early_finish"
	onHitTaken    = "hit_taken"
	onInterrupt   = "interrupt"
	onLowHP       = "low_hp" // once per fight
)

// link tells every move where it belongs.
func (s *Skill) link() {
	for i := range s.Stages {
		s.Stages[i].Skill, s.Stages[i].Stage = s, i
	}
}

// Energy is what all stages of s give together, or cost if it is below 0.
func (s *Skill) Energy() int {
	n := 0
	for i := range s.Stages {
		n += s.Stages[i].Energy
	}
	return n
}

// Loads is how long all stages of s take the player together.
func (s *Skill) Loads() time.Duration {
	var all time.Duration
	for i := range s.Stages {
		all += s.Stages[i].Time
	}
	return paced(all, heroPace)
}

// Rests is how long the cooldown of s takes the player.
func (s *Skill) Rests() time.Duration { return s.rests(heroPace) }

// rests is the cooldown at a pace. A healing skill of the player is ready sooner than the pace
// says: one that comes once in five fights is no help in any of them.
func (s *Skill) rests(pace int) time.Duration {
	d := paced(s.Cooldown, pace)
	if s.Slot == Heal && pace != 0 {
		d = (d * healRests / 100).Round(time.Second) // in whole seconds, as they stand on the skill
	}
	return d
}

// Instant reports whether s works at once, while the own bar goes on charging.
func (s *Skill) Instant() bool {
	return s.Stages[0].Time == 0
}

// cost is the energy needed to play the whole combo from its start.
func (s *Skill) cost() int { return max(-s.Energy(), 0) }

// Interrupts reports whether m throws away what the foe is charging.
func (m *Move) Interrupts() bool {
	return m.does(func(e Effect) bool { return e.Do == doInterrupt })
}

func (k *Link) interrupts() bool {
	return slices.ContainsFunc(k.Effects, func(e Effect) bool { return e.Do == doInterrupt })
}

// Aims reports whether m does anything to the foe.
func (m *Move) Aims() bool {
	return m.does(Effect.aims)
}

// Sells reports whether m is an auction of a skill of the foe.
func (m *Move) Sells() bool {
	return m.does(func(e Effect) bool { return e.Do == doSell })
}

// Rewinds reports whether m turns back the time.
func (m *Move) Rewinds() bool {
	return m.does(func(e Effect) bool { return e.Do == doRewind })
}

// Holds reports whether m drains the foe as long as it is in the bar.
func (m *Move) Holds() bool {
	return m.does(func(e Effect) bool { return e.Do == doHold })
}

// Floods reports whether m brings the high tide.
func (m *Move) Floods() bool {
	return m.does(func(e Effect) bool { return e.Do == doFlood })
}

// Kept reports whether m is what a boss keeps for the second half of its fight.
func (m *Move) Kept() bool { return m.Rewinds() || m.Holds() }

// Heals reports whether m brings back HP.
func (m *Move) Heals() bool {
	return m.does(func(e Effect) bool { return e.Do == doHeal })
}

// Hits reports whether m always deals damage.
func (m *Move) Hits() bool {
	return slices.ContainsFunc(m.Effects, func(e Effect) bool { return e.Do == doDamage })
}

// suits reports whether m is the kind of move that l waits for. The basic attack only
// takes what is meant for it: which skill comes next is the choice of whoever fights.
func (l *Follow) suits(m *Move) bool {
	basic := m.Skill.Slot == Auto
	switch l.On {
	case byAuto:
		return basic
	case byHeal:
		return m.Skill.Slot == Heal
	case byHit:
		return !basic && m.Hits()
	}
	return !basic
}

// Says tells the player what l does and what it waits for.
func (l *Follow) Says() string {
	if l.On == byAuto {
		return fmt.Sprintf(TextFollowBasic, l.Text)
	}
	return fmt.Sprintf(TextFollow, l.Text)
}

// Gives reports whether m puts the status on someone.
func (m *Move) Gives(s Status) bool {
	return m.does(func(e Effect) bool { return e.Do == doApply && e.Status == s })
}

// does reports whether any effect of m fits. Bonuses count as well.
func (m *Move) does(fits func(Effect) bool) bool {
	return slices.ContainsFunc(m.Effects, fits) ||
		slices.ContainsFunc(m.Bonus, func(b Bonus) bool { return slices.ContainsFunc(b.Effects, fits) })
}

// Chain is how far a fighter has come with a skill.
type Chain struct {
	Skill    *Skill
	Stage    int           // the next one
	Cooldown time.Duration // until it can be used again
	Filling  time.Duration // and then until its other charges are full as well, 0 for most skills
	Gem      *Gem          // nil if none is set
	Called   bool          // it is up for sale, using it now keeps it
	Sold     time.Duration // until it comes back
	Taped    time.Duration // the same for a skill that is taped shut
	Shut     time.Duration // the same for a skill with a lock on it. What is loading already may go on
	Tape     int           // perfect moves that tear it open before
	Empty    bool          // a drawer without anything in it
	Rests    bool          // it cannot be used for now, see Rush
	Free     bool          // the next use costs nothing
	Extra    int           // energy that it costs more for now, never more than there can be
	Sure     bool          // it ends perfectly by itself, but only who presses parries or gets the praise for it
	uses     int           // moves that took effect
	pace     int           // of the fighter

	// Only for display.
	Refused  time.Duration // time left to show that it could not be used
	Fired    time.Duration // time left to show that its passive worked
	Sparkled time.Duration // the same for its gem

	left    time.Duration // until an open combo starts over
	rest    time.Duration // until the passive can work again
	power   time.Duration // left of the lasting power
	onRest  time.Duration // the same for the lasting power
	gemRest time.Duration // the same for the gem

	repeated bool // the running combo is of the skill that landed before it
}

// Next is the move that pressing the skill starts.
func (c *Chain) Next() *Move {
	return &c.Skill.Stages[c.Stage]
}

// Remaining is the share of time left to continue an open combo, from 1 to 0.
func (c *Chain) Remaining() float32 {
	return float32(c.left) / float32(paced(chainWindow, c.pace))
}

// On reports whether the lasting power works.
func (c *Chain) On() bool { return c.power > 0 }

// Lasts is how many seconds are left of the lasting power.
func (c *Chain) Lasts() int { return int((c.power + time.Second - 1) / time.Second) }

// turnOn starts the lasting power. Using the skill again only starts its time over.
func (c *Chain) turnOn() {
	if c.Skill.Lasting == nil {
		return
	}
	on := c.On()
	if c.power = paced(lastingTime, c.pace); on {
		return
	}
	c.onRest = 0
	if c.Skill.Lasting.Trigger == onInterval {
		c.onRest = paced(c.Skill.Lasting.Seconds, c.pace)
	}
}

// step moves on after the next move took effect.
func (c *Chain) step() {
	switch {
	case c.Stage < len(c.Skill.Stages)-1:
		c.Stage++
		c.left = paced(chainWindow, c.pace)
	case c.Skill.Hold:
		c.left = paced(chainWindow, c.pace)
	default:
		c.close()
	}
}

// close ends the combo. Only then the cooldown starts, or one more charge has to fill.
func (c *Chain) close() {
	c.Stage, c.left = 0, 0
	spare := time.Duration(c.Most()-1) * c.Rest()
	c.Filling += c.Rest()
	c.Cooldown = max(c.Filling-spare, 0)
	c.Filling -= c.Cooldown
}

// Most is how many charges there can be, 1 for a usual skill.
func (c *Chain) Most() int { return max(c.Skill.Charges, 1) }

// Charges is how many times the skill can be used now.
func (c *Chain) Charges() int {
	if c.Cooldown > 0 {
		return 0
	}
	return c.Most() - int((c.Filling+c.Rest()-1)/max(c.Rest(), 1))
}

// Charge is how full the next charge is, from 0 to 1.
func (c *Chain) Charge() float32 {
	left := c.Cooldown
	if left == 0 && c.Filling > 0 {
		left = (c.Filling-1)%c.Rest() + 1
	}
	return 1 - float32(left)/float32(max(c.Rest(), 1))
}

// cool brings the cooldown closer to its end, and what is over goes into the next charge.
func (c *Chain) cool(d time.Duration) {
	first := min(d, c.Cooldown)
	c.Cooldown -= first
	c.Filling = max(c.Filling-(d-first), 0)
}

// Rest is how long the cooldown of the skill takes.
func (c *Chain) Rest() time.Duration { return c.Skill.rests(c.pace) }

// advance lets time pass. An open combo does not run out while its next move
// is charging.
func (c *Chain) advance(dt time.Duration, charging bool) {
	if charging || c.Stage == 0 {
		return
	}
	c.left -= dt
	if c.left <= 0 {
		c.close()
	}
}

// recover lets the cooldown and everything that is only shown run out.
func (c *Chain) recover(dt time.Duration) {
	c.cool(dt)
	c.Sold = max(c.Sold-dt, 0)
	c.Taped = max(c.Taped-dt, 0)
	c.Shut = max(c.Shut-dt, 0)
	c.Refused = max(c.Refused-dt, 0)
	c.Fired = max(c.Fired-dt, 0)
	c.Sparkled = max(c.Sparkled-dt, 0)
}

func (c *Chain) speedUp(seconds int) {
	c.cool(paced(time.Duration(seconds)*time.Second, c.pace))
}
