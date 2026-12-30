package core

import "time"

// The rules of the last act of the sixth saga: a lamp that swings over the ring, and the
// three bosses. The numbers and texts are in content_sunrise.go.

// The glow of the eyes of a foe in the dark, see Swing.Eyes.
const (
	EyesGlow   = 1 // it loads a big move
	EyesBright = 2 // and The Pinch can take it right now
)

// Swing is the rule of the way up: a lamp swings from the foe to the heroes and back. A foe
// in the light takes more, heroes in the light load faster and do not see the bar of the
// foe. Every fallen foe leaves a lamp behind, and with enough of them the bar stays in
// sight. It stays for a whole run.
type Swing struct {
	noTrick
	Side  Turns // Other: the light is on the heroes, else on the foe. Side.Left is the time until it changes
	Lamps int   // that fallen foes have left in this run
	Eyes  int   // how much the eyes of the foe glow in the dark: 0, EyesGlow or EyesBright
}

func newSwing() Trick { return &Swing{Side: Turns{Every: swingEvery}} }

// Dark reports whether the bar of the foe lies in the dark.
func (s *Swing) Dark() bool { return s.Side.Other && s.Lamps < lampsToSee }

func (s *Swing) Begin(*Bout) { s.Side, s.Eyes = Turns{Every: swingEvery}, 0 }

func (s *Swing) Pass(b *Bout) bool {
	s.Side.Pass(b.Dt)
	s.Eyes = 0
	if !s.Dark() {
		return false
	}
	b.Once(swingSeen, textWatchHisEyes)
	if m := b.Loads(); m != nil && m.Big {
		s.Eyes = EyesGlow
		if p := pinchOf(b); p != nil && p.Gold {
			s.Eyes = EyesBright
		}
	}
	return false
}

func (s *Swing) Won(b *Bout) {
	s.Eyes = 0
	s.Lamps++
	b.Count(lampKey)
	b.Count(stoveLampKey)
}

func (s *Swing) Edges() Edges {
	if s.Side.Other {
		return Edges{HeroSpeed: swingFast}
	}
	return Edges{Taken: swingMore}
}

// Flint is Captain Flint: hits on him light lamps at the edge of the ring, which make both
// sides stronger. Below a half he takes his helmet off, and his big moves take longer.
type Flint struct {
	noTrick
	Sparks int  // lamps that are lit at the edge
	Helmet bool // he has taken it off

	hits  int  // pressed ones since the last lamp
	heavy bool // he loads a big move without the helmet
}

func newFlint() Trick { return &Flint{} }

func (f *Flint) bares(b *Bout) {
	if !f.Helmet && b.Foe.Alive() && b.Halved() {
		f.Helmet = true
		b.Say(textHelmetOff)
	}
}

func (f *Flint) Pass(b *Bout) bool {
	f.bares(b)
	m := b.Loads()
	f.heavy = f.Helmet && m != nil && m.Big
	return false
}

func (f *Flint) Feel(b *Bout, m Blow) {
	if m.Pressed && m.Damage > 0 && f.Sparks < SparksMost {
		if f.hits++; f.hits == sparkEvery {
			f.hits = 0
			f.Sparks++
		}
	}
	f.bares(b)
}

func (f *Flint) Weigh(_ *Bout, m Blow) int {
	if m.Theirs {
		return int(float64(m.Damage)*(1+float64(f.Sparks)*sparkHis/100) + 0.5)
	}
	return m.Damage
}

func (f *Flint) Edges() Edges {
	e := Edges{HeroForce: f.Sparks * sparkMore}
	if f.heavy {
		e.FoeSpeed = 100*100/flintShows - 100
	}
	return e
}

// SootKing lets the basic attack do less in his soot. A costly hit lets daylight in for a
// moment, in which everything hits him harder and his bar is slow.
type SootKing struct {
	noTrick
	Day Pause // the daylight that is left
}

func newSootKing() Trick { return &SootKing{} }

func (s *SootKing) half(b *Bout) {
	if b.Foe.Alive() && b.Halved() {
		b.Say(textMyFingerprint)
	}
}

func (s *SootKing) Pass(b *Bout) bool {
	s.Day.Pass(b.Dt)
	s.half(b)
	return false
}

func (s *SootKing) Weigh(_ *Bout, m Blow) int {
	if s.Day == 0 && !m.Theirs && !m.Pressed {
		return (m.Damage*sootSoftens + 50) / 100
	}
	return m.Damage
}

func (s *SootKing) Feel(b *Bout, m Blow) {
	if s.Day == 0 && m.Pressed && m.Costly() && m.Damage > 0 && b.Foe.Alive() {
		s.Day = Pause(dayFor)
		b.Count(dayKey)
		b.Say(textNotSoBright)
	}
	s.half(b)
}

func (s *SootKing) Won(*Bout) { s.Day = 0 }

func (s *SootKing) Edges() Edges {
	if s.Day > 0 {
		return Edges{Taken: dayMore, FoeSpeed: -daySlower}
	}
	return Edges{}
}

// Countess is Countess Crumb. She blows out her candle again and again, which hides her
// bar. With two thirds left many lights come on, and below one third she is out of her
// thimble and every hit pushes her towards the hole.
type Countess struct {
	noTrick
	Out   bool          // the candle is out: her bar cannot be seen
	Next  time.Duration // until she blows it out
	Phase int           // 1, 2 with the many lights, 3 without the thimble
	Near  float32       // how near the hole she is, from 0 to 1 in the last phase
}

func newCountess() Trick { return &Countess{Next: candleFirst, Phase: 1} }

func (c *Countess) follow(b *Bout) {
	hp, most := b.Foe.HP, b.Foe.MaxHP
	if !b.Foe.Alive() {
		return
	}
	switch {
	case 3*hp < most:
		if c.Phase < 3 {
			c.Phase = 3
			b.Say(textBetweenDresses)
		}
		c.Near = max(c.Near, 1-float32(3*hp)/float32(most))
	case 3*hp < 2*most && c.Phase < 2:
		c.Phase = 2
		b.Say(textEveryMatch, textSoManyOfYou)
	}
}

func (c *Countess) Pass(b *Bout) bool {
	c.follow(b)
	if c.Next -= b.Dt; c.Next <= 0 {
		c.Next += candleEvery
		if !c.Out {
			c.Out = true
			b.Say(textCosierLikeThis)
		}
	}
	return false
}

func (c *Countess) Feel(b *Bout, m Blow) {
	if m.Pressed && m.Costly() && m.Damage > 0 {
		c.Out = false
	}
	c.follow(b)
}

func (c *Countess) Won(*Bout) { c.Out, c.Near = false, 1 }

func (c *Countess) Edges() (e Edges) {
	if c.Out {
		e.FoeSpeed = candleFast
	}
	switch c.Phase {
	case 2:
		e.Taken = crowdMore
	case 3:
		e.FoeSpeed += fleaFast
		e.FoeForce = -fleaSoft
	}
	return e
}
