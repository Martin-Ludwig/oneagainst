package core

import "time"

// The bosses on Marrow Bay. Two of them guard what helped them once, and each one asks
// for something else: many moves while the paint is wet, or one big one against the flag.
// The third is only too wide, and his waves go to whoever hit last.

// Paint is on a foe who paints himself. While it is wet it heals him, and every move that
// lands on it comes off and heals the hero a little. Whoever interrupts him keeps him dry.
type Paint struct {
	Wet    time.Duration // time left until it is dry
	Rubbed time.Duration // since some of it came off
	Coats  int           // so often he was done

	beat time.Duration // since it healed him
}

// Share is how much of the coat is still wet, from 1 to 0.
func (p *Paint) Share() float32 { return float32(p.Wet) / float32(PaintWet) }

// coat covers him anew.
func (p *Paint) coat() {
	p.Wet, p.beat = PaintWet, 0
	p.Coats++
}

// rub lets a move of the hero take some of the paint along, however often it hit. It
// reports whether there was any.
func (p *Paint) rub() bool {
	if p == nil || p.Wet == 0 {
		return false
	}
	p.Rubbed = 0
	return true
}

// dry lets time pass for a foe who paints himself.
func (e *Enemy) dry(dt time.Duration, hero *Fighter) {
	p := e.Paint
	if e.halved() {
		e.remark(textWatchSleeves)
	}
	p.Rubbed += dt
	if p.Wet == 0 {
		return
	}
	p.Wet = max(p.Wet-dt, 0)
	if p.beat += dt; p.beat >= time.Second {
		p.beat -= time.Second
		e.heal(paintHeals, true, hero)
	}
}

// Flag flies over a foe. As long as it is up it heals him. A big move that costs energy
// brings it down for a while. Then he does not heal and hits less hard, and has to pull it
// up again before anybody can lower it once more.
type Flag struct {
	Down time.Duration // time left until it is up again

	beat time.Duration
}

// Height is how far it is up, from 0 right after it came down to 1.
func (f *Flag) Height() float32 { return 1 - float32(f.Down)/float32(FlagDown) }

// lower brings the flag down if m is strong enough for that, and reports whether it was.
func (f *Flag) lower(m *Move) bool {
	if f == nil || f.Down > 0 || !m.Big || m.Energy >= 0 {
		return false
	}
	f.Down, f.beat = FlagDown, 0
	return true
}

// courage is what the damage is multiplied with. Nobody else has any.
func (f *Flag) courage() float64 {
	if f == nil || f.Down == 0 {
		return 1
	}
	return flagHits
}

// fly lets time pass for the foe under the flag.
func (e *Enemy) fly(dt time.Duration, hero *Fighter) {
	f := e.Flag
	if e.halved() {
		e.remark(textOneLeg)
	}
	if f.Down > 0 {
		f.Down = max(f.Down-dt, 0)
		return
	}
	if f.beat += dt; f.beat >= time.Second {
		f.beat -= time.Second
		e.heal(flagHeals, true, hero)
	}
}

// Slosh is a sky in a bay that is too small for it. A wave comes over the edge now and
// then and heals whoever hit last. The water leans that way before, so one always sees
// whose the next one is.
type Slosh struct {
	Hero  bool          // the hero hit last
	Since time.Duration // the last wave, or the fight began
	Waves int
	Mine  bool // the last one was for the hero
	Small int  // how often he shrank

	beat time.Duration
}

// Near is how close the next wave is, from 0 to 1.
func (s *Slosh) Near() float32 { return float32(s.Since) / float32(WaveEvery) }

// lean remembers who hit last.
func (s *Slosh) lean(hero bool) {
	if s != nil {
		s.Hero = hero
	}
}

// slosh lets time pass for the sky. He grows smaller twice and never larger again.
func (e *Enemy) slosh(dt time.Duration, hero *Fighter) {
	s := e.Slosh
	for s.Small < len(textSmaller) && e.HP*3 < e.MaxHP*(2-s.Small) {
		e.remark(textSmaller[s.Small])
		s.Small++
	}
	if s.beat += dt; s.beat >= time.Second {
		s.beat -= time.Second
		e.heal(blueHeals, true, hero)
	}
	if s.Since += dt; s.Since < WaveEvery {
		return
	}
	s.Since -= WaveEvery
	s.Waves++
	if s.Mine = s.Hero; s.Mine {
		hero.heal(waveHeals, false, &e.Fighter)
		hero.Deeds.Waves++
	} else {
		e.heal(waveHeals, false, hero)
	}
}

// touched is what a move that reached its foe does to these three. f made it.
func (f *Fighter) touched(m *Move, foe *Fighter) {
	if foe.Paint.rub() {
		f.heal(rubHeals, true, foe)
		f.Deeds.Rubbed++
	}
	f.Deeds.Lowered += one(foe.Flag.lower(m))
	foe.Slosh.lean(true)
	f.Slosh.lean(false)
}

// collectPoints counts moves that landed, and a perfect one twice.
func collectPoints(n int, area string) Task {
	return Task{
		Text: "Land " + times(n, "move") + ", perfect ones count twice", Need: n, What: "moves", Area: area,
		count: func(d deed) int { return d.points },
	}
}
