package core

import (
	"fmt"
	"time"
)

// Mood is how a foe of Guffaw takes the fight. Small hits cheer it up, and whoever is
// beaten in a good mood pays double. A move that costs energy annoys it: it drops its
// shield and is easier to hurt. The next foe starts in the mood in which the last one left.
type Mood int

const (
	Calm Mood = iota // only at the beginning of a trip
	Glad
	Cross
)

// moodsKey is how it is saved that somebody has explained the moods.
const moodsKey = "moods"

// Temper is the mood of a foe and what it takes to change it.
type Temper struct {
	Mood     Mood
	Since    time.Duration // it got into it, or the fight began
	Cheers   int           // small hits since the last costly one
	Turned   time.Duration // since everything is the other way round, 0 as long as it is not
	Reversed bool          // costly moves cheer it up now, and small ones annoy it

	need   int  // so many small hits change it
	laughs bool // it is the old laugh, whose moods weigh on both
	beat   time.Duration
}

// Half reports whether one more small hit changes the mood.
func (t *Temper) Half() bool {
	return t.Cheers > 0 && t.Cheers >= t.need-1 && t.Mood != t.by(false)
}

// by is the mood that a move brings, costly or not.
func (t *Temper) by(costly bool) Mood {
	if costly != t.Reversed {
		return Cross
	}
	return Glad
}

// feel lets a move that reached the foe work on its mood. What only heals or shields does
// nothing to it. A perfect counts as two small hits.
func (t *Temper) feel(m *Move, early bool, damage int) {
	if t == nil || damage == 0 && !m.Interrupts() {
		return
	}
	costly := m.Energy < 0
	if !costly {
		if t.Cheers += 1 + one(early); t.Cheers < t.need {
			return
		}
	}
	t.Cheers = 0
	if to := t.by(costly); to != t.Mood {
		t.Mood, t.Since, t.beat = to, 0, 0
	}
}

// sore is what the damage it takes is multiplied with, loud the damage it does.
func (t *Temper) sore() float64 {
	if t == nil || t.Mood != Cross {
		return 1
	}
	return crossTakes
}

func (t *Temper) loud() float64 {
	if t == nil || !t.laughs {
		return 1
	}
	return t.sore()
}

// brood lets time pass for a foe with moods.
func (e *Enemy) brood(dt time.Duration, hero *Fighter) {
	t := e.Temper
	t.Since += dt
	if t.laughs && e.halved() {
		if !t.Reversed {
			t.Reversed, t.Cheers = true, 0
			e.remark(textReversed)
		}
		t.Turned += dt
	}
	if t.Mood == Cross && e.Has(Shield) > 0 {
		e.drop(Shield)
	}
	if !t.laughs || t.Mood != Glad {
		return
	}
	if t.beat += dt; t.beat >= time.Second {
		t.beat -= time.Second
		e.heal(gladHeals, true, hero)
		hero.heal(gladHeals, true, &e.Fighter)
	}
}

// Reply is what the Straight Man got for an answer.
type Reply int

const (
	NoReply     Reply = iota // he has not asked yet, or still waits
	SmallReply               // a move that costs nothing: he loses his thread
	CostlyReply              // he falls over
	Silence                  // and the silence hurts
)

// Asking is what a foe does who only has the first half of a joke. He says it now and
// then and waits. Whatever lands in the pause is the answer.
type Asking struct {
	Clock  time.Duration // since the last pause ended, or since he asked
	Asks   bool          // he waits for the answer now
	Reply  Reply         // to the last question
	Age    time.Duration // since then
	Hearer bool          // something has landed, act has to see to it
	costly bool
}

// every is how long it takes from one question to the next.
func (e *Enemy) every() time.Duration {
	if e.halved() {
		return asksSooner
	}
	return asksEvery
}

// Telling is how much of the question he has said, from 0 to 1, and 0 if he is not at it.
func (e *Enemy) Telling() float32 {
	a := e.Asking
	if a == nil || a.Asks {
		return 0
	}
	return max(1-float32(e.every()-a.Clock)/float32(asksFor), 0)
}

// Waits is how much of the pause is left, from 1 to 0, and 0 if he does not wait.
func (a *Asking) Waits() float32 {
	if a == nil || !a.Asks {
		return 0
	}
	return 1 - float32(a.Clock)/float32(answerIn)
}

// hear remembers the first move of the hero that lands in the pause.
func (a *Asking) hear(m *Move) {
	if a != nil && a.Asks && !a.Hearer {
		a.Hearer, a.costly = true, m.Energy < 0
	}
}

// ask lets time pass for him.
func (e *Enemy) ask(dt time.Duration, hero *Fighter) {
	a := e.Asking
	e.remark(textLastAct)
	if e.halved() {
		e.remark(textFromTheTop)
	}
	a.Clock += dt
	a.Age += dt
	if !a.Asks {
		if a.Clock >= e.every() {
			a.Asks, a.Hearer, a.Clock, a.Reply = true, false, 0, NoReply
			e.remark(textSoup)
		}
		return
	}
	switch {
	case a.Hearer && a.costly:
		a.Reply = CostlyReply
		e.steady = 0
		e.interrupted()
		e.lose(topples, noStatus)
	case a.Hearer:
		a.Reply = SmallReply
		e.Bar.Charged = 0
	case a.Clock >= answerIn:
		a.Reply = Silence
		hero.hurt(silenceHurts, 1)
	default:
		return
	}
	hero.Deeds.Answers += one(a.Hearer)
	a.Asks, a.Hearer, a.Clock, a.Age = false, false, 0, 0
}

// cheered counts a foe that was beaten, and reports whether it left in a good mood.
func (r *Run) cheered() bool {
	t, d := r.Enemy.Temper, &r.Hero.Deeds
	if t == nil {
		return false
	}
	r.mood = t.Mood
	if t.Mood != Glad {
		d.Merry = 0
		return false
	}
	d.Cheered++
	d.Merry++
	return true
}

// soothe gives an enemy of such a place the mood of the last one.
func (r *Run) soothe() {
	if !r.Area.Moody || r.Enemy.Asking != nil {
		return
	}
	if r.Enemy.Temper == nil {
		r.Enemy.Temper = &Temper{need: cheersNeeded}
	}
	r.Enemy.Temper.Mood = r.mood
}

func beatCheerful(n int) Task {
	return Task{fmt.Sprintf("Beat %d cheerful foes", n), n, "cheerful foes", "jokes", func(d deed) int { return d.cheered }}
}
