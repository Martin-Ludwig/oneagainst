package core

import "time"

// The rules of the last act of the fourth saga: tracks in the snow, a snow plow that wipes, a
// scout with three hats and a colonel with locks. The numbers are in content_chair.go. The
// basic attack goes on by itself, so it leaves no track and counts for nothing.

const (
	hornShows  = time.Second // it raises the horn before the call
	locksFew   = 2           // so many skills or fewer are locked at most every second time
	slopeDoors = 2           // in the sky
	callMove   = 1           // the chain of the post horn
)

// Tracks is the rule of the White Page: a skill that costs energy leaves a track if it
// begins right after a move of the foe, and every second one that lands does.
type Tracks struct {
	noTrick
	Here int // tracks in this fight, the floor shows up to TracksSlow

	since   time.Duration // the last move of the foe that landed
	loading *Move         // of the heroes, as it was last seen
	quick   bool          // that one began in time
	landed  int           // costly skills of this fight
}

func newTracks() Trick { return &Tracks{since: time.Hour} }

func (t *Tracks) Begin(*Bout) { *t = Tracks{since: time.Hour} }

func (t *Tracks) Pass(b *Bout) bool {
	t.since += b.Dt
	if m := b.Heroes.Bar.Move; m != t.loading {
		t.loading, t.quick = m, m != nil && t.since < trackWithin
	}
	return false
}

func (t *Tracks) Struck(*Bout, Blow) { t.since = 0 }

func (t *Tracks) Feel(b *Bout, m Blow) {
	quick := t.since < trackWithin // what was never in the bar begins now
	if m.Move == t.loading {
		quick, t.loading = t.quick, nil
	}
	if !m.Pressed || !m.Costly() {
		return
	}
	if t.landed++; quick || t.landed%2 == 0 {
		t.Here++
		b.Count(tracksKey)
	}
}

// Costs is the rule of the Windows: it only counts the moves that cost energy.
type Costs struct{ noTrick }

func newCosts() Trick { return &Costs{} }

func (c *Costs) Feel(b *Bout, m Blow) {
	if m.Pressed && m.Costly() {
		b.Count(bigHitKey)
	}
}

// Eraser lowers its plow now and then and wipes away a part of the last hit. Enough tracks
// make it brake, and then it wipes nothing any more.
type Eraser struct {
	noTrick
	Clock  time.Duration // since it wiped the last time
	Lowers bool          // the plow comes down in a moment
	Wiped  time.Duration // since it has brought HP back
	Braked bool          // there are too many tracks for it

	last int // damage of the last hit
}

func newEraser() Trick { return &Eraser{Wiped: time.Hour} }

func (e *Eraser) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textARabbit)
	}
	e.Wiped += b.Dt
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(*Tracks); ok && t.Here >= TracksSlow {
			e.Braked = true
		}
	}
	if e.Braked {
		e.Lowers = false
		return false
	}
	if e.Clock += b.Dt; e.Clock >= wipesEvery {
		e.Clock = 0
		if hp := min(e.last/2, wipesMost); hp > 0 && b.Foe.Alive() {
			b.Foe.heal(hp, false, b.Heroes)
			e.Wiped = 0
		}
		e.last = 0
	}
	e.Lowers = e.Clock >= wipesEvery-wipesShows
	return false
}

func (e *Eraser) Feel(_ *Bout, m Blow) {
	if m.Damage > 0 {
		e.last = m.Damage
	}
}

func (e *Eraser) Edges() Edges {
	if e.Braked {
		return Edges{FoeSpeed: -eraserSlow}
	}
	return Edges{}
}

func (e *Eraser) Won(*Bout) { e.Lowers = false }

// The hats of the Reflection, one for every third of its HP.
const (
	GreenHat = iota + 1
	HornHat
	BobbleHat
)

// Reflection wears one hat after the other. No hit goes past the end of one.
type Reflection struct {
	noTrick
	Hat    int           // GreenHat, HornHat or BobbleHat
	Clock  time.Duration // since the last call, or since the bobble was ready again
	Raised bool          // the horn is up: the call comes or loads
	Ready  bool          // the bobble catches the next hit of the basic attack
	Caught time.Duration // since it has caught one
}

func newReflection() Trick { return &Reflection{Hat: GreenHat, Caught: time.Hour} }

// Begin finds the hat by the HP, for a boss that comes back.
func (r *Reflection) Begin(b *Bout) {
	*r = Reflection{Hat: GreenHat, Caught: time.Hour}
	for r.Hat < BobbleHat && b.Foe.HP <= hatEnds(b, r.Hat) {
		r.Hat++
	}
	b.Foe.floor = hatEnds(b, r.Hat)
	r.hold(b)
}

// hatEnds is the HP at which a hat falls, 0 for the last one.
func hatEnds(b *Bout, hat int) int { return b.Foe.MaxHP * (BobbleHat - hat) / BobbleHat }

// hold keeps the horn silent: only the clock of the trick blows it.
func (r *Reflection) hold(b *Bout) { b.Foe.Chains[callMove].Cooldown = hornEvery }

func (r *Reflection) change(b *Bout) {
	if r.Hat == BobbleHat || b.Foe.HP > b.Foe.floor || !b.Foe.Alive() {
		return
	}
	r.Hat++
	b.Foe.floor = hatEnds(b, r.Hat)
	r.Clock, r.Raised = 0, false
	if r.Hat == HornHat {
		b.Say(textSignHere)
	} else {
		b.Say(textOnlyHums)
	}
}

func (r *Reflection) Pass(b *Bout) bool {
	r.change(b)
	r.hold(b)
	r.Caught += b.Dt
	switch r.Hat {
	case HornHat:
		call := b.Foe.Chains[callMove].Next()
		// A call that is due while it is dazed waits for that to end.
		if r.Clock += b.Dt; r.Clock >= hornEvery && b.Foe.Interrupted == 0 {
			e := b.Foe
			r.Clock = 0
			e.charging, e.plan, e.begun, e.Parried = callMove, 0, false, false
			e.Bar.start(call, e.takes(call.Time))
		}
		r.Raised = r.Clock >= hornEvery-hornShows || b.Loads() == call
	case BobbleHat:
		if r.Clock += b.Dt; r.Clock >= bobbleEvery {
			r.Clock, r.Ready = 0, true
		}
	}
	return false
}

func (r *Reflection) catches(m Blow) bool { return r.Ready && !m.Theirs && !m.Pressed }

func (r *Reflection) Weigh(_ *Bout, m Blow) int {
	if r.catches(m) {
		return 0
	}
	return m.Damage
}

func (r *Reflection) Feel(b *Bout, m Blow) {
	if r.catches(m) {
		r.Ready, r.Caught = false, 0
	}
	r.change(b)
}

func (r *Reflection) Edges() Edges {
	switch r.Hat {
	case GreenHat:
		return Edges{FoeSpeed: greenFaster, FoeForce: -greenSofter}
	case BobbleHat:
		return Edges{FoeForce: -bobbleSoft}
	}
	return Edges{}
}

func (r *Reflection) Won(*Bout) { r.Raised, r.Ready = false, false }

// Latch locks one skill after the other. Below two thirds of his HP the heroes bring the snow
// down on him, and that opens the doors in the sky. Below one third he has no locks left.
type Latch struct {
	noTrick
	Part  int           // 1, 2 below two thirds, 3 below one third
	Clock time.Duration // since the last try to lock
	Loud  int           // costly skills towards the next avalanche
	Still Pause         // left in which he stands under the snow
	Fell  time.Duration // since the last avalanche
	Doors int           // open in the sky: Neon Alley, then Highbough

	began bool
	tries int // with few skills
}

func newLatch() Trick { return &Latch{Part: 1, Fell: time.Hour} }

func (l *Latch) Begin(*Bout) { *l = Latch{Part: 1, Fell: time.Hour} }

func (l *Latch) Pass(b *Bout) bool {
	if !l.began {
		l.began = true
		b.Say(textLoudEverybody)
		for _, t := range b.Foe.Tricks {
			if t, ok := t.(*Knot); ok && t.Tied {
				t.Turns = KnotTurns
			}
		}
	}
	l.Fell += b.Dt
	if l.Part == 1 && b.Foe.HP*3 <= b.Foe.MaxHP*2 {
		l.Part = 2
		b.Say(textWholeSlope)
	}
	if l.Part == 2 && b.Foe.HP*3 <= b.Foe.MaxHP {
		l.Part = 3
		unlock(b)
		for l.Doors < slopeDoors {
			l.open(b)
		}
	}
	if l.Part < 3 {
		if l.Clock += b.Dt; l.Clock >= locksEvery {
			l.Clock = 0
			l.lock(b)
		}
	}
	return l.Still.Pass(b.Dt)
}

// lock puts a lock on one of the skills that are there.
func (l *Latch) lock(b *Bout) {
	var there []int
	for i := 1; i < len(b.Heroes.Chains); i++ {
		if !b.Skill(i).Empty {
			there = append(there, i)
		}
	}
	if len(there) == 0 {
		return
	}
	if len(there) <= locksFew {
		if l.tries++; l.tries%2 == 0 {
			return
		}
	}
	b.Skill(there[b.Rng.IntN(len(there))]).Shut = LocksFor
	b.Say(textThatOneShut)
}

func unlock(b *Bout) {
	for i := range b.Heroes.Chains {
		b.Skill(i).Shut = 0
	}
}

func (l *Latch) Feel(b *Bout, m Blow) {
	if !m.Pressed || !m.Costly() {
		return
	}
	for i := range b.Heroes.Chains {
		c := b.Skill(i)
		c.Shut = max(c.Shut-lockShorter, 0)
	}
	// What the two do together is told by pulled, right after this.
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(*Knot); ok && t.shares(m) {
			return
		}
	}
	if l.Part == 1 {
		return
	}
	if l.Loud++; l.Loud >= slideNeeds {
		l.slide(b)
	}
}

func (l *Latch) pulled(b *Bout) {
	unlock(b)
	if l.Part > 1 {
		l.slide(b)
	}
}

// slide brings the snow down on him.
func (l *Latch) slide(b *Bout) {
	l.Loud = 0
	if !b.Foe.Alive() {
		return
	}
	b.Harm(slideHits)
	l.Still, l.Fell = Pause(slideStops), 0
	if l.Doors < slopeDoors {
		l.open(b)
	}
}

// open opens the next door in the sky.
func (l *Latch) open(b *Bout) {
	l.Doors++
	b.Say([...]string{textNeonAlley, textMyChimney}[l.Doors-1])
}

func (l *Latch) Edges() Edges {
	if l.Part == 3 {
		return Edges{FoeSpeed: lastFaster}
	}
	return Edges{}
}

func (l *Latch) Won(b *Bout) {
	unlock(b)
	l.Doors, l.Still = slopeDoors, 0
}
