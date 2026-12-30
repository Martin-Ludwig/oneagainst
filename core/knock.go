package core

// The rule of the sixth act of the seventh saga, its numbers are in content_knock.go.

// NightLight is the rule of the Night Light: every costly hit of the heroes lights a window of
// the corridor, and while it is bright both sides hit harder. At the third one somebody turns
// over, both stand still, and then all windows are dark.
type NightLight struct {
	noTrick
	Lit     [windowsMost]Pause // how long each window stays bright, 0 is dark
	Turning Pause              // left of the time in which both stand still, all windows bright
	woke    bool               // the third window has been bright in this fight
}

func newNightLight() Trick { return &NightLight{} }

// Bright is how many windows are lit.
func (l *NightLight) Bright() (n int) {
	for _, left := range l.Lit {
		if left > 0 {
			n++
		}
	}
	return n
}

func (l *NightLight) Feel(b *Bout, m Blow) {
	if l.Turning > 0 || !m.Pressed || !m.Costly() || m.Damage == 0 {
		return
	}
	for i := range l.Lit {
		if l.Lit[i] == 0 {
			l.Lit[i] = Pause(WindowStays)
			break
		}
	}
	b.Say(textWokenSomebody)
	if l.Bright() == windowsMost {
		l.Turning, l.woke = Pause(WindowStops), true
		b.Halt(WindowStops)
		b.Say(textDontMove)
	}
}

func (l *NightLight) Pass(b *Bout) (idle bool) {
	if l.Turning > 0 { // the windows do not burn down meanwhile
		if idle = l.Turning.Pass(b.Dt); !idle {
			l.Lit = [windowsMost]Pause{}
		}
		return idle
	}
	for i := range l.Lit {
		l.Lit[i].Pass(b.Dt)
	}
	return false
}

func (l *NightLight) Won(b *Bout) {
	if !l.woke {
		b.Count(wokeNobodyKey)
	}
}

func (l *NightLight) Edges() Edges {
	more := windowMore * l.Bright()
	return Edges{FoeForce: more, HeroForce: more}
}
