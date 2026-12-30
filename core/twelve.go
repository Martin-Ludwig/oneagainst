package core

import (
	"slices"
	"time"
)

// The rules of the act "twelve": Nearly counts, the two bosses of the clock tower and Rush
// Hour once more. The Jump of one place is in jump.go, Borrowed time of the other in
// borrow.go, the constants of the texts and times are in content_twelve.go.

const (
	countFrom   = 12 // what Nearly says in the first fight
	countFights = 10 // of an area, the boss is "one"

	oneMinuteKeeps = 10                      // percent of HP that it keeps until all three were fetched
	spellShows     = 1500 * time.Millisecond // before the next moment comes
	breakfastHeals = 2                       // HP every second
	rainSlows      = 25                      // percent, for both sides
	landingHits    = 25                      // percent harder
)

// Countdown is Nearly on Tau's shoulder: he counts the fights of a run down to midnight.
type Countdown struct {
	noTrick
	Left   int // the number beside the clock, 0 if there is none
	fights int
}

func newCountdown() Trick { return &Countdown{} }

func (c *Countdown) Begin(b *Bout) {
	c.fights++
	behind := b.Boss() && c.fights == 1 // through the back door there is nothing to count
	switch {
	case behind:
		c.Left = 0
	case b.Boss():
		c.Left = 1
		b.Say(textOneNotNervous)
	default:
		c.Left = max(countFrom-(c.fights-1)*(countFrom-1)/(countFights-1), 2)
	}
	if c.fights > 1 || behind {
		return
	}
	first := textHandAgain
	for _, t := range b.Foe.Tricks {
		if _, ok := t.(*Borrow); ok {
			first = textMindTheThird
		}
	}
	b.Foe.silent = TwistShown // whoever hails there is read first
	b.Say(first, textTwelveToGo)
}

// ElevenFiftyNine can be held until the next jump, which then gives her nothing back.
type ElevenFiftyNine struct {
	noTrick
	Held bool
	Hits int // costly ones towards the next time
}

func newElevenFiftyNine() Trick { return &ElevenFiftyNine{} }

func (*ElevenFiftyNine) every() time.Duration { return jumpEvery }
func (*ElevenFiftyNine) keepsHeroes() bool    { return false }
func (e *ElevenFiftyNine) holds() bool        { return e.Held }
func (e *ElevenFiftyNine) jumped(*Bout)       { e.Held = false }

func (e *ElevenFiftyNine) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textSomebodyBehindMe)
	}
	return false
}

func (e *ElevenFiftyNine) Feel(b *Bout, m Blow) {
	if e.Held || !m.Pressed {
		return
	}
	if m.Costly() && m.Damage > 0 {
		e.Hits++
	}
	if m.Early || e.Hits >= HoldEvery {
		e.Held, e.Hits = true, 0
		b.Count(lastHeldKey)
		b.Say(textLookedAtMe)
	}
}

// PilePicture is one of the moves that wait in the line above the Pile.
type PilePicture int

const (
	PileStrike PilePicture = iota
	PileBig
	PilePause
	pilePictures
)

// ThePile does what the first picture of its line says, until the line pushes on. The two
// turn the line with their skills, and two of a kind behind each other stumble.
type ThePile struct {
	noTrick
	Line  []PilePicture // the first one is what it does now
	Still Pause         // it has stumbled
	Clock time.Duration // of the first picture

	swung bool // the big move of this picture has begun
}

func newThePile() Trick { return &ThePile{Line: []PilePicture{PileStrike, PileBig, PilePause}} }

// join puts a new picture behind, never one like its neighbour.
func (p *ThePile) join(b *Bout) {
	n := PilePicture(b.Rng.IntN(int(pilePictures)))
	if len(p.Line) > 0 && n == p.Line[len(p.Line)-1] {
		n = (n + 1 + PilePicture(b.Rng.IntN(int(pilePictures)-1))) % pilePictures
	}
	p.Line = append(p.Line, n)
}

func (p *ThePile) Pass(b *Bout) bool {
	if asking(b) {
		return false
	}
	if b.Halved() {
		b.Say(textStillMyTurn)
	}
	for len(p.Line) < int(pilePictures) {
		p.join(b)
	}
	if p.Still.Pass(b.Dt) {
		return true
	}
	if p.Clock += b.Dt; p.Clock >= PushEvery {
		p.Clock, p.swung = 0, false
		p.Line = p.Line[1:]
		p.join(b)
	}
	m := b.Loads()
	p.swung = p.swung || p.Line[0] == PileBig && m != nil && m.Big
	big := b.Skill(1)
	if big.Rests = p.Line[0] != PileBig || p.swung; !big.Rests {
		big.Cooldown, b.Foe.Energy = 0, MaxEnergy
	}
	return p.Line[0] == PilePause && m == nil // what it loads is finished first
}

func (p *ThePile) Feel(b *Bout, m Blow) {
	if len(p.Line) < int(pilePictures) {
		return
	}
	switch l := p.Line; m.Of() {
	case Tau:
		p.Line = []PilePicture{l[1], l[2], l[0]}
	case Riva:
		p.Line = []PilePicture{l[2], l[0], l[1]}
	default:
		return
	}
	for i := range len(p.Line) - 1 {
		if p.Line[i] == p.Line[i+1] {
			p.Line = slices.Delete(p.Line, i, i+2)
			p.Still = Pause(PushStops)
			b.Count(stumbleKey)
			b.Say(textNoImSorry)
			return
		}
	}
}

// Spell is one of the moments that Rush Hour holds in the finale.
type Spell int

const (
	NoSpell Spell = iota
	SpellBreakfast
	SpellRain
	SpellLanding
)

// fetches are those who come up the stairs, in this order.
var fetches = [...]struct {
	spell      Spell
	above, one int // it is fetched once the HP are below above/one
	line       string
}{
	{SpellRain, 2, 3, textThatWednesday},
	{SpellBreakfast, 1, 2, textBreakfastToo},
	{SpellLanding, 1, 3, textTakeTheLanding},
}

// OneMinute is Rush Hour in the finale of the saga. It begins like the first time, then the
// two have At Once, and three moments take turns until each was fetched.
type OneMinute struct {
	noTrick
	Throng         // the four bars, only while Flashback
	Flashback bool // the first seconds
	Now, Next Spell
	In        time.Duration // until Next is Now
	Soon      bool          // the picture of Next shows
	Fetched   [SpellLanding + 1]bool
	Hand      float64 // of the big clock, 1 is twelve

	clock, fed time.Duration
	busy       Pause // somebody is on the stairs
}

func newOneMinute() Trick { return &OneMinute{} }

func (o *OneMinute) Begin(b *Bout) {
	o.Flashback = true
	o.begin(b)
	o.times()
}

// after is the next moment that is still there.
func (o *OneMinute) after(s Spell) Spell {
	for range SpellLanding {
		if s = s%SpellLanding + 1; !o.Fetched[s] {
			return s
		}
	}
	return NoSpell
}

// turn makes s the moment of now.
func (o *OneMinute) turn(s Spell) {
	o.Now, o.Next, o.In, o.fed = s, o.after(s), MomentLasts, 0
}

func (o *OneMinute) Pass(b *Bout) bool {
	if asking(b) || !b.Foe.Alive() {
		return false
	}
	o.show(b)
	if o.Flashback {
		o.clock += b.Dt
		o.load(b.Dt)
		o.mend(b)
		if o.clock >= rushAlone {
			o.Flashback = false
			b.Heroes.hurt(b.Heroes.MaxHP*nowTakes/100, 1)
			b.Say(textRushAndNow)
			b.FillAtOnce()
			b.Keep(oneMinuteKeeps)
			o.turn(SpellBreakfast)
		}
		return true
	}
	if b.Heroes.Duet != nil {
		b.Say(textBothNow)
	}
	if !o.busy.Pass(b.Dt) {
		o.fetch(b)
	}
	if o.Now == NoSpell {
		return false
	}
	if o.Now == SpellBreakfast {
		for o.fed += b.Dt; o.fed >= time.Second; o.fed -= time.Second {
			b.Foe.change(Hit{HP: breakfastHeals, Tick: true})
		}
	}
	if o.In -= b.Dt; o.In <= 0 {
		o.turn(o.Next)
	}
	o.Soon = o.Next != o.Now && o.In <= spellShows
	return false
}

// fetch lets the next one take their moment, if it is time.
func (o *OneMinute) fetch(b *Bout) {
	for i, f := range fetches {
		if o.Fetched[f.spell] {
			continue
		}
		if b.Foe.HP*f.one >= b.Foe.MaxHP*f.above {
			return
		}
		o.Fetched[f.spell], o.busy = true, Pause(TwistShown)
		b.Say(f.line)
		b.FillAtOnce()
		if i == len(fetches)-1 {
			b.Say(textOnlyOneMinute)
			b.Keep(0)
			o.turn(NoSpell)
			o.Next, o.In, o.Soon = NoSpell, 0, false
		} else if o.Now == f.spell {
			o.turn(o.after(o.Now))
		} else {
			o.Next = o.after(o.Now)
		}
		return
	}
}

func (o *OneMinute) show(b *Bout) { o.Hand = 1 - float64(b.Foe.HP)/float64(b.Foe.MaxHP) }

func (o *OneMinute) Feel(b *Bout, _ Blow) { o.show(b) }

func (o *OneMinute) Won(*Bout) { o.Hand, o.Soon = 1, false }

func (o *OneMinute) Edges() Edges {
	switch o.Now {
	case SpellRain:
		return Edges{FoeSpeed: -rainSlows, HeroSpeed: -rainSlows}
	case SpellLanding:
		return Edges{FoeForce: landingHits}
	}
	return Edges{}
}
