package core

import "time"

// Lean is to which side a crooked floor or the house itself hangs over. Everything a foe
// does towards the heroes is downhill then: heavy and slow. Away from them it is light and
// quick. The moves of the heroes stay as they are.
type Lean int

const (
	Straight Lean = iota
	Forward       // towards the heroes
	Backward
)

// floorsKey is how it is saved that the player has seen a crooked floor, entryKey that the
// lodgers have warned of them, and banisterKey that somebody has mended something.
const (
	floorsKey   = "floors"
	entryKey    = "floors/entry"
	banisterKey = "floors/banister"
)

// bedside is the picture of the window over the bed.
const bedside = "bedside"

// House is how the floor of a foe leans. The boss is the house itself: every hit of the
// heroes pushes it back until it swings over and falls towards them. Whoever finishes a
// move perfectly catches it, and so does every move of the partner.
type House struct {
	Lean Lean
	Tips bool // it is the house itself

	Push    int           // damage since it stood the last time
	Falls   time.Duration // left to catch it, 0 as long as it stands
	Since   time.Duration // it was caught or not
	Caught  bool          // and which of the two
	Fell    bool          // at least once
	caught  bool          // in this frame, sway has to see to it
	tiptoes bool
}

// limit is so much damage as it takes to make it fall.
func (h *House) limit() int {
	if h.tiptoes {
		return tiptoeTips
	}
	return tipsAt
}

// Full is how high the tea stands, from 0 to 1. At 1 the house falls.
func (h *House) Full() float32 {
	if h.Falls > 0 {
		return 1
	}
	return min(float32(h.Push)/float32(h.limit()), 1)
}

// Left is how much of the time is left to catch it, from 1 to 0.
func (h *House) Left() float32 { return float32(h.Falls) / float32(catchIn) }

// Falling reports whether the house has to be caught now.
func (h *House) Falling() bool { return h != nil && h.Falls > 0 }

// weight is what the damage of a foe is multiplied with, pace the speed of its moves.
func (h *House) weight() float64 {
	switch {
	case h == nil:
	case h.Lean == Forward:
		return (100 + leanHeavy) / 100.
	case h.Lean == Backward:
		return (100 - leanLight) / 100.
	}
	return 1
}

func (h *House) pace(speed int) int {
	switch {
	case h == nil:
	case h.Lean == Forward:
		return speed * 100 / leanSlow
	case h.Lean == Backward:
		return speed * 100 / leanQuick
	}
	return speed
}

// feel lets a move of the heroes that landed work on the house. A move that was already
// loading when it began to fall may catch it as well.
func (h *House) feel(m *Move, early bool, damage int) {
	switch {
	case h == nil || !h.Tips:
	case h.Falls > 0:
		h.caught = h.caught || early || Pieces[PieceFor(m.Skill)].Hers
	default:
		h.Push += damage
	}
}

// sway lets time pass for the house and reports whether it is falling.
func (e *Enemy) sway(dt time.Duration, hero *Fighter) bool {
	h := e.House
	h.Since += dt
	if e.halved() && h.Falls == 0 {
		h.tiptoes = true
		e.remark(textOnTiptoe)
	}
	if h.Falls == 0 {
		if h.Push < h.limit() {
			if h.Lean = Forward; h.Push*2 >= h.limit() {
				h.Lean = Backward
			}
			return false
		}
		h.Falls, h.Lean, h.caught = catchIn, Forward, false
		e.Bar.Move, e.wait = nil, e.pause
		e.remark(textItFalls)
		return true
	}
	h.Falls -= dt
	switch {
	case h.caught:
		hero.Deeds.Caught++
		e.lose(catchHurts, noStatus)
		hero.heal(catchHeals, false, &e.Fighter)
	case h.Falls <= 0:
		hero.Deeds.Spilled++
		hero.hurt(teaScalds, 1)
	default:
		return true
	}
	h.Fell, h.Caught, h.Push, h.Falls, h.Since = true, h.caught, 0, 0, 0
	return true
}

// Floor is the storey of a house that a fight takes place on, 0 where there is none. The
// house itself is fought in front of its door.
func (r *Run) Floor() int {
	if !r.Area.Crooked || r.Depth() >= r.Area.Stages {
		return 0
	}
	return (r.Depth() + 1) / 2
}

// slant lets a new enemy stand on the floor of its storey.
func (r *Run) slant() {
	if r.Enemy.House != nil || r.Floor() == 0 {
		return
	}
	r.Enemy.House = &House{}
	if r.Depth() >= crookedFrom {
		r.Enemy.House.Lean = Backward - Lean(r.Depth()%2)
	}
}

// explain says once what is new on the way up.
func (r *Run) explain() {
	if r.Floor() == 0 || r.Intro > 0 || r.Twist.Shown() {
		return
	}
	p := &r.game.Profile
	for _, l := range [...]struct {
		stage     int
		key, line string
	}{{1, entryKey, textFloorsLean}, {landingAt, banisterKey, textBanister}, {crookedFrom, floorsKey, textWhichWay}} {
		if r.Depth() == l.stage && !p.has(l.key) {
			p.Seen = append(p.Seen, l.key)
			r.say(l.line)
		}
	}
}

// atWindow names the picture of what is seen from the bed: another one once the view is
// back.
func (p *Profile) atWindow(still string) string {
	if still == bedside && p.saw(houseEnd) {
		return still + "_after"
	}
	return still
}
