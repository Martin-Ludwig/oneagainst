package core

import (
	"slices"
	"time"
)

// A booster pack is a lunch tin with two rivets in it. This file plans what
// happens when it is opened: the rivets roll out and fall over one after the other,
// those that are doubles break, and their parts hop into the ten notches of the
// tin. A full row is pressed into scrap.

// reveal is the plan, in times since the tin was opened.
type reveal struct {
	Falls   []time.Duration // when every rivet lies still and shows its skill
	Breaks  []time.Duration // when it breaks, 0 if it does not
	Hops    []Hop           // the parts, in their order
	Presses []time.Duration // when a full row becomes scrap
	End     time.Duration   // from then on everything stays
}

// Hop is the way of a part from its rivet into a notch.
type Hop struct {
	Card, Notch int
	At          time.Duration // when it takes off
}

// planReveal plans the opening of a tin with before parts in its notches.
func planReveal(cards []Card, before int) reveal {
	r := reveal{Breaks: make([]time.Duration, len(cards))}
	still := TinLift
	for i, c := range cards {
		falls := TinLift + time.Duration(i)*tinApart + c.Turns()
		if i > 0 {
			falls = max(falls, still+tinApart)
		}
		r.Falls = append(r.Falls, falls)
		still = falls
	}
	at, notch := time.Duration(0), before
	for i, c := range cards {
		if c.Parts == 0 {
			continue
		}
		at = max(at, still, r.Falls[i]) + TinShake
		r.Breaks[i] = at
		for range c.Parts {
			r.Hops = append(r.Hops, Hop{i, notch, at})
			at += tinHopApart
			if notch++; notch == PartsPerScrap {
				at += TinHop
				r.Presses = append(r.Presses, at)
				at += tinPress
				notch = 0
			}
		}
		at += TinHop
	}
	r.End = max(at, still) + tinRest
	return r
}

// Notches is how many notches are full at the time t, starting with before.
func (r *reveal) Notches(before int, t time.Duration) int {
	n := before
	for _, h := range r.Hops {
		if h.At+TinHop <= t {
			n++
		}
	}
	return n - PartsPerScrap*r.Pressed(t)
}

// Pressed is how many rows have become scrap at the time t.
func (r *reveal) Pressed(t time.Duration) int {
	n := 0
	for _, at := range r.Presses {
		if at <= t {
			n++
		}
	}
	return n
}

// Turns is how long the rivet of a card rolls and turns until it lies. A rare one
// takes its time.
func (c Card) Turns() time.Duration {
	if c.Skill.Rare() {
		return tinTurnsRare
	}
	return tinTurns
}

// tinLine is what stands below a closed tin: the first time what the player
// should know about rivets, then once for every area what the scout has to say.
// Its key is remembered when the tin is opened.
func (p *Profile) tinLine(set string) (key, line string) {
	if !slices.Contains(p.Heard, firstTin) {
		return firstTin, textFirstTin
	}
	if said, ok := scoutLines[set]; ok && !slices.Contains(p.Heard, set) {
		return set, textScout + ": " + said
	}
	return "", textRattle
}
