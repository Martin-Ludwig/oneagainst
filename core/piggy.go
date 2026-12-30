package core

// The rule of the second act of the fifth saga. Its other numbers are in content_piggy.go.

const (
	coinEnergy   = 1 // comes back with every hit that shakes a coin out
	cheapCoins   = 1
	costlyCoins  = 2
	lightQuarter = 4 // the last one of so many parts of its HP
)

// Piggy is the rule of Clink. Every pressed hit shakes coins out of it, and with each one it
// gets quicker. Almost empty of HP it is light: it takes more and hops.
type Piggy struct {
	noTrick
	Out   int  // coins on the floor, of CoinsInside. The last one is the golden thread
	Light bool // it is in its last quarter
	Hops  int  // hits that it has taken there, for a hop each
}

func newPiggy() Trick { return &Piggy{} }

func (p *Piggy) weigh(b *Bout) {
	p.Light = b.Foe.HP*lightQuarter <= b.Foe.MaxHP
}

func (p *Piggy) Pass(b *Bout) bool {
	p.weigh(b)
	if b.Halved() {
		b.Say(textDontGuess)
	}
	return false
}

func (p *Piggy) Feel(b *Bout, m Blow) {
	if m.Damage == 0 {
		return
	}
	if p.weigh(b); p.Light {
		p.Hops++
	}
	if !m.Pressed || p.Out == CoinsInside {
		return
	}
	coins := cheapCoins
	if m.Costly() {
		coins = costlyCoins
	}
	b.Heroes.Energy = addEnergy(b.Heroes.Energy, coinEnergy)
	if p.Out = min(p.Out+coins, CoinsInside); p.Out == CoinsInside {
		b.Count(coinsKey)
	}
}

func (p *Piggy) Edges() Edges {
	e := Edges{FoeSpeed: min(p.Out*coinFaster, coinFastest)}
	if p.Light {
		e.Taken = lightMore
	}
	return e
}
