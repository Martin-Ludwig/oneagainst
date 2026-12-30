package core

import "time"

// Shake is how the two heroes greet each other before every run: fist against fist, and
// then each of them touches the red cloth. The time of the fight stands still for it,
// and any press ends it.
type Shake struct {
	Age    time.Duration
	Lasts  time.Duration // no longer than this, 0 if there is none
	Arm    bool          // she keeps her cloth in the arm and touches that
	Averse bool          // they look into different directions
	Alone  bool          // he holds out his fist and nobody is there
	Unmet  bool          // she is there, but she does not hold out hers
	Helped bool          // this once a helper is
	Twice  bool          // both fists meet twice, since she had to practise alone
	Firm   bool          // no press ends it
	Button bool          // he presses a button into her hand
}

// On reports whether they still greet each other.
func (s Shake) On() bool { return s.Age < s.Lasts }

// shake is how they greet each other by now. There is nobody to greet before the first
// finale. A later act adds its own way here.
func (p *Profile) shake() Shake {
	switch {
	case !p.met():
		return Shake{}
	case p.Gone(), p.Astray():
		return Shake{Lasts: shakeLasts, Alone: true}
	}
	if p.has(crankVisits[0].Key) && !p.has(fingers) { // she does not hold out hers
		return Shake{Lasts: shakeLasts, Alone: true, Unmet: true}
	}
	s := Shake{
		Lasts:  shakeLasts,
		Arm:    p.saw(lowArrival) && !p.saw(bathEnding),
		Averse: p.saw(quarrel) && !p.saw(promise),
		Twice:  p.Returned(),
		Button: p.has(ballEnding.Key) && !p.has(buttonsBack) && p.Counts[buttonsKey] < buttonsMost,
	}
	if s.Twice {
		s.Lasts = shakeTwice
	}
	return s
}

// Greeting is what is to be seen of it. While a foe talks to them it waits, and they look
// at the foe. Only the reunion is a talk between the two.
func (r *Run) Greeting() Shake {
	if r.Speaking() && !r.Shake.Firm {
		return Shake{}
	}
	return r.Shake
}
