package core

import "time"

// Gesture is what one hero does when the other one helped. It is only to be seen and
// changes nothing.
type Gesture int

const (
	NoGesture Gesture = iota
	Thanks            // she healed him when it was close, and he touches his scarf
	Relief            // a shield took a big move, and he breathes out
	Praise            // his big move beat the foe, and her thumb goes up
	Rest              // that was close: both sit down, back to back
)

// Moment is the gesture of a fight and how long ago it began.
type Moment struct {
	Gesture Gesture
	Age     time.Duration
}

// Shown reports whether it is still to be seen.
func (m Moment) Shown() bool { return m.Gesture != NoGesture && m.Age < gestureShown }

// react looks for a reason for a gesture after dt has passed. There is at most one in a
// fight, only the rest after a close one comes on top. low says that the HP were low before.
func (r *Run) react(low bool, dt time.Duration) {
	hero, foe := &r.Hero, &r.Enemy
	if !hero.Duo || hero.PartnerSleeps || !hero.Alive() {
		return
	}
	done := !foe.Alive() && r.aside == nil
	if done && hero.HP <= narrowHP {
		r.Moment = Moment{Gesture: Rest}
		return
	}
	if r.Moment.Gesture != NoGesture {
		return
	}
	mine, theirs := hero.Last, foe.Last
	switch {
	case done && mine.Reached() && mine.Move.Big && !hero.Hers(mine.Move):
		r.Moment = Moment{Gesture: Praise}
	case low && mine.Age <= dt && hero.Hers(mine.Move) && hero.healed(dt):
		r.Moment = Moment{Gesture: Thanks}
	case theirs.Reached() && theirs.Age <= dt && theirs.Move.Big && theirs.Blocked > 0:
		r.Moment = Moment{Gesture: Relief}
	}
}

// healed reports whether a move brought HP back within the last dt.
func (f *Fighter) healed(dt time.Duration) bool {
	for _, h := range f.Hits {
		if h.HP > 0 && !h.Tick && h.Age <= dt {
			return true
		}
	}
	return false
}
