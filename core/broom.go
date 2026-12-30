package core

import "time"

// The rules of the seventh act of the sixth saga. Its texts and numbers are in content_broom.go.

const (
	broomStages = 3                      // of the shadow, the darkest one last
	broomSwung  = 600 * time.Millisecond // for which a sweep is shown
)

// Broom lays its shadow over the ring again and again, and then sweeps away what the heroes
// load. A costly hit shortly before the wind counts double and bends a bristle.
type Broom struct {
	noTrick
	Left   time.Duration // until the next sweep is due, 0 once the broom has fallen
	Swept  time.Duration // since it has swept the last time
	Bent   int           // bristles in this fight
	Skips  int           // sweeps to come that fall out, they have no shadow
	Kneels bool          // Fenna has knelt down, at half of its HP
}

func newBroom() Trick { return &Broom{Left: sweepFirst + sweepShows, Swept: time.Hour} }

// Shadow is how dark the shadow over the ring is, from 1 to 3, 0 if there is none.
func (t *Broom) Shadow() int {
	if t.Skips > 0 || t.Left <= 0 || t.Left > sweepShows {
		return 0
	}
	return 1 + int((sweepShows-t.Left)*broomStages/sweepShows)
}

// Ripe reports whether a costly hit bends a bristle now.
func (t *Broom) Ripe() bool { return t.Shadow() > 0 && t.Left <= sweepWindow }

// Sweeping reports whether the broom has just swept.
func (t *Broom) Sweeping() bool { return t.Swept < broomSwung }

func (t *Broom) Begin(*Bout) { *t = *newBroom().(*Broom) }

func (t *Broom) Won(*Bout) { t.Left, t.Swept = 0, time.Hour }

func (t *Broom) bends(m Blow) bool {
	return t.Ripe() && !m.Theirs && m.Pressed && m.Costly() && m.Damage > 0
}

func (t *Broom) Weigh(_ *Bout, m Blow) int {
	if t.bends(m) {
		return m.Damage * sweepHits / 100
	}
	return m.Damage
}

func (t *Broom) Feel(b *Bout, m Blow) {
	if t.bends(m) {
		b.Count(bristleKey)
		if t.Bent++; t.Bent%bentToSkip == 0 {
			t.Skips++
		}
	}
	t.kneel(b)
}

// kneel is what happens at half of its HP: one more sweep falls out.
func (t *Broom) kneel(b *Bout) {
	if !t.Kneels && b.Foe.Alive() && b.Halved() {
		t.Kneels = true
		t.Skips++
		b.Say(textDidSomethingMove)
	}
}

// Pass comes after the moves of the heroes, so a hit of the same moment still counts.
func (t *Broom) Pass(b *Bout) bool {
	t.kneel(b)
	t.Swept += b.Dt
	if t.Left -= b.Dt; t.Left <= 0 {
		t.Left += sweepEvery
		if t.Skips > 0 {
			t.Skips--
		} else {
			t.sweep(b)
		}
	}
	if t.Shadow() > 0 {
		b.Say(textFirstTheShadow)
	}
	return false
}

// sweep takes what the heroes load, which costs neither HP nor the row of perfect finishes.
func (t *Broom) sweep(b *Bout) {
	t.Swept = 0
	h := b.Heroes
	if m := h.Bar.Move; m != nil {
		h.Lost = Loss{Move: m, Progress: h.Bar.Progress(), Counter: h.Bar.Counter, Broken: true}
		h.Bar.interrupt()
		h.Interrupted = interruptedShown
	}
	h.held = 0
	b.Halt(sweepStops)
}
