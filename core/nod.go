package core

import "time"

// The rules of the place where everybody agrees. Whoever lands the same costly skill again
// gets a nod for it, and each nod makes the next use of that skill stronger. One nod too many,
// and the foe claps with all its might. Another costly skill ends the applause without any
// harm. The basic attack and whatever costs nothing do not count, and foes get no applause.
//
// Each boss there teaches to hold back a costly move and to change to another one: the first
// gets stuck, the second loses its shield, the third hears a no, and the last one cannot nod at
// what it has hardly seen.

// Applause is the applause that the heroes have got so far. The next foe has watched, so it goes
// on from fight to fight until the run is over.
type Applause struct {
	Skill *Skill        // that everybody claps for, nil before the first costly move
	Nods  int           // it has got
	Since time.Duration // the last of them

	stands bool // one too many: the foe gets up as soon as it can
	fresh  bool // a nod in this frame, the run has to see to it
}

// More is how many percent the next use of the skill s is stronger.
func (p *Applause) More(s *Skill) int {
	if p == nil || p.Skill != s {
		return 0
	}
	return min(p.Nods, nodsCount) * nodAdds
}

// praised is the same for a move, and nothing for one without a price.
func (f *Fighter) praised(m *Move) int {
	if m.Energy >= 0 {
		return 0
	}
	return f.Applause.More(m.Skill)
}

// hear counts a move that landed on foe.
func (p *Applause) hear(m *Move, foe *Fighter, d *Deeds) {
	if p == nil || m.Energy >= 0 {
		return
	}
	if p.Skill != m.Skill {
		d.Switched += one(p.Nods >= nodsCount)
		p.Skill, p.Nods = m.Skill, 0
		return
	}
	p.Nods++
	p.Since, p.fresh = 0, true
	if p.Nods >= foe.patience() {
		p.Nods, p.stands = 0, true
	}
}

// patience is the nod at which a foe gets up.
func (f *Fighter) patience() int {
	if f.Nodder != nil {
		return nodsOfNod
	}
	return nodsToRise
}

// NodsCount is how many nods foe can stand: with one more it gets up.
func NodsCount(foe *Fighter) int { return foe.patience() - 1 }

// Agree reports whether everybody nods where the skills of s live.
func Agree(s *Set) bool {
	w := WorldOf(Area{Set: s})
	return w != nil && w.Agrees
}

// applaud lets time pass for the applause: it says once what the nods mean, and makes the
// foe get up after one too many.
func (r *Run) applaud(dt time.Duration) {
	p, foe := r.Hero.Applause, &r.Enemy
	p.Since += dt
	if !foe.Alive() { // whoever falls does not clap any more
		p.fresh, p.stands = false, false
		return
	}
	if p.fresh {
		p.fresh = false
		if foe.Nodder != nil {
			r.Hero.heal(nodHeals, false, &foe.Fighter)
			foe.heal(nodHealsNod, false, &r.Hero)
		}
		if p.stands {
			r.sayOnce(risenKey, textTooMuch)
		} else {
			r.sayOnce(nodsKey, textTheyClap)
		}
	}
	if p.stands && foe.Interrupted == 0 && !foe.speechless() {
		p.stands = false
		foe.rise()
	}
}

// sayOnce shows a line that nobody has to read twice.
func (r *Run) sayOnce(key, line string) {
	if p := &r.game.Profile; !p.has(key) {
		p.Seen = append(p.Seen, key)
		r.say(line)
	}
}

// rise makes the enemy forget what it was doing and clap.
func (e *Enemy) rise() {
	i := len(e.Chains) - 1
	m := e.Chains[i].Next()
	e.charging, e.plan = i, 0
	e.Bar.start(m, m.Time)
}

// Rises reports whether the fighter loads the big applause.
func (f *Fighter) Rises() bool { return f.Bar.Move != nil && f.Bar.Move.Skill == ovation }

// speechless reports whether a boss of this place does nothing at all for a moment.
func (e *Enemy) speechless() bool {
	return e.Hedge.still() || e.Votes.Glad()
}

// agree lets time pass for the bosses of this place, and for the one in queue.go. It reports whether the boss does
// nothing for now.
func (e *Enemy) agree(dt time.Duration, hero *Fighter) (idle bool) {
	switch {
	case e.Hedge != nil:
		return e.turnRound(dt)
	case e.Sweater != nil:
		e.knit(dt, hero)
	case e.Votes != nil:
		return e.callVote(dt, hero)
	case e.Nodder != nil:
		e.nod(dt, hero)
	case e.Manners != nil:
		return e.courtesy(dt, hero)
	}
	return false
}

// Shape is what the Topiary is cut into.
type Shape int

const (
	Peacock Shape = iota
	Turning       // on its way to the other side
	Teapot
	TurningBack
)

// Hedge is a boss with two sides. A costly hit while it turns makes it stuck, and so do two
// of them while it is a teapot. Stuck it is both, and does nothing.
type Hedge struct {
	Shape Shape
	Clock time.Duration // in this shape
	Stuck time.Duration // left

	hits   int  // costly ones on the teapot
	sticks bool // turnRound has to see to it
}

func (h *Hedge) turns() bool { return h.Shape == Turning || h.Shape == TurningBack }

// Turned is how far it is on its way to the other side, from 0 to 1.
func (h *Hedge) Turned() float32 { return min(float32(h.Clock)/float32(hedgeTurns), 0.99) }

func (h *Hedge) still() bool { return h != nil && (h.Stuck > 0 || h.turns()) }

// feel lets a costly hit work on it.
func (h *Hedge) feel(m *Move, damage int) {
	if h == nil || h.Stuck > 0 || m.Energy >= 0 || damage == 0 {
		return
	}
	if h.Shape == Teapot {
		h.hits++
	}
	h.sticks = h.sticks || h.turns() || h.hits == potHits
}

// become gives the boss its next shape, and the move that belongs to it.
func (e *Enemy) become(s Shape) {
	h := e.Hedge
	h.Shape, h.Clock, h.hits = s, 0, 0
	e.Chains[0].Skill = topiarySkills[one(s == Teapot)]
	e.Bar.Move, e.Bar.Charged = nil, 0
	e.wait = e.pause
}

func (e *Enemy) turnRound(dt time.Duration) (idle bool) {
	h := e.Hedge
	if e.halved() {
		e.remark(textIAmBoth)
	}
	if h.sticks {
		h.sticks = false
		h.Stuck, h.Clock, h.hits = hedgeSticks, 0, 0
		e.Bar.Move, e.Bar.Charged = nil, 0
	}
	if h.Stuck > 0 {
		if h.Stuck -= dt; h.Stuck <= 0 {
			next := Teapot
			if h.Shape != Turning {
				next = Peacock
			}
			e.become(next)
		}
		return true
	}
	if e.Rises() { // it claps first
		return false
	}
	h.Clock += dt
	stays := hedgeStays
	if h.turns() {
		stays = hedgeTurns
	}
	if h.Clock >= stays {
		e.become((h.Shape + 1) % (TurningBack + 1))
	}
	return h.turns()
}

// Sweater is what two bosses share. One of them pulls at the heroes, the other one pulls a
// sleeve over both that takes the damage.
type Sweater struct {
	Clock time.Duration // how far the sleeve is
	HP    int           // that it still holds, 0 if there is none
	Whole int           // that it held in the beginning
	Since time.Duration // it came, or broke
	Torn  bool          // from then on both hurry

	broke bool // the sleeve did, knit has to see to it
}

// Load is how far the next sleeve is, from 0 to 1.
func (s *Sweater) Load() float32 { return min(float32(s.Clock)/float32(sleeveTakes), 1) }

// hold takes the damage that the sleeve catches and returns it. What is too much for it is
// lost.
func (s *Sweater) hold(damage int) int {
	if s == nil || s.HP == 0 || damage <= 0 {
		return 0
	}
	if s.HP = max(s.HP-damage, 0); s.HP == 0 {
		s.Since, s.Clock, s.broke = 0, 0, true
	}
	return damage
}

// feel lets a move work on the lower bar. broke says whether it has stopped a big move of the
// upper one.
func (s *Sweater) feel(m *Move, damage int, broke bool) {
	switch {
	case s == nil || s.HP > 0:
	case m.Interrupts() && !broke:
		s.Clock = 0
	case m.Energy < 0 && damage > 0:
		s.Clock = max(s.Clock-sleeveLoses, 0)
	}
}

func (e *Enemy) knit(dt time.Duration, hero *Fighter) {
	s := e.Sweater
	s.Since += dt
	if s.broke {
		s.broke = false
		hero.Deeds.Sleeves++
	}
	if e.halved() {
		s.Torn = true
		e.remark(textThisSleeve)
	}
	if s.HP > 0 {
		return
	}
	if s.Torn {
		dt = dt * (100 + tornFast) / 100
	}
	if s.Clock += dt; s.Clock >= sleeveTakes {
		s.Whole = e.MaxHP * sleeveHolds / 100
		s.HP, s.Clock, s.Since = s.Whole, 0, 0
	}
}

// Votes are what the third boss waits for. A perfect while her motion loads is a no, and two
// costly hits are one as well, which may wait for the next motion. The third no leaves her
// speechless.
type Votes struct {
	Noes  int           // of NoesNeeded
	Half  bool          // one costly hit, the next one makes it a no
	Ready bool          // a no that waits for the next motion
	Since time.Duration // the last no
	Left  time.Duration // for which she is speechless

	perfect bool // callVote has to see to it
}

// Glad reports whether she is speechless.
func (v *Votes) Glad() bool { return v != nil && v.Left > 0 }

// sore is what the damage is multiplied with that she takes while she is glad.
func (v *Votes) sore() float64 {
	if v.Glad() {
		return gladHurts
	}
	return 1
}

// Voting reports whether all hands are up, because the motion loads.
func (f *Fighter) Voting() bool {
	return f.Votes != nil && f.Bar.Move != nil && f.Bar.Move.Skill == motionCarried
}

// feel lets a move that landed be a no. voting says whether all hands were up until then.
func (v *Votes) feel(m *Move, early bool, damage int, voting bool) {
	if v == nil || v.Glad() {
		return
	}
	if early && voting {
		v.perfect = true
		return
	}
	if m.Energy >= 0 || damage == 0 || v.Ready {
		return
	}
	v.Half, v.Ready = !v.Half, v.Half
}

func (e *Enemy) callVote(dt time.Duration, hero *Fighter) (idle bool) {
	v := e.Votes
	v.Since += dt
	if e.halved() {
		e.remark(textWasThatANo)
	}
	if v.Glad() {
		if v.Left -= dt; v.Left <= 0 {
			v.Left, v.Noes = 0, 0
		}
		return true
	}
	if !v.perfect && !(v.Ready && e.Voting()) {
		return false
	}
	if !v.perfect {
		v.Ready = false
	}
	v.perfect = false
	v.Noes++
	v.Since = 0
	hero.Deeds.Noes++
	e.Bar.Charged /= 2
	if v.Noes < NoesNeeded {
		return false
	}
	v.Left, v.Half, v.Ready = gladLasts, false, false
	e.drowse()
	return true
}

// Nodder is the last boss there. The neighbours help against him once a third of his HP is
// gone. With a third left he nods himself better at all he has seen before, and the
// skill that has landed least in this fight is what he has no answer to.
type Nodder struct {
	Helps   int           // how often a neighbour has helped, the left one first
	Since   time.Duration // the last time
	Refused bool          // he has heard a no
	Healed  int           // times he nodded himself better

	landed [len(Loadout{})]int  // moves by the skills of the heroes
	rare   [len(Loadout{})]bool // those he has hardly seen, once she has said so
	told   bool                 // she has
	asks   time.Duration        // since a third is left, 0 before
	missed bool                 // something he has seen before has landed, nod has to see to it
}

// Hurries reports whether he nods as fast as he can.
func (n *Nodder) Hurries() bool { return n.asks > 0 }

// hear counts a move of the heroes that landed with skill i. old says that it was on its way
// before she said what he cannot do.
func (n *Nodder) hear(i int, old bool) {
	switch {
	case n == nil:
	case !n.told || old:
		n.landed[i]++
	case n.rare[i]:
		n.Refused = true
	default:
		n.missed = true
	}
}

func (e *Enemy) nod(dt time.Duration, hero *Fighter) {
	n := e.Nodder
	n.Since += dt
	if n.Refused {
		e.floor, e.HP = 0, 0
		hero.Deeds.Refused = true
		return
	}
	if e.HP*3 <= e.MaxHP*2 && (n.Helps == 0 || n.Since >= adviceEvery) {
		n.Helps++
		if n.Since = 0; n.Helps%2 == 1 {
			hero.give(Shield, beansShield, hero)
			e.remark(textTakeAShield)
		} else {
			hero.give(Haste, peasHaste, hero)
			e.remark(textHurryUp)
		}
	}
	if e.HP*3 > e.MaxHP && n.asks == 0 {
		return
	}
	if n.asks += dt; !n.told {
		e.remark(textYesYes)
		if n.asks >= rivaSees {
			n.told, e.floor = true, 0
			e.remark(textOnlyNods)
			hero.offer(&n.landed, &n.rare)
		}
		return
	}
	if n.missed {
		n.missed = false
		if n.Healed < len(nodsBetter) {
			e.change(Hit{HP: e.MaxHP * nodsBetter[n.Healed] / 100})
			n.Healed++
		}
	}
}

// offer readies the skills that have landed least: they can be used at once, and the first
// time for nothing.
func (f *Fighter) offer(landed *[len(Loadout{})]int, rare *[len(Loadout{})]bool) {
	first := one(f.Tireless) // the basic attack goes on anyway
	least := landed[first]
	for i := first; i < len(f.Chains); i++ {
		least = min(least, landed[i])
	}
	for i := first; i < len(f.Chains); i++ {
		if c := &f.Chains[i]; landed[i] == least {
			rare[i], c.Cooldown, c.Free = true, 0, true
		}
	}
	f.begun = f.Bar.Move != nil
}
