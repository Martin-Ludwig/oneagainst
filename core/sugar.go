package core

import "time"

// The rules of the town where everybody praises everything. The foes of both areas pay
// compliments, each of which makes one thing better and another one worse. The Portrait paints
// the heroes, the Seventh Layer is eaten layer by layer, and against the Baker nobody is hurt:
// whoever has added enough ingredients to the cake first ends the contest.

const (
	praiseInLayer = 500 * time.Millisecond // until the compliment in the sixth layer
	waveLayer     = 2
	stampLayer    = 4
	praisingLayer = 6
	lastOfLayers  = 7
)

// Compliment is what a foe has just said about the heroes.
type Compliment int

const (
	NoCompliment Compliment = iota
	PraiseStrong            // more damage, slower bars
	PraiseQuick             // faster bars, less damage
)

// Compliments is the rule of both areas. A compliment is turned down with a perfect skill or
// with a second one.
type Compliments struct {
	noTrick
	Kind   Compliment    // that applies right now
	Skills int           // pressed since it applies, 0 or 1
	Next   time.Duration // until the next one
}

func newCompliments() Trick { return &Compliments{Next: praiseFirst} }

func (c *Compliments) Begin(*Bout) { *c = Compliments{Next: praiseFirst} }

func (c *Compliments) Pass(b *Bout) bool {
	if b.Boss() && !praisingCake(b.Foe) { // the Portrait pays none, the cake only in one layer
		*c = Compliments{Next: praiseInLayer}
		return false
	}
	if c.Next -= b.Dt; c.Next > 0 {
		return false
	}
	c.Next, c.Skills = praiseEvery, 0
	switch {
	case b.Once(praiseKey, textHitHarder): // the first one that is ever heard
		c.Kind = PraiseStrong
	case b.Rng.IntN(2) == 0:
		c.Kind = PraiseStrong
	default:
		c.Kind = PraiseQuick
	}
	return false
}

// praisingCake reports whether e is the cake and its layer is the one that pays compliments.
func praisingCake(e *Enemy) bool {
	for _, t := range e.Tricks {
		if l, ok := t.(*SeventhLayer); ok {
			return l.Layer == praisingLayer
		}
	}
	return false
}

func (c *Compliments) Feel(b *Bout, m Blow) {
	if c.Kind == NoCompliment || !m.Pressed {
		return
	}
	if c.Skills++; !m.Early && c.Skills < praiseTurns {
		return
	}
	c.Kind, c.Skills = NoCompliment, 0
	b.Empty()
	b.Count(refusedKey)
	b.Once(turnedKey, textReallyNot)
}

func (c *Compliments) Won(b *Bout) {
	if c.Kind != NoCompliment {
		b.Count(praisedKey)
	}
}

func (c *Compliments) Edges() Edges {
	switch c.Kind {
	case PraiseStrong:
		return Edges{HeroForce: praiseGood, HeroSpeed: -praiseSlow}
	case PraiseQuick:
		return Edges{HeroSpeed: praiseQuick, HeroForce: -praiseWeak}
	}
	return Edges{}
}

// Portrait is the rule of the first boss: now and then it paints the heroes, and as long as
// the paint shines their skills do more and the basic attack less. At half of its HP it has no
// paint left.
type Portrait struct {
	noTrick
	Gloss Pause         // that is left of the shine, 0 if there is none
	Next  time.Duration // until it paints again
	Empty bool          // the paint is used up
}

func newPortrait() Trick { return &Portrait{Next: glossFirst} }

func (p *Portrait) Pass(b *Bout) bool {
	if b.Halved() {
		p.Empty, p.Gloss = true, 0
		b.Say(textNoPaint)
	}
	if p.Empty {
		return false
	}
	p.Gloss.Pass(b.Dt)
	if p.Next -= b.Dt; p.Next <= 0 {
		p.Gloss, p.Next = Pause(glossLasts), p.Next+glossEvery
	}
	return false
}

func (p *Portrait) Edges() Edges {
	if p.Gloss > 0 {
		return Edges{Pressed: glossSkill, Basic: -glossBasic}
	}
	return Edges{}
}

// SeventhLayer is the rule of the cake: it is eaten layer by layer from the top, no hit goes
// on into the next one, and some layers have a rule of their own.
type SeventhLayer struct {
	noTrick
	Layer  int  // from 1 at the top to 7
	Lifted bool // a perfect costly skill has lifted the stamp of this layer
}

func newSeventhLayer() Trick { return &SeventhLayer{Layer: 1} }

func (l *SeventhLayer) Begin(b *Bout) {
	*l = SeventhLayer{Layer: 1}
	b.Keep(layersOf[0])
}

func (l *SeventhLayer) Pass(b *Bout) bool {
	if l.Layer < lastOfLayers && b.Foe.HP <= b.Foe.MaxHP*layersOf[l.Layer-1]/100 {
		l.Layer, l.Lifted = l.Layer+1, false
		b.Keep(layersOf[l.Layer-1])
	}
	if b.Halved() {
		b.Say(textBadWeek)
	}
	if l.Layer == lastOfLayers {
		b.Say(textFirstLayer)
	}
	return false
}

func (l *SeventhLayer) Feel(_ *Bout, m Blow) {
	if l.Layer == stampLayer && m.Pressed && m.Early && m.Costly() {
		l.Lifted = true
	}
}

func (l *SeventhLayer) Edges() Edges {
	switch {
	case l.Layer == waveLayer:
		return Edges{Big: tideOfLayer}
	case l.Layer == stampLayer && !l.Lifted:
		return Edges{Big: -stampOfLayer}
	case l.Layer == lastOfLayers:
		return Edges{FoeSpeed: -lastLayer}
	}
	return Edges{}
}

// BakingContest is the rule of the finale: nobody loses HP, both add ingredients to a cake,
// and whoever has all of them first ends the fight, which is won either way.
type BakingContest struct {
	noTrick
	Ours, Theirs int   // ingredients, up to BakeNeed
	Tasting      Pause // the Baker tries his cake and does nothing
	done         bool
}

func newBakingContest() Trick { return &BakingContest{} }

// Begin keeps burn and poison from him, which take no way through Catch.
func (c *BakingContest) Begin(b *Bout) {
	*c = BakingContest{}
	b.Keep(100)
}

func (c *BakingContest) Catch(damage int) int { return damage }

func (c *BakingContest) Feel(b *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	n := 1
	if m.Costly() {
		n = 2
	}
	if m.Early {
		n++
		b.Count(flawless)
	}
	c.Ours = min(c.Ours+n, BakeNeed)
}

func (c *BakingContest) Struck(b *Bout, m Blow) {
	n := 1
	if m.Move.Skill.Slot != Auto {
		n = 2
	}
	before := c.Theirs
	c.Theirs = min(c.Theirs+n, BakeNeed)
	if c.Theirs/BakeTaste > before/BakeTaste {
		c.Tasting = Pause(bakeTastes)
		b.Empty()
	}
}

// Pass ends the contest once both have added what landed, so a tie is ours.
func (c *BakingContest) Pass(b *Bout) bool {
	switch {
	case c.done:
		return true
	case c.Ours >= BakeNeed:
		b.Count(betterKey)
	case c.Theirs >= BakeNeed:
		b.Say(textIdEatYours)
	default:
		if c.ahead() {
			b.Say(textTakeTime)
		}
		return c.Tasting.Pass(b.Dt)
	}
	c.done = true
	b.Win()
	return true
}

func (c *BakingContest) ahead() bool { return c.Theirs-c.Ours >= bakeAhead }

func (c *BakingContest) Edges() Edges {
	if c.ahead() {
		return Edges{FoeSpeed: -bakeWaits}
	}
	return Edges{}
}
