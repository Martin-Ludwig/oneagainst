package core

import "time"

// The rules of the sea floor. A pull goes through the ring again and again: whoever it
// takes drifts for a moment, and their bar stands still. It always takes the foe. The
// heroes hold on to each other after every move of hers, and then it leaves them alone.
// The boss there is the pull herself.

// Pull is the current of a run. Its clock goes on from foe to foe and stands still in
// between.
type Pull struct {
	Next   time.Duration // until it comes
	Held   time.Duration // left in which the heroes hold on
	Since  time.Duration // the last one
	Pulls  int           // so many have come
	Missed bool          // the last one did not get the heroes
	Last   bool          // she has nothing else left: it comes more often, and takes only her
}

// Lies reports whether the grass lies down, because a pull is about to come.
func (p *Pull) Lies() bool { return p != nil && p.Next <= grassLies }

// Holds is how much of the time is left in which the heroes hold on, from 1 to 0.
func (p *Pull) Holds() float32 {
	if p == nil {
		return 0
	}
	return float32(p.Held) / float32(pullHolds)
}

// hold is called for every move of the heroes that lands. What counts is the piece, because
// the chain holds before anybody knows whose it is.
func (p *Pull) hold(m *Move) {
	if p != nil && Pieces[PieceFor(m.Skill)].Hers {
		p.Held = pullHolds
	}
}

// Drifts is how much of the time is left that the fighter drifts, from 1 to 0.
func (f *Fighter) Drifts() float32 { return float32(f.Drift) / float32(pullDrifts) }

// flow lets time pass for the pull.
func (r *Run) flow(dt time.Duration) {
	p := r.Pull
	if p == nil {
		return
	}
	hero, foe := &r.Hero, &r.Enemy
	p.Since += dt
	p.Held = max(p.Held-dt, 0)
	p.Next -= dt
	if h := foe.Hem; h != nil && h.empty(foe) && !p.Last {
		p.Last, p.Next = true, min(p.Next, pullLast)
		foe.remark(textHemEmpty)
	}
	r.warn()
	if p.Next > 0 {
		return
	}
	if p.Next += pullEvery; p.Last {
		p.Next -= pullEvery - pullLast
	}
	p.Pulls++
	p.Since, p.Missed = 0, p.Held > 0 || p.Last
	foe.Drift = pullDrifts
	if !p.Missed {
		hero.Drift = pullDrifts
	}
	hero.Deeds.Held += one(p.Held > 0)
	if h := foe.Hem; h != nil && !p.Last {
		h.tuck, h.soft = tuckAfter, p.Held > 0
		if foe.remark(textComeAlong); h.soft {
			foe.remark(textHoldingOn)
		}
	}
}

// warn says once what the grass means, and later what the chain does.
func (r *Run) warn() {
	p := &r.game.Profile
	switch {
	case r.Pull.Lies() && !p.has(pullKey):
		p.Seen = append(p.Seen, pullKey)
		r.say(textGrass)
	case r.Pull.Held > 0 && p.has(pullKey) && !p.has(holdKey) && !r.Twist.Shown():
		p.Seen = append(p.Seen, holdKey)
		r.say(textThatHand)
	}
}

// Costume is what the boss puts on over nothing.
type Costume int

const (
	NoCostume Costume = iota
	Helmet
	Beard
	Plumes
)

// Hem is where the boss keeps everything that she ever took along. She gets a costume out
// of it at fixed marks. As long as she wears one it takes all the damage for her, and what
// is too much for it is lost. Once the hem is empty she can only pull.
type Hem struct {
	Wears Costume
	Cloth int           // that the costume still holds
	Whole int           // that it held in the beginning
	Shed  Costume       // the last one that fell down
	Since time.Duration // it did, or since she put the other one on

	taken    int           // so many costumes
	swallows int           // of the next hit
	mends    time.Duration // until the beard does some good
	tuck     time.Duration // until her big move comes, 0 if none does
	soft     bool          // the last pull got only her
}

// empty reports whether nothing is left in it.
func (h *Hem) empty(e *Enemy) bool {
	return h.taken == len(costumesAt) && h.Wears == NoCostume && e.HP*3 <= e.MaxHP
}

// Empty is the same for those who draw.
func (e *Enemy) Empty() bool { return e.Hem != nil && e.Hem.empty(e) }

// Wearing reports whether a costume takes the damage.
func (h *Hem) Wearing() bool { return h != nil && h.Wears != NoCostume }

// swallow is what the helmet keeps of the first hit.
func (h *Hem) swallow(damage int) int {
	if h == nil || h.swallows == 0 || damage <= 0 {
		return 0
	}
	kept := min(damage, h.swallows)
	h.swallows = 0
	return kept
}

// wear lets the costume take the damage instead of her.
func (h *Hem) wear(damage int) {
	if h.Cloth -= damage; h.Cloth <= 0 {
		h.Shed, h.Wears, h.Cloth, h.Since, h.swallows = h.Wears, NoCostume, 0, 0, 0
	}
}

// gentle is what the damage of her big move is multiplied with.
func (h *Hem) gentle(charging int) float64 {
	if h != nil && h.soft && charging == tuckMove {
		return tuckGentle
	}
	return 1
}

// mark is the HP at which she takes the next costume. Nothing gets past it before.
func (e *Enemy) mark() int {
	if e.Hem.taken == len(costumesAt) {
		return 0
	}
	return e.MaxHP * costumesAt[e.Hem.taken] / 100
}

// tuckMove is the big move among the skills of the boss. She never chooses it herself.
const tuckMove = 1

// dress lets time pass for the hem.
func (e *Enemy) dress(dt time.Duration) {
	h := e.Hem
	h.Since += dt
	if at := e.mark(); !h.Wearing() && at > 0 && e.HP <= at {
		h.taken++
		h.Wears, h.Since = Costume(h.taken), 0
		h.Whole = e.MaxHP * costumeHolds / 100
		h.Cloth = h.Whole
		switch h.Wears {
		case Helmet:
			h.swallows = helmetKeeps
		case Beard:
			h.mends = beardEvery
			e.remark(textTryBeard)
		}
		e.floor = e.mark()
	}
	if h.Wears == Beard {
		if h.mends -= dt; h.mends <= 0 {
			h.mends += beardEvery
			e.change(Hit{HP: e.MaxHP * beardHeals / 100, Tick: true})
		}
	}
	if h.tuck == 0 || h.tuck > dt {
		h.tuck = max(h.tuck-dt, 0)
		return
	}
	if e.Interrupted > 0 { // she gets up first
		return
	}
	h.tuck = 0
	if h.empty(e) {
		return
	}
	m := e.Chains[tuckMove].Next()
	e.charging, e.plan = tuckMove, 0
	e.Bar.start(m, m.Time)
}
