package core

import "time"

// Move is something a bar can charge.
type Move struct {
	Name   string
	Time   time.Duration
	Damage int
	Energy int // gained when it takes effect
}

// Bar is the charge bar of one fighter. A move takes effect when the bar is
// full. Pressing the next one late enough (early finish) makes the running
// move take effect at once; pressing it too early throws the running one away.
type Bar struct {
	Move    *Move // nil while the bar rests
	Charged time.Duration
	Counter int // moves in a row, early finishes count twice
	Bonus   int // percent the early finish zone is larger, without limit
}

// Threshold is the percentage from which pressing finishes early. At zero or
// below, every press does.
func (b *Bar) Threshold() int {
	return earlyFinishAt - b.Bonus
}

// Progress is how full the bar is, from 0 to 1.
func (b *Bar) Progress() float32 {
	if b.Move == nil {
		return 0
	}
	return min(float32(b.Charged)/float32(b.Move.Time), 1)
}

// press starts m. land is called if this finishes the running move.
func (b *Bar) press(m *Move, land func(*Move)) {
	if b.Move != nil {
		// Whole numbers keep the edge of the zone exact.
		if b.Charged*100 >= b.Move.Time*time.Duration(b.Threshold()) {
			b.Counter += 2
			land(b.Move)
		} else {
			b.Counter = 0
		}
	}
	b.Move, b.Charged = m, 0
}

// advance lets time pass. land is called when the bar fills up.
func (b *Bar) advance(dt time.Duration, land func(*Move)) {
	if b.Move == nil {
		return
	}
	b.Charged += dt
	if b.Charged < b.Move.Time {
		return
	}
	m := b.Move
	b.Move, b.Charged = nil, 0
	b.Counter++
	land(m)
}
