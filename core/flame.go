package core

import "time"

// The numbers of the flame stand in content_course.go.

// stove is what the bosses of the act see of the flame.
type stove interface {
	step() int
	turnUp(b *Bout, line string) // the foe turns it up, line is said if it boils over
}

// stoveOf is the flame of a fight, nil if there is none.
func stoveOf(b *Bout) stove {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(stove); ok {
			return t
		}
	}
	return nil
}

// Flame is the little stove beside the clock. Every costly move turns it up, whoever makes it,
// and at the last step it boils over and burns whoever that was. It stays for a whole run.
type Flame struct {
	noTrick
	Step   int           // from flameAfter to flameMost - 1
	Cool   time.Duration // since the last step up or down
	Boiled Pause         // it has just boiled over
	Theirs bool          // and it was the foe who did that
}

// flameShows is how long Boiled lasts.
const flameShows = time.Second

func newFlame() Trick { return &Flame{Step: flameStarts} }

func (f *Flame) step() int { return f.Step }

func (f *Flame) Pass(b *Bout) bool {
	f.Boiled.Pass(b.Dt)
	for _, t := range b.Foe.Tricks {
		if len(t.Offers()) > 0 { // the fight stands still, and so does the stove
			return false
		}
	}
	if f.Cool += b.Dt; f.Cool >= flameCools {
		f.Cool, f.Step = 0, max(f.Step-1, flameAfter)
	}
	return false
}

func (f *Flame) Feel(b *Bout, m Blow) {
	if !m.Pressed || !m.Costly() {
		return
	}
	if f.Step >= 3 && m.Damage > 0 {
		b.Count(glowKey)
	}
	f.raise(b, false, "")
}

func (f *Flame) Struck(b *Bout, m Blow) {
	if m.Costly() {
		f.raise(b, true, textHeTurnedItUp)
	}
}

func (f *Flame) turnUp(b *Bout, line string) { f.raise(b, true, line) }

// raise turns it up by one step, theirs says whether the foe has done it.
func (f *Flame) raise(b *Bout, theirs bool, line string) {
	f.Cool = 0
	f.Step++
	if f.Step >= 3 {
		b.Once(flameSeen, textHotter)
	}
	if f.Step < flameMost {
		return
	}
	f.Step, f.Boiled, f.Theirs = flameAfter, Pause(flameShows), theirs
	if theirs {
		b.Say(line)
		b.Count(boilKey)
		b.Harm(flameBurnsIt)
		return
	}
	b.Say(textOneTooMany)
	if b.Heroes.HP > flameBurnsUs { // it never beats them
		b.Heroes.change(Hit{HP: -flameBurnsUs})
	}
}

func (f *Flame) Edges() Edges { return Edges{HeroForce: flameMore * f.Step} }

// For the picture of the flame.
const (
	FlameMost  = flameMost
	FlameAfter = flameAfter
	FlameCools = flameCools
)
