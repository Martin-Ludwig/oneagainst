package core

import (
	"slices"
	"time"
)

// The rules of the two bosses in the Post Office. Both are about speed: one of them gets
// faster with every move until he has to brake, the other one has two ends that do not talk
// to each other.

// Sleepers are the moves from one curve to the next. The last of them is the curve.
const Sleepers = 5

// Rails is the way of a boss on a handcar. It goes by moves and not by the clock, so that
// the player can count along.
type Rails struct {
	At     int           // the sleeper he is on, -1 before the first one
	Since  time.Duration // he left the rails the last time
	Fell   bool          // at least once
	curve  bool          // he is in it now
	thrown bool          // in this frame, brake has to see to it
}

// Curves reports whether he is in the curve now, where a costly move throws him off.
func (r *Rails) Curves() bool { return r != nil && r.curve }

// Off reports whether he still picks up his letters.
func (r *Rails) Off() bool { return r != nil && r.Fell && r.Since < interruptedShown }

// Sparks reports whether the curve comes next, or whether he is braking already.
func (r *Rails) Sparks() bool { return r != nil && r.At >= Sleepers-2 }

// share is how much of its time a move on this sleeper takes, in percent.
func (r *Rails) share(halved bool) int {
	if r.At == Sleepers-1 {
		return curveTakes
	}
	step := fasterBy
	if halved {
		step += fasterLate
	}
	return 100 - step*r.At
}

// feel lets a move of the heroes that landed work on him.
func (r *Rails) feel(m *Move, damage int) {
	if r.Curves() && shoves(m, damage) {
		r.thrown = true
	}
}

// shoves reports whether a move that landed is one of those that both bosses feel: it costs
// energy and hurts, or it interrupts.
func shoves(m *Move, damage int) bool { return m.Energy < 0 && damage > 0 || m.Interrupts() }

// brake lets time pass on the rails, and throws him off them.
func (e *Enemy) brake(dt time.Duration, hero *Fighter) {
	r := e.Rails
	r.Since += dt
	if e.halved() {
		e.remark(textHoldOn)
	}
	if r.thrown {
		hero.Deeds.Derailed++
		e.steady = 0
		e.interrupted()
		e.lose(derailHurts, noStatus)
		r.At, r.Since, r.Fell = -1, 0, true
	}
	r.curve, r.thrown = r.curve && !r.thrown && e.Bar.Move != nil, false
}

// Ends are the two ends of the string. Each has a life of its own, and HP of the fighter is
// always the sum of both.
type Ends struct {
	HP     [2]int        // of the quick and of the slow one
	Active int           // the one that swings, or was the last to
	Limp   time.Duration // since the first of them has given up
}

func newEnds(hp int) *Ends { return &Ends{HP: [2]int{hp - hp/2, hp / 2}} }

// Alone reports whether the other end lies there already.
func (e *Ends) Alone() bool { return e != nil && e.HP[1-e.Active] == 0 }

// take lets the end feel it that swings, and the other one what is too much for it.
func (e *Ends) take(hp int) {
	if e == nil {
		return
	}
	left := e.HP[e.Active] - hp
	e.HP[e.Active] = max(left, 0)
	if left < 0 {
		e.HP[1-e.Active] = max(e.HP[1-e.Active]+left, 0)
	}
}

// hurry is how many percent less time the end needs that swings, because it has more HP
// left than the other one.
func (e *Ends) hurry(whole int) int {
	more := (e.HP[e.Active] - e.HP[1-e.Active]) * 200 / whole
	return min(max(more, 0), endHurries)
}

// feel remembers at which end the heroes have stopped a move.
func (e *Ends) feel(m *Move, damage int, swings bool, d *Deeds) {
	if e != nil && swings && shoves(m, damage) {
		d.Ends |= 1 << e.Active
	}
}

// next is the end that swings after this one. An empty one leaves everything to the other.
func (e *Ends) next() int {
	if e.HP[1-e.Active] == 0 {
		return e.Active
	}
	return 1 - e.Active
}

// departs is what a move that has just begun means for the rails and for the ends.
func (e *Enemy) departs() {
	m := e.Bar.Move
	if m == nil {
		return
	}
	if r := e.Rails; r != nil {
		r.At = (r.At + 1) % Sleepers
		r.curve = r.At == Sleepers-1
		e.Bar.Time = e.Bar.Time * time.Duration(r.share(e.halved())) / 100
		switch r.At {
		case 1:
			e.remark(textFaster)
		case Sleepers - 2:
			e.remark(textInTheBend)
		}
	}
	if s := e.Ends; s != nil {
		s.Active = one(m.Big)
		e.Bar.Time = e.Bar.Time * time.Duration(100-s.hurry(e.MaxHP)) / 100
		if slices.Contains(e.said, textWhichEnd) {
			e.remark(textForgotten)
		}
		e.remark(textWhichEnd)
	}
}

// dangle lets the string see which of its ends is left.
func (e *Enemy) dangle(dt time.Duration) {
	s := e.Ends
	if s.HP[0] == 0 || s.HP[1] == 0 {
		s.Limp += dt
		e.remark(textOtherEnd)
	}
	if e.Bar.Move == nil {
		e.Chains[0].Stage = s.next()
	}
}
