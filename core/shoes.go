package core

// The rules of the fourth act of the seventh saga. Its numbers are in content_shoes.go.

// HourCandle burns down: every move of hers, the basic attack as well, takes a part of her
// HP, whether it hits or not. The lower she is, the harder she hits.
type HourCandle struct {
	noTrick
	Burned int // percent of her HP that she has taken from herself
	Harder int // percent that her moves hit harder by now: 0, then two steps
	taken  int // HP of that
}

func newHourCandle() Trick { return &HourCandle{} }

// own is how many percent the moves that she has made so far cost her.
func (c *HourCandle) own(b *Bout) (percent int) {
	for _, chain := range b.Foe.Chains {
		percent += chain.uses * candleBurns
	}
	return percent
}

func (c *HourCandle) Pass(b *Bout) bool {
	c.Burned = c.own(b)
	if hp := b.Foe.MaxHP * c.Burned / 100; hp > c.taken {
		b.Harm(hp - c.taken)
		c.taken = hp
	}
	switch hp, full := b.Foe.HP*3, b.Foe.MaxHP; {
	case !b.Foe.Alive():
	case hp < full:
		c.Harder = CandleHot
		b.Say(textTenMinutesLeft)
	case hp < 2*full:
		c.Harder = CandleWarm
		b.Say(textTwoHoursLeft)
	}
	return false
}

func (c *HourCandle) Won(b *Bout) {
	// Her last move counts, even if she fell before she could burn for it.
	if c.Burned = c.own(b); c.Burned <= CandleLow {
		b.Count(lowKey)
	}
}

func (c *HourCandle) Edges() Edges { return Edges{FoeForce: c.Harder} }
