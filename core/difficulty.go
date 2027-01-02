package core

import "slices"

// Both difficulties have the same foes, skills and rewards. The big moves of the foes are
// heavy: they do much more damage unless the hero finishes a move perfectly while one
// loads. That parries it: little is left of it, and the hero heals a little. On Easy they are
// only a little heavy, on Normal one feels every one of them, and all foes hit harder as well.
// So the game asks the player to watch the foe, and never to hit it for longer.
const (
	Easy   = "easy"
	Normal = "normal"
)

// parryKey is how it is saved that the player has parried once, see Run.drill.
const parryKey = "parried"

// strength is what a difficulty gives the foes, in percent on top of their damage.
type strength struct {
	heavy, heavyAtFirst int // for big moves, the second one in the first area
	power, step         int // for everything, reached in steps from area to area
	later               int // more for every area after laterAfter, because the hero finds better skills and gems
	finale              int // more in a finale, where the hero comes fresh and fights only once
}

// weigh makes a new enemy as strong as the difficulty wants it. The first areas are gentle.
func (r *Run) weigh() {
	r.Enemy.easy = r.game.Profile.Difficulty == Easy
	s, ok := strengths[r.game.Profile.Difficulty]
	if !ok {
		return
	}
	at := func(id string) int { return slices.IndexFunc(Areas, func(a Area) bool { return a.ID == id }) }
	e, i := &r.Enemy, at(r.Area.ID)
	if r.venture != nil {
		s.heavy, s.heavyAtFirst, s.power = s.heavy*ventureWeight/100, s.heavyAtFirst*ventureWeight/100, s.power*venturePower/100
	}
	more := s.power
	if e.Weight = s.heavy; i == 0 {
		e.Weight = s.heavyAtFirst
	}
	if i >= 0 {
		more = min(i*s.step, s.power)
	}
	more += s.later * max(max(i, at(r.Area.After))-laterAfter, 0) // a finale comes after an area
	if r.Area.Duel {
		more += s.finale
		if r.Area.ID == firstLight.ID { // nobody has fought alone like that before, so it is as hard as an area
			more -= s.finale
		}
	}
	if r.Behind { // the boss comes first there, and no level brings HP back after it
		e.Weight, more = e.Weight*behindWeight/100, more*behindWeight/100
	}
	e.Power += (e.Power*more + 50) / 100
}

// MayParry reports whether a perfect finish now parries the big move that the foe loads.
func (f *Fighter) MayParry(foe *Fighter) bool {
	return foe.Weight > 0 && !foe.Parried && foe.LoadsBig() &&
		slices.ContainsFunc(foe.Bar.Move.Effects, func(e Effect) bool { return e.Do == doDamage })
}

// parry takes the weight off the big move of the foe. It returns false if there is none.
func (f *Fighter) parry(foe *Fighter) bool {
	if !f.MayParry(foe) {
		return false
	}
	foe.Parried = true
	f.change(Hit{HP: parryHeals, Tick: true})
	return true
}

// force is what the damage of m is multiplied with because it is heavy or was parried.
func (f *Fighter) force(m *Move) float64 {
	switch {
	case f.Weight == 0 || !m.Big:
		return 1
	case f.Parried:
		return parriedShare / 100.0
	}
	return float64(100+f.Weight) / 100
}

// drill lets the player parry once: the first time that a perfect finish would, the fight
// stands still until something is pressed. It reports whether it does.
func (r *Run) drill() bool {
	p := &r.game.Profile
	waits := r.Twist.Text == textParryNow
	if p.has(parryKey) || r.Intro > 0 || r.Twist.Shown() && !waits {
		return false
	}
	if waits && r.Hero.Last.Parries {
		p.Seen = append(p.Seen, parryKey)
		r.taught = true
		r.say(textParryDone)
		r.Twist.then = textParryIsNot
		return false
	}
	if r.Hero.Duet != nil && r.Hero.backIsNext() { // the one that a press of the clock finishes
		r.Hero.swap()
	}
	if !r.fights() || r.Hall != nil || !r.Hero.Bar.InZone() || !r.Hero.MayParry(&r.Enemy.Fighter) {
		return false
	}
	if !waits {
		r.say(textParryNow)
	}
	r.Twist.Age = min(r.Twist.Age, TwistShown/4) // it stays until then
	r.Hero.Bar.Missed = false
	return true
}

// Drills reports whether the fight stands still until the player parries.
func (r *Run) Drills() bool {
	return r.fights() && !r.Between() && r.Twist.Text == textParryNow && r.Twist.Shown() && r.Hero.MayParry(&r.Enemy.Fighter)
}

// teachParry says again how to parry in a trip after a lost one.
func (r *Run) teachParry() {
	p := &r.game.Profile
	if r.Intro > 0 || !r.Hero.MayParry(&r.Enemy.Fighter) || r.taught || !p.has(parryKey) || p.LostInARow == 0 {
		return
	}
	r.taught = true
	r.say(textParry)
}

// console is the tip after a lost trip. Whoever loses again and again on Normal hears in its
// place that there is Easy.
func (g *Game) console() Advice {
	if g.Profile.Difficulty == Normal && g.lost >= tooManyLost {
		g.lost = 0
		return Advice{"gear", textEasier}
	}
	return g.advise()
}

// askDifficulty lets the player choose, before anything else is told, and goes on with then.
func (g *Game) askDifficulty(then func()) {
	choose := func(difficulty string) func() {
		return func() {
			g.Profile.Difficulty = difficulty
			g.save()
			then()
		}
	}
	m := &Menu{Kind: DifficultyQuestion, Heading: TextDifficulty}
	m.Buttons = []Button{
		{Label: textEasy, Area: Rect{60, 96, 520, 136}, Do: choose(Easy)},
		{Label: textNormal, Area: Rect{60, 248, 520, 136}, Do: choose(Normal)},
	}
	for i, b := range m.Buttons { // whoever taps past the title twice has not chosen yet
		m.Buttons[i].Do = func() {
			if m.age >= slideAfter {
				b.Do()
			}
		}
	}
	g.Screen = m
}
