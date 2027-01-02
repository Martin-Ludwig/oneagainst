package core

import (
	"slices"
	"time"
)

// Fighter is someone who fights with bar and skills: the hero or an enemy.
// All of them follow the same rules.
type Fighter struct {
	Name   string
	HP     int
	MaxHP  int
	Power  int // percent of the damage its moves do
	Energy int
	Bar    Bar
	Gate   int      // percent the early finish zone is larger, besides its passives
	Chains []Chain  // one per skill, the first is the auto attack
	Traits []Effect // of the equipment, always at work

	Tide   *Tide   // that both fight in, nil anywhere but on the world that has them
	Stamps *Stamps // the rules on the floor, the same way

	Weather *Weather // of the free map, nil anywhere else

	Weight  int  // percent that its big moves do more, see difficulty.go
	Parried bool // the big move it loads, or loaded last, does less

	Tireless bool // the basic attack goes on by itself, and only the other skills are pressed

	Mirrored bool // its buttons stand the other way round

	Duo           bool  // the hero fights with a partner, see Hers
	second        bool  // the partner goes on with the basic attack, see Hers
	Duet          *Duet // both act at once, nil most of the time
	Inside        Hero  // who is not at the ring for now: the other one goes on, and hits from in there pass a shield
	open          bool  // a hit that no shield holds lands right now
	Watched       bool  // she stands by and does nothing, because this is a case
	PartnerSleeps bool  // so nobody can use her pieces
	Pace, Might   int   // percent of what the data of the skills says, 0 for all of it
	Waiting       *Move // left a follow-up for the next skill, nil if there is none

	// Only for display.
	Interrupted time.Duration // time left to show that a move was interrupted
	Hits        []Hit
	Last        Landing
	Lost        Loss

	Deeds Deeds

	states    [statusCount]state
	floor     int           // HP that nothing takes away
	least     int           // the same for one that comes back later, no rule of a boss lets go of it
	spare     int           // damage that it did not need any more
	charging  int           // the chain whose move is in the bar, or was the last one there
	earlier   int           // HP some seconds ago, as long as the enemy remembers
	steady    time.Duration // until it can be interrupted again
	wasLow    bool          // the passives that wait for low HP have worked
	announces bool          // shows its instant skills in the bar first
	drifts    bool          // its shield is loose at high tide, and it is slow at low tide
	even      bool          // no tide changes how long its big moves take
	before    *Skill        // that landed last
	Form      int           // 1 stretched, -1 pulled together, 0 for whoever does neither
	Coat      string        // the color of the skill that hurt it last, if it takes them on
	mimics    bool          // so a repeated skill does nothing to it as long as that is a rule
	Cabinet   *Cabinet      // nil if it has none
	Paper     *Paper        // the same
	Barrel    *Barrel       // and the same
	Swift     time.Duration // time left in which its bar runs faster, see comeIn
	freed     int           // drawers that were emptied
	spilled   int           // loose moves that were stopped
	Whistle   *Whistle      // whose turn it is, nil if nobody blows one
	Scarf     bool          // the next attack on it misses
	Safe      bool          // nothing hurts it any more
	Oven      *Oven         // nil if it does not burn
	Ears      *Ears         // nil if it does not listen
	Paint     *Paint        // nil if it does not paint itself
	Flag      *Flag         // nil if it has none
	Slosh     *Slosh        // nil if no waves come out of it
	Asking    *Asking       // nil if it does not ask anything
	Temper    *Temper       // nil if it has no moods
	House     *House        // nil if it does not stand in one
	Rails     *Rails        // nil if it does not drive on them
	Ends      *Ends         // nil if it is no string
	Post      *Post         // nil anywhere but where everything lands twice
	Covered   bool          // the tablecloth lies on it, and no status works or runs out
	Sleepy    *Sleepy       // nil if it does not have to go to bed
	Sand      *Sand         // nil if it does not build towers
	Cloth     *Cloth        // nil if it is none
	Trail     *Trail        // nil if it does not leave one
	Pull      *Pull         // that the heroes hold on in, nil anywhere but on the sea floor
	Drift     time.Duration // left in which the pull carries it along, and its bar stands still
	Halt      time.Duration // left in which its bar stands still because of a trick
	Polite    bool          // it does not begin the fight before the player presses something
	Parted    bool          // it was left in peace: nobody fights any more, and it waves
	Poured    time.Duration // left until what the mould holds comes again
	Hem       *Hem          // nil if it has none
	Strange   bool          // her pieces work, but nobody has found her yet
	Applause  *Applause     // nil anywhere but where everybody nods
	Hedge     *Hedge        // nil if it has only one side
	Sweater   *Sweater      // nil if nobody shares one
	Votes     *Votes        // nil if it does not wait for a no
	Nodder    *Nodder       // nil if it says no as well
	asEnemy   *Enemy        // for the tricks, nil for the heroes
	Tricks    []Trick       // the rules of this foe and of its place
	against   []Trick       // those of the foe that this one fights
	blows     []Blow        // that landed and that the tricks have not heard of
	Manners   *Manners      // nil if it does not let anybody go first
	given     bool          // the move that lands is perfect without anybody's doing, see Chain.Sure
	lent      bool          // the move that lands next is borrowed, see borrow.go
	begun     bool          // the running move was in the bar before she saw through the last boss there
}

// Hit is a change of HP that is still shown.
type Hit struct {
	HP   int    // negative is damage
	By   Status // what caused it, none for a move
	Tick bool   // a small one: from a status or a passive
	Mail bool   // it was delivered for the second time
	Nth  int    // several at the same moment are shown one after the other
	Age  time.Duration
}

// Landing is the last move of a fighter that took effect.
type Landing struct {
	Move     *Move  // nil if there was none
	Hers     bool   // the partner of the hero made it
	Early    bool   // the player finished it early
	Missed   bool   // blinded, or it met a decoy, or it bounced
	Bounced  bool   // off a foe that knows this skill already
	Share    int    // percent of the damage that the rules on the floor have left
	Resisted bool   // the foe cannot be interrupted again so soon
	Heavy    bool   // a big move that landed at low tide
	Parries  bool   // it took the weight off the big move of the foe, see difficulty.go
	Damage   int    // of the move itself, before the shield
	Blocked  int    // so much of it was taken by the shield
	Followed *Move  // the one whose follow-up it used, nil if there was none
	Linked   Status // the one that made it stronger through its link, none if there was none
	TurnedOn bool   // its lasting power began with it
	Age      time.Duration
}

// Reached reports whether the move did something to the foe.
func (l Landing) Reached() bool {
	return l.Move != nil && l.Move.Aims() && !l.Missed
}

// Loss is the last move of a fighter that was thrown away or interrupted.
type Loss struct {
	Move     *Move   // nil if there was none
	Broken   bool    // interrupted by the foe
	Progress float32 // how far its bar was
	Counter  int     // what the counter had reached
	Kept     bool    // an auction, and the foe did not sell
	Age      time.Duration
}

// newHero returns the hero as a run starts.
func newHero(l Loadout) Fighter {
	f := Fighter{
		Name: HeroName, HP: heroHP, MaxHP: heroHP, Power: 100, Energy: startEnergy,
		Pace: heroPace, Might: heroMight, Chains: equip(l[:]),
	}
	for i := range f.Chains {
		f.Chains[i].pace = f.Pace
	}
	return f
}

// Hers reports whether the partner of the hero makes the move now. Both share everything
// else, so the piece that holds the skill decides who steps forward. The basic attack belongs
// to both: whoever made the last move goes on with it until its combo is complete, then it is
// the turn of the other one.
func (f *Fighter) Hers(m *Move) bool {
	switch {
	case !f.Duo || m == nil:
		return false
	case m.Skill == f.Chains[0].Skill && f.Duet != nil:
		return f.second
	case m.Skill == f.Chains[0].Skill:
		return (f.second || f.Inside == Tau) && f.Inside != Riva && !f.PartnerSleeps
	}
	return Pieces[PieceFor(m.Skill)].Hers
}

// takeTurns decides who goes on after m of skill i has landed.
func (f *Fighter) takeTurns(i int, m *Move) {
	if f.Duet != nil { // each has a bar
		return
	}
	f.second = f.Hers(m)
	if i == 0 && m.Stage == len(m.Skill.Stages)-1 {
		f.second = !f.second
	}
}

// Alive reports whether the fighter can still fight.
func (f *Fighter) Alive() bool {
	return f.HP > 0
}

// Current is the chain the fighter used last, nil if it has no skills.
func (f *Fighter) Current() *Chain {
	if len(f.Chains) == 0 {
		return nil
	}
	return &f.Chains[f.charging]
}

// Charging reports whether the next move of skill i is in the bar.
func (f *Fighter) Charging(i int) bool {
	return f.Bar.Move != nil && i == f.charging || f.Duet.charges(i)
}

// Strikes reports whether the basic attack goes on by itself and is in the bar.
func (f *Fighter) Strikes() bool { return f.Tireless && f.Bar.Move != nil && f.charging == 0 }

// Basic is how far the basic attack is, from 0 to 1. It is at 0 as long as a skill loads.
func (f *Fighter) Basic() float32 {
	if f.Bar.Move != nil && f.charging == 0 {
		return f.Bar.Progress()
	}
	return 0
}

// goOn puts the basic attack into a bar that rests. Every skill makes it start over, but its
// combo goes on.
func (f *Fighter) goOn(foe *Fighter) {
	if f.Duet != nil {
		f.goOnBoth(foe)
		return
	}
	f.goOnAlone(foe)
}

func (f *Fighter) goOnAlone(foe *Fighter) {
	if !f.Tireless || f.Polite || f.Bar.Move != nil || !foe.Alive() {
		return
	}
	m := f.Chains[0].Next()
	f.charging, f.begun = 0, false
	f.Bar.start(m, f.takes(m.Time))
}

// finishes reports whether pressing skill i now finishes the running move early. For the
// hero every skill does, even one that is not ready: so there is always a way to parry.
func (f *Fighter) finishes(i int) bool {
	bar, _ := f.barOf(i)
	return bar.InZone() && (f.Tireless || !f.atOnce(i))
}

// LoadsBig reports whether a big move is in the bar.
func (f *Fighter) LoadsBig() bool {
	return f.Bar.Move != nil && f.Bar.Move.Big
}

// Swings reports whether the fighter has chosen to load a big move. The basic attack may end
// with one as well, but it goes on by itself.
func (f *Fighter) Swings() bool { return f.LoadsBig() && !f.Strikes() }

// Answers reports whether using skill i now stops or softens the big move that
// the foe is loading.
func (f *Fighter) Answers(i int, foe *Fighter) bool {
	if !foe.Alive() || !foe.LoadsBig() || !f.CanPress(i) {
		return false
	}
	m := f.Chains[i].Next()
	big := foe.Bar.Move
	if f.Chains[i].Called && big.Sells() {
		return true
	}
	if f.lasts(i, m) >= foe.Bar.Time-foe.Bar.Charged { // too late
		return false
	}
	return (m.Interrupts() || f.linked(m, foe) && m.Link.interrupts()) && !foe.firm() ||
		big.Aims() && (m.Gives(Blind) || m.Gives(Decoy)) || // whatever does not aim cannot miss
		!big.Sells() && !big.Rewinds() && m.Gives(Shield)
}

// CanPress reports whether skill i can be used now.
func (f *Fighter) CanPress(i int) bool {
	if f.PartnerSleeps && Pieces[i].Hers || f.Tireless && i == 0 || f.owes() {
		return false
	}
	energy, chain := f.Ahead(i)
	return !chain.Rests && chain.Cooldown == 0 && chain.Sold == 0 && chain.Taped == 0 && chain.Shut == 0 && !chain.Empty && energy+f.Price(chain.Next()) >= 0
}

// InVain reports whether skill i keeps its charge for now, because it interrupts and nothing
// can interrupt the foe. A skill that is up for sale can always be kept by using it.
func (f *Fighter) InVain(i int, foe *Fighter) bool {
	c := &f.Chains[i]
	return c.Most() > 1 && c.Charges() > 0 && !c.Called && c.Next().Interrupts() && foe.Alive() && foe.firm()
}

// Ahead returns the energy and the chain of skill i as they are when it is
// pressed now. If that would finish the running move early, the move counts
// already.
func (f *Fighter) Ahead(i int) (energy int, chain Chain) {
	energy, chain = f.Energy-f.promised(i), f.Chains[i]
	if f.finishes(i) {
		bar, charging := f.barOf(i)
		energy = addEnergy(energy, f.Price(bar.Move))
		if i == charging {
			chain.step()
		}
	}
	return energy, chain
}

// Follows returns the move whose follow-up skill i would use if it is pressed
// now, nil if there is none. Like for Ahead, a move that would be finished early
// counts already.
func (f *Fighter) Follows(i int, foe *Fighter) *Move {
	from := f.Waiting
	if f.finishes(i) {
		bar, _ := f.barOf(i)
		switch m := bar.Move; {
		case f.leaves(m):
			from = m
		case m.Pours > 0 && from != nil && from.Skill == m.Skill: // it still waits from the last time
		case m.Skill.Slot != Auto || f.follows(from, m, foe, true): // the basic attack only takes what is meant for it
			from = nil
		}
	}
	_, chain := f.Ahead(i)
	if !foe.Alive() || !f.follows(from, chain.Next(), foe, true) {
		return nil
	}
	return from
}

// Linked returns the status that makes skill i stronger if it is pressed now, none if its
// link does not work.
func (f *Fighter) Linked(i int, foe *Fighter) Status {
	_, chain := f.Ahead(i)
	if m := chain.Next(); foe.Alive() && f.linked(m, foe) {
		return m.Link.If.Status
	}
	return noStatus
}

// atOnce reports whether skill i works without the bar.
func (f *Fighter) atOnce(i int) bool {
	return f.Chains[i].Skill.Instant() && !f.announces
}

// addEnergy returns the energy after gaining or paying n.
func addEnergy(energy, n int) int {
	return max(min(energy+n, MaxEnergy), 0)
}

// press starts the next move of skill i. If it cannot be used nothing happens
// and the running move goes on.
func (f *Fighter) press(i int, foe *Fighter) {
	if !foe.Alive() || foe.Parted {
		return
	}
	f.Polite = false
	both := f.Duet != nil
	if both {
		f.bring(Pieces[i].Hers)
		defer f.settle()
	}
	if f.Tireless && f.finishes(i) {
		f.finish(foe)
		f.part()
		if !foe.Alive() || !f.CanPress(i) || f.InVain(i, foe) { // it was only pressed to finish early
			return
		}
	}
	if !f.CanPress(i) || f.InVain(i, foe) {
		f.Chains[i].Refused = refusedShown
		return
	}
	if f.Chains[i].Called {
		f.keep(i, foe)
	}
	if f.atOnce(i) {
		if f.Strikes() {
			f.Bar.start(f.Bar.Move, f.Bar.Time)
		}
		f.borrow(i, f.Chains[i].Next(), false)
		f.land(i, foe, false)
		return
	}
	if both && f.Duet == nil && f.loadsSkill() { // it is over, and what the other one loads still lands
		f.Chains[i].Refused = refusedShown
		return
	}
	if f.Strikes() {
		f.Bar.Move, f.Bar.Charged = nil, 0
	}
	if f.Bar.Move != nil && !f.Bar.InZone() {
		f.forget()
	}
	f.finish(foe)
	f.charging, f.begun, f.Parried = i, false, false
	m := f.Chains[i].Next()
	f.second = f.Hers(m) // and stays in front if a foe breaks it
	f.Bar.start(m, f.takes(m.Time))
	if m.Time == 0 {
		f.Bar.Time = instantCharge
	}
	f.borrow(i, m, true)
}

// strikeAfter is how old a move has to be until pressing the clock counts as a try: a double
// tap that finished the move before does no harm.
const strikeAfter = 300 * time.Millisecond

// strike presses the clock of the basic attack: at the golden end it finishes the running
// move early, whatever that is. Too early it only spends the one try that every move has, or
// hammering on it would make each move perfect.
func (f *Fighter) strike(foe *Fighter) {
	if f.Polite && !foe.Parted { // it only begins the fight
		f.Polite = false
		return
	}
	if f.Duet != nil {
		if f.backIsNext() {
			f.swap()
		}
		defer f.settle()
	}
	switch b := &f.Bar; {
	case !foe.Alive() || foe.Parted:
	case b.InZone() && !b.Missed:
		f.finish(foe)
		f.part()
	case f.Duet != nil && f.Last.Early && f.Last.Age < strikeAfter: // the second tap meets the other bar
	case b.Move == nil || b.Charged >= strikeAfter:
		b.Missed = true
		f.Chains[0].Refused = refusedShown
	}
}

// finish lets the running move take effect early, or throws it away.
func (f *Fighter) finish(foe *Fighter) {
	if m := f.Bar.stop(); m != nil {
		f.land(f.charging, foe, true)
	}
}

// forget remembers the running move for display, before it is thrown away.
func (f *Fighter) forget() {
	f.Deeds.Streak = 0
	f.Lost = Loss{Move: f.Bar.Move, Progress: f.Bar.Progress(), Counter: f.Bar.Counter}
}

// interrupted throws away the running move because the foe broke it. It
// returns false if there was none or the last time is not long ago.
func (f *Fighter) interrupted() bool {
	if f.Duet != nil && f.Bar.Move == nil {
		f.swap()
	}
	if f.Bar.Move == nil || f.firm() {
		return false
	}
	f.lapse()
	f.steady = steadyTime
	return true
}

// firm reports whether nothing interrupts the fighter now.
func (f *Fighter) firm() bool { return f.steady > 0 || f.Trail.Wet() || f.unshaken() }

// powered is damage with the power of the fighter, rounded.
func (f *Fighter) powered(damage int) int {
	return (damage*f.Power + 50) / 100
}

// hurt is a hit by a move, shown as several numbers. The shield takes it first;
// it returns how much of it.
func (f *Fighter) hurt(damage, hits int) (blocked int) {
	if shield := f.Has(Shield); shield > 0 && !f.adrift() && !f.open {
		blocked = min(shield, damage)
		if f.states[Shield].n -= blocked; f.states[Shield].n == 0 {
			f.drop(Shield)
		}
	}
	left := damage - blocked
	for i := range hits {
		part := left / (hits - i)
		left -= part
		torn := f.Paper.tear(part)
		torn += f.Sand.hold(part - torn)
		torn += f.Hem.swallow(part - torn)
		torn += f.Sweater.hold(part - torn)
		torn += f.catch(part - torn)
		part -= torn
		blocked += torn
		f.change(Hit{HP: -part})
	}
	return blocked
}

// lose takes HP away, past any shield.
func (f *Fighter) lose(hp int, by Status) {
	f.change(Hit{HP: -hp, By: by, Tick: true})
}

// heal brings HP back.
func (f *Fighter) heal(hp int, tick bool, foe *Fighter) {
	hp = (hp*(100+f.modifier(statHealing, foe)) + 50) / 100
	f.change(Hit{HP: hp, Tick: tick})
}

// change changes the HP and remembers it for display.
func (f *Fighter) change(h Hit) {
	if h.HP == 0 {
		return
	}
	if f.Safe && h.HP < 0 {
		return
	}
	worn := h.HP < 0 && f.Hem.Wearing()
	if worn {
		f.Hem.wear(-h.HP)
	} else {
		f.spare += max(-f.HP-h.HP, 0)
		f.HP = max(min(f.HP+h.HP, f.MaxHP), f.floor, f.least)
	}
	f.Ends.take(-h.HP)
	f.Deeds.Hurt += max(-h.HP, 0)
	if n := len(f.Hits); n > 0 && f.Hits[n-1].Tick == h.Tick && f.Hits[n-1].Age <= 0 {
		h.Nth, h.Age = f.Hits[n-1].Nth+1, f.Hits[n-1].Age-hitsApart
	}
	f.Hits = append(f.Hits, h)
}

// begin prepares the passives for a new fight.
func (f *Fighter) begin(foe *Fighter) {
	f.wasLow = false
	for i := range f.Chains {
		c := &f.Chains[i]
		c.rest, c.gemRest = 0, 0
		if p := c.Skill.Passive; p != nil && p.Trigger == onInterval {
			c.rest = f.takes(p.Seconds)
		}
	}
	f.trigger(onFightStart, foe)
}

// rest ends a fight with one foe. Whatever has a time of its own goes on with the next one:
// statuses, lasting powers and cooldowns, and a follow-up waits for its skill.
func (f *Fighter) rest() {
	f.Bar.Move, f.Bar.Charged = nil, 0
	f.Duet.rest()
	f.part()
	for i := range f.Chains {
		c := &f.Chains[i]
		c.Stage, c.left, c.Free, c.Sure, c.Extra = 0, 0, false, false, 0
	}
	f.steady, f.before = 0, nil
	f.Covered, f.Drift, f.Halt = false, 0, 0
}

// calm is rest for somebody who does not fight any more.
func (f *Fighter) calm() {
	f.rest()
	f.states, f.Waiting = [statusCount]state{}, nil
	for i := range f.Chains {
		f.Chains[i].power = 0
	}
}

// advance lets time pass: first for what works on the fighter, then for the bar.
func (f *Fighter) advance(dt time.Duration, foe *Fighter) {
	f.recover(dt)
	f.steady = max(f.steady-dt, 0)
	f.Swift = max(f.Swift-dt, 0)
	f.Bar.Bonus = f.Gate + f.modifier(statGate, foe)
	speed, other := f.speed(f.Bar.Move), time.Duration(0)
	if d := f.Duet; d != nil {
		d.back.bar.Bonus = f.Bar.Bonus
		other = f.speed(d.back.bar.Move)
	}
	if f.Drift > 0 {
		f.Drift, speed, other = max(f.Drift-dt, 0), 0, 0
	}
	if f.Halt > 0 {
		f.Halt, speed, other = max(f.Halt-dt, 0), 0, 0
	}
	f.suffer(dt, foe)
	if !f.Alive() || !foe.Alive() {
		return
	}
	sooner := dt * time.Duration(f.modifier(statCooldown, foe)) / 100
	for i := range f.Chains {
		f.Chains[i].cool(sooner)
		f.Chains[i].advance(dt, f.Charging(i) || i == 0 && f.Tireless) // no skill breaks the combo of the basic attack
		f.Chains[i].rest = max(f.Chains[i].rest-dt, 0)
		f.Chains[i].onRest = max(f.Chains[i].onRest-dt, 0)
		f.Chains[i].power = max(f.Chains[i].power-dt, 0)
		f.Chains[i].gemRest = max(f.Chains[i].gemRest-dt, 0)
	}
	f.trigger(onInterval, foe)
	if !f.wasLow && f.HP*100 < f.MaxHP*lowHP {
		f.wasLow = true
		f.trigger(onLowHP, foe)
	}
	if !foe.Alive() {
		return
	}
	f.load(dt*speed/100, foe)
	if f.Duet != nil {
		f.loadBoth(dt, dt*other/100, foe)
	}
}

// load fills the bar, and a move that is through lands.
func (f *Fighter) load(d time.Duration, foe *Fighter) {
	if m := f.Bar.advance(d); m != nil {
		f.given = f.Chains[f.charging].Sure
		f.land(f.charging, foe, f.given)
		f.given = false
	}
}

// recover lets the cooldowns and everything that is only shown run out.
func (f *Fighter) recover(dt time.Duration) {
	f.Interrupted = max(f.Interrupted-dt, 0)
	f.Poured = max(f.Poured-dt, 0)
	f.Last.Age += dt
	f.Lost.Age += dt
	for i := range f.Chains {
		f.Chains[i].recover(dt)
	}
	for i := range f.Hits {
		f.Hits[i].Age += dt
	}
	f.Hits = slices.DeleteFunc(f.Hits, func(h Hit) bool { return h.Age >= HitShown })
}

// suffer lets every status take its course. The ticks of one moment are shown
// as one number, named after the worst of them.
func (f *Fighter) suffer(dt time.Duration, foe *Fighter) {
	if f.Covered {
		return
	}
	damage, worst, by := 0, 0, noStatus
	for s := noStatus + 1; s < statusCount; s++ {
		due := f.pass(s, dt)
		switch {
		case due == 0:
		case s == Regen:
			f.change(Hit{HP: due, By: Regen, Tick: true})
		case s == Ally:
			foe.lose(due, Ally)
		default:
			damage += due
			if due > worst {
				worst, by = due, s
			}
		}
	}
	f.lose(damage, by)
}
