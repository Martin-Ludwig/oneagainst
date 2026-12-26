package core

import "time"

// Whistle says whose turn it is. Nobody has to wait: whoever strikes out of turn only
// hits less hard. What the hero lands right after the whistle for their own turn hits
// harder, so a move that is begun before and ends just after it is the best one.
type Whistle struct {
	Hero  bool          // it is the turn of the hero
	Age   time.Duration // of the turn
	Turns int           // so often it was blown
}

// pass lets time go by. It changes the turn whenever one is over.
func (w *Whistle) pass(dt time.Duration) {
	if w.Age += dt; w.Age >= whistleEvery {
		w.Age -= whistleEvery
		w.Hero = !w.Hero
		w.Turns++
	}
}

// Left is how much of the turn is still to come, from 1 to 0.
func (w *Whistle) Left() float32 { return 1 - float32(w.Age)/float32(whistleEvery) }

// Raised reports whether the next whistle is about to be blown.
func (w *Whistle) Raised() bool { return w.Age >= whistleEvery-whistleRaised }

// Cue reports whether the turn of the hero has just begun.
func (w *Whistle) Cue() bool { return w.Hero && w.Age < whistleCue }

// turn is what the damage of the fighter is multiplied with because of whose turn it is.
func (f *Fighter) turn() float64 {
	w := f.Whistle
	switch {
	case w == nil:
	case f.announces && w.Hero:
		return foeOffTurn
	case !f.announces && !w.Hero:
		return heroOffTurn
	case !f.announces && w.Cue():
		return heroOnCue
	}
	return 1
}

// cued counts a move that landed right after the whistle.
func (f *Fighter) cued() {
	if f.Whistle != nil && !f.announces && f.Whistle.Cue() {
		f.Deeds.Cued++
	}
}
