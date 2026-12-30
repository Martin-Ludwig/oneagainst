package core

import "time"

// Bar is the charge bar of one fighter. A move takes effect when the bar is
// full. Pressing the next one late enough (early finish) makes the running
// move take effect at once; pressing it too early throws the running one away.
type Bar struct {
	Move    *Move         // nil while the bar rests
	Time    time.Duration // until it takes effect
	Charged time.Duration
	Counter int  // moves in a row, early finishes count twice
	Bonus   int  // percent the early finish zone is larger, without limit
	Missed  bool // the clock was pressed too early, it takes no second try for this move
	Twice   bool // it takes longer because time was borrowed, see borrow.go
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
	return min(float32(b.Charged)/float32(b.Time), 1)
}

// InZone reports whether pressing now finishes the running move early.
func (b *Bar) InZone() bool {
	// Whole numbers keep the edge of the zone exact.
	return b.Move != nil && b.Charged*100 >= b.Time*time.Duration(b.Threshold())
}

// start begins charging m from zero, for time t.
func (b *Bar) start(m *Move, t time.Duration) {
	b.Move, b.Time, b.Charged, b.Missed, b.Twice = m, t, 0, false, false
}

// stop empties the bar because another move was pressed. It returns the
// running move if that takes effect early, or nil if it is thrown away.
func (b *Bar) stop() *Move {
	m, early := b.Move, b.InZone()
	b.Move, b.Charged = nil, 0
	switch {
	case m == nil:
		return nil
	case !early:
		b.Counter = 0
		return nil
	}
	b.Counter += 2
	return m
}

// interrupt throws the running move away because a foe broke it.
func (b *Bar) interrupt() {
	b.Move, b.Charged, b.Counter = nil, 0, 0
}

// advance lets time pass. It returns the move that filled the bar, if any.
func (b *Bar) advance(dt time.Duration) *Move {
	if b.Move == nil {
		return nil
	}
	b.Charged += dt
	if b.Charged < b.Time {
		return nil
	}
	m := b.Move
	b.Move, b.Charged = nil, 0
	b.Counter++
	return m
}
