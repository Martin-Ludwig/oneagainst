package core

import "time"

// Oven is a foe that gets hotter every second, and the hotter it is the harder it hits.
// When it lets off steam it stands there with its door open, and every move that lands
// until it shuts again cools it down. Whoever interrupts the steam is spared the blow,
// but the door stays shut.
type Oven struct {
	Heat float64       // up to OvenHeat
	Open time.Duration // time left until the door shuts

	cooled float64 // since the door opened
}

// Strokes are how many of the OvenHeat strokes of its thermometer are full.
func (o *Oven) Strokes() int { return int(o.Heat) }

// heat is what the damage is multiplied with. Nobody else has any.
func (o *Oven) heat() float64 {
	if o == nil {
		return 1
	}
	return ovenCold + ovenPerHeat*float64(o.Strokes())
}

// glow lets time pass.
func (o *Oven) glow(dt time.Duration) {
	o.Heat = min(o.Heat+ovenRise*dt.Seconds(), OvenHeat)
	o.Open = max(o.Open-dt, 0)
}

// vent opens the door.
func (o *Oven) vent() { o.Open, o.cooled = OvenOpen, 0 }

// cool takes away heat for a move that landed, however often it hit. It reports whether
// that was the one that made the pause worth it.
func (o *Oven) cool(m *Move) bool {
	if o == nil || o.Open == 0 {
		return false
	}
	less := 1.
	if m.Energy < 0 {
		less = 2
	}
	less = min(less, o.Heat)
	o.Heat -= less
	before := o.cooled
	o.cooled += less
	return before < ovenCooled && o.cooled >= ovenCooled
}

// coolDown asks to use the open door well, in as many runs as it takes.
func coolDown(n int, name string) Goal {
	return Goal{Text: "Cool " + name + " down " + times(n, "time"), reached: func(r *Run) bool { return r.game.Profile.Cooled+r.Hero.Deeds.Cooled-r.cooled >= n }, tally: func(p *Profile) int { return p.Cooled }, need: n}
}
