package core

// The rules of Behind the Stove, fifth act of the sixth saga. Its texts and most numbers are
// in content_sock.go.

const (
	largeSlower = giantSlower / 2 // percent
	largeHarder = 10              // percent
	largeTakes  = 12              // percent more damage
)

// OldFluff has four sizes. The basic attack stirs up dust that makes him grow, a costly hit
// takes some off him, and the two striking together leave him tiny.
type OldFluff struct {
	noTrick
	Size int // 1 is the smallest, fluffSizes the biggest
	Hits int // hits of the basic attack towards the next size
}

func newOldFluff() Trick { return &OldFluff{Size: fluffStart} }

func (o *OldFluff) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textPapaIsBusy)
	}
	return false
}

// Feel changes the size after the move has been weighed, so it still has what the old size
// gives. The move that beats him changes nothing: he falls as big as he was.
func (o *OldFluff) Feel(b *Bout, m Blow) {
	switch {
	case m.Damage <= 0 || !b.Foe.Alive():
	case m.Pressed:
		if m.Costly() {
			o.Size = max(o.Size-1, 1)
		}
	default:
		if o.Hits++; o.Hits >= fluffGrows {
			o.Hits = 0
			if o.Size < fluffSizes {
				o.Size++
				b.Say(textGiveHimABigOne)
			}
		}
	}
}

// pulled is the knot: the two strike together.
func (o *OldFluff) pulled(*Bout) { o.Size = 1 }

func (o *OldFluff) Won(b *Bout) {
	if o.Size == fluffSizes {
		b.Count(biggestKey)
	}
}

func (o *OldFluff) Edges() Edges {
	switch o.Size {
	case 1:
		return Edges{FoeSpeed: tinyFaster, FoeForce: -tinySofter}
	case 3:
		return Edges{FoeSpeed: -largeSlower, FoeForce: largeHarder, Taken: largeTakes}
	case fluffSizes:
		return Edges{FoeSpeed: -giantSlower, FoeForce: giantHarder, Taken: giantTakes}
	}
	return Edges{}
}
