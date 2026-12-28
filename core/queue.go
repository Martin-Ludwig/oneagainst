package core

import "time"

// The rule of the boss at the head of the long queue. The queue itself needs none: every
// fight is one place further.
//
// The Doorman lets everybody go first. Before the fight and after each of his moves he waits
// with an empty bar until a skill of the heroes has landed, but not forever, and his next move
// is the harder for it. Whoever lands a skill in the second half of his big move has pushed in:
// the move is lost, and he stands there for a moment and cannot believe it. Below half of his
// HP that works with all of his moves, but he gets over it sooner. The basic attack goes on by
// itself, so it is never a push, and never what he waits for.

// Manners is what the Doorman has too much of.
type Manners struct {
	Waits   time.Duration // left in which he lets the heroes go first, 0 if he does not
	Steps   int           // that his next move is harder, see mannersAdd
	Shocked time.Duration // left in which he only stands there
	Whole   time.Duration // that it was in the beginning
	Since   time.Duration // somebody has pushed in

	opens  bool // the fight has not begun, and his big move comes first
	went   bool // a skill has landed while he waited, courtesy has to see to it
	pushed bool // or in the gap of his bar
}

// Outraged reports whether somebody has just pushed in.
func (m *Manners) Outraged() bool { return m != nil && m.Shocked > 0 }

// sore is what the damage is multiplied with that he takes meanwhile.
func (m *Manners) sore() float64 {
	if m.Outraged() {
		return shockHurts
	}
	return 1
}

// extra is what the damage of his own moves is multiplied with.
func (m *Manners) extra() float64 {
	if m == nil {
		return 1
	}
	return float64(100+m.Steps*mannersAdd) / 100
}

// MayPush reports whether his running move has a gap where one can push in: the second half
// of its bar.
func (f *Fighter) MayPush() bool {
	return f.Manners != nil && f.Bar.Move != nil && (f.Bar.Move.Big || f.halved())
}

// gapes reports whether that gap is open now.
func (f *Fighter) gapes() bool { return f.MayPush() && f.Bar.Progress() >= pushFrom }

// feel lets a skill of the heroes that landed work on him. gap says whether his bar was in
// the gap until then.
func (m *Manners) feel(gap bool) {
	if m == nil || m.Outraged() {
		return
	}
	m.pushed = m.pushed || gap
	m.went = m.went || m.Waits > 0
}

// bow is called when one of his own moves has landed: now it is the turn of the others.
func (m *Manners) bow() {
	if m != nil {
		m.Waits, m.Steps, m.went = mannersWait, 0, false
	}
}

// courtesy lets time pass for him. It reports whether he does nothing for now.
func (e *Enemy) courtesy(dt time.Duration, hero *Fighter) (idle bool) {
	m := e.Manners
	m.Since += dt
	if e.halved() {
		e.remark(textInsistTwice)
	}
	if m.pushed {
		*m = Manners{Shocked: shockLasts}
		if e.halved() {
			m.Shocked = shockLastsLow
		}
		m.Whole = m.Shocked
		hero.Deeds.Pushed++
		e.drowse()
		e.remark(textYouPushed)
		return true
	}
	if m.Outraged() {
		m.Shocked = max(m.Shocked-dt, 0)
		return true
	}
	if m.Waits == 0 {
		return false
	}
	if m.Waits = max(m.Waits-dt, 0); m.Waits > 0 && !m.went {
		return true
	}
	m.Waits, m.went, m.Steps = 0, false, 1+one(e.halved())
	e.wait = e.pause
	if m.opens {
		m.opens = false
		e.remark(textDontPush)
		e.Energy = addEnergy(e.Energy, -e.Chains[insistMove].Skill.Stages[0].Energy) // the first one is free
		e.charging, e.plan = insistMove, 0
		next := e.Chains[insistMove].Next()
		e.Bar.start(next, next.Time)
	}
	return true
}
