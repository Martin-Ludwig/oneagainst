package core

import "time"

// The rules of the bosses of Nestborough. Their numbers are in content_bill.go, the price
// tags are in tags.go.

// Takes is what the Repossessor bows to.
type Takes int

const (
	TakesNothing Takes = iota // he has not bowed yet, or has let go
	TakesCard
	TakesEnergy
	TakesShield
	TakesSpoon // there is nothing to take
)

// Repossessor bows to what he wants, and takes it a moment later unless a costly hit comes first.
type Repossessor struct {
	noTrick
	Wants  Takes
	Bow    Pause         // left until he takes it, 0 if he does not bow
	Spoons int           // picked up in this fight
	Hat    bool          // he wears the hat of Tau
	HatFor time.Duration // so long

	wait time.Duration // since the last bow
}

func newRepossessor() Trick { return &Repossessor{} }

func (r *Repossessor) Pass(b *Bout) bool {
	if b.Halved() {
		r.Hat = true
		b.Say(textSuitsMe)
	}
	if r.Hat {
		r.HatFor += b.Dt
	}
	if r.Bow > 0 && !r.Bow.Pass(b.Dt) {
		r.take(b)
	}
	if r.wait += b.Dt; r.wait >= bowsEvery {
		r.wait -= bowsEvery
		r.bow(b)
	}
	return false
}

// WearsHat reports whether Tau wears the hat that the Repossessor takes.
func (r *Run) WearsHat() bool {
	his, _ := r.game.Profile.Outfits()
	return his == "hero_hat"
}

// Since is how long ago he took what he had bowed to, false if he has not.
func (r *Repossessor) Since() (time.Duration, bool) {
	return r.wait - BowsFor, r.Wants != TakesNothing && r.Bow == 0
}

func (r *Repossessor) bow(b *Bout) {
	r.Bow = Pause(BowsFor)
	switch p := pinchOf(b); {
	case p != nil && p.Card != nil:
		r.Wants = TakesCard
	case b.Heroes.Energy > 0:
		r.Wants = TakesEnergy
	case b.Heroes.Has(Shield) > 0:
		r.Wants = TakesShield
	default:
		r.Wants = TakesSpoon
	}
}

// take takes what he has bowed to, as far as it is still there.
func (r *Repossessor) take(b *Bout) {
	switch r.Wants {
	case TakesCard:
		if p := pinchOf(b); p != nil {
			p.Card = nil
		}
	case TakesEnergy:
		b.Heroes.Energy = max(b.Heroes.Energy-takesMost, 0)
	case TakesShield:
		b.Heroes.drop(Shield)
	case TakesSpoon:
		r.Spoons++
	}
}

func (r *Repossessor) Feel(_ *Bout, m Blow) {
	if r.Bow > 0 && m.Pressed && m.Costly() && m.Damage > 0 {
		r.Wants, r.Bow = TakesNothing, 0
	}
}

// UncleCarat shines, so costly skills do less, until enough skills have made him dull.
type UncleCarat struct {
	noTrick
	Points int   // towards dull, while he shines
	Dull   Pause // left in which everything hits him harder
	Polish Pause // left until he shines again
}

func newUncleCarat() Trick { return &UncleCarat{} }

// Shines reports whether costly skills do less.
func (u *UncleCarat) Shines() bool { return u.Dull == 0 && u.Polish == 0 }

func (u *UncleCarat) Pass(b *Bout) bool {
	if b.Halved() {
		b.Say(textAnotherNinety)
	}
	switch {
	case u.Dull > 0:
		if !u.Dull.Pass(b.Dt) {
			u.Polish = Pause(PolishFor)
		}
	default:
		u.Polish.Pass(b.Dt)
	}
	return false
}

func (u *UncleCarat) Weigh(_ *Bout, m Blow) int {
	if u.Shines() && !m.Theirs && m.Pressed && m.Costly() {
		return m.Damage * shinyTakes / 100
	}
	return m.Damage
}

func (u *UncleCarat) Feel(b *Bout, m Blow) {
	if u.Shines() && m.Pressed && m.Costly() && m.Damage > 0 {
		b.Say(textFreshlyPolished)
	}
	switch {
	case !m.Pressed || u.Dull > 0:
		return
	case u.Polish > 0:
		if m.Damage > 0 {
			u.dull()
		}
		return
	case m.Costly():
		u.Points += 2
	default:
		u.Points++
	}
	if u.Points >= DullNeeds {
		u.dull()
	}
}

func (u *UncleCarat) dull() { u.Points, u.Dull, u.Polish = 0, Pause(DullFor), 0 }

func (u *UncleCarat) Edges() Edges {
	if u.Dull > 0 {
		return Edges{Taken: dullMore}
	}
	return Edges{}
}

// LongArm has three parts: price tags, then a chain that the friends pull at, then no chain.
type LongArm struct {
	noTrick
	Part  int   // 1 to 3
	Still Pause // its bar stands because the ship has jerked down
	Jolts int   // so often it has

	hits int // costly ones since the last jolt for them
}

func newLongArm() Trick { return &LongArm{Part: 1} }

const (
	armSecondPart = 66 // percent of its HP
	armLastPart   = 33
)

func (a *LongArm) Begin(b *Bout) { b.Keep(armSecondPart) }

// turn goes on to the next part once the HP of this one are gone.
func (a *LongArm) turn(b *Bout) {
	switch {
	case a.Part == 1 && b.Foe.HP <= b.Foe.MaxHP*armSecondPart/100:
		a.Part = 2
		b.Keep(armLastPart)
		for _, t := range b.Foe.Tricks {
			if t, ok := t.(tagger); ok {
				t.stopTags()
			}
		}
		b.Say(textGotTheChain)
	case a.Part == 2 && b.Foe.HP <= b.Foe.MaxHP*armLastPart/100:
		a.Part = 3
		b.Keep(0)
	}
}

func (a *LongArm) Pass(b *Bout) bool {
	a.turn(b)
	return a.Still.Pass(b.Dt)
}

func (a *LongArm) Feel(b *Bout, m Blow) {
	if a.Part == 2 && m.Pressed && m.Costly() && m.Damage > 0 {
		if a.hits++; a.hits == JoltNeeds {
			a.hits = 0
			a.jolt(b)
		}
	}
	a.turn(b)
}

// Hits counts the costly hits towards the next jolt.
func (a *LongArm) Hits() int { return a.hits }

func (a *LongArm) robbed(b *Bout, _ *Move) {
	if a.Part == 2 {
		a.jolt(b)
	}
}

func (a *LongArm) jolt(b *Bout) {
	a.Still = Pause(JoltStops)
	a.Jolts++
	b.Say(textTakeAgain)
}

func (a *LongArm) Edges() Edges {
	if a.Part == 3 {
		return Edges{FoeSpeed: armFaster}
	}
	return Edges{}
}
