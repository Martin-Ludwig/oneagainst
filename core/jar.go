package core

import "time"

// The rules of the bosses among the jars. What they have in common with their place is in
// borrow.go, the constants are in content_jar.go.

// FullestJar has a lid on. A pressed skill of the one who was not the last to use one opens it.
type FullestJar struct {
	noTrick
	Open Pause // the lid is off
	Last Hero  // whose skill landed last, Nobody at first
}

func newFullestJar() Trick { return &FullestJar{} }

func (j *FullestJar) Pass(b *Bout) bool {
	j.Open.Pass(b.Dt)
	return false
}

func (j *FullestJar) Feel(_ *Bout, m Blow) {
	who := m.Of()
	if who == Nobody {
		return
	}
	if j.Last != Nobody && who != j.Last {
		j.Open = Pause(jarOpens)
	}
	j.Last = who
}

func (j *FullestJar) Edges() Edges {
	if j.Open > 0 {
		return Edges{Taken: jarMore}
	}
	return Edges{Taken: -jarLess}
}

// Nearly sits behind a little door, which every costly hit shuts. Below two thirds of his HP he
// throws jars, below one third he takes a deep breath as well.
type Nearly struct {
	noTrick
	Shut   Pause         // his door: the basic attack does half
	Flying Pause         // a jar, until it falls
	Next   time.Duration // until he throws the next one
	Caught int           // jars in this fight

	Breath time.Duration // how long he has been breathing in, 0 if he is not
	Hits   int           // costly ones since then
	Open   Pause         // nothing but a hoarse sound came, and he takes more
	Cough  Pause         // he does nothing

	tried bool // the first breath is over, which nothing stops
}

const (
	jarFlies   = time.Second // a skill that lands meanwhile catches the jar
	breathHits = 2           // costly ones make him cough
	breathMore = 25          // percent, while he is open

	nearlyWaits = 33 // percent that he keeps until his first breath
)

func newNearly() Trick { return &Nearly{Next: jarsEvery} }

func (n *Nearly) Begin(b *Bout) { b.Keep(nearlyWaits) }

func (n *Nearly) Pass(b *Bout) (idle bool) {
	n.Open.Pass(b.Dt)
	n.Flying.Pass(b.Dt)
	n.Shut.Pass(b.Dt)
	if n.Shut > 0 && b.Loading() != Nobody { // whatever loads now was pressed after the hit
		n.knock(b)
	}
	if n.Cough > 0 {
		return n.Cough.Pass(b.Dt)
	}
	if b.Foe.HP*3 < b.Foe.MaxHP*2 {
		if n.Next -= b.Dt; n.Next <= 0 {
			n.Next, n.Flying = n.Next+jarsEvery, Pause(jarFlies)
			b.Say(textThrowThemOver)
		}
	}
	if b.Foe.HP*3 < b.Foe.MaxHP && n.Open == 0 {
		n.breathe(b)
	}
	return false
}

// breathe goes on with his breath. The first one always comes to its end.
func (n *Nearly) breathe(b *Bout) {
	if n.Breath == 0 {
		n.Hits = 0
		b.Say(textListenEverybody)
		if !n.tried {
			b.Keep(1)
		}
	}
	if n.Breath += b.Dt; n.Breath < breathTakes {
		return
	}
	n.Breath, n.Open, n.tried = 0, Pause(breathOpen), true
	b.Keep(0)
	b.Say(textTipOfMyTongue)
}

func (n *Nearly) knock(b *Bout) {
	n.Shut = 0
	b.Say(textOneMoment)
}

func (n *Nearly) Feel(b *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	if n.Flying > 0 {
		n.Flying = 0
		n.Caught++
		b.Heroes.Energy = addEnergy(b.Heroes.Energy, jarsGive)
	}
	if n.Shut > 0 { // a skill without a bar
		n.knock(b)
	}
	if !m.Costly() || m.Damage == 0 {
		return
	}
	n.Shut = Pause(doorShuts)
	if n.Breath == 0 || !n.tried {
		return
	}
	if n.Hits++; n.Hits == breathHits {
		n.Breath, n.Hits, n.Cough = 0, 0, Pause(coughStops)
	}
}

func (n *Nearly) Edges() (e Edges) {
	if n.Shut > 0 {
		e.Basic = -doorHalves
	}
	if n.Open > 0 {
		e.Taken = breathMore
	}
	return e
}
