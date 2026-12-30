package core

import (
	"slices"
	"time"
)

// Rule is what the bailiffs stamp on the floor of the ring. It holds for both fighters
// until the ink is dry or the hero objects.
type Rule int

const (
	SmallSteps Rule = iota // big moves deal half damage
	NoRepeats              // the same skill twice in a row deals half damage
	PleaseWait             // whatever costs energy costs one more
	ruleCount
)

// Name is what stands on the stamp.
func (r Rule) Name() string { return ruleTexts[r].name }

// Stamp is one rule on the floor.
type Stamp struct {
	Rule  Rule
	Empty bool // there was no ink left, so it changes nothing
	Left  time.Duration
	Age   time.Duration
	lasts time.Duration
}

// Share is how much of the ink is still wet, from 1 to 0.
func (s *Stamp) Share() float32 { return float32(s.Left) / float32(s.lasts) }

// Stamps are the rules of one fight. Both fighters share them, and with every foe they
// start again. The clock runs only while somebody fights.
type Stamps struct {
	Active   []Stamp       // the oldest first
	Objected time.Duration // time left to show that the last objection was heard
	Lifted   Rule          // by it

	plan   stampPlan
	next   time.Duration // until the next one falls
	turn   int           // which rule that is
	both   bool          // two of them fall at once
	dry    bool          // the ink is used up
	fallen int           // so many so far
}

// stampPlan is who stamps what how often.
type stampPlan struct {
	rules       []Rule
	lasts, rest time.Duration
	big         bool // it also falls as soon as the hero loads a big move
}

func newStamps(p stampPlan) *Stamps { return &Stamps{plan: p, next: stampFirst} }

// pass lets time go by. It reports whether a stamp fell just now.
func (s *Stamps) pass(dt time.Duration, hero *Fighter) bool {
	s.Objected = max(s.Objected-dt, 0)
	if len(s.Active) > 0 {
		for i := range s.Active {
			s.Active[i].Left -= dt
			s.Active[i].Age += dt
		}
		s.Active = slices.DeleteFunc(s.Active, func(a Stamp) bool { return a.Left <= 0 })
		return false
	}
	if s.next -= dt; s.next > 0 && !(s.plan.big && s.fallen > 0 && hero.Swings()) {
		return false
	}
	n := 1
	if s.both {
		n = 2
	}
	for range n {
		s.Active = append(s.Active, Stamp{Rule: s.plan.rules[s.turn%len(s.plan.rules)], Empty: s.dry, Left: s.plan.lasts, lasts: s.plan.lasts})
		s.turn++
	}
	s.next = s.plan.rest
	s.fallen++
	return true
}

// ruled reports whether r holds in the fight now.
func (f *Fighter) ruled(r Rule) bool {
	return f.Stamps != nil && slices.ContainsFunc(f.Stamps.Active, func(s Stamp) bool { return s.Rule == r && !s.Empty })
}

// Price is the energy that m gives, or what it costs now if it is negative.
func (f *Fighter) Price(m *Move) int {
	if m.Energy < 0 && slices.ContainsFunc(f.Chains, func(c Chain) bool { return c.Free && c.Skill == m.Skill }) {
		return 0
	}
	if m.Energy >= 0 {
		return m.Energy
	}
	price := m.Energy
	if f.ruled(PleaseWait) {
		price -= waitCosts
	}
	for i := range f.Chains {
		if c := &f.Chains[i]; c.Extra > 0 && c.Skill == m.Skill {
			price = min(max(price-c.Extra, -MaxEnergy), price)
		}
	}
	return price
}

// stamped is the share of its damage that a move keeps under the rules, in percent.
func (f *Fighter) stamped(m *Move, repeated bool) int {
	share := 100
	if m.Big && f.ruled(SmallSteps) {
		share = share * stampHalves / 100
	}
	if repeated && f.ruled(NoRepeats) {
		share = share * stampHalves / 100
	}
	return share
}

// object lifts the oldest rule, because the hero finished a move early that costs
// energy. The move itself still had to follow it.
func (f *Fighter) object(m *Move) {
	s := f.Stamps
	if s == nil || m.Energy >= 0 {
		return
	}
	i := slices.IndexFunc(s.Active, func(a Stamp) bool { return !a.Empty })
	if i < 0 {
		return
	}
	s.Lifted, s.Objected = s.Active[i].Rule, ObjectionShown
	s.Active = slices.Delete(s.Active, i, i+1)
	f.Deeds.Objections++
}

// repeats reports whether chain i goes on with the skill that landed last. A combo is
// one move, so only its first stage decides, and that counts for all of it.
func (f *Fighter) repeats(chain Chain) bool {
	if chain.Stage > 0 && !(chain.Skill.Hold && f.before == chain.Skill && f.Last.Move == chain.Next()) {
		return chain.repeated
	}
	return f.before == chain.Skill
}

// wouldRepeat is the same for skill i if it is pressed now. A move that this finishes
// early counts already.
func (f *Fighter) wouldRepeat(i int) bool {
	_, chain := f.Ahead(i)
	switch {
	case !f.finishes(i) || f.Strikes(): // the basic attack is no skill between two others
		return f.repeats(chain)
	case i != f.charging:
		return chain.Stage > 0 && chain.repeated
	}
	return chain.Stage == 0 || f.repeats(f.Chains[i])
}

// Rules are those that hold for skill i if it is pressed now, for the signs on its
// button.
func (f *Fighter) Rules(i int) []Rule {
	if f.Stamps == nil {
		return nil
	}
	var all []Rule
	_, chain := f.Ahead(i)
	repeated := f.wouldRepeat(i)
	m := chain.Next()
	hits := slices.ContainsFunc(m.Effects, func(e Effect) bool { return e.Do == doDamage })
	for r := range ruleCount {
		if f.ruled(r) && (r == SmallSteps && m.Big && hits || r == NoRepeats && repeated && hits || r == PleaseWait && m.Energy < 0) {
			all = append(all, r)
		}
	}
	return all
}

// stretch lets a foe switch between long and short. Long it hits harder, short it is
// harder to hurt.
func (e *Enemy) stretch(dt time.Duration) {
	if e.Form == 0 {
		return
	}
	if e.halved() {
		e.remark(textShorter)
	}
	if e.formLeft -= dt; e.formLeft > 0 {
		return
	}
	e.Form, e.formLeft = -e.Form, stretchLasts
	if e.halved() {
		e.formLeft = stretchLasts / 2
	}
}

// Cabinet is where a foe files what is wrong with it. While it is open every hit goes in
// deeper, and when it falls over everything comes back at once.
type Cabinet struct {
	Open  time.Duration // for so long
	Fell  bool
	shut  time.Duration // until it may open again
	filed [statusCount]int
}

// file puts the debuffs of a foe into its cabinet, or opens it just to look.
func (e *Enemy) file(dt time.Duration, hero *Fighter) {
	c := e.Cabinet
	if c == nil || c.Fell {
		return
	}
	if e.halved() {
		c.Fell, c.Open = true, 0
		e.remark(textCabinet)
		as := *hero
		as.Pace = 0 // what lies in it has its time already
		for s, n := range c.filed {
			if n > 0 {
				e.give(Status(s), n, &as)
			}
		}
		return
	}
	if c.Open > 0 {
		if c.Open = max(c.Open-dt, 0); c.Open == 0 {
			c.shut = cabinetShut
		}
		return
	}
	c.shut -= dt
	ill := slices.ContainsFunc(cleanseOrder, func(s Status) bool { return e.Has(s) > 0 })
	if c.shut > 0 && !(ill && c.shut < cabinetShut-cabinetLeast) {
		return
	}
	for _, s := range cleanseOrder {
		c.filed[s] = min(c.filed[s]+e.Has(s), statusRules[s].most)
		e.drop(s)
	}
	c.Open = cabinetOpen
}

// inspect is what the one with all three rules does as it gets weaker: first two of
// them at once, and in the end there is no ink left.
func (e *Enemy) inspect() {
	s := e.Stamps
	if !e.inspects || s == nil {
		return
	}
	switch {
	case e.HP*3 < e.MaxHP:
		if !s.dry && len(s.Active) == 0 {
			s.dry, s.both = true, false
		}
	case e.HP*3 < e.MaxHP*2 && !s.both:
		s.both = true
		e.remark(textTwoRules)
	}
}

// cost is the energy that s needs from its start under the rules of now.
func (f *Fighter) cost(s *Skill) int {
	sum := 0
	for i := range s.Stages {
		sum += f.Price(&s.Stages[i])
	}
	return max(-sum, 0)
}

// Hides reports whether one cannot see what the enemy loads.
func (e *Enemy) Hides() bool { return e.mimics && e.halved() }

// lay prepares the floor for the next foe.
func (r *Run) lay() {
	p := r.Enemy.stamps
	if len(p.rules) == 0 {
		p.rules, p.lasts, p.rest = r.Area.Rules, stampLasts, stampRest
	}
	r.Stamps = nil
	if len(p.rules) > 0 {
		r.Stamps = newStamps(p)
	}
	r.Hero.Stamps, r.Enemy.Stamps = r.Stamps, r.Stamps
}

// stamp lets the ink dry. The first rules come with a word about how to object, until the
// first objection.
func (r *Run) stamp(dt time.Duration) {
	s := r.Stamps
	if s == nil || !s.pass(dt, &r.Hero) {
		return
	}
	switch {
	case s.dry:
		r.Enemy.remark(textDry)
	case r.Enemy.inspects:
		r.Enemy.remark(textHouseRules)
	case r.Stage == 1 && r.Hero.Deeds.Objections == 0 && !r.game.Profile.beaten(r.Area.ID):
		r.say(textObject)
	}
}
