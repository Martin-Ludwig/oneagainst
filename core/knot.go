package core

import "time"

// Knot ties the two together: taking turns pulls a knot tight, and then they strike together.
// It is a rule of its own that a place adds in Area.Also, so later acts can have it too. It
// stays for a whole run. Its numbers are in content_hats.go.
type Knot struct {
	noTrick
	Tied   bool          // somebody of each has a skill: without that there is nothing to show
	Turns  int           // changes between the two so far, KnotTurns is tight
	Saves  int           // changes that somebody in the pocket does for them
	By     Hero          // whose skill has landed last
	Jumped time.Duration // since they struck together
}

func newKnot() Trick { return &Knot{Jumped: time.Hour} }

// pulled is a boss that has a say when the two strike together.
type pulled interface{ pulled(b *Bout) }

// Needs is how many changes pull it tight.
func (k *Knot) Needs() int { return KnotTurns - k.Saves }

// Tight reports whether the next costly skill that does damage is for both of them.
func (k *Knot) Tight() bool { return k.Tied && k.Turns >= k.Needs() }

func (k *Knot) Begin(b *Bout) {
	var tau, riva bool
	for _, c := range b.Heroes.Chains[1:] {
		tau, riva = tau || heroOf(c.Skill) == Tau, riva || heroOf(c.Skill) == Riva
	}
	k.Tied = tau && riva
}

func (k *Knot) Pass(b *Bout) bool {
	k.Jumped += b.Dt
	return false
}

// shares reports whether a move is the one that the two make together.
func (k *Knot) shares(m Blow) bool {
	return k.Tight() && !m.Theirs && m.Pressed && m.Costly() && m.Damage > 0
}

func (k *Knot) Weigh(_ *Bout, m Blow) int {
	if k.shares(m) {
		return m.Damage * (100 + knotDoes) / 100
	}
	return m.Damage
}

func (k *Knot) Feel(b *Bout, m Blow) {
	who := m.Of()
	switch {
	case !k.Tied || who == Nobody:
	case k.shares(m):
		k.Turns, k.By, k.Jumped = 0, Nobody, 0
		b.Count(knotKey)
		for _, t := range b.Foe.Tricks {
			if t, ok := t.(pulled); ok && b.Foe.Alive() {
				t.pulled(b)
			}
		}
		b.Once(knotSeen, textPull) // last, or the page of the snow would wipe the line
	default:
		if k.By != Nobody && who != k.By {
			k.Turns = min(k.Turns+1, k.Needs())
		}
		k.By = who
	}
}
