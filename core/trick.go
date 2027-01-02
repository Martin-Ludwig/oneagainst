package core

import (
	"maps"
	"math/rand/v2"
	"slices"
	"time"
)

// Trick is the rule of one boss (EnemyKind.trick) or of a whole place (Area.Trick). Each is
// a type with a file of its own that embeds noTrick and has only the methods it needs. The
// state it shows on the screen lies in exported fields, see act.go of the interface. That of a
// boss is new for every fight, that of a place stays for a whole run and sees every foe.
type Trick interface {
	// Begin is called when a foe comes in. A place forgets here what does not go on.
	Begin(b *Bout)
	// Misses makes a move of either side miss, before it lands. Such a move costs no energy.
	// It must change nothing.
	Misses(b *Bout, m Blow) bool
	// Weigh is the damage of a whole move of either side, before a shield. It must change
	// nothing, and Coming asks it as well.
	Weigh(b *Bout, m Blow) int
	// Offers are the buttons that take the place of the skills, at most three, usually none.
	// As long as there are any, the fight stands still and nobody can lose HP. Pass goes on.
	// An empty label is no button, the fight only stands still.
	Offers() []string
	// Pressed is told which of them was pressed.
	Pressed(b *Bout, i int)
	// Pass lets time go by, before the foe does anything. It reports whether the foe does
	// nothing at all for now: it begins no move, and one that it loads waits.
	Pass(b *Bout) (idle bool)
	// Won is told that the foe has lost, however that came.
	Won(b *Bout)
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
	Tau, Riva                                int  // speed of the heroes while they load a skill of Tau or of Riva
	Taken                                    int  // damage that the foe takes
	Big                                      int  // damage of big moves, for both sides
	Pressed, Basic                           int  // damage of the heroes with what somebody pressed, and with the basic attack
	Follow                                   int  // what a follow-up of the heroes adds
	Firm                                     bool // nothing interrupts the foe
}

// noTrick has every method and does nothing.
type noTrick struct{}

func (noTrick) Won(*Bout)                 {}
func (noTrick) Begin(*Bout)               {}
func (noTrick) Misses(*Bout, Blow) bool   { return false }
func (noTrick) Weigh(_ *Bout, m Blow) int { return m.Damage }
func (noTrick) Offers() []string          { return nil }
func (noTrick) Pressed(*Bout, int)        {}
func (noTrick) Pass(*Bout) bool           { return false }
func (noTrick) Feel(*Bout, Blow)          {}
func (noTrick) Struck(*Bout, Blow)        {}
func (noTrick) Catch(int) int             { return 0 }
func (noTrick) Edges() Edges              { return Edges{} }

// doubler is a trick under which a move may do everything several times over, 1 if it does not:
// damage, healing and statuses. It is asked for the moves of both and may not change anything.
type doubler interface {
	Times(of *Fighter, m *Move) int
}

// keeper is a rule whose best result stays in the saved game, under a key.
type keeper interface{ best() (key string, n int) }

// Bout is the fight as a trick sees it.
type Bout struct {
	Foe    *Enemy
	Heroes *Fighter
	Dt     time.Duration // since the last frame, 0 in Feel and Struck
	Rng    *rand.Rand    // only in Pass
}

// Blow is a move that landed, or that is about to in Misses and Weigh.
type Blow struct {
	Index   int // of its skill
	Move    *Move
	Pressed bool // somebody chose it: false for every hit of the basic attack, however it ended
	Early   bool // a perfect finish
	Damage  int  // of all its hits
	Raw     int  // the same before any trick has weighed it
	Stopped bool // it interrupted a move, which is Foe.Lost.Move
	Parried bool // a move of the foe of which little was left because of a perfect finish
	Hers    bool // Riva has made it
	Theirs  bool // the foe has made it
	Lent    bool // it landed at once because time was borrowed, see borrow.go
}

// Costly reports whether it cost energy.
func (m Blow) Costly() bool { return m.Move.Energy < 0 }

// Of is the hero whose piece the skill of the move comes from. It is Nobody for a move of the
// foe and for the basic attack, which both share.
func (m Blow) Of() Hero {
	if m.Theirs || !m.Pressed {
		return Nobody
	}
	return heroOf(m.Move.Skill)
}

// Hero is one of the two.
type Hero int

const (
	Nobody Hero = iota
	Tau
	Riva
)

func heroOf(s *Skill) Hero {
	switch i := PieceFor(s); {
	case i <= 0: // the weapon is for both
		return Nobody
	case Pieces[i].Hers:
		return Riva
	}
	return Tau
}

// Loading is the hero who loads a skill, Nobody if that is the basic attack or nothing.
func (b *Bout) Loading() Hero {
	if m := b.Heroes.Bar.Move; m != nil && m.Skill != b.Heroes.Chains[0].Skill {
		return heroOf(m.Skill)
	}
	return Nobody
}

// Harm takes HP from the foe without a move, with a number that is just what it says: neither
// the pace of the heroes nor any trick changes it. A shield still holds it.
func (b *Bout) Harm(hp int) { b.Foe.hurt(hp, 1) }

// Strike hits the heroes without the bar of the foe, for a second arm or a tail: nothing
// interrupts or parries it. damage is the number of the data, so the strength of the foe, all
// tricks and a shield count as for any of its moves.
func (b *Bout) Strike(damage int) {
	m := Blow{Move: &Move{Time: time.Second}, Theirs: true, Raw: int(float64(damage)*b.Foe.factor(b.Heroes) + 0.5)}
	m.Damage = m.Raw
	b.Heroes.hurt(b.Foe.weighed(m, b.Heroes), 1)
}

// Halt lets the bar of the heroes stand still for so long. What it loads goes on afterwards.
// For the foe that is what Pass reports.
func (b *Bout) Halt(d time.Duration) { b.Heroes.Halt = max(b.Heroes.Halt, d) }

// Say shows lines above the foe, each once in every fight, one after the other.
func (b *Bout) Say(lines ...string) {
	for _, line := range lines {
		b.Foe.says(line)
	}
}

// Count adds one to what the player did, for challenges and requests, see counted. The key
// is saved: never rename it.
func (b *Bout) Count(key string) { b.Heroes.Deeds.count(key) }

// Halved reports whether the foe has lost half of its HP.
func (b *Bout) Halved() bool { return b.Foe.halved() }

// Loads is what the foe loads, nil if it does nothing.
func (b *Bout) Loads() *Move { return b.Foe.Bar.Move }

// Next is what the foe loads, or what it will do after its pause. Only Pass may ask.
func (b *Bout) Next() *Move {
	if m := b.Loads(); m != nil {
		return m
	}
	i := b.Foe.choose(b.Heroes, b.Rng)
	if i > 0 && b.Foe.Chains[i].Stage == 0 {
		b.Foe.plan = i // it sticks to it
	}
	return b.Foe.Chains[i].Next()
}

// Coming is the damage that the move in the bar of the foe would do if it landed now, after
// all tricks and before a shield. It is 0 if the foe does nothing.
func (b *Bout) Coming() int {
	if b.Loads() == nil {
		return 0
	}
	return b.Foe.foresee(b.Heroes)
}

// Easy reports whether the player has chosen the gentle difficulty.
func (b *Bout) Easy() bool { return b.Foe.easy }

// Empty stops what the foe loads. It begins again after its usual pause.
func (b *Bout) Empty() { b.Foe.drowse() }

// Once shows a line only once in a saved game, and reports whether that was now. It opens the
// page of the guide with this key, see lesser. The key is saved: never rename it.
func (b *Bout) Once(key, line string) bool { return b.Foe.tells(key, line) }

// Boss reports whether the foe is the boss.
func (b *Bout) Boss() bool { return b.Foe.Boss }

// Win ends the fight in this frame although the foe still stands.
func (b *Bout) Win() { b.Foe.yields = true }

// Skill is a button of the heroes, 0 is the basic attack. Free makes its next use cost
// nothing, Rests keeps it from being used until the trick lets go of it, Extra makes it cost
// more until the trick sets it back.
func (b *Bout) Skill(i int) *Chain { return &b.Heroes.Chains[i] }

// Keep lets the foe not fall below so many percent of its HP, 0 lets it fall.
func (b *Bout) Keep(percent int) { b.Foe.floor = b.Foe.MaxHP * percent / 100 }

// EveryTrick is one of each, for a look at all of them.
func EveryTrick() (all []Trick) {
	all = append(all, newPinch(), newPocket(&smalls[0]), newAtOnce(&Profile{}), &Meal{Dish: &dishes[0]})
	for _, a := range Places() {
		for _, make := range append([]func() Trick{a.Trick, a.Boss.trick}, a.Also...) {
			if make != nil {
				all = append(all, make())
			}
		}
	}
	return all
}

// tricks are new ones of a place, for a run.
func (a Area) tricks() []Trick {
	all := []Trick{}
	if a.Trick != nil {
		all = append(all, a.Trick())
	}
	for _, make := range a.Also {
		all = append(all, make())
	}
	return all
}

// play lets time pass for all tricks.
func (e *Enemy) play(dt time.Duration, hero *Fighter, rng *rand.Rand) (idle bool) {
	b := Bout{e, hero, dt, rng}
	for _, t := range e.Tricks {
		idle = t.Pass(&b) || idle
	}
	if idle {
		e.Halt = max(e.Halt, dt)
	}
	e.speak(dt)
	return idle
}

// rules are the tricks of the fight, asked from either side, and that fight.
func (f *Fighter) rules(foe *Fighter) ([]Trick, *Bout) {
	if len(f.Tricks) > 0 {
		return f.Tricks, &Bout{Foe: f.asEnemy, Heroes: foe}
	}
	return f.against, &Bout{Foe: foe.asEnemy, Heroes: f}
}

// slips reports whether a trick makes the move miss.
func (f *Fighter) slips(m Blow, foe *Fighter) bool {
	tricks, b := f.rules(foe)
	return slices.ContainsFunc(tricks, func(t Trick) bool { return t.Misses(b, m) })
}

// weighed is the damage of a move after all tricks.
func (f *Fighter) weighed(m Blow, foe *Fighter) int {
	tricks, b := f.rules(foe)
	for _, t := range tricks {
		e, more := t.Edges(), 0
		if m.Move.Big {
			more = e.Big
		}
		switch {
		case m.Theirs:
		case m.Pressed:
			more += e.Pressed
		default:
			more += e.Basic
		}
		m.Damage = max(t.Weigh(b, m), 0) * max(100+more, 0) / 100
	}
	return m.Damage
}

// foresee is the damage of the move in the bar, reckoned the way land does it for a foe.
func (f *Fighter) foresee(foe *Fighter) int {
	m := f.Bar.Move
	factor := f.factor(foe) * f.force(m)
	if m.Big && f.low() {
		factor = factor * (100 + tideHeavy) / 100
	}
	blow := Blow{Index: f.charging, Move: m, Pressed: true, Theirs: true, Raw: raw(f.read(m, foe, false), factor)}
	blow.Damage = blow.Raw
	return f.weighed(blow, foe)
}

// offers are the buttons of a trick in place of the skills, and what they do.
func (r *Run) offers() (all []Button) {
	for _, t := range r.Enemy.Tricks {
		list := t.Offers()
		for i, label := range list {
			w := (BellArea.W - 12*int32(len(list)-1)) / int32(len(list))
			all = append(all, Button{Label: label, Area: Rect{BellArea.X + int32(i)*(w+12), BellArea.Y, w, BellArea.H}, Disabled: label == "", Do: func() {
				t.Pressed(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, i)
			}})
		}
	}
	return all
}

// Offered is how many of the buttons, from the first one on, a trick puts in place of the skills.
func (r *Run) Offered() int { return len(r.offers()) }

// fallen tells the tricks that the foe has lost.
func (r *Run) fallen() {
	for _, t := range r.Enemy.Tricks {
		t.Won(&Bout{Foe: &r.Enemy, Heroes: &r.Hero, Rng: r.game.rng})
		if t, ok := t.(keeper); ok {
			key, n := t.best()
			r.game.Profile.Counts[key] = max(r.game.Profile.Counts[key], n)
		}
	}
}

// wait lets only the tricks go on, while they have an offer.
func (r *Run) wait(dt time.Duration) {
	r.Enemy.calm()
	r.Enemy.play(dt, &r.Hero, r.game.rng)
	if line := r.Enemy.line; line != "" {
		r.say(line)
		r.Enemy.line = ""
	}
	r.Hero.recover(dt)
	r.Enemy.recover(dt)
	if r.Enemy.yields {
		r.fallen()
		r.cleared()
		r.watch(true)
		return
	}
	r.watch(false)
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

// The numbers that a move asks for: that of the foe if the fighter has tricks, that of
// the heroes if it fights somebody who has.
func foeSpeed(e Edges) int  { return e.FoeSpeed }
func foeForce(e Edges) int  { return e.FoeForce }
func heroSpeed(e Edges) int { return e.HeroSpeed }
func heroForce(e Edges) int { return e.HeroForce + e.Taken }

// speedOf is heroSpeed with what only one of the two feels.
func (f *Fighter) speedOf(m *Move) func(Edges) int {
	if m == nil || m.Skill == nil || m.Skill.Slot == Auto {
		return heroSpeed
	}
	switch heroOf(m.Skill) {
	case Tau:
		return func(e Edges) int { return e.HeroSpeed + e.Tau }
	case Riva:
		return func(e Edges) int { return e.HeroSpeed + e.Riva }
	}
	return heroSpeed
}

func noEdge(Edges) int { return 0 }

func (f *Fighter) edge(own, theirs func(Edges) int) (percent int) {
	for _, t := range f.Tricks {
		percent += own(t.Edges())
	}
	for _, t := range f.against {
		percent += theirs(t.Edges())
	}
	return max(percent, -90)
}

// unshaken reports whether a trick keeps the foe from being interrupted.
func (f *Fighter) unshaken() bool {
	return slices.ContainsFunc(f.Tricks, func(t Trick) bool { return t.Edges().Firm })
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
	return Goal{Text: text, reached: func(r *Run) bool { return r.game.Profile.Counts[key] >= n }, tally: func(p *Profile) int { return p.Counts[key] }, need: n}
}

// countedOnce is the same within one run.
func countedOnce(key string, n int, text string) Goal {
	return Goal{Text: text, reached: func(r *Run) bool { return r.Hero.Deeds.Counts[key] >= n }}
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
