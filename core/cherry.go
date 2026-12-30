package core

import "time"

// The rules of the bosses of the seventh act of the seventh saga. Their numbers are in
// content_cherry.go, the rule of the place is in first.go.

// The lines of the First Rule, in the order in which it writes them.
const (
	LineFreeMoves   = iota // free moves hit harder
	LineCostlyMoves        // costly moves hit harder
	LineHeals              // both heal now and then
	RuleLines
)

const lineHealsEvery = 5 * time.Second

// FirstRule writes one line after the other. A line holds for both sides once it is dry, and
// two pressed skills smudge it while it is wet.
type FirstRule struct {
	noTrick
	Dry    int           // lines that are dry, the first ones of the three: they hold
	Wet    Pause         // as long as it lasts, line number Dry is there and still wet
	Smears int           // pressed skills that have landed on the wet one
	next   time.Duration // until it writes
	heal   Turns
}

func newFirstRule() Trick { return &FirstRule{next: lineFirst, heal: Turns{Every: lineHealsEvery}} }

func (r *FirstRule) Pass(b *Bout) bool {
	if r.Dry > LineHeals && r.heal.Pass(b.Dt) {
		for _, f := range []*Fighter{&b.Foe.Fighter, b.Heroes} {
			if f.Alive() {
				f.change(Hit{HP: lineHeals, By: Regen, Tick: true})
			}
		}
	}
	if r.Wet > 0 && !r.Wet.Pass(b.Dt) {
		r.Dry++
	}
	if r.next -= b.Dt; r.next <= 0 {
		r.next += lineEvery
		if r.Dry < RuleLines {
			r.Wet, r.Smears = Pause(LineWet), 0
			switch r.Dry {
			case LineFreeMoves:
				b.Say(textFreeMovesHurt)
			case LineCostlyMoves:
				b.Say(textCostlyMovesHurt)
			}
		}
	}
	return false
}

func (r *FirstRule) Feel(b *Bout, m Blow) {
	if r.Wet == 0 || !m.Pressed {
		return
	}
	if r.Smears++; r.Smears == lineSmears {
		r.Wet = 0
		b.Count(wetKey)
		b.Say(textNotDryYet)
	}
}

func (r *FirstRule) Weigh(_ *Bout, m Blow) int {
	line := LineFreeMoves
	if m.Costly() {
		line = LineCostlyMoves
	}
	if r.Dry > line {
		return m.Damage * (100 + lineMore) / 100
	}
	return m.Damage
}

// CrowdSide is whom the Crowd cheers for.
type CrowdSide int

const (
	CheersNobody CrowdSide = iota
	CheersHeroes
	CheersFoe
)

// TheCrowd cheers for the side that has hit last with a costly move, which is faster then. At
// every third change of side it is hoarse and stands still.
type TheCrowd struct {
	noTrick
	Last    CrowdSide // who has hit last with a costly move
	Hoarse  Pause     // as long as it lasts, nobody is cheered and it stands still
	Changes int       // of side in this fight
}

func newTheCrowd() Trick { return &TheCrowd{} }

// Cheers is whom it cheers for right now.
func (c *TheCrowd) Cheers() CrowdSide {
	if c.Hoarse > 0 {
		return CheersNobody
	}
	return c.Last
}

func (c *TheCrowd) Pass(b *Bout) bool { return c.Hoarse.Pass(b.Dt) }

func (c *TheCrowd) Feel(b *Bout, m Blow)   { c.hit(b, m, CheersHeroes) }
func (c *TheCrowd) Struck(b *Bout, m Blow) { c.hit(b, m, CheersFoe) }

func (c *TheCrowd) hit(b *Bout, m Blow, side CrowdSide) {
	if !m.Costly() || m.Damage == 0 {
		return
	}
	changed := c.Last != CheersNobody && c.Last != side
	c.Last = side
	if !changed || c.Hoarse > 0 {
		return
	}
	switch c.Changes++; {
	case c.Changes%cheersMost == 0:
		c.Hoarse = Pause(HoarseFor)
		b.Count(hoarseKey)
		b.Say(textSomeWater)
	case c.Changes == 1:
		b.Say(textAlwaysOnThatSide)
	}
}

func (c *TheCrowd) Edges() Edges {
	switch c.Cheers() {
	case CheersHeroes:
		return Edges{HeroSpeed: cheerFast}
	case CheersFoe:
		return Edges{FoeSpeed: cheerFast}
	}
	return Edges{}
}

// AuntieAgain is Auntie Once, who forgets what she has seen: the stars of FirstTime come back.
type AuntieAgain struct {
	noTrick
	Forgets Turns // until all stars come back
	Stopped bool  // she does not attack any more, she is only in the way
	last    int   // the button of the skill that was pressed last, 0 if none
}

func newAuntieAgain() Trick { return &AuntieAgain{Forgets: Turns{Every: forgetEvery}} }

// surprised and tired report how far she is.
func (a *AuntieAgain) surprised(b *Bout) bool { return b.Foe.HP*3 < b.Foe.MaxHP*2 }
func (a *AuntieAgain) tired(b *Bout) bool     { return b.Foe.HP*3 < b.Foe.MaxHP }

func (a *AuntieAgain) stars(b *Bout, do func(starry)) {
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(starry); ok {
			do(t)
		}
	}
}

func (a *AuntieAgain) Pass(b *Bout) bool {
	if a.Forgets.Pass(b.Dt) {
		a.stars(b, func(s starry) { s.allAgain(b) })
		b.Say(textWhatDoesThisOneDo)
	}
	if a.surprised(b) {
		b.Say(textFullOfSurprises)
	}
	if !a.Stopped && a.tired(b) {
		a.Stopped = true
		b.Empty()
		b.Say(textMindTheChalk)
	}
	return a.Stopped
}

func (a *AuntieAgain) Feel(b *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	if last := a.last; last != 0 && last != m.Index && a.surprised(b) {
		a.stars(b, func(s starry) { s.again(b, last) })
	}
	a.last = m.Index
}
