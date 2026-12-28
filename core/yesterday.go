package core

import "time"

// The rules of the place where everything lands twice. A costly move of either fighter comes
// back once more after a while, at half its strength. All bosses there play with it: one
// yawns whenever a parcel arrives, one is washed clean by a wave, one covers everything up,
// and the last one has everything of his own delivered twice.

// Post is what is still on the way from one fighter to the other. It goes on into the next
// fight, on both sides, and its clock stands still in between.
type Post struct {
	Open []Letter // the oldest first

	// Only for display.
	Brought int           // so many have arrived, all in all
	Since   time.Duration // the last of them did
}

// Letter is a move that lands again. It is no move of its own: it uses no follow-up, and it
// is not delivered a third time.
type Letter struct {
	Due time.Duration // until it arrives

	damage, heal, shield int
}

// Share is how much of its way a letter has behind it, from 0 to 1.
func (l Letter) Share() float32 { return 1 - float32(l.Due)/float32(postTakes) }

func half(n int) int { return n * postShare / 100 }

// send puts a move on the way once more that has just landed.
func (f *Fighter) send(m *Move, damage, healed, shielded int) {
	if f.Post == nil || !f.sendsAgain(m) {
		return
	}
	f.Post.Open = append(f.Post.Open, Letter{Due: postTakes, damage: half(damage), heal: half(healed), shield: half(shielded)})
}

// sendsAgain reports whether m is one of those that land twice.
func (f *Fighter) sendsAgain(m *Move) bool {
	if f.Trail != nil {
		return f.Trail.Wet()
	}
	return m.Energy < 0
}

// lose lets everything vanish that is still on the way.
func (p *Post) lose() {
	if p != nil {
		p.Open = nil
	}
}

// deliver lets time pass for the post of f and returns how many letters have arrived.
func (f *Fighter) deliver(dt time.Duration, foe *Fighter) (arrived int) {
	p := f.Post
	p.Since += dt
	for i := range p.Open {
		p.Open[i].Due -= dt
	}
	for len(p.Open) > 0 && p.Open[0].Due <= 0 && f.Alive() && foe.Alive() {
		l := p.Open[0]
		p.Open = p.Open[1:]
		arrived++
		p.Brought++
		p.Since = 0
		mine, his := len(f.Hits), len(foe.Hits)
		if l.damage > 0 {
			foe.hurt(int(float64(l.damage)*foe.Sleepy.sore()), 1)
		}
		if l.heal > 0 {
			f.heal(l.heal, false, foe)
		}
		if l.shield > 0 {
			f.give(Shield, l.shield, f)
		}
		for i := range f.Hits[mine:] {
			f.Hits[mine+i].Mail = true
		}
		for i := range foe.Hits[his:] {
			foe.Hits[his+i].Mail = true
		}
	}
	return arrived
}

// repeat lets time pass for everything of this place: the post of both, and what the boss
// makes of it. It reports whether the boss does nothing for now.
func (e *Enemy) repeat(dt time.Duration, hero *Fighter) (idle bool) {
	arrived := 0
	if !hero.Covered {
		arrived = hero.deliver(dt, &e.Fighter)
		e.deliver(dt, hero)
	}
	if !hero.Alive() || !e.Alive() {
		return true
	}
	switch {
	case e.Sleepy != nil:
		return e.yawn(dt, arrived, hero)
	case e.Sand != nil:
		return e.build(dt, hero)
	case e.Cloth != nil:
		e.cover(dt, hero)
	case e.Trail != nil:
		e.crawl(dt, arrived, hero)
	}
	return false
}

// drowse throws away what the boss has begun, and lets it start with a pause afterwards.
func (e *Enemy) drowse() {
	e.Bar.Move, e.Bar.Charged = nil, 0
	e.plan, e.wait = 0, e.pause
}

// Sleepy is a boss who should be in bed. Every letter that arrives makes him yawn, and the
// last yawn sends him to sleep for a moment.
type Sleepy struct {
	Yawns int           // of YawnsToNap
	Since time.Duration // the last one
	Nap   time.Duration // that is left of it

	excuses int
}

// sore is what the damage is multiplied with that somebody takes in his sleep.
func (s *Sleepy) sore() float64 {
	if s != nil && s.Nap > 0 {
		return napHurts
	}
	return 1
}

func (e *Enemy) yawn(dt time.Duration, arrived int, hero *Fighter) (idle bool) {
	s := e.Sleepy
	s.Since += dt
	if s.Nap > 0 {
		if s.Nap -= dt; s.Nap <= 0 {
			s.Yawns = 0
		}
		return true
	}
	for range arrived {
		s.Yawns++
		s.Since = 0
		e.Bar.Charged = max(e.Bar.Charged-yawnTakes, 0)
		if s.Yawns == YawnsToNap {
			s.Nap = mayorNaps
			e.drowse()
			e.line = textRestingHat
			hero.Deeds.Naps++
			return true
		}
		e.line = textExcuses[s.excuses%len(textExcuses)]
		s.excuses++
	}
	return false
}

// Sand is what the prince builds. The wave comes by the clock and takes everything that is
// not nailed down, on both sides.
type Sand struct {
	Clock time.Duration // since the last wave
	HP    int           // that the tower still holds, 0 if there is none
	Whole int           // that it held in the beginning
	Fell  time.Duration // since the heroes have broken it
	Stare time.Duration // left in which he looks after the last one
	Waves int

	built  bool // before this wave
	passed bool // the next hit goes past the tower, because nobody has aimed it
}

// Tide is how far the water has come, from 0 to 1.
func (s *Sand) Tide() float32 { return float32(s.Clock) / float32(SandWaves) }

// hold takes the damage that the tower catches and returns it.
func (s *Sand) hold(damage int) int {
	if s == nil || s.HP == 0 || s.passed || damage <= 0 {
		return 0
	}
	held := min(damage, s.HP)
	if s.HP -= held; s.HP == 0 {
		s.Fell = 0
	}
	return held
}

func (e *Enemy) build(dt time.Duration, hero *Fighter) (idle bool) {
	s := e.Sand
	s.Clock += dt
	s.Fell += dt
	if e.halved() {
		e.remark(textEarlyWave)
	}
	if !s.built && s.Clock >= SandWaves-towerStands {
		s.built, s.Whole = true, e.MaxHP*towerHolds/100
		s.HP = s.Whole
	}
	if s.Clock >= SandWaves {
		s.Clock, s.built = 0, false
		s.Waves++
		hero.wash()
		e.wash()
		if s.HP > 0 {
			s.HP, s.Stare = 0, princeStares
			e.drowse()
			e.remark(textHadAWindow)
			hero.Deeds.Towers++
		}
	}
	s.Stare = max(s.Stare-dt, 0)
	return s.Stare > 0
}

// wash takes away what a wave can carry.
func (f *Fighter) wash() {
	f.drop(Shield)
	f.Post.lose()
}

// Cloth is laid over the ring now and then. What lies below it waits: every status and all
// post. A costly move that lands pulls it away.
type Cloth struct {
	Clock time.Duration // since it was pulled away, or since it lies there
	Lies  bool
	Pulls int  // of the heroes
	Clean bool // the last pull left every glass standing

	pulled, clean bool // in this frame, cover has to see to it
}

// feel lets a move of the heroes that landed pull at it.
func (c *Cloth) feel(m *Move, early bool) {
	if c != nil && c.Lies && m.Energy < 0 {
		c.pulled, c.clean = true, early
	}
}

func (e *Enemy) cover(dt time.Duration, hero *Fighter) {
	c := e.Cloth
	c.Clock += dt
	if e.halved() {
		e.remark(textNobodySpills)
	}
	lie := func(lies bool) {
		c.Lies, c.Clock = lies, 0
		hero.Covered, e.Covered = lies, lies
	}
	switch {
	case !c.Lies && c.Clock >= clothComes:
		lie(true)
	case c.pulled:
		lie(false)
		c.Pulls++
		if c.Clean = c.clean; c.Clean {
			hero.Deeds.Glasses++
			e.Post.lose()
		}
		for _, p := range [...]*Post{hero.Post, e.Post} {
			for i := range p.Open {
				p.Open[i].Due = min(p.Open[i].Due, clothSpills)
			}
		}
	case c.Lies && c.Clock >= clothSlips:
		lie(false)
	}
	c.pulled, c.clean = false, false
}

// Gift is what the Postmaster fetches out of his house.
type Gift int

const (
	NoGift Gift = iota
	OneAugust
	OneLaugh
	OneBlue
)

// Trail is what the Postmaster leaves behind him. As long as it shines nothing stops him,
// and everything of his is delivered twice. A letter of the heroes that arrives dries it.
//
// He is never beaten: with a third of his HP left he goes into his house, and from then on
// all that is left to do is to ring.
type Trail struct {
	Dry    time.Duration // left in which he can be interrupted
	Coming Gift          // it was announced and works once Clock is over
	Laugh  time.Duration // left to answer it with a move that lands
	Last   Gift          // that has worked
	Clock  time.Duration // until the announced one works, and since the last one did
	Closed bool          // he is in his house
	Since  time.Duration // he is

	given int
}

// Wet reports whether the trail shines.
func (t *Trail) Wet() bool { return t != nil && t.Dry <= 0 }

// Opens reports whether the bell can be rung.
func (t *Trail) Opens() bool { return t != nil && t.Closed && t.Since >= bellAfter }

// feel lets the heroes answer a laugh.
func (t *Trail) feel() {
	if t != nil {
		t.Laugh = 0
	}
}

func (e *Enemy) crawl(dt time.Duration, arrived int, hero *Fighter) {
	t := e.Trail
	if t.Closed {
		return
	}
	t.Dry = max(t.Dry-dt, 0)
	if arrived > 0 {
		if t.Dry == 0 {
			hero.Deeds.Dried++
		}
		t.Dry = trailDries
	}
	if e.HP <= e.floor {
		t.Closed, t.Coming, t.Laugh = true, NoGift, 0
		return
	}
	if t.Laugh > 0 {
		if t.Laugh -= dt; t.Laugh <= 0 {
			hero.hurt(laughCosts, 1)
		}
	}
	if t.Coming != NoGift {
		if t.Clock -= dt; t.Clock <= 0 {
			e.unpack(t.Coming, hero)
			t.Last, t.Coming, t.Clock = t.Coming, NoGift, 0
		}
		return
	}
	t.Clock += dt
	if t.given < len(giftsAt) && e.HP*100 <= e.MaxHP*giftsAt[t.given] {
		t.given++
		t.Coming, t.Clock = Gift(t.given), giftComes
		e.remark(textAllThree)
	}
}

// unpack lets a gift work on both.
func (e *Enemy) unpack(g Gift, hero *Fighter) {
	switch g {
	case OneAugust:
		hero.give(Burn, augustBurns, &e.Fighter)
		e.give(Burn, augustBurns, hero)
	case OneLaugh:
		e.Trail.Laugh = laughWaits
	case OneBlue:
		hero.wash()
		e.wash()
	}
}

// close is what happens while he sits in his house: nothing that could hurt anybody, until
// somebody rings.
func (r *Run) close(dt time.Duration) {
	hero, foe := &r.Hero, &r.Enemy
	if foe.Trail.Since == 0 {
		hero.rest()
		foe.rest()
		hero.Post.lose()
		foe.Post.lose()
		foe.Safe = true
		r.Selected = 0 // the bell, once it is there
		r.say(textClosed)
	}
	foe.Trail.Since += dt
	hero.recover(dt)
	foe.recover(dt)
	r.watch(false)
}

// ring ends the fight.
func (r *Run) ring() {
	r.Hero.Deeds.Rang = true
	r.cleared()
	r.watch(true)
}

// LandsTwice reports whether every costly move lands again where the skills of s live.
func LandsTwice(s *Set) bool {
	w := WorldOf(Area{Set: s})
	return w != nil && w.Twice
}

// Announced is the gift that was announced, and how much of the time until it works has
// passed, from 0 to 1.
func (t *Trail) Announced() (Gift, float32) {
	if t == nil || t.Coming == NoGift {
		return NoGift, 0
	}
	return t.Coming, 1 - float32(t.Clock)/float32(giftComes)
}

// Laughing is how much time is left to answer the laugh, from 1 to 0.
func (t *Trail) Laughing() float32 {
	if t == nil {
		return 0
	}
	return max(float32(t.Laugh)/float32(laughWaits), 0)
}

// Built is how long the tower stands already, and whether there is one.
func (s *Sand) Built() (time.Duration, bool) {
	return s.Clock - (SandWaves - towerStands), s.HP > 0
}
