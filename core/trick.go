package core

import (
	"maps"
	"math/rand/v2"
	"time"
)

// Trick is the rule of one boss (EnemyKind.trick) or of a whole place (Area.Trick). Each is
// a type with a file of its own that embeds noTrick and has only the methods it needs. The
// state it shows on the screen lies in exported fields, see tricks in trick.go of the
// interface. A new one exists for every fight.
type Trick interface {
	// Pass lets time go by, before the foe does anything. It reports whether the foe does
	// nothing at all for now.
	Pass(b *Bout) (idle bool)
	// Feel is told of every move of the heroes that did not miss.
	Feel(b *Bout, m Blow)
	// Struck is told of every move of the foe that did not miss.
	Struck(b *Bout, m Blow)
	// Catch takes damage in place of the foe and returns how much.
	Catch(damage int) int
	// Edges are what it changes for both sides right now.
	Edges() Edges
}

// Edges are percents that come on top, 0 if nothing changes.
type Edges struct {
	FoeSpeed, FoeForce, HeroSpeed, HeroForce int
	Taken                                    int // damage that the foe takes
}

// noTrick has every method and does nothing.
type noTrick struct{}

func (noTrick) Pass(*Bout) bool    { return false }
func (noTrick) Feel(*Bout, Blow)   {}
func (noTrick) Struck(*Bout, Blow) {}
func (noTrick) Catch(int) int      { return 0 }
func (noTrick) Edges() Edges       { return Edges{} }

// Bout is the fight as a trick sees it.
type Bout struct {
	Foe    *Enemy
	Heroes *Fighter
	Dt     time.Duration // since the last frame, 0 in Feel and Struck
	Rng    *rand.Rand    // only in Pass
}

// Blow is a move that landed.
type Blow struct {
	Index   int // of its skill
	Move    *Move
	Pressed bool // somebody chose it: false for every hit of the basic attack, however it ended
	Early   bool // a perfect finish
	Damage  int
	Stopped bool // it interrupted a move, which is Foe.Lost.Move
	Hers    bool // Riva has made it
}

// Costly reports whether it cost energy.
func (m Blow) Costly() bool { return m.Move.Energy < 0 }

// Say shows a line above the foe, once in every fight.
func (b *Bout) Say(line string) { b.Foe.remark(line) }

// Count adds one to what the player did, for challenges and requests, see counted. The key
// is saved: never rename it.
func (b *Bout) Count(key string) { b.Heroes.Deeds.count(key) }

// Halved reports whether the foe has lost half of its HP.
func (b *Bout) Halved() bool { return b.Foe.halved() }

// Loads is what the foe loads, nil if it does nothing.
func (b *Bout) Loads() *Move { return b.Foe.Bar.Move }

// Empty stops what the foe loads. It begins again after its usual pause.
func (b *Bout) Empty() { b.Foe.drowse() }

// Keep lets the foe not fall below so many percent of its HP, 0 lets it fall.
func (b *Bout) Keep(percent int) { b.Foe.floor = b.Foe.MaxHP * percent / 100 }

// EveryTrick is one of each, for a look at all of them.
func EveryTrick() (all []Trick) {
	for _, a := range Areas {
		for _, make := range []func() Trick{a.Trick, a.Boss.trick} {
			if make != nil {
				all = append(all, make())
			}
		}
	}
	return all
}

// play lets time pass for all tricks.
func (e *Enemy) play(dt time.Duration, hero *Fighter, rng *rand.Rand) (idle bool) {
	b := Bout{e, hero, dt, rng}
	for _, t := range e.Tricks {
		idle = t.Pass(&b) || idle
	}
	return idle
}

// catch lets the tricks take damage in place of the fighter.
func (f *Fighter) catch(damage int) int {
	caught := 0
	for _, t := range f.Tricks {
		caught += t.Catch(damage - caught)
	}
	return caught
}

// feel tells the tricks of a foe what has landed since the last frame.
func (e *Enemy) feel(hero *Fighter) {
	b := Bout{Foe: e, Heroes: hero}
	theirs, own := hero.blows, e.blows
	hero.blows, e.blows = nil, nil
	for _, t := range e.Tricks {
		for _, m := range theirs {
			t.Feel(&b, m)
		}
		for _, m := range own {
			t.Struck(&b, m)
		}
	}
}

// The four numbers that a move asks for: that of the foe if the fighter has tricks, that of
// the heroes if it fights somebody who has.
func foeSpeed(e Edges) int  { return e.FoeSpeed }
func foeForce(e Edges) int  { return e.FoeForce }
func heroSpeed(e Edges) int { return e.HeroSpeed }
func heroForce(e Edges) int { return e.HeroForce + e.Taken }

func (f *Fighter) edge(own, theirs func(Edges) int) (percent int) {
	for _, t := range f.Tricks {
		percent += own(t.Edges())
	}
	for _, t := range f.against {
		percent += theirs(t.Edges())
	}
	return max(percent, -90)
}

// tally moves what the tricks have counted since the last frame into the profile, nil if
// that is nothing.
func (r *Run) tally() *map[string]int {
	var fresh map[string]int
	for key, n := range r.Hero.Deeds.Counts {
		if more := n - r.counts[key]; more > 0 {
			if fresh == nil {
				fresh = map[string]int{}
			}
			fresh[key] = more
			r.game.Profile.Counts[key] += more
		}
	}
	if fresh == nil {
		return nil
	}
	r.counts = maps.Clone(r.Hero.Deeds.Counts)
	return &fresh
}

// counted is the goal of a challenge: a trick has counted key so often, over all runs.
func counted(key string, n int, text string) Goal {
	return Goal{text, func(r *Run) bool { return r.game.Profile.Counts[key] >= n }, noStatus}
}

// countedOnce is the same within one run.
func countedOnce(key string, n int, text string) Goal {
	return Goal{text, func(r *Run) bool { return r.Hero.Deeds.Counts[key] >= n }, noStatus}
}

// countUp is a request for what a trick counts. what names the things for the map.
func countUp(key string, n int, area, text, what string) Task {
	return Task{text, n, what, area, func(d deed) int {
		if d.counted == nil {
			return 0
		}
		return (*d.counted)[key]
	}}
}

// Turns is a clock for whatever changes from one side to the other and back.
type Turns struct {
	Every time.Duration
	Clock time.Duration // on this side
	Other bool          // it is the other side now
}

// Pass lets time go by and reports whether the side has just changed.
func (t *Turns) Pass(dt time.Duration) (changed bool) {
	if t.Clock += dt; t.Clock < t.Every {
		return false
	}
	t.Clock, t.Other = 0, !t.Other
	return true
}

// Left is how long this side still lasts.
func (t *Turns) Left() time.Duration { return t.Every - t.Clock }

// Pause is a time that runs out, for a foe that stands still or a rule that sleeps.
type Pause time.Duration

// Pass lets time go by and reports whether it still lasts.
func (r *Pause) Pass(dt time.Duration) bool {
	*r = max(*r-Pause(dt), 0)
	return *r > 0
}
