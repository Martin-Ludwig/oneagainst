package core

import "time"

// Hoist is what King Ant holds over his head.
type Hoist int

const (
	LiftsNothing Hoist = iota
	LiftsCrumb
	LiftsSugar
	LiftsRiva
)

// KingAnt lifts one thing after the other and throws it. A costly hit makes him drop it on his
// own head. Riva cannot be dropped: he throws her, and she lands on him. She fights on up
// there, so only the display takes her out of the scene while Holds is LiftsRiva. His numbers
// are in content_rusk.go.
type KingAnt struct {
	noTrick
	Holds Hoist         // what is up right now
	Left  time.Duration // until he throws it
	Until time.Duration // until he lifts the next thing
	Lifts int           // things that he has lifted in this fight
}

func newKingAnt() Trick { return &KingAnt{Until: liftFirst} }

func (k *KingAnt) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textHeavierCheese)
	}
	if k.Holds != LiftsNothing {
		if k.Left -= b.Dt; k.Left <= 0 {
			k.throw(b)
		}
	}
	if k.Until -= b.Dt; k.Until <= 0 {
		k.Until += liftEvery
		k.Holds, k.Left = Hoist(k.Lifts%liftsRiva)+LiftsCrumb, liftHolds
		k.Lifts++
		if k.Holds == LiftsRiva {
			b.Say(textPutMeDown)
		}
	}
	return false
}

func (k *KingAnt) throw(b *Bout) {
	held := k.Holds
	k.Holds, k.Left = LiftsNothing, 0
	if held == LiftsRiva {
		b.Harm(dropHits)
		return
	}
	b.Strike(throwHits)
}

func (k *KingAnt) Feel(b *Bout, m Blow) {
	if k.Holds == LiftsNothing || k.Holds == LiftsRiva || !m.Pressed || !m.Costly() || m.Damage == 0 {
		return
	}
	k.Holds, k.Left = LiftsNothing, 0
	b.Count(dropKey)
	b.Harm(dropHits)
}

// Won puts down whatever he still holds.
func (k *KingAnt) Won(*Bout) { k.Holds, k.Left = LiftsNothing, 0 }
