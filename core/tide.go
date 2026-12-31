package core

import (
	"fmt"
	"time"
)

// Tide is high and low water without any water, on a world where the sea is gone and its
// tides have stayed. At high tide everything is light and all bars load faster, at low
// tide everything is heavy and big moves hit harder. It is the same for both fighters,
// and what counts for a big move is the moment in which it lands.
//
// The clock runs only while somebody fights. It goes on from one foe to the next, so a
// trip is one long row of tides that starts with a high one.
type Tide struct {
	Low  bool
	Left time.Duration // until it turns
	Age  time.Duration // since it turned
}

func newTide() *Tide { return &Tide{Left: tideLasts} }

// pass lets time go by.
func (t *Tide) pass(dt time.Duration) {
	t.Age += dt
	if t.Left -= dt; t.Left <= 0 {
		t.Low, t.Left, t.Age = !t.Low, t.Left+tideLasts, 0
	}
}

// flood starts a whole high tide at once.
func (t *Tide) flood() { *t = *newTide() }

// Share is how much of the tide is still to come, from 1 to 0.
func (t *Tide) Share() float32 { return float32(t.Left) / float32(tideLasts) }

// Turns reports whether the tide is about to change, which is seen in advance.
func (t *Tide) Turns() bool { return t.Left < tideWarns }

// Says is the name of the tide and what it does, for the fight.
func (t *Tide) Says() (name, does string) {
	if t.Low {
		return textLowTide, fmt.Sprintf(textTideHeavy, tideHeavy)
	}
	return textHighTide, fmt.Sprintf(textTideFast, tideFast)
}

// low reports whether big moves are heavy now.
func (f *Fighter) low() bool { return f.Tide != nil && f.Tide.Low }

// high reports whether everything is light now.
func (f *Fighter) high() bool { return f.Tide != nil && !f.Tide.Low }

// speed is how fast the bar loads m, in percent.
func (f *Fighter) speed(m *Move) time.Duration { return f.speedAt(m, f.high()) }

func (f *Fighter) speedAt(m *Move, high bool) time.Duration {
	speed := 100
	if f.Has(Slow) > 0 {
		speed = speed * (100 - statusRules[Slow].amount) / 100
	}
	if f.Has(Haste) > 0 {
		speed = speed * (100 + statusRules[Haste].amount) / 100
	}
	if f.Swift > 0 {
		speed = speed * (100 + tideFast) / 100
	}
	switch {
	case f.even && m != nil && m.Big: // the tide does not touch it
	case high:
		speed = speed * (100 + tideFast) / 100
	case f.drifts:
		speed = speed * (100 - driftSlow) / 100
	}
	if f.Hem.Wearing() && f.Hem.Wears == Plumes {
		speed = speed * (100 + plumesFast) / 100
	}
	if f.Sweater != nil && f.Sweater.Torn {
		speed = speed * (100 + tornFast) / 100
	}
	speed = speed * (100 + f.edge(foeSpeed, f.speedOf(m))) / 100
	return time.Duration(f.House.pace(speed))
}

// TurnsAt is where in the running bar the tide will change, from 0 to 1. It is false if
// the move lands before.
func (f *Fighter) TurnsAt() (share float32, ok bool) {
	m := f.Bar.Move
	if m == nil || f.Tide == nil {
		return 0, false
	}
	at := f.Bar.Charged + f.Tide.Left*f.speed(m)/100
	return float32(at) / float32(f.Bar.Time), at < f.Bar.Time
}

// LandsLow reports whether the running move lands at low tide if nobody presses.
func (f *Fighter) LandsLow() bool {
	_, turns := f.TurnsAt()
	return f.Tide != nil && f.Bar.Move != nil && f.Tide.Low != turns
}

// wouldLandLow reports whether m would land at low tide if it started now.
func (f *Fighter) wouldLandLow(m *Move) bool {
	if f.Tide == nil {
		return true
	}
	turns := f.Tide.Left*f.speed(m)/100 < m.Time
	return f.Tide.Low != turns
}

// adrift reports whether the shield of a fighter does nothing, because its blocks are too
// light to stay in their place.
func (f *Fighter) adrift() bool { return f.drifts && f.high() }

// Adrift is the same for the display, as long as there is a shield.
func (f *Fighter) Adrift() bool { return f.adrift() && f.Has(Shield) > 0 }
