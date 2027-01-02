package core

import (
	"math/rand/v2"
	"time"
)

// The bosses of the last world of the first saga have a rule each:
//
//   - One wraps herself in paper. Every hit tears off one layer, however hard it was, and
//     in the second half she tapes a skill of the hero shut.
//   - One counts every move that lands, no matter whose, and whoever makes the seventh is
//     run over by the herd.
//   - One sits and is hard to hurt. His own big move lifts him off, and then everything
//     hits twice as hard.
//
// The foe of the finale pulls drawers. Whoever interrupts him empties the drawer for the
// rest of the fight. The one who sits in the last drawer is not beaten: the fight ends
// with a fifth of the HP left.

// Paper is what a fighter is wrapped in.
type Paper struct {
	Layers int
	Bare   time.Duration // since the last one was torn
}

// tear lets the paper take a hit. It returns how much of it.
func (p *Paper) tear(damage int) int {
	if p == nil || p.Layers == 0 || damage <= 0 {
		return 0
	}
	p.Layers--
	p.Bare = 0
	return min(damage, paperHolds)
}

// layers are how many a fighter still has.
func (f *Fighter) layers() int {
	if f.Paper == nil {
		return 0
	}
	return f.Paper.Layers
}

// Barrel is what somebody sits on, and there he is hard to hurt.
type Barrel struct {
	Aloft time.Duration // time left off it
}

// Herd counts moves.
type Herd struct {
	Count int           // moves of both since the last run
	Down  bool          // it is said the other way round
	Runs  int           // so often the herd came
	Since time.Duration // then
	Hero  bool          // it ran over the hero

	landed int // of the deeds of both, already counted
}

// Says is the number that is called next to the ring.
func (h *Herd) Says() int {
	if h.Down {
		return HerdRuns - h.Count
	}
	return h.Count
}

// lapse throws the running move away, whatever protects it.
func (f *Fighter) lapse() {
	if f.Bar.Move == nil {
		return
	}
	f.empty()
	f.spill()
	f.forget()
	f.Lost.Broken = true
	f.Bar.interrupt()
	f.Duet.interrupt()
	f.Interrupted = interruptedShown
}

// empty sets free what is in the drawer that is being pulled.
func (f *Fighter) empty() {
	if f.Bar.Move != nil && f.Bar.Move.Skill.Drawer {
		f.Chains[f.charging].Empty = true
		f.freed++
	}
}

// house lets the rule of the boss work, before it does anything else.
func (e *Enemy) house(dt time.Duration, hero *Fighter, rng *rand.Rand) {
	half := e.HP*2 < e.MaxHP
	if p := e.Paper; p != nil {
		if p.Layers == 0 {
			if p.Bare += dt; p.Bare >= wrapsAfter {
				p.Layers = PaperLayers
				e.tapes = half
			}
		}
		if half && !e.taped {
			e.taped, e.tapes = true, true
		}
		if e.tapes {
			e.tapes = false
			if lots := hero.lots(); len(lots) > 0 {
				e.remark(textTaped)
				c := &hero.Chains[lots[rng.IntN(len(lots))]]
				c.Taped, c.Tape = tapeHolds, tapeStrips
			}
		} else if e.Boss {
			e.remark(textPaper)
		}
	}
	if h := e.Herd; h != nil {
		e.count(h, half, dt, hero)
	}
	if s := e.Barrel; s != nil {
		s.Aloft = max(s.Aloft-dt, 0)
		if e.Deeds.Landed > e.seen {
			e.seen = e.Deeds.Landed
			switch m := e.Last.Move; {
			case m.Big:
				s.Aloft = max(s.Aloft, aloftLong)
				e.remark(textLifted)
			case half && e.Last.Damage > 0:
				s.Aloft = max(s.Aloft, aloftShort)
				e.remark(textTwoHoles)
			}
		} else {
			e.remark(textSeated)
		}
	}
	e.host(hero)
	if e.freed > e.told {
		e.told = e.freed
		e.line = textDrawerFree
	}
	if m := e.Bar.Move; m != nil && m.Skill.Drawer {
		e.remark(drawerTexts[m.Skill.ID])
	}
}

// count adds the moves that landed since the last frame.
func (e *Enemy) count(h *Herd, half bool, dt time.Duration, hero *Fighter) {
	h.Since += dt
	switch {
	case half && !h.Down:
		h.Down = true
		e.remark(textBackwards)
	default:
		e.remark(textHerd)
	}
	if h.landed < 0 { // what the hero did to the foes before does not count
		h.landed = hero.Deeds.Landed
	}
	mine, theirs := e.Deeds.Landed-e.seen, hero.Deeds.Landed-h.landed
	e.seen, h.landed = e.Deeds.Landed, hero.Deeds.Landed
	for i := range theirs + mine {
		if h.Count++; h.Count < HerdRuns {
			continue
		}
		h.Count, h.Since, h.Hero = 0, 0, i < theirs
		h.Runs++
		if h.Hero {
			hero.lose(herdHurts, noStatus)
			hero.Deeds.Trampled++
		} else {
			e.lose(herdHurts, noStatus)
		}
	}
}

// Size is how large the foe with the drawers still is, from drawerSizes down to 0.
func (e *Enemy) Size() int {
	gone := e.freed
	for _, at := range shrinksAt {
		if e.HP*100 <= e.MaxHP*at {
			gone++
		}
	}
	return max(DrawerSizes-gone, 0)
}

// Drawers reports whether the foe has any.
func (e *Enemy) Drawers() bool {
	for i := range e.Chains {
		if e.Chains[i].Skill.Drawer {
			return true
		}
	}
	return false
}

// peel lets a perfect move of the fighter loosen the tape on the skills.
func (f *Fighter) peel() {
	for i := range f.Chains {
		c := &f.Chains[i]
		if c.Taped == 0 {
			continue
		}
		if c.Tape--; c.Tape == 0 {
			c.Taped, c.Fired = 0, firedShown
		}
	}
}

// laugh gives Rage to whoever was perfect last. The foe never is, so it is the hero if
// the last move was.
func (f *Fighter) laugh(foe *Fighter, n int) {
	if foe.Last.Early && !foe.Last.Missed {
		foe.give(Rage, n, foe)
		return
	}
	f.give(Rage, n, f)
}

// comeBack brings her into the last third of the finale. The helpers make room, and the
// foe has lost the thread. Everything else goes on where it was.
func (r *Run) comeBack() {
	r.Returned, r.Hero.Duo, r.Ring = true, true, nil
	r.Enemy.lapse()
	r.Enemy.Dozes = dozeLasts
	r.Shake = Shake{Lasts: reunionLasts, Twice: true, Firm: true}
	if p := &r.game.Profile; !p.has(comebackKey) {
		r.Words = Words{Lines: comebackWords, key: comebackKey}
	}
}

// rescue looks whether it is time for that, or whether the last drawer opens.
func (r *Run) rescue() {
	switch e := &r.Enemy; {
	case !r.Area.Rescue || !e.Alive() || !r.Hero.Alive():
	case !r.Returned:
		if e.HP*100 <= e.MaxHP*comesBackAt {
			r.comeBack()
		}
	case e.HP <= e.floor:
		r.Hero.calm()
		e.calm()
		r.cleared()
		r.watch(true)
		r.handOver()
	}
}
