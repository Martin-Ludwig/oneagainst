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
	Fresh int  // of them, those that the last move shook out
	Light bool // it is in its last quarter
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
	p.Fresh = 0
	if m.Damage == 0 {
		return
	}
	p.weigh(b)
	if !m.Pressed || p.Out == CoinsInside {
		return
	}
	coins := cheapCoins
	if m.Costly() {
		coins = costlyCoins
	}
	b.Heroes.Energy = addEnergy(b.Heroes.Energy, coinEnergy)
	p.Fresh = min(coins, CoinsInside-p.Out)
	if p.Out += p.Fresh; p.Out == CoinsInside {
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
