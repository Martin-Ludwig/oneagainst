package core

import (
	"fmt"
	"slices"
	"time"
)

// The effects of the fights come one after the other. The boss of an area may teach
// one when it is beaten for the first time. Until then no skill of the hero has it:
// some skills sleep and do only the rest of what they can, all others wait. The foes
// of an area know the effect that is taught there, and otherwise as much as the hero.

// teachers are all places where a boss can teach something, which is every place there
// is. What runs in every frame looks here, since Places makes a new list. It is filled by
// init, because the achievements of the worlds count skills and so depend on it.
var teachers []Area

func init() {
	teachers = Places()
	lookUp()
}

// lore is which statuses somebody knows.
type lore [statusCount]bool

// knowing is the lore of whoever beat those bosses among areas that beaten says yes to.
func knowing(areas []Area, beaten func(area string) bool) lore {
	var l lore
	for _, s := range firstEffects {
		l[s] = true
	}
	for i := range areas {
		if a := &areas[i]; a.Teaches != noStatus && beaten(a.ID) {
			l[a.Teaches] = true
		}
	}
	l[noStatus] = true // whatever has no status is no secret
	return l
}

// lore is what the player has learned. Nothing is saved for it, because the
// challenges say the same.
func (p *Profile) lore() lore { return knowing(teachers, p.beaten) }

// someday is what can be learned in the game as it is now. The other effects wait
// for areas still to come.
func someday() lore { return knowing(teachers, anywhere) }

func anywhere(string) bool { return true }

// lore is what can be learned up to the finale of the world. Skills with effects of
// later worlds do not count for it, so a world that is complete stays complete.
func (w *World) lore() lore {
	all := w.places()
	last := slices.IndexFunc(teachers, func(a Area) bool { return a.ID == all[len(all)-1].ID })
	return knowing(teachers[:last+1], anywhere)
}

func (l lore) knows(e Effect) bool { return l[e.Status] && (e.Per == nil || l[e.Per.Status]) }

func (l lore) all(effects []Effect) bool {
	return !slices.ContainsFunc(effects, func(e Effect) bool { return !l.knows(e) })
}

func (l lore) may(c *Condition) bool { return c == nil || l[c.Status] }

// some returns the effects that are known. What counts the stacks of an unknown
// status does without them.
func (l lore) some(effects []Effect) []Effect {
	var out []Effect
	for _, e := range effects {
		if !l[e.Status] {
			continue
		}
		if e.Per != nil && !l[e.Per.Status] {
			if e.Per = nil; e.Amount == 0 {
				continue
			}
		}
		out = append(out, e)
	}
	return out
}

// missing are the statuses that the moves of s need and l does not have. A
// follow-up, a link, a passive or a lasting power with them is only left out.
func (s *Skill) missing(l lore) []Status {
	var out []Status
	need := func(st Status) {
		if !l[st] && !slices.Contains(out, st) {
			out = append(out, st)
		}
	}
	effects := func(all []Effect) {
		for _, e := range all {
			need(e.Status)
			if e.Per != nil {
				need(e.Per.Status)
			}
		}
	}
	for _, m := range s.Stages {
		effects(m.Effects)
		for _, b := range m.Bonus {
			need(b.If.Status)
			effects(b.Effects)
		}
	}
	return out
}

// lacks are the missing statuses that s cannot do without.
func (s *Skill) lacks(l lore) []Status {
	return slices.DeleteFunc(s.missing(l), func(st Status) bool { return slices.Contains(sleepers[s.ID].Without, st) })
}

// ready reports whether s is of use with this lore, maybe while a part of it
// sleeps.
func (s *Skill) ready(l lore) bool { return len(s.lacks(l)) == 0 }

// under returns s with only what l knows, s itself if that is all of it.
func (s *Skill) under(l lore) *Skill {
	c, changed := *s, len(s.missing(l)) > 0
	if early := sleepers[s.ID]; changed && early.Text != "" {
		c.Text = heroic(early.Text)
	}
	if p := s.Passive; p != nil && !(l.may(p.If) && l.all(p.Effects)) {
		c.Passive, changed = nil, true
	}
	if p := s.Lasting; p != nil && !(l.may(p.If) && l.all(p.Effects)) {
		c.Lasting, changed = nil, true
	}
	c.Stages = slices.Clone(s.Stages)
	for i := range c.Stages {
		m := &c.Stages[i]
		m.Effects = l.some(m.Effects)
		var bonus []Bonus
		for _, b := range m.Bonus {
			if effects := l.some(b.Effects); l.may(&b.If) && len(effects) > 0 {
				bonus = append(bonus, Bonus{If: b.If, Effects: effects})
			}
		}
		m.Bonus = bonus
		if k := m.Link; k != nil && !(l.may(&k.If) && l.all(k.Effects)) {
			m.Link, changed = nil, true
		}
		if f := m.Follow; f != nil && !(l.may(f.If) && l.all(f.Effects)) {
			m.Follow, changed = nil, true
		}
	}
	if !changed {
		return s
	}
	c.link()
	return &c
}

// know leaves the fighter only what l knows. A skill that does nothing without the
// rest is gone, but never the basic attack.
func (f *Fighter) know(l lore) {
	for i := range f.Chains {
		f.Chains[i].Skill = f.Chains[i].Skill.under(l)
	}
	first := true
	f.Chains = slices.DeleteFunc(f.Chains, func(c Chain) bool {
		basic := first
		first = false
		return !basic && slices.ContainsFunc(c.Skill.Stages, func(m Move) bool { return len(m.Effects) == 0 })
	})
}

// View is s as the player can use it now, or with all that can be learned if it still
// waits.
func (p *Profile) View(s *Skill) *Skill {
	for _, l := range []lore{p.lore(), someday()} {
		if s.ready(l) {
			return p.poured(p.Upgraded(s).under(l))
		}
	}
	return s
}

// Wakes names the effect that s waits for, nothing if it is of use already.
func (p *Profile) Wakes(s *Skill) string {
	lacks := s.lacks(p.lore())
	if len(lacks) == 0 {
		return ""
	}
	return fmt.Sprintf(textNeedEffect, lacks[0].Name())
}

// Waits reports whether nobody can reach the goal yet, because it is about an
// effect that the player does not know.
func (g Goal) Waits(p *Profile) bool { return !p.lore()[g.needs] }

// learn gives the player the basic skills that are ready. Everybody has them, so
// they are free.
func (p *Profile) learn() {
	l := p.lore()
	for _, id := range slices.Concat(defaultLoadout[:], starterSkills) {
		s := SkillByID(id)
		if p.Owns(id) || !s.ready(l) {
			continue
		}
		p.Skills = append(p.Skills, id)
		if p.Imprints != nil {
			piece := Pieces[PieceFor(s)].ID
			p.Imprints[piece] = append(p.Imprints[piece], id)
		}
	}
}

// Lesson is the screen that explains something new after a boss was beaten for the
// first time: an effect, or that there are gems now.
type Lesson struct {
	ButtonList
	Status Status   // the new effect, none if it is about gems
	Gem    *Gem     // the first one
	Name   string   // of what is new
	Text   string   // what it does
	Skills []*Skill // of the player that can do more now
	Hint   string   // how to get it
	Age    time.Duration
	back   func()
}

// Name is what a status is called.
func (s Status) Name() string { return effectNames[s] }

// showLessons explains what the first victory in an area brings, the effect before
// the gem, and goes on with back.
func (g *Game) showLessons(a Area, back func()) {
	if i := slices.IndexFunc(Gems, func(gem Gem) bool { return gem.After == a.ID }); i >= 0 {
		then := back
		back = func() {
			g.showLesson(&Lesson{Gem: &Gems[i], Name: Gems[i].Stone, Text: textFirstGem, Hint: textGemHint}, then)
		}
	}
	if s := a.Teaches; s != noStatus {
		then := back
		back = func() { g.showLesson(g.effectLesson(s), then) }
	}
	back()
}

func (g *Game) showLesson(l *Lesson, back func()) {
	l.back = back
	l.layout()
	g.Screen = l
}

// effectLesson is about a status the player has just learned.
func (g *Game) effectLesson(s Status) *Lesson {
	now := g.Profile.lore()
	before := now
	before[s] = false
	l := &Lesson{Status: s, Name: s.Name(), Text: effectTexts[s], Hint: textEffectPacks}
	for _, id := range g.Profile.Skills {
		if skill := SkillByID(id); skill.ready(now) && (!skill.ready(before) || skill.under(before) != skill.under(now) && skill.uses(s)) {
			l.Skills = append(l.Skills, skill)
		}
	}
	if len(l.Skills) > 0 {
		l.Hint = textEffectSkills
	}
	return l
}

// uses reports whether anything about s has to do with a status.
func (s *Skill) uses(st Status) bool {
	all := someday()
	for i := range all {
		all[i] = Status(i) != st
	}
	return s.under(all) != s
}

func (l *Lesson) layout() {
	l.Buttons = []Button{{
		Label: textContinue, Area: Rect{452, 388, 184, 88},
		Disabled: l.Age < continueAfter, Do: l.back,
	}}
}

// Update handles one frame: input first, then time passes.
func (l *Lesson) Update(in Input, dt time.Duration) {
	if in.Back && l.Age >= continueAfter {
		l.back()
		return
	}
	l.press(in)
	l.Age += dt
	l.layout()
}
