package core

import "time"

// The rules of the yard where the ships were made. Old Clinker turns a smooth patch to the
// heroes and away again, the Blueprint draws what it is about to do, the Night Watch swings
// his lamp from one side to the other, and she who made them all fills her ladle while the
// heroes sing. The numbers and texts are in content_yard.go.

// made is how many moves the foe has landed, whether they hit or missed.
func made(e *Enemy) (n int) {
	for i := range e.Chains {
		n += e.Chains[i].uses
	}
	return n
}

// Patch is Old Clinker. With his smooth patch turned away everything does less to him. While
// it is in front, the first pressed skill that does damage makes him ring.
type Patch struct {
	noTrick
	Front   bool  // the smooth patch points to the heroes, it turns with every move of his
	Rang    bool  // he has rung since it came to the front
	Ringing Pause // left of the ring, in which his bar stands

	made int
}

func newPatch() Trick { return &Patch{Front: true} }

func (p *Patch) Pass(b *Bout) (idle bool) {
	if n := made(b.Foe); n != p.made {
		p.made, p.Front = n, !p.Front
		p.Rang = p.Rang && p.Front
	}
	return p.Ringing.Pass(b.Dt)
}

func (p *Patch) Weigh(_ *Bout, m Blow) int {
	if m.Theirs || p.Front {
		return m.Damage
	}
	return m.Damage * (100 - patchWeak) / 100
}

func (p *Patch) Feel(b *Bout, m Blow) {
	if !p.Front || p.Rang || !m.Pressed || m.Damage == 0 {
		return
	}
	p.Rang, p.Ringing = true, Pause(patchRings)
	b.Count(ringKey)
	b.Say(textLouder)
}

// Plan is the Blueprint. What it loads is drawn on the floor before it lands.
type Plan struct {
	noTrick
	Drawn  bool          // there is a drawing, because it loads something
	Hidden bool          // only the time is drawn, not the damage nor the arrow
	Damage int           // of the move, before a shield
	Left   time.Duration // until it lands
}

func newPlan() Trick { return &Plan{} }

func (p *Plan) Pass(b *Bout) (idle bool) {
	p.Hidden = float64(b.Foe.HP) < float64(b.Foe.MaxHP)*planHides
	if p.Hidden {
		b.Say(textPageTwo)
	}
	m := b.Loads()
	if p.Drawn = m != nil; !p.Drawn {
		p.Damage, p.Left = 0, 0
		return false
	}
	p.Damage = b.Coming()
	if speed := b.Foe.speed(m); speed > 0 {
		p.Left = max(b.Foe.Bar.Time-b.Foe.Bar.Charged, 0) * 100 / speed
	}
	return false
}

func (p *Plan) Feel(_ *Bout, m Blow) {
	if m.Stopped {
		p.Drawn, p.Damage, p.Left = false, 0, 0
	}
}

// Lamp is the Night Watch. His light lies on one side, then on the other, and whoever stands
// in it loads faster.
type Lamp struct {
	noTrick
	Side   Turns // Other: the light is on the foe
	Swings bool  // the lamp is about to go to the other side
}

func newLamp() Trick { return &Lamp{Side: Turns{Every: lampStays}} }

func (l *Lamp) Pass(b *Bout) (idle bool) {
	l.Side.Pass(b.Dt)
	l.Swings = l.Side.Left() <= lampWarns
	if b.Halved() {
		b.Say(textCountYou)
	}
	return false
}

func (l *Lamp) Feel(b *Bout, m Blow) {
	if !l.Side.Other && m.Pressed && m.Costly() && m.Damage > 0 {
		b.Count(inLightKey)
	}
}

func (l *Lamp) Edges() Edges {
	if l.Side.Other {
		return Edges{FoeSpeed: lampHaste}
	}
	return Edges{HeroSpeed: lampHaste}
}

// Ladle is Foundry Mother. Below two thirds of her HP the channels in the floor glow and every
// follow-up does more. At one third her HP stay where they are and she only fills her ladle,
// which lies in her bar as her big move, so that it can be parried. Every pressed skill is a
// line of the song, and the last line wins.
type Ladle struct {
	noTrick
	Channels bool          // they glow
	Singing  bool          // the last part: the ladle fills
	Fill     time.Duration // of ladleFills
	Lines    int           // of the song, of SongLines
	Spills   int           // the ladle was full so often
}

// SongLines is how many lines the song has.
const SongLines = songLines

func newLadle() Trick { return &Ladle{} }

// Full is how full the ladle is, from 0 to 1.
func (l *Ladle) Full() float32 { return min(float32(l.Fill)/float32(ladleFills), 1) }

func (l *Ladle) Begin(b *Bout) { b.Keep(ladleKeeps) }

// big is the chain of her big move, which the ladle is while it fills.
const big = 1

func (l *Ladle) Pass(b *Bout) (idle bool) {
	e := b.Foe
	if e.HP*3 < e.MaxHP*2 {
		l.Channels = true
		b.Say(textMindFeet)
	}
	switch {
	case l.Lines >= songLines:
		return true
	case !l.Singing:
		if e.HP > e.floor {
			return false
		}
		l.Singing = true
		b.Say(textHoldStill, textKnowTheTune)
		l.dip(b)
	case e.Bar.Move != e.Chains[big].Next(): // it has been poured
		l.Spills++
		b.Say(textSpilled)
		l.dip(b)
	}
	l.Fill += b.Dt
	// The bar is moved along with the ladle, so that nothing makes it faster or slower.
	e.Bar.Charged = max(l.Fill-b.Dt, 0)
	return false
}

// dip puts the empty ladle into her bar.
func (l *Ladle) dip(b *Bout) {
	e := b.Foe
	l.Fill, e.charging, e.plan, e.Parried = 0, big, 0, false
	e.Bar.start(e.Chains[big].Next(), ladleFills)
}

func (l *Ladle) Weigh(b *Bout, m Blow) int {
	if !l.Singing || !m.Theirs {
		return m.Damage
	}
	hp := ladleSpills
	if b.Easy() {
		hp = ladleEasy
	}
	if m.Parried {
		hp = hp * parriedShare / 100
	}
	return hp
}

func (l *Ladle) Feel(b *Bout, m Blow) {
	if !l.Singing || !m.Pressed || l.Lines >= songLines {
		return
	}
	b.Say(songOf[l.Lines])
	if l.Lines++; l.Lines < songLines {
		return
	}
	if l.Spills == 0 {
		b.Count(inTimeKey)
	}
	b.Empty()
	b.Win()
}

func (l *Ladle) Edges() Edges {
	e := Edges{Firm: l.Singing}
	if l.Channels {
		e.Follow = channelFollow
	}
	return e
}

// Tracing is the rule of the Pattern Loft: it only counts the follow-ups that are used up.
type Tracing struct{ noTrick }

func newTracing() Trick { return &Tracing{} }

func (*Tracing) Feel(b *Bout, m Blow) {
	if last := b.Heroes.Last; m.Pressed && last.Move == m.Move && last.Followed != nil {
		b.Count(followedKey)
	}
}
