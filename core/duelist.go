package core

import (
	"slices"
	"time"
)

// Duelist is someone who fights with bar and chains: the hero, an enemy or
// the training dummy. All of them follow the same rules.
type Duelist struct {
	Name   string
	HP     int
	MaxHP  int
	Energy int
	Bar    Bar
	Chains []Chain // one per skill, the first is the basic attack
	Slowed time.Duration
	Hits   []Hit

	charging int // the chain whose move is in the bar
	poison   []dot
	bleed    dot
}

// Hit is a change of HP that is still shown.
type Hit struct {
	HP   int  // negative is damage
	Tick bool // caused by poison or bleeding
	Age  time.Duration
}

// dot is damage over time. It works once per second.
type dot struct {
	ticks int // still to come
	wait  time.Duration
}

// advance lets time pass and returns how many ticks were due.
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
	return 1
}

// Poison is the number of poison stacks on the fighter.
func (d *Duelist) Poison() int {
	return len(d.poison)
}

// Bleeding reports whether the fighter still bleeds.
func (d *Duelist) Bleeding() bool {
	return d.bleed.ticks > 0
}

// Charging reports whether the next move of skill i is in the bar.
func (d *Duelist) Charging(i int) bool {
	return d.Bar.Move != nil && i == d.charging
}

// CanPress reports whether there is enough energy for skill i. If pressing
// would finish the running move early, that move counts already.
func (d *Duelist) CanPress(i int) bool {
	energy, chain := d.Energy, d.Chains[i]
	if d.Bar.InZone() {
		energy = addEnergy(energy, d.Bar.Move)
		if i == d.charging {
			chain.step()
		}
	}
	return energy+chain.Next().Energy >= 0
}

// addEnergy returns the energy after m took effect.
func addEnergy(energy int, m *Move) int {
	return max(min(energy+m.Energy, MaxEnergy), 0)
}

// press starts the next move of skill i. Without enough energy nothing
// happens and the running move goes on.
func (d *Duelist) press(i int, foe *Duelist) {
	if !d.CanPress(i) {
		d.Chains[i].Refused = refusedShown
		return
	}
	if m := d.Bar.stop(); m != nil {
		d.land(m, foe)
	}
	d.charging = i
	d.Bar.start(d.Chains[i].Next())
}

// land makes a move take effect.
func (d *Duelist) land(m *Move, foe *Duelist) {
	d.Chains[d.charging].step()
	d.Energy = addEnergy(d.Energy, m)
	d.change(m.Heal, false)

	damage := m.Damage
	if foe.Poison() > 0 {
		damage += damage * m.VsPoisoned / 100
	}
	if m.PerPoison > 0 {
		damage += m.PerPoison * foe.Poison()
		foe.poison = nil
	}
	foe.change(-damage, false)

	for range m.Poison {
		foe.poison = append(foe.poison, dot{ticks: poisonSeconds})
	}
	// Bleeding does not stack, it only starts over.
	foe.bleed.ticks = max(foe.bleed.ticks, m.Bleed)
	foe.Slowed = max(foe.Slowed, m.Slow)
}

// change adds hp to the HP and remembers it for display.
func (d *Duelist) change(hp int, tick bool) {
	if hp == 0 {
		return
	}
	d.HP = max(min(d.HP+hp, d.MaxHP), 0)
	d.Hits = append(d.Hits, Hit{HP: hp, Tick: tick})
}

// advance lets time pass: first for what works on the fighter, then for the bar.
func (d *Duelist) advance(dt time.Duration, foe *Duelist) {
	for i := range d.Hits {
		d.Hits[i].Age += dt
	}
	d.Hits = slices.DeleteFunc(d.Hits, func(h Hit) bool { return h.Age >= HitShown })
	d.suffer(dt)
	for i := range d.Chains {
		d.Chains[i].advance(dt, d.Charging(i))
	}

	if d.Slowed > 0 {
		d.Slowed = max(d.Slowed-dt, 0)
		dt = dt * (100 - slowPercent) / 100
	}
	if m := d.Bar.advance(dt); m != nil {
		d.land(m, foe)
	}
}

// suffer lets poison and bleeding take their course.
func (d *Duelist) suffer(dt time.Duration) {
	damage := d.bleed.advance(dt) * bleedDamage
	for i := range d.poison {
		damage += d.poison[i].advance(dt) * poisonDamage
	}
	d.poison = slices.DeleteFunc(d.poison, func(p dot) bool { return p.ticks == 0 })
	d.change(-damage, true)
}
