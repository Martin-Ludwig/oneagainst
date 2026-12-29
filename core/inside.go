package core

import "time"

// The rules of the house in which everybody is warm and nobody may leave. The foes throw
// blankets over the two, and each boss has a way to make them stay. The numbers and texts are
// in content_inside.go. The basic attack goes on by itself, so it never counts for anything.

const (
	sitsBeat = time.Second           // between two heals in the armchair
	doorEnds = 2 * Pause(TwistShown) // the open door, long enough for both lines
	sundayAt = "blanket_sunday"      // textSunday was said
	tailName = "Tail"                // the move at the far end of the dog
	argueAt  = 2                     // the part of the finale from two thirds on
	doorAt   = 3                     // the part with the door, from one third on
)

// tailMove is the blow of the far end. It loads in a bar of its own.
var tailMove = Move{Name: tailName, Time: tailEvery, Effects: []Effect{{Do: doDamage, Amount: tailHurt}}}

// bedding is what the last boss there asks the place about its blankets.
type bedding interface {
	lying() int
	drop()
}

// Blankets is the rule of every place there. It stays for the whole run.
type Blankets struct {
	noTrick
	Lies   int           // on the two, they stay from foe to foe until a boss falls
	Clock  time.Duration // since the last one was due, it goes on from foe to foe
	Slowed Pause         // left in which a thrown blanket lies on the foe
	Off    bool          // they have all fallen down, and no more come
}

func newBlankets() Trick { return &Blankets{} }

func (l *Blankets) Begin(*Bout) { l.Slowed, l.Off = 0, false }

func (l *Blankets) Pass(b *Bout) bool {
	l.Slowed.Pass(b.Dt)
	if l.Clock += b.Dt; l.Clock < blanketEvery {
		return false
	}
	l.Clock -= blanketEvery
	if !l.Off && l.Lies < blanketsMost {
		l.Lies++
		b.Once(sundayAt, textSunday)
	}
	return false
}

// Feel lets a skill of Riva's throw one of the blankets on the foe.
func (l *Blankets) Feel(b *Bout, m Blow) {
	if m.Of() != Riva || l.Lies == 0 || !b.Foe.Alive() {
		return
	}
	l.Lies--
	l.Slowed = Pause(thrownFor)
	b.Count(thrownKey)
	b.Once(blanketSeen, textHaveIt)
}

func (l *Blankets) Weigh(_ *Bout, m Blow) int {
	if m.Theirs {
		return m.Damage * (100 - blanketSafe*l.Lies) / 100
	}
	return m.Damage
}

func (l *Blankets) Edges() Edges {
	e := Edges{HeroSpeed: -blanketSlow * l.Lies}
	if l.Slowed > 0 {
		e.FoeSpeed = -thrownSlow
	}
	return e
}

func (l *Blankets) Won(b *Bout) {
	if l.Lies == blanketsMost {
		b.Count(sundayKey)
	}
	if l.Lies <= 1 {
		b.Count(lightKey)
	}
	if b.Boss() {
		l.Lies = 0
	}
}

func (l *Blankets) lying() int { return l.Lies }

func (l *Blankets) drop() { l.Lies, l.Slowed, l.Off = 0, 0, true }

// Armchair tells a story. Whoever presses nothing for a while sits down to listen.
type Armchair struct {
	noTrick
	Idle time.Duration // since a pressed skill has landed
	Sits bool          // the two sit on the cushion
	Sat  time.Duration // for so long
}

func newArmchair() Trick { return &Armchair{} }

func (a *Armchair) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textGoBack)
	}
	if !a.Sits {
		if a.Idle += b.Dt; a.Idle < sitsAfter {
			return false
		}
		a.Sits, a.Sat = true, 0
	} else {
		before := a.Sat
		if a.Sat += b.Dt; a.Sat/sitsBeat > before/sitsBeat {
			b.Heroes.change(Hit{HP: sitsHeals, Tick: true})
			b.Foe.change(Hit{HP: sitsHeals, Tick: true})
		}
		if a.Sat >= sitsLongest {
			a.stand()
			return false
		}
	}
	if b.Heroes.Strikes() { // only the basic attack rests, a skill loads on
		b.Halt(b.Dt)
	}
	return true
}

func (a *Armchair) stand() { a.Sits, a.Sat, a.Idle = false, 0, 0 }

func (a *Armchair) Weigh(_ *Bout, m Blow) int {
	if a.Sits && !m.Theirs && m.Pressed && m.Costly() {
		return m.Damage * (100 + sitsForce) / 100
	}
	return m.Damage
}

func (a *Armchair) Feel(_ *Bout, m Blow) {
	if m.Pressed {
		a.stand()
	}
}

func (a *Armchair) Won(*Bout) { a.stand() }

// TailorsDoll puts the two into costumes now and then. Only the buttons look different, the
// fight does not change.
type TailorsDoll struct {
	noTrick
	Clock   time.Duration // since the last costumes came
	Dressed Pause         // left in which all four buttons show the same picture
}

func newTailorsDoll() Trick { return &TailorsDoll{} }

func (d *TailorsDoll) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textNobodyInside)
	}
	d.Dressed.Pass(b.Dt)
	if d.Clock += b.Dt; d.Clock >= dressEvery {
		d.Clock -= dressEvery
		d.Dressed = Pause(dressFor)
		b.Say(textOtherClothes)
	}
	return false
}

func (d *TailorsDoll) Won(*Bout) { d.Dressed = 0 }

// Sausage has a head in front and a tail far behind, which strikes from a bar of its own.
// A costly skill sends a wave through the wool that halves that bar when it gets there.
type Sausage struct {
	noTrick
	Tail  time.Duration // loaded in the bar of the tail, of tailEvery
	Wave  Pause         // left until the wave is at the back, 0 if none runs
	Swung time.Duration // since the tail has struck
}

func newSausage() Trick { return &Sausage{Swung: time.Hour} }

func (s *Sausage) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textTailWags)
	}
	s.Swung += b.Dt
	if s.Tail += b.Dt; s.Tail >= tailEvery {
		s.Tail -= tailEvery
		s.swing(b)
	}
	if s.Wave > 0 && !s.Wave.Pass(b.Dt) {
		s.Tail /= 2 // after the blow, if both are due now
	}
	return false
}

// swing is a move of the foe without its bar: nothing interrupts or parries it. All rules
// weigh it like any other, and a shield takes it first.
func (s *Sausage) swing(b *Bout) {
	s.Swung = 0
	m := Blow{Move: &tailMove, Pressed: true, Theirs: true}
	m.Raw = int(float64(tailHurt)*b.Foe.factor(b.Heroes) + 0.5)
	m.Damage = m.Raw
	b.Heroes.hurt(b.Foe.weighed(m, b.Heroes), 1)
}

func (s *Sausage) Feel(_ *Bout, m Blow) {
	if s.Wave == 0 && m.Pressed && m.Costly() {
		s.Wave = Pause(waveNeeds)
	}
}

func (s *Sausage) Edges() Edges { return Edges{FoeSpeed: -headSlow} }

func (s *Sausage) Won(*Bout) { s.Wave, s.Tail = 0, 0 }

// Housekeeper is Aunt Winter at the front door. From two thirds of her HP on the blankets
// decide who is faster. At one third her HP stay, and the fight is about the door.
type Housekeeper struct {
	noTrick
	Part int   // 1 while she only throws blankets, argueAt, doorAt
	Door int   // steps that it is open, of doorSteps
	Held Pause // left in which nothing closes it
	Open Pause // left in which it stands wide open, then the fight is won

	bed bedding
}

func newHousekeeper() Trick { return &Housekeeper{Part: 1} }

func (h *Housekeeper) Begin(b *Bout) {
	b.Foe.floor = b.Foe.MaxHP / 3 // exactly a third, a whole percent would miss it
	for _, t := range b.Foe.Tricks {
		if t, ok := t.(bedding); ok {
			h.bed = t
		}
	}
}

func (h *Housekeeper) Pass(b *Bout) bool {
	if h.Part < argueAt && b.Foe.HP*3 <= b.Foe.MaxHP*2 {
		h.Part = argueAt
		b.Say(textCloseIt, textLeaveOpen)
	}
	if h.Part < doorAt && b.Foe.HP <= b.Foe.floor {
		h.Part = doorAt
		b.Say(textFallOut, textDriveThrough)
		if h.bed != nil {
			h.bed.drop()
		}
	}
	h.Held.Pass(b.Dt)
	switch {
	case h.Door < doorSteps:
		return false
	case h.Open == 0:
		h.Open, b.Heroes.Safe = doorEnds, true
		b.Say(textNobodyLeaves, textNobodyStays)
	case !h.Open.Pass(b.Dt):
		b.Win()
	}
	return true
}

func (h *Housekeeper) Feel(_ *Bout, m Blow) {
	if h.Part == doorAt && m.Pressed {
		h.open()
	}
}

func (h *Housekeeper) open() { h.Door = min(h.Door+1, doorSteps) }

// pulled is told by the knot that the two have struck together: that is a second step, and
// then the door is held. No snow falls here.
func (h *Housekeeper) pulled(*Bout) {
	if h.Part == doorAt {
		h.open()
		h.Held = Pause(doorSharedFor)
	}
}

func (h *Housekeeper) Struck(_ *Bout, m Blow) {
	if m.Move.Big && h.Held == 0 && h.Door < doorSteps {
		h.Door = max(h.Door-1, 0)
	}
}

func (h *Housekeeper) Edges() Edges {
	switch {
	case h.Part != argueAt || h.bed == nil:
		return Edges{}
	case h.bed.lying() <= 1:
		return Edges{HeroSpeed: argueHelps}
	}
	return Edges{FoeSpeed: argueHelps}
}
