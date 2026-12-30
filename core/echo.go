package core

import (
	"slices"
	"time"
)

// Ears are those of the echo. It has the first move of the fight. After that its ears go
// up now and then, and the last move of the hero that lands in that time comes back a
// little later, much weaker: damage hurts the heroes, healing heals the echo and a shield
// is its own. Once half of its HP is gone it remembers two of them. Statuses and
// interruptions never come back. Whoever keeps silent is called at.
type Ears struct {
	Up   bool
	Held []Answer      // in the order in which they come back, or what it has heard so far
	Said time.Duration // since the last one came back
	Last Answer        // which was this one

	age    time.Duration // since they went up, less than nothing before the first time
	spoken int           // answers so far
	began  bool          // it made its first move
	ready  bool          // and that is over
}

// Answer is a move that comes back.
type Answer struct {
	Move                 *Move // nil if nobody said anything
	Damage, Heal, Shield int
	Due                  time.Duration
}

// Rising is how far the ears are up, from 0 to 1. One sees it coming.
func (s *Ears) Rising() float32 {
	if s.Up {
		return 1
	}
	left := -s.age
	if s.age >= 0 {
		left = echoEvery - s.age
	}
	if !s.ready || left >= echoRaises {
		return 0
	}
	return 1 - float32(left)/float32(echoRaises)
}

// Listens is how much of the time is left in which it listens, from 1 to 0.
func (s *Ears) Listens() float32 {
	if !s.Up {
		return 0
	}
	return 1 - float32(s.age)/float32(echoListens)
}

// Spoken is how often something came back.
func (s *Ears) Spoken() int { return s.spoken }

// hear remembers a move that landed while the ears are up.
func (s *Ears) hear(m *Move, damage, heal, shield int) {
	if s == nil || !s.Up {
		return
	}
	s.Held = append(s.Held, Answer{Move: m, Damage: damage, Heal: heal, Shield: shield})
	if len(s.Held) > echoRemembers {
		s.Held = s.Held[1:]
	}
}

// opens reports whether the foe still has to make the first move of the fight.
func (s *Ears) opens() bool { return s != nil && !s.began }

// listen lets the rule of the echo work.
func (e *Enemy) listen(dt time.Duration, hero *Fighter) {
	s := e.Ears
	if e.halved() {
		e.remark(textTwoAtOnce)
	}
	s.Said += dt
	if !s.ready {
		if s.ready = s.began && e.Bar.Move == nil; s.ready {
			s.age = -echoWaits
		}
		return
	}
	s.age += dt
	switch {
	case s.Up && s.age >= echoListens:
		s.Up = false
		s.keep(e.halved())
	case !s.Up && s.age >= echoEvery:
		s.age -= echoEvery
		s.Up, s.Held = true, nil
	case !s.Up && s.age >= 0 && s.age < dt: // the first time
		s.Up, s.Held = true, nil
	}
	if s.Up {
		return
	}
	for i := range s.Held {
		s.Held[i].Due -= dt
	}
	for len(s.Held) > 0 && s.Held[0].Due <= 0 && hero.Alive() {
		a := s.Held[0]
		s.Held = s.Held[1:]
		s.Said, s.Last = 0, a
		s.spoken++
		e.answers(a, hero)
	}
}

// keep decides what comes back, and when.
func (s *Ears) keep(two bool) {
	most := 1
	if two {
		most = echoRemembers
	}
	s.Held = s.Held[max(len(s.Held)-most, 0):]
	if len(s.Held) == 0 {
		s.Held = []Answer{{}}
	}
	for i := range s.Held {
		s.Held[i].Due = echoHolds + time.Duration(i)*echoApart
	}
}

// answers sends one back. The shield of the heroes takes it like any other hit.
func (e *Enemy) answers(a Answer, hero *Fighter) {
	back := func(n int) int { return (n*echoShare + 50) / 100 }
	if a.Move == nil {
		hero.hurt(e.powered(echoCall), 1)
		return
	}
	if n := back(a.Damage); n > 0 {
		hero.hurt(n, 1)
	}
	if n := back(a.Heal); n > 0 {
		e.heal(n, false, hero)
	}
	if n := back(a.Shield); n > 0 {
		e.give(Shield, n, &e.Fighter)
	}
}

// listenAt is reached on the map, see Map.hear.
func listenAt(places ...string) Goal {
	return Goal{Text: "Listen at all three places", reached: func(r *Run) bool {
		return !slices.ContainsFunc(places, func(key string) bool { return !slices.Contains(r.game.Profile.Stops, key) })
	}}
}
