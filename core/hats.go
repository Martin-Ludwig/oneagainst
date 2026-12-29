package core

import (
	"slices"
	"time"
)

// The rules of the mountain that takes every noise for a cry for help. Every move that costs
// energy pushes the snow at the edge one step further, whoever makes it, and when it falls it
// hits whoever was loud last. From the second place on the heroes are tied together: taking
// turns pulls a knot tight, and then they strike together. The numbers are in content_hush.go.
// The basic attack goes on by itself, so it never counts for anything.

// The rules of the mountain that takes every noise for a cry for help. Every move that costs
// energy pushes the snow at the edge one step further, whoever makes it, and when it falls it
// hits whoever was loud last. The numbers are in content_hats.go. The basic attack goes on by
// itself, so it never counts for anything.

const (
	loudLastKey = "snow_loud_last" // textLoudLast was said
	notMeKey    = "snow_not_me"    // textNotMe was said
)

// Loud is who was loud last.
type Loud int

const (
	LoudNone Loud = iota // only perfect moves since the snow fell
	LoudDuo
	LoudFoe
)

// Snow is the rule of every place there.
type Snow struct {
	noTrick
	Rim    int           // steps of snow, it goes on from foe to foe until the run is over
	Last   Loud          // over whom it trickles
	Fell   time.Duration // since it fell the last time
	OnFoe  bool          // that was on the foe, not on the heroes
	Buried Pause         // left in which the bar of the heroes stands under it

	hit bool // it has fallen on the heroes in this fight
}

func newSnow() Trick { return &Snow{Fell: time.Hour} }

// The bosses there have a say in what the snow does to them.
type (
	deaf      interface{ deaf() }                // its moves push no snow
	catcher   interface{ catches(b *Bout) bool } // it takes the snow that was meant for the heroes
	snowbound interface{ snowed(b *Bout) }       // the snow has hit it
)

// dropper is the snow, as a boss sees it.
type dropper interface{ onFoe(b *Bout) }

func (s *Snow) Begin(*Bout) { s.hit, s.Buried = false, 0 }

func (s *Snow) Pass(b *Bout) bool {
	s.Fell += b.Dt
	s.Buried.Pass(b.Dt)
	return false
}

func (s *Snow) Feel(b *Bout, m Blow) {
	if !m.Pressed || !m.Costly() {
		return
	}
	if !m.Early {
		s.Last = LoudDuo
	}
	// A line about the fall itself comes first, this one then waits for the next move.
	if !s.push(b) {
		b.Once(loudLastKey, textLoudLast)
	}
}

func (s *Snow) Struck(b *Bout, m Blow) {
	if !m.Costly() || slices.ContainsFunc(b.Foe.Tricks, func(t Trick) bool { _, ok := t.(deaf); return ok }) {
		return
	}
	s.Last = LoudFoe
	s.push(b)
}

// push moves the snow one step, lets it fall after the last one and reports whether it fell.
// Nobody is hit after the foe has fallen.
func (s *Snow) push(b *Bout) (fell bool) {
	if s.Rim++; s.Rim < SnowSteps {
		return false
	}
	last := s.Last
	s.Rim, s.Last = 0, LoudNone
	if !b.Foe.Alive() || !b.Heroes.Alive() {
		return false
	}
	if last != LoudDuo {
		s.onFoe(b)
	} else {
		s.onDuo(b)
	}
	return true
}

// onFoe drops the snow on the foe.
func (s *Snow) onFoe(b *Bout) {
	s.Fell, s.OnFoe = 0, true
	b.Harm(snowHits)
	b.Count(fellKey)
	b.Once(snowSeen, "")
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(snowbound); ok {
			t.snowed(b)
		}
	}
}

// onDuo drops it on the heroes, unless somebody is in the way.
func (s *Snow) onDuo(b *Bout) {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(catcher); ok && t.catches(b) {
			s.onFoe(b)
			return
		}
	}
	s.Fell, s.OnFoe, s.hit = 0, false, true
	s.Buried = Pause(snowStops)
	b.Halt(snowStops)
	b.Once(snowSeen, "") // first, or it would wipe the line
	b.Once(notMeKey, textNotMe)
}

func (s *Snow) Won(b *Bout) {
	if !s.hit {
		b.Count(dryKey)
	}
}

// Rescuer listens now and then. A loud skill then makes him throw himself over the two, and
// for that time neither side gets anywhere.
type Rescuer struct {
	noTrick
	Clock    time.Duration // since he began to listen the last time
	Ears     Pause         // left in which they are up
	Protects Pause         // left in which he lies on the two
}

func newRescuer() Trick { return &Rescuer{} }

func (r *Rescuer) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textNotSaved)
	}
	r.Ears.Pass(b.Dt)
	if r.Clock += b.Dt; r.Clock >= earsEvery {
		r.Clock, r.Ears = 0, Pause(EarsStay)
	}
	return r.Protects.Pass(b.Dt)
}

func (r *Rescuer) Feel(b *Bout, m Blow) {
	if r.Ears == 0 || !m.Pressed || !m.Costly() || !b.Foe.Alive() {
		return
	}
	r.Ears, r.Protects = 0, Pause(DogProtects)
	b.Halt(DogProtects) // the foe stands as long as Pass says so
}

func (r *Rescuer) catches(*Bout) bool { return r.Protects > 0 }

// Sentry goes into the snow now and then. Only a costly hit or the snow itself gets him out.
type Sentry struct {
	noTrick
	Clock  time.Duration // since he went in the last time
	Hidden Pause         // left in the snow
	Out    Pause         // left in which he takes more damage, after he was pulled out
}

func newSentry() Trick { return &Sentry{} }

func (s *Sentry) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textSheep)
	}
	s.Out.Pass(b.Dt)
	hidden := s.Hidden.Pass(b.Dt)
	if s.Clock += b.Dt; s.Clock >= hidesEvery {
		s.Clock, s.Hidden, s.Out = 0, Pause(HidesFor), 0
		b.Empty()
		return true
	}
	return hidden
}

// fetches reports whether a move gets him out.
func (s *Sentry) fetches(m Blow) bool {
	return s.Hidden > 0 && !m.Theirs && m.Pressed && m.Costly() && m.Damage > 0
}

func (s *Sentry) Misses(_ *Bout, m Blow) bool { return s.Hidden > 0 && !m.Theirs && !m.Pressed }

func (s *Sentry) Weigh(_ *Bout, m Blow) int {
	if !m.Theirs && (s.Out > 0 || s.fetches(m)) {
		return m.Damage * (100 + comesTakes) / 100
	}
	return m.Damage
}

func (s *Sentry) Feel(_ *Bout, m Blow) {
	if s.fetches(m) {
		s.Hidden, s.Out = 0, Pause(ComesOut)
	}
}

func (s *Sentry) snowed(*Bout) { s.Hidden = 0 }

// AuntWinter is the boss at the end. Below two thirds of her HP she lays a quilt on Tau again
// and again, and below one third Colonel Latch sets off to lock the last hut.
type AuntWinter struct {
	noTrick
	Clock   time.Duration // since the last quilt
	Quilt   Pause         // left in which it lies
	Quilted bool          // the quilts have begun
	Walks   bool          // Latch is on his way
	Walked  time.Duration // of LatchWalks
	Held    Pause         // left in which he stands
	Arrived bool          // the third hut is locked
}

func newAuntWinter() Trick { return &AuntWinter{} }

func (w *AuntWinter) deaf() {}

func (w *AuntWinter) Pass(b *Bout) bool {
	third := func(n int) bool { return b.Foe.HP*3 <= b.Foe.MaxHP*n }
	w.Quilt.Pass(b.Dt)
	switch {
	case !third(2):
	case !w.Quilted:
		w.Quilted = true
		w.lay() // the first one with her words
		b.Say(textThickest, textPullOff)
	default:
		if w.Clock += b.Dt; w.Clock >= quiltEvery {
			w.lay()
		}
	}
	if third(1) && !w.Walks && !w.Arrived {
		w.Walks = true
		b.Say(textFirstShut, textTheSnow)
	} else if w.Walks && !w.Held.Pass(b.Dt) {
		if w.Walked += b.Dt; w.Walked >= LatchWalks {
			w.Walks, w.Arrived = false, true
			b.Say(textThirdShut)
		}
	}
	return false
}

func (w *AuntWinter) lay() { w.Clock, w.Quilt = 0, Pause(QuiltStays) }

func (w *AuntWinter) Weigh(_ *Bout, m Blow) int {
	if m.Theirs && w.Quilt > 0 {
		return m.Damage * (100 - quiltKeeps) / 100
	}
	return m.Damage
}

func (w *AuntWinter) Edges() Edges {
	if w.Quilt > 0 {
		return Edges{Tau: -quiltSlows}
	}
	return Edges{}
}

func (w *AuntWinter) Feel(_ *Bout, m Blow) {
	if m.Of() == Riva {
		w.Quilt = 0
	}
}

// pulled lets the snow fall on her as well. That fall is what holds Latch, see snowed.
func (w *AuntWinter) pulled(b *Bout) {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(dropper); ok {
			t.onFoe(b)
		}
	}
}

func (w *AuntWinter) snowed(*Bout) {
	if w.Walks {
		w.Held += Pause(latchWaits)
	}
}

func (w *AuntWinter) Won(*Bout) { w.Walks = false }
