package core

import (
	"slices"
	"time"
)

// A twist is what a boss keeps for the moment when half of its HP is gone, so that
// its fight is like no other. It needs no effect that has to be learned:
//
//   - One sends its little ones first. They are fought one after the other, and
//     then it is back as it was.
//   - One turns back the time for both with a big move that can be interrupted.
//   - One falls asleep and heals until a hard hit wakes it.
//   - One holds a note, and until somebody interrupts it the energy of the hero runs out.
//   - One is a mirror: the buttons of the hero stand the other way round until the end.

// Three bosses have a rule of their own instead. One keeps its great move for the low
// tide, one has a shield that is loose at high tide, and one answers every big move of the
// hero unless it loads one itself. Each says its rule when it matters for the first time.

// Twist is said when it happens.
type Twist struct {
	Text string
	Age  time.Duration
	then string // what is said once this was read
}

// say shows the text of a twist.
func (r *Run) say(text string) { r.Twist = Twist{Text: text} }

// sayNext is say for what can wait until something said in this moment was read.
func (r *Run) sayNext(text string) {
	if t := &r.Twist; t.Shown() && t.Age == 0 {
		t.then = text
	} else {
		r.say(text)
	}
}

// Shown reports whether the text is still to be read.
func (t Twist) Shown() bool { return t.Text != "" && t.Age < TwistShown }

// halved reports whether the enemy has lost half of its HP.
func (f *Fighter) halved() bool { return f.Alive() && f.HP*2 < f.MaxHP }

// callLittle lets the boss step aside for its little ones, once.
func (r *Run) callLittle() {
	boss := r.Enemy
	r.little, boss.little = boss.little, nil
	r.aside = &boss
	for s := noStatus + 1; s < statusCount; s++ { // they stay on the ground for the little ones
		if !s.Buff() {
			boss.drop(s)
		}
	}
	r.say(textLittleOnes)
	r.nextLittle()
}

// nextLittle brings the next of the little ones, or the boss once all are beaten.
func (r *Run) nextLittle() {
	r.Turn++
	if len(r.little) == 0 {
		last := r.Enemy
		r.Enemy, r.aside = *r.aside, nil
		r.passOn(&last)
		r.Enemy.wait = r.Enemy.pause
		return
	}
	last := r.Enemy
	r.Enemy = newEnemy(r.little[0], 1, false)
	r.little = r.little[1:]
	r.meet()
	r.Enemy.begin(&r.Hero)
	r.passOn(&last)
	r.Intro = introShown
}

// fallAsleep starts the nap. No time has passed in it yet, so that the hit that caused it
// is older and does not wake the boss again.
func (e *Enemy) fallAsleep() {
	e.naps, e.Asleep = false, 1
	e.Bar.Move = nil
}

// nap lets the boss sleep while time passes: it does nothing and gets better, until the
// hero does enough damage with one move or it has slept long enough.
func (e *Enemy) nap(dt time.Duration, hero *Fighter) {
	if l := hero.Last; l.Reached() && l.Age < e.Asleep && l.Damage >= NapHit || e.Asleep >= napLongest {
		e.Asleep, e.wait = 0, e.pause
		return
	}
	before := e.Asleep / napEvery
	if e.Asleep += dt; e.Asleep/napEvery > before {
		e.change(Hit{HP: e.MaxHP * napHeals / 100, Tick: true})
	}
}

// hold takes energy from the hero for every second that a held note is in the bar.
func (e *Enemy) hold(dt time.Duration, hero *Fighter) {
	m := e.Bar.Move
	if !m.Holds() || e.Bar.Charged/time.Second == (e.Bar.Charged+dt)/time.Second {
		return
	}
	for _, effect := range m.Effects {
		if effect.Do == doHold {
			hero.Energy = max(hero.Energy-effect.Amount, 0)
		}
	}
}

// moment is how much HP both had at some time.
type moment struct{ enemy, hero int }

// remember writes down the HP of both, as far back as time can be turned.
func (e *Enemy) remember(dt time.Duration, hero *Fighter) {
	if e.sinceMoment += dt; len(e.past) > 0 && e.sinceMoment < momentEvery {
		return
	}
	e.sinceMoment = 0
	e.past = append(e.past, moment{e.HP, hero.HP})
	if most := int(turnsBack/momentEvery) + 1; len(e.past) > most {
		e.past = slices.Delete(e.past, 0, len(e.past)-most)
	}
	e.earlier, hero.earlier = e.past[0].enemy, e.past[0].hero
}

// rewind gives both the HP they had some time ago.
func (f *Fighter) rewind(foe *Fighter) {
	for _, who := range []*Fighter{f, foe} {
		who.change(Hit{HP: who.earlier - who.HP, Tick: true})
	}
}

// remark lets the enemy say something about its rule, once in a fight.
func (e *Enemy) remark(line string) {
	if !slices.Contains(e.said, line) {
		e.said, e.line = append(e.said, line), line
	}
}

// says is remark for a trick: a second line waits until the first was read.
func (e *Enemy) says(line string) {
	if !slices.Contains(e.said, line) {
		e.said, e.saying = append(e.said, line), append(e.saying, line)
		e.speak(0)
	}
}

// speak lets the time pass in which a line is read, and then shows the next one.
func (e *Enemy) speak(dt time.Duration) {
	if e.silent = max(e.silent-dt, 0); e.silent == 0 && len(e.saying) > 0 {
		e.line, e.saying, e.silent = e.saying[0], e.saying[1:], TwistShown
	}
}

// replies lets an enemy break the big move that the hero is loading. It cannot do that
// while it loads one itself, which is the moment for the hero to swing.
func (e *Enemy) replies(hero *Fighter) bool {
	i := slices.IndexFunc(e.Chains, func(c Chain) bool { return c.Skill.ID == e.answer })
	switch {
	case i < 0:
		return false
	case e.LoadsBig():
		e.remark(textKiteRests)
		return false
	case !hero.Swings() || hero.steady > 0 || e.Charging(i) || !e.CanPress(i):
		return false
	}
	e.remark(textKiteSwings)
	e.Bar.Move = nil // whatever else it was about to do
	e.press(i, hero)
	e.wait = e.pause
	return true
}
