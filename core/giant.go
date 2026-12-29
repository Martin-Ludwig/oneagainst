package core

import "time"

// Little is the rule of the giant: a hand that waves every so often, and a village that has
// to put its church up again when the wave lands. A costly skill that lands while he waves
// makes him forget it, and so does an interruption. Below half of his HP he is ticklish.
// His numbers are in content_giant.go.
type Little struct {
	noTrick
	Clock    time.Duration // since the last wave began
	Waving   bool          // the wave is in his bar
	Fallen   bool          // the church lies on the ground
	Since    time.Duration // since it fell, up to ChurchDown
	Ticklish bool          // he is below half
	Tickles  int           // costly skills towards the next tickle, of TickleHits
	Still    Pause         // he is tickled and his bar stands still
	Forgot   Pause         // he has just forgotten his wave, one sees it on him
}

const (
	waveMove   = 1               // the chain of the wave
	ChurchDown = 4 * time.Second // until the village has put it up again
	forgetting = 900 * time.Millisecond
)

func newLittle() Trick { return &Little{} }

func (l *Little) Begin(b *Bout) {
	*l = Little{}
	l.hold(b)
}

// hold keeps him from waving by himself: only the clock of the trick starts a wave.
func (l *Little) hold(b *Bout) { b.Foe.Chains[waveMove].Cooldown = wavesEvery }

func (l *Little) wave(b *Bout) *Move { return b.Foe.Chains[waveMove].Next() }

func (l *Little) Pass(b *Bout) (idle bool) {
	l.hold(b)
	l.Forgot.Pass(b.Dt)
	if l.Fallen {
		if l.Since += b.Dt; l.Since >= ChurchDown/2 { // first one sees it fall
			b.Say(textChurch)
		}
		if l.Since >= ChurchDown {
			l.Fallen, l.Since = false, 0
		}
	}
	if b.Halved() {
		l.Ticklish = true
		b.Say(textThumb)
	}
	idle = l.Still.Pass(b.Dt)
	l.Waving = b.Loads() == l.wave(b)
	// A wave that is due while he is tickled or dazed waits for that to end.
	if l.Clock += b.Dt; l.Clock >= wavesEvery && !idle && b.Foe.Interrupted == 0 {
		l.begin(b)
	}
	return idle
}

// begin puts the wave into his bar, in place of whatever was there.
func (l *Little) begin(b *Bout) {
	e, m := b.Foe, l.wave(b)
	l.Clock -= wavesEvery
	l.Waving = true
	e.charging, e.plan, e.begun, e.Parried = waveMove, 0, false, false
	e.Bar.start(m, e.takes(wavesFor))
}

func (l *Little) Feel(b *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	switch wave := l.wave(b); {
	case m.Stopped && b.Foe.Lost.Move == wave:
		l.stopped(b)
	case m.Costly() && b.Loads() == wave:
		b.Empty()
		l.stopped(b)
	}
	if !l.Ticklish || !m.Costly() {
		return
	}
	if l.Tickles++; l.Tickles == TickleHits {
		l.Tickles, l.Still = 0, Pause(TickleHolds)
	}
}

func (l *Little) stopped(b *Bout) {
	l.Waving, l.Forgot = false, Pause(forgetting)
	b.Count(wavesKey)
}

// Struck lets the church fall, parried or not.
func (l *Little) Struck(b *Bout, m Blow) {
	if m.Move != l.wave(b) {
		return
	}
	l.Waving, l.Fallen, l.Since = false, true, 0
}

func (l *Little) Won(*Bout) { l.Waving, l.Fallen, l.Since, l.Still, l.Forgot = false, false, 0, 0, 0 }
