package core

import (
	"slices"
	"time"
)

// Hall is the audience of the finale in the opera, a whole town that was sung to
// sleep. Whatever is loud wakes somebody: a perfect, an interruption, a big move that
// hits and a follow-up that is used. Whoever is awake throws pillows at the foe. Her
// lullaby puts some of them back to sleep.
//
// The partner of the hero sits in the first seat. As long as she sleeps, her two
// pieces do. She is the first to wake, and nothing puts her back to sleep.
//
// The foe cannot be beaten: with little HP left she gets tired, and only a hero who
// does nothing for a moment lets her fall asleep.
type Hall struct {
	Seats  [HallSeats]Seat
	Broken int           // jars, each of which gave a sound back
	Thrown Pillow        // the last one
	Tired  bool          // she is about to fall asleep
	Since  time.Duration // she is tired, or the fight began
	Still  time.Duration // nobody has pressed anything
	Almost int           // so often somebody did

	loud, lulled int           // of the deeds of both, already heard
	cheer        time.Duration // until the next pillow, for all who are awake
	next         int           // the seat that throws it
}

// Seat is one place of the audience.
type Seat struct {
	Awake bool
	Since time.Duration // it woke up or fell asleep
}

// Pillow is on its way from a seat to the foe.
type Pillow struct {
	Seat int
	Nth  int // counted from 1, 0 before the first
	Age  time.Duration
}

// herSeat is where the partner of the hero sits.
const herSeat = 0

// Awake is how many of the audience are.
func (h *Hall) Awake() int {
	n := 0
	for _, s := range h.Seats {
		if s.Awake {
			n++
		}
	}
	return n
}

// Fading is how pale the skills are, because nobody should press them, from 0 to 1.
func (h *Hall) Fading() float32 {
	if !h.Tired {
		return 0
	}
	return min(float32(max(h.Since-hintAfter, 0))/float32(time.Second), 1)
}

// set wakes a seat or lets it sleep.
func (h *Hall) set(seat int, awake bool) { h.Seats[seat] = Seat{Awake: awake} }

// wake wakes the next n who sleep, she first.
func (h *Hall) wake(n int) {
	for range n {
		i := slices.IndexFunc(h.Seats[:], func(s Seat) bool { return !s.Awake })
		if i < 0 {
			return
		}
		h.set(i, true)
	}
}

// lull puts the last n back to sleep, but never her.
func (h *Hall) lull(n int) {
	for i := len(h.Seats) - 1; i > herSeat && n > 0; i-- {
		if h.Seats[i].Awake {
			h.set(i, false)
			n--
		}
	}
}

// listen lets the audience react to what happened in this frame.
func (r *Run) listen(dt time.Duration) {
	h, hero, foe := r.Hall, &r.Hero, &r.Enemy
	h.Since += dt
	h.Thrown.Age += dt
	for i := range h.Seats {
		h.Seats[i].Since += dt
	}
	h.wake(moveCounts * (hero.Deeds.Loud - h.loud))
	h.loud = hero.Deeds.Loud
	for ; h.lulled < foe.Deeds.Big; h.lulled++ {
		h.lull(lullabyPutsDown)
	}
	for h.Broken < len(jarsBreakAt) && foe.HP*100 <= foe.MaxHP*jarsBreakAt[h.Broken] {
		h.Broken++
		h.wake(jarWakes)
		r.say(textJars[h.Broken-1])
	}
	if hero.PartnerSleeps && h.Since >= potFallsAfter {
		h.wake(1)
	}
	if hero.PartnerSleeps && h.Seats[herSeat].Awake {
		hero.PartnerSleeps = false
		r.say(textRivaAwake)
	}

	if h.cheer += dt * time.Duration(h.Awake()); h.cheer >= cheerEvery {
		h.cheer -= cheerEvery
		for h.next = (h.next + 1) % HallSeats; !h.Seats[h.next].Awake; h.next = (h.next + 1) % HallSeats {
		}
		h.Thrown = Pillow{Seat: h.next, Nth: h.Thrown.Nth + 1}
		foe.lose(pillowDamage, noStatus)
	}
	if foe.HP <= foe.floor {
		h.Tired, h.Since, h.Still = true, 0, 0
		hero.rest()
		foe.rest()
		r.say(textYawn)
	}
}

// settle waits until nobody has pressed anything for a while. Then she sleeps.
func (r *Run) settle(dt time.Duration) {
	h := r.Hall
	h.Since += dt
	h.Still += dt
	h.Thrown.Age += dt
	for i := range h.Seats {
		h.Seats[i].Since += dt
	}
	r.Hero.recover(dt)
	r.Enemy.recover(dt)
	if h.Still < stillFor {
		return
	}
	r.Enemy.floor, r.Enemy.HP = 0, 0
	r.cleared()
	r.watch(true)
}

// disturb is what a press does while she is falling asleep.
func (r *Run) disturb() {
	if h := r.Hall; h.Since >= disturbAfter {
		h.Still = 0
		h.Almost++
		r.say(textAlmost)
	}
}
