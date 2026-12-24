package core

import (
	"slices"
	"time"
)

// Fighter is someone who fights with bar and chains: the hero, an enemy or
// the training dummy. All of them follow the same rules.
type Fighter struct {
	Name     string
	HP       int
	MaxHP    int
	Power    int // percent of the damage its moves do
	Energy   int
	Bar      Bar
	Chains   []Chain  // one per skill, the first is the basic attack
	Instant  *Instant // nil if it has none
	Cooldown time.Duration
	Slowed   time.Duration

	// Only for display.
	Interrupted time.Duration // time left to show that a move was interrupted
	Hits        []Hit
	Last        Landing
	Lost        Loss
	Refused     time.Duration // time left to show that the instant skill was not ready

	charging int // the chain whose move is in the bar, or was the last one there
	poison   []dot
	bleed    dot
}

// Hit is a change of HP that is still shown.
type Hit struct {
	HP   int  // negative is damage
	Tick bool // caused by poison or bleeding
	Age  time.Duration
}

// Landing is the last move of a fighter that took effect.
type Landing struct {
	Move     *Move // nil if there was none
	Finisher bool
	Early    bool // the player finished it early
	Age      time.Duration
}

// Loss is the last move of a fighter that was thrown away or interrupted.
type Loss struct {
	Move     *Move // nil if there was none
	Finisher bool
	Progress float32 // how far its bar was
	Counter  int     // what the counter had reached
	Age      time.Duration
}

// dot is damage over time. It works once per second.
type dot struct {
	ticks  int // still to come
	damage int // per tick
	wait   time.Duration
}

// advance lets time pass and returns the damage that was due.
func (d *dot) advance(dt time.Duration) int {
	if d.ticks == 0 {
		d.wait = 0
		return 0
	}
	d.wait += dt
	if d.wait < dotInterval {
		return 0
	}
	d.wait -= dotInterval
	d.ticks--
	return d.damage
}

// newHero returns the hero as a run or a training starts.
func newHero() Fighter {
	return Fighter{
		Name: HeroName, HP: heroHP, MaxHP: heroHP, Power: 100, Energy: startEnergy,
		Chains:  []Chain{{Skill: &AttackSkill}, {Skill: &PoisonSkill}, {Skill: &BloodSkill}},
		Instant: &Kick,
	}
}

// Alive reports whether the fighter can still fight.
func (f *Fighter) Alive() bool {
	return f.HP > 0
}

// Poison is the number of poison stacks on the fighter.
func (f *Fighter) Poison() int {
	return len(f.poison)
}

// Bleeding reports whether the fighter still bleeds.
func (f *Fighter) Bleeding() bool {
	return f.bleed.ticks > 0
}

// BleedingFor is the number of seconds the fighter still bleeds.
func (f *Fighter) BleedingFor() int {
	return f.bleed.ticks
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
	return f.Bar.Move != nil && i == f.charging
}

// CanPress reports whether there is enough energy for skill i.
func (f *Fighter) CanPress(i int) bool {
	energy, chain := f.Ahead(i)
	return energy+chain.Next().Energy >= 0
}

// Ahead returns the energy and the chain of skill i as they are when it is
// pressed now. If that would finish the running move early, the move counts
// already.
func (f *Fighter) Ahead(i int) (energy int, chain Chain) {
	energy, chain = f.Energy, f.Chains[i]
	if f.Bar.InZone() {
		energy = addEnergy(energy, f.Bar.Move)
		if i == f.charging {
			chain.step()
		}
	}
	return energy, chain
}

// addEnergy returns the energy after m took effect.
func addEnergy(energy int, m *Move) int {
	return max(min(energy+m.Energy, MaxEnergy), 0)
}

// press starts the next move of skill i. Without enough energy nothing
// happens and the running move goes on.
func (f *Fighter) press(i int, foe *Fighter) {
	if !foe.Alive() {
		return
	}
	if !f.CanPress(i) {
		f.Chains[i].Refused = refusedShown
		return
	}
	if f.Bar.Move != nil && !f.Bar.InZone() {
		f.lose()
	}
	if m := f.Bar.stop(); m != nil {
		f.land(m, foe)
		f.Last.Early = true
	}
	f.charging = i
	f.Bar.start(f.Chains[i].Next())
}

// useInstant uses the instant skill, if it is ready. The bar does not notice.
func (f *Fighter) useInstant(foe *Fighter) {
	if f.Instant == nil || !foe.Alive() {
		return
	}
	if f.Cooldown > 0 {
		f.Refused = refusedShown
		return
	}
	f.Cooldown = f.Instant.Cooldown
	f.hit(&f.Instant.Move, foe)
	f.Last = Landing{Move: &f.Instant.Move}
}

// lose remembers the running move, which is about to be thrown away.
func (f *Fighter) lose() {
	f.Lost = Loss{Move: f.Bar.Move, Finisher: f.Current().FinisherReady(), Progress: f.Bar.Progress(), Counter: f.Bar.Counter}
}

// land makes the move from the bar take effect.
func (f *Fighter) land(m *Move, foe *Fighter) {
	chain := &f.Chains[f.charging]
	f.Last = Landing{Move: m, Finisher: chain.FinisherReady()}
	chain.step()
	f.Energy = addEnergy(f.Energy, m)
	f.hit(m, foe)
}

// hit does everything m says to foe and to the fighter.
func (f *Fighter) hit(m *Move, foe *Fighter) {
	f.change(m.Heal, false)

	damage := m.Damage
	if foe.Poison() > 0 {
		damage += damage * m.VsPoisoned / 100
	}
	if m.PerPoison > 0 {
		damage += m.PerPoison * foe.Poison()
		foe.poison = nil
	}
	foe.change(-f.powered(damage), false)

	for range m.Poison {
		foe.poison = append(foe.poison, dot{ticks: poisonSeconds, damage: f.powered(poisonDamage)})
	}
	if m.Bleed > 0 {
		// Bleeding does not stack, it only starts over.
		foe.bleed.ticks = max(foe.bleed.ticks, m.Bleed)
		foe.bleed.damage = f.powered(bleedDamage)
	}
	foe.Slowed = max(foe.Slowed, m.Slow)
	if m.Interrupt && foe.Bar.Move != nil {
		foe.lose()
		foe.Bar.interrupt()
		foe.Interrupted = interruptedShown
	}
}

// powered is damage with the power of the fighter, rounded.
func (f *Fighter) powered(damage int) int {
	return (damage*f.Power + 50) / 100
}

// change adds hp to the HP and remembers it for display.
func (f *Fighter) change(hp int, tick bool) {
	if hp == 0 {
		return
	}
	f.HP = max(min(f.HP+hp, f.MaxHP), 0)
	f.Hits = append(f.Hits, Hit{HP: hp, Tick: tick})
}

// rest drops everything that does not carry over to the next fight.
func (f *Fighter) rest() {
	f.Bar.Move, f.Bar.Charged = nil, 0
	for i := range f.Chains {
		f.Chains[i] = Chain{Skill: f.Chains[i].Skill}
	}
	f.poison, f.bleed, f.Slowed = nil, dot{}, 0
}

// advance lets time pass: first for what works on the fighter, then for the bar.
func (f *Fighter) advance(dt time.Duration, foe *Fighter) {
	f.recover(dt)
	f.suffer(dt)
	if !f.Alive() {
		return
	}
	for i := range f.Chains {
		f.Chains[i].advance(dt, f.Charging(i))
	}

	if f.Slowed > 0 {
		f.Slowed = max(f.Slowed-dt, 0)
		dt = dt * (100 - slowPercent) / 100
	}
	if m := f.Bar.advance(dt); m != nil {
		f.land(m, foe)
	}
}

// recover lets the cooldown and everything that is only shown run out.
func (f *Fighter) recover(dt time.Duration) {
	f.Cooldown = max(f.Cooldown-dt, 0)
	f.Interrupted = max(f.Interrupted-dt, 0)
	f.Refused = max(f.Refused-dt, 0)
	f.Last.Age += dt
	f.Lost.Age += dt
	for i := range f.Hits {
		f.Hits[i].Age += dt
	}
	f.Hits = slices.DeleteFunc(f.Hits, func(h Hit) bool { return h.Age >= HitShown })
}

// suffer lets poison and bleeding take their course.
func (f *Fighter) suffer(dt time.Duration) {
	damage := f.bleed.advance(dt)
	for i := range f.poison {
		damage += f.poison[i].advance(dt)
	}
	f.poison = slices.DeleteFunc(f.poison, func(d dot) bool { return d.ticks == 0 })
	f.change(-damage, true)
}
