package core

import "time"

// The bosses of the first world of the second saga show what they do before they do it,
// and none of them asks for a certain skill:
//
//   - One heaps up snow for a shield. An interruption or a big move that costs energy
//     tips the heap over him.
//   - One bites off a carrot to heal. Whoever stops the bite the same way gets it.
//   - One blows a whistle, see whistle.go.
//
// The foe of the finale knits. The stitches are a shield that gets thicker, and whatever
// is left of it in the end becomes a scarf that lets the next hit miss. See lid.go for
// what comes after that.

// spill counts a move that was knocked over.
func (f *Fighter) spill() {
	if f.Bar.Move == nil {
		return
	}
	if f.Bar.Move.Skill.Loose {
		f.spilled++
	}
	if f.Bar.Move.Skill.Knits {
		f.drop(Shield)
	}
}

// tips lets a big move that costs energy do what else only an interruption does, if what
// the foe is loading does not stand firmly.
func (f *Fighter) tips(m *Move, foe *Fighter) bool {
	if !m.Big || m.Energy >= 0 || foe.Bar.Move == nil || !foe.Bar.Move.Skill.Loose {
		return false
	}
	foe.lapse()
	foe.steady = steadyTime
	return true
}

// Shaky reports whether the hero is about to tip over what the enemy is loading.
func (e *Enemy) Shaky(hero *Fighter) bool {
	return e.Bar.Move != nil && e.Bar.Move.Skill.Loose && hero.LoadsBig() && hero.Bar.Move.Energy < 0
}

// Pile is how high the heap is, from 0 to 1, and how it lies there once it fell.
func (e *Enemy) Pile() (share float32, fell bool) {
	switch {
	case !e.Heaps:
		return 0, false
	case e.Interrupted > 0 && e.spilled > 0 && e.Lost.Move != nil && e.Lost.Move.Skill.Loose:
		return e.Lost.Progress, true
	case e.Bar.Move != nil && e.Bar.Move.Skill.Loose:
		return e.Bar.Progress(), false
	}
	return 0, false
}

// Stitches are how many are on the needles.
func (e *Enemy) Stitches() int {
	if e.Bar.Move == nil || !e.Bar.Move.Skill.Knits {
		return 0
	}
	return min(int(e.Bar.Charged/stitchEvery), knitStitches)
}

// host lets the rules of these bosses work.
func (e *Enemy) host(hero *Fighter) {
	half := e.HP*2 < e.MaxHP
	fell := e.spilled > e.fallen
	e.fallen = e.spilled
	var landed *Skill // since the last frame
	if e.Heaps || e.Nibbles || e.knits {
		if e.Deeds.Landed > e.seen && e.Last.Move != nil {
			landed = e.Last.Move.Skill
		}
		e.seen = e.Deeds.Landed
	}
	loose := e.Bar.Move != nil && e.Bar.Move.Skill.Loose
	switch {
	case e.Heaps:
		if fell {
			e.lose(heapHurts, noStatus)
		}
		if loose {
			e.remark(textHeap)
		}
		if half {
			e.remark(textLastLayer)
		}
	case e.Lifts:
		e.lift(fell, hero)
	case e.Nibbles:
		if fell || landed != nil && landed.Loose {
			e.Carrots--
			for i := range e.Chains {
				if c := &e.Chains[i]; c.Skill.Loose && e.Carrots <= 0 {
					c.Empty = true
				}
			}
		}
		if fell {
			hero.change(Hit{HP: carrotHeals})
			hero.Deeds.Bites++
		}
		if loose {
			e.remark(textBite)
		}
		if half {
			e.remark(textEatsStock)
		}
	case e.Whistle != nil && e.Boss:
		e.remark(textWhistle)
		if half {
			e.remark(textNoRunning)
		}
	case e.knits:
		n := e.Stitches()
		if n > e.stitches {
			e.give(Shield, stitchHolds, &e.Fighter)
		}
		e.stitches = n
		if landed != nil && landed.Knits && e.Has(Shield) > 0 {
			e.Scarf = true
			e.Scarves++
		}
		if n > 0 {
			e.remark(textThreeRows)
		}
		if 3*e.HP <= 2*e.MaxHP {
			e.remark(textBehindMe)
		}
	}
}

// walkForks asks for roads at forks, see Road.points.
func walkForks(n int, area string) Task {
	return Task{
		Text: "Walk " + times(n, "fork") + ", drifted ones count twice", Need: n, What: "forks", Area: area,
		count: func(d deed) int { return d.forks },
	}
}

// haltThem counts whoever is beaten, and an interruption as one more.
func haltThem(n int, area string) Task {
	t := stopThem(n, area)
	t.count = func(d deed) int { return one(d.foe) + d.broken }
	return t
}

// onlyDrifted asks for the harder road at every fork.
func onlyDrifted() Goal {
	return Goal{Text: "Take only drifted roads", reached: func(r *Run) bool { return r.won() && r.drifts > 0 && r.drifts == len(r.Area.Forks.Before) }}
}

// winBeforeScarf asks to win before the scarf is done.
func winBeforeScarf() Goal {
	return Goal{Text: "Win before a scarf is done", reached: func(r *Run) bool { return r.won() && r.Enemy.Scarves == 0 }}
}

// shutWithin asks for the last part of the finale.
func shutWithin(d time.Duration) Goal {
	return Goal{Text: "Shut the lid in " + d.String()[:len(d.String())-1] + " seconds", reached: func(r *Run) bool { return r.won() && r.Lid != nil && r.Lid.Since <= d }}
}
