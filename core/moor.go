package core

// The rule of the boss at the end of the Smooth Road: a rope between two ships, pulled tight
// and left to hang in turns. A skill of Tau holds its left end, one of Riva its right end.
// With both ends held, nobody pulls, and it rests.

// Rope is that boss. It is new for every fight.
type Rope struct {
	noTrick
	Turn        Turns // Other: it hangs slack, else it is taut
	Ours        bool  // the ship of the heroes pulls now, or next while it is slack, else the Agreeable
	Left, Right bool  // the end is held, by Tau and by Riva
	Rest        Pause // left of its rest, in which neither taut nor slack counts and Turn stands
}

// The keys of the lines that come once in a saved game: never rename them.
const (
	ropeSlackKey = "rope_slack"
	ropeHeldKey  = "rope_holds"
	ropeRestKey  = "rope_rests"
	ropeAskKey   = "rope_asks"
)

func newRope() Trick {
	r := &Rope{}
	r.Begin(nil)
	return r
}

// Pulling reports whether a ship is to be seen pulling, the one that Ours says: while the
// rope is taut, and shortly before it gets taut again. It is false while the rope rests.
func (r *Rope) Pulling() bool {
	return r.Rest == 0 && (!r.Turn.Other || r.Turn.Left() <= ropeWarns)
}

func (r *Rope) Begin(*Bout) { *r = Rope{Turn: Turns{Every: ropeTurns}} }

func (r *Rope) Pass(b *Bout) (idle bool) {
	if b.Halved() {
		b.Once(ropeAskKey, textAskTheRope)
	}
	if r.Rest > 0 {
		if r.Rest.Pass(b.Dt) {
			return true
		}
		r.Left, r.Right = false, false
		return false
	}
	if r.Turn.Pass(b.Dt) && r.Turn.Other {
		r.Ours = !r.Ours
		b.Once(ropeSlackKey, textGoneSlack)
	}
	return false
}

func (r *Rope) Feel(b *Bout, m Blow) {
	if r.Rest > 0 || !m.Pressed {
		return
	}
	end, line := &r.Left, textTauHolds
	if m.Hers {
		end, line = &r.Right, textRivaHolds
	}
	if *end {
		return
	}
	if *end = true; !r.Left || !r.Right {
		b.Once(ropeHeldKey, line)
		return
	}
	r.Rest = Pause(ropeRests)
	b.Count(heldKey)
	b.Once(ropeRestKey, textNobodyPull)
}

func (r *Rope) Edges() Edges {
	switch {
	case r.Rest > 0:
		return Edges{Taken: ropeOpen}
	case r.Turn.Other:
		return Edges{FoeSpeed: -ropeFast, HeroSpeed: -ropeFast, FoeForce: ropeSoft, HeroForce: ropeSoft}
	}
	return Edges{FoeSpeed: ropeFast, HeroSpeed: ropeFast, FoeForce: -ropeSoft, HeroForce: -ropeSoft}
}
