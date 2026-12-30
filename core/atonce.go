package core

import (
	"fmt"
	"time"
)

// AtOnce collects sparks: every change between a pressed skill of Tau's and one of Riva's
// brings one. With enough of them a button lets both act at once for a while, see Duet. From
// the scene after the fifty-sixth act on it is there in every fight. The sparks lie in the
// profile, so they stay from run to run. Its numbers are in content_cherry.go.
type AtOnce struct {
	noTrick
	By      Hero          // whose skill has landed last
	Age     time.Duration // since the last spark
	profile *Profile
}

func newAtOnce(p *Profile) Trick { return &AtOnce{Age: time.Hour, profile: p} }

// AtOnce reports whether the heroes know how that works. Before, nothing may show it.
func (p *Profile) AtOnce() bool { return p.has(sparkSeen) }

// atOnceOf is the one of the running fight, nil if there is none.
func atOnceOf(tricks []Trick) *AtOnce {
	for _, t := range tricks {
		if a, ok := t.(*AtOnce); ok {
			return a
		}
	}
	return nil
}

// AtOnce is the one of this run, nil as long as nobody knows of it.
func (r *Run) AtOnce() *AtOnce { return atOnceOf(r.place) }

// Sparks is how many there are, Needs how many it takes.
func (a *AtOnce) Sparks() int { return a.profile.Sparks }

// Needs is how many sparks it takes.
func (a *AtOnce) Needs() int { return onceSparks }

// Full reports whether there are enough.
func (a *AtOnce) Full() bool { return a.Sparks() >= a.Needs() }

func (a *AtOnce) Pass(b *Bout) bool {
	a.Age += b.Dt
	return false
}

// Weigh keeps old bosses from falling too soon: only one of the two basic attacks hits with
// all its force.
func (a *AtOnce) Weigh(b *Bout, m Blow) int {
	if b.Heroes.Duet != nil && !m.Theirs && !m.Pressed && m.Hers {
		return m.Damage * onceBasic / 100
	}
	return m.Damage
}

func (a *AtOnce) Feel(b *Bout, m Blow) {
	who := m.Of()
	if who == Nobody {
		return
	}
	if b.Heroes.Duet == nil && a.By != Nobody && who != a.By && !a.Full() {
		a.profile.Sparks++
		a.Age = 0
	}
	a.By = who
}

// FillAtOnce makes it ready right away. While both act at once, their time begins anew.
func (b *Bout) FillAtOnce() {
	a := atOnceOf(b.Foe.Tricks)
	switch d := b.Heroes.Duet; {
	case a == nil:
	case d != nil:
		d.left = onceLasts
	default:
		a.profile.Sparks, a.Age = a.Needs(), 0
	}
}

// The clock leaves room for the button above it.
var (
	AtOnceArea     = Rect{260, 330, 120, 72}
	lowerClockArea = Rect{260, 402, 120, 78}
)

func (r *Run) clockArea() Rect {
	if r.AtOnce() != nil {
		return lowerClockArea
	}
	return clockArea
}

// offerAtOnce adds the button to those of a fight.
func (r *Run) offerAtOnce() {
	a := r.AtOnce()
	if a == nil {
		return
	}
	b := Button{Label: TextAtOnce, Area: AtOnceArea, Key: KeyUp, Do: func() {
		a.profile.Sparks = 0
		r.Hero.bothAtOnce()
	}}
	b.Why = r.notAtOnce(a)
	b.Disabled = b.Why != ""
	r.Buttons = append(r.Buttons, b)
}

// notAtOnce says why the button does nothing, nothing if it works.
func (r *Run) notAtOnce(a *AtOnce) string {
	switch f := &r.Hero; {
	case f.PartnerSleeps:
		return textRivaAsleep
	case !f.Duo || f.Inside == Riva:
		return textRivaAway
	case f.Inside == Tau:
		return textTauAway
	case f.Duet != nil:
		if f.Duet.left <= time.Second {
			return textSecondLeft
		}
		return fmt.Sprintf(textSecondsLeft, (f.Duet.left+time.Second-1)/time.Second)
	case !a.Full():
		return fmt.Sprintf(textSparks, a.Sparks(), a.Needs())
	}
	return ""
}

// Duet is the time in which each of the two has a bar. The one in front is Fighter.Bar with all
// that belongs to it, where every rule looks: it is the one with a pressed skill if there is
// only one. The other one waits here, and takes its place whenever something happens in it.
// The owner of the one in front is Fighter.second. Everything else both share.
type Duet struct {
	left time.Duration // of the fight
	back lane
}

// lane is what each of the two has alone.
type lane struct {
	bar      Bar
	charging int
	held     time.Duration
	begun    bool
	stage    int // of the combo of the basic attack
	closes   time.Duration
}

// Lane is the bar of one of the two while both act at once.
type Lane struct {
	Hero    Hero
	Bar     Bar
	Strikes bool    // it is the basic attack
	Basic   float32 // how far that is, also while a skill holds it up
}

// Left is how much of the time is left, from 0 to 1. At 0 what is in the bars still lands.
func (d *Duet) Left() float32 {
	if d == nil {
		return 0
	}
	return float32(d.left) / float32(onceLasts)
}

// Lanes are the bars of Tau and of Riva, nil unless both act at once.
func (f *Fighter) Lanes() []Lane {
	if f.Duet == nil {
		return nil
	}
	both := make([]Lane, 2)
	f.each(func() { both[one(f.second)] = Lane{f.owner(), f.Bar, f.Strikes(), f.Basic()} })
	return both
}

// ClockOf is whose move the clock finishes while both act at once: that of the one who lands
// next. It is Nobody at any other time.
func (f *Fighter) ClockOf() Hero {
	switch {
	case f.Duet == nil:
		return Nobody
	case f.second != f.backIsNext():
		return Riva
	}
	return Tau
}

// bothAtOnce begins it. What is in the bar goes on in that of the one it belongs to.
func (f *Fighter) bothAtOnce() {
	if f.Bar.Move != nil {
		f.second = f.Hers(f.Bar.Move)
	}
	f.Duet = &Duet{left: onceLasts}
	f.Duet.back.bar.Bonus = f.Bar.Bonus
}

func (f *Fighter) owner() Hero {
	if f.second {
		return Riva
	}
	return Tau
}

// swap brings the other bar to the front. The moves in a row are counted for both together.
func (f *Fighter) swap() {
	b, basic := &f.Duet.back, &f.Chains[0]
	b.bar.Counter = f.Bar.Counter
	f.Bar, b.bar = b.bar, f.Bar
	f.charging, b.charging = b.charging, f.charging
	f.held, b.held = b.held, f.held
	f.begun, b.begun = b.begun, f.begun
	basic.Stage, b.stage = b.stage, basic.Stage
	basic.left, b.closes = b.closes, basic.left
	f.second = !f.second
}

// each does something for both bars.
func (f *Fighter) each(do func()) {
	do()
	f.swap()
	do()
	f.swap()
}

// bring takes the bar of one of the two to the front.
func (f *Fighter) bring(hers bool) {
	if f.Duet != nil && f.second != hers {
		f.swap()
	}
}

// loadsSkill reports whether something that somebody has pressed is in the bar.
func (f *Fighter) loadsSkill() bool { return f.Bar.Move != nil && !f.Strikes() }

// settle leaves the bar in front that has a pressed skill, or the one of who is at the ring.
func (f *Fighter) settle() {
	if f.Duet == nil || f.loadsSkill() {
		return
	}
	if b := &f.Duet.back; b.bar.Move != nil && (b.charging != 0 || f.Inside == f.owner()) {
		f.swap()
	}
}

// part ends it once the time is up and one of the two has nothing in the bar any more. What
// the other one loads still lands.
func (f *Fighter) part() {
	d := f.Duet
	if d == nil || d.left > 0 || f.Bar.Move != nil && d.back.bar.Move != nil {
		return
	}
	if f.Bar.Move == nil {
		f.swap()
	}
	f.Duet = nil
}

// goOnBoth is goOn for both. Whoever is not at the ring has no basic attack.
func (f *Fighter) goOnBoth(foe *Fighter) {
	f.each(func() {
		switch away := f.Inside == f.owner(); {
		case away && f.Strikes():
			f.held, f.Bar.Move, f.Bar.Charged = f.Bar.Charged, nil, 0
		case !away && f.Duet.left > 0:
			f.goOnAlone(foe)
		}
	})
	f.settle()
}

// loadBoth fills the bar behind, and lets the time run out.
func (f *Fighter) loadBoth(dt, d time.Duration, foe *Fighter) {
	if f.Alive() && foe.Alive() {
		f.swap()
		f.load(d, foe)
		f.swap()
	}
	if !f.Polite {
		f.Duet.left = max(f.Duet.left-dt, 0)
	}
	f.settle()
	f.part()
}

// backIsNext reports whether the move in the bar behind lands before the one in front.
func (f *Fighter) backIsNext() bool {
	a, b := &f.Bar, &f.Duet.back.bar
	if a.Move == nil || b.Move == nil {
		return b.Move != nil
	}
	return (b.Time-b.Charged)*f.speed(a.Move) < (a.Time-a.Charged)*f.speed(b.Move)
}

// barOf is the bar in which skill i loads, and what is in there now.
func (f *Fighter) barOf(i int) (*Bar, int) {
	if d := f.Duet; d != nil && i > 0 && Pieces[i].Hers != f.second {
		return &d.back.bar, d.back.charging
	}
	return &f.Bar, f.charging
}

// promised is the energy that the other one needs for the move that already loads, so that
// both cannot spend it.
func (f *Fighter) promised(i int) int {
	if f.Duet == nil || i == 0 {
		return 0
	}
	m := f.Duet.back.bar.Move
	if bar, _ := f.barOf(i); bar != &f.Bar {
		m = f.Bar.Move
	}
	if m == nil {
		return 0
	}
	return min(max(-f.Price(m), 0), f.Energy)
}

// charges reports whether skill i is in the bar behind.
func (d *Duet) charges(i int) bool {
	return d != nil && d.back.bar.Move != nil && d.back.charging == i
}

// interrupt breaks the move in the bar behind as well.
func (d *Duet) interrupt() {
	if d != nil {
		d.back.bar.interrupt()
	}
}

// rest empties the bar behind between two fights.
func (d *Duet) rest() {
	if d != nil {
		d.back = lane{bar: Bar{Bonus: d.back.bar.Bonus}}
	}
}
