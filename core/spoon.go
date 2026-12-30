package core

import (
	"slices"
	"time"
)

// The rules behind the stove: somebody walks past up there, lamps come on, and the three
// bosses. The numbers are in content_spoon.go.

const (
	dustFrom = time.Second // after the foe has come in
	whole    = 100         // percent
)

// Steps is the rule of Soot Harbour: in every third fight somebody walks past, and once the
// step shakes all bars back.
type Steps struct {
	noTrick
	Passing bool          // somebody walks past in this fight
	Since   time.Duration // the foe has come in
	Dust    bool          // dust trickles and the shadow of a shoe lies over the ring
	Stepped bool          // the foot has come down

	fights int
}

func newSteps() Trick { return &Steps{} }

func (s *Steps) Begin(*Bout) {
	s.fights++
	s.Passing = s.fights%stepsEvery == 0
	s.Since, s.Dust, s.Stepped = 0, false, false
}

func (s *Steps) Pass(b *Bout) bool {
	if !s.Passing || s.Stepped {
		return false
	}
	if s.Since += b.Dt; s.Since < dustFrom {
		return false
	}
	if !s.Dust {
		s.Dust = true
		if b.Once(stepSeen, textThatsTheWeather) {
			b.Foe.silent = TwistShown // she answers once that is read
			b.Say(textLeftFootFirst)
		}
	}
	if s.Since < stepAfter || b.Loads() == nil || b.Foe.Bar.Progress()*2 < 1 {
		return false
	}
	s.Stepped, s.Dust = true, false
	slipBack(&b.Foe.Bar, stepFoe)
	slipBack(&b.Heroes.Bar, stepHero)
	b.Heroes.Energy = addEnergy(b.Heroes.Energy, stepGives)
	b.Count(stepKey)
	return false
}

// slipBack takes so many percent of the ring from a bar, never below nothing.
func slipBack(bar *Bar, percent int) {
	bar.Charged = max(bar.Charged-bar.Time*time.Duration(percent)/100, 0)
}

// Lamps is the rule of Match Street: lamps come on as foes fall, and stay on until the run
// ends. They do nothing in a fight.
type Lamps struct {
	noTrick
	Lit int // lamps that are on

	dry     int  // foes that fell without burning since the last lamp for them
	burning bool // the foe was seen to burn
}

func newLamps() Trick { return &Lamps{} }

func (l *Lamps) Begin(*Bout) { l.burning = false }

// Pass looks before the flames of this frame: the last of them may be what fells the foe.
func (l *Lamps) Pass(b *Bout) bool {
	l.burning = b.Foe.Fighter.Carries(Burn) > 0
	return false
}

func (l *Lamps) Won(b *Bout) {
	if !l.burning && b.Foe.Fighter.Carries(Burn) == 0 {
		if l.dry++; l.dry < lampEvery {
			return
		}
		l.dry = 0
	}
	l.Lit++
	b.Count(lampKey)
	b.Once(lampSeen, textTheBaker)
}

// Dockmaster clamps a costly skill now and then. Two other pressed skills get it free, and
// then it hits twice as hard the next time.
type Dockmaster struct {
	noTrick
	Wiggles int           // the button that is about to be clamped, 0 if none
	Held    int           // the clamped button, 0 if none
	Loose   int           // other pressed skills since, of ClampNeeds
	Doubled int           // the button that hits double the next time, 0 if none
	Since   time.Duration // Held has been clamped

	clock time.Duration // until the next clamp
}

func newDockmaster() Trick { return &Dockmaster{clock: clampFirst} }

// clampable are the buttons with a costly skill that nothing else keeps from being used.
func clampable(b *Bout) (all []int) {
	for i := 1; i < len(b.Heroes.Chains); i++ {
		if c := b.Skill(i); !c.Empty && !c.Rests && c.Next().Energy < 0 {
			all = append(all, i)
		}
	}
	return all
}

func (d *Dockmaster) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textNeverLetGo)
	}
	if d.Held > 0 {
		if d.Since += b.Dt; d.Since >= ClampStays {
			d.open(b)
		}
	}
	if d.clock -= b.Dt; d.clock <= clampShows && d.Wiggles == 0 && d.Held == 0 {
		if all := clampable(b); len(all) > 0 {
			d.Wiggles = all[b.Rng.IntN(len(all))]
		}
	}
	if d.clock > 0 {
		return false
	}
	if d.Wiggles == 0 { // there is nothing to clamp
		d.clock += clampEvery
		return false
	}
	// what loads is finished first
	if m := b.Heroes.Bar.Move; m != nil && m.Skill == b.Skill(d.Wiggles).Skill {
		return false
	}
	d.clock = clampEvery // from now on, or the next one falls into the time of this one and is left out
	d.Held, d.Wiggles, d.Loose, d.Since = d.Wiggles, 0, 0, 0
	b.Skill(d.Held).Rests = true
	b.Say(textStaysAtThePier)
	return false
}

// open takes the clamp off.
func (d *Dockmaster) open(b *Bout) {
	if d.Held > 0 {
		b.Skill(d.Held).Rests = false
		d.Held, d.Loose, d.Since = 0, 0, 0
	}
}

func (d *Dockmaster) Weigh(_ *Bout, m Blow) int {
	if !m.Theirs && m.Pressed && m.Index == d.Doubled {
		return m.Damage * clampMore / whole
	}
	return m.Damage
}

func (d *Dockmaster) Feel(b *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	if m.Index == d.Doubled {
		d.Doubled = 0
	}
	if d.Held == 0 || m.Index == d.Held {
		return
	}
	if d.Loose++; d.Loose >= ClampNeeds {
		d.Doubled = d.Held
		d.open(b)
	}
}

func (d *Dockmaster) Won(b *Bout) {
	d.Wiggles = 0
	d.open(b)
}

// LordMatchbox burns the matches in his hat one by one, and each makes his next move
// stronger. Without any left he is slow and weak.
type LordMatchbox struct {
	noTrick
	Matches int  // still in his hat
	Burns   bool // one burns for his next move
	Windows int  // that come on for the matches he has kept, set when he has lost

	clock time.Duration
}

func newLordMatchbox() Trick { return &LordMatchbox{Matches: matches} }

// Out reports whether all matches are gone and none burns.
func (l *LordMatchbox) Out() bool { return l.Matches == 0 && !l.Burns }

func (l *LordMatchbox) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textICountMyMatches)
	}
	if l.Matches > 0 {
		if l.clock += b.Dt; l.clock >= matchEvery {
			l.clock -= matchEvery
			l.Matches--
			l.Burns = true
		}
	}
	if l.Out() {
		b.Say(textGotALight)
	}
	return false
}

func (l *LordMatchbox) Weigh(_ *Bout, m Blow) int {
	if m.Theirs && l.Burns {
		return m.Damage * (whole + matchMore) / whole
	}
	return m.Damage
}

func (l *LordMatchbox) Struck(*Bout, Blow) { l.Burns = false }

func (l *LordMatchbox) Edges() Edges {
	if l.Out() {
		return Edges{FoeSpeed: -darkSlower, FoeForce: -darkSofter}
	}
	return Edges{}
}

func (l *LordMatchbox) best() (string, int) { return WindowsKey, l.Windows }

func (l *LordMatchbox) Won(*Bout) { l.Windows = max(l.Matches, windowsLeast) }

// Wheel rolls down on the heroes again and again. Low on HP it can be tied down with ropes.
type Wheel struct {
	noTrick
	Next  time.Duration // until it rolls
	Still Pause         // it is held and the roll waits
	Rolls int           // so far
	Foot  bool          // a foot is raised above
	Kick  float32       // the bar of the foot, it never gets full
	Tied  bool          // the ropes are out
	Ropes int           // that hold it

	hits  int // costly ones since the last that brought a rope
	began bool
}

func newWheel() Trick { return &Wheel{Next: RollEvery} }

const (
	footFills = 60 * time.Second // the bar of the foot would take to be full
	footMost  = 0.9
	ropeHits  = 2 // costly ones for a rope
)

// Shadow reports whether it is about to roll.
func (w *Wheel) Shadow() bool { return w.Next <= RollShows }

func (w *Wheel) Pass(b *Bout) bool {
	if !w.began {
		w.began = true
		b.Say(textIllHoldItBack)
	}
	hp, most := b.Foe.HP, b.Foe.MaxHP
	switch low := 3*hp < most; {
	case low && !w.Tied:
		w.Tied, w.Foot, w.Ropes = true, false, 1
		b.Say(textItIsLukewarm, textRopes)
	case !w.Tied && !w.Foot && 3*hp < 2*most:
		w.Foot = true
		b.Say(textOneMoreKick)
	}
	if w.Foot {
		w.Kick = min(w.Kick+float32(b.Dt)/float32(footFills), footMost)
	}
	if w.Still.Pass(b.Dt) {
		return false
	}
	if w.Next -= b.Dt; w.Next <= 0 {
		w.Next += RollEvery
		w.Rolls++
		b.Heroes.hurt(rollHits, 1)
	}
	return false
}

func (w *Wheel) Feel(_ *Bout, m Blow) {
	if !m.Pressed {
		return
	}
	hit := m.Costly() && m.Damage > 0
	if hit {
		w.Next += rollLater
	}
	armor := slices.IndexFunc(Pieces[:], func(p Piece) bool { return p.ID == "dented_armor" })
	if PieceFor(m.Move.Skill) == armor {
		w.Still = Pause(rollStops)
	}
	if !w.Tied {
		return
	}
	rope := m.Early
	if hit {
		if w.hits++; w.hits == ropeHits {
			w.hits, rope = 0, true
		}
	}
	if rope {
		w.Ropes = min(w.Ropes+1, ropesMost)
	}
}

func (w *Wheel) Edges() Edges { return Edges{FoeSpeed: -ropeSlows * w.Ropes} }
