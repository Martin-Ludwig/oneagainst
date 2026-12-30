package main

import (
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The clock between the thumbs shows the basic attack, which goes on by itself: its picture
// in a ring that fills, and around it the energy that it brings. Pressed at the golden end it
// finishes the running move early.
const (
	clockX, clockY = 320, 382
	clockR         = 37 // of the ring

	lowClockY, lowClockR = 441, 22 // below the button of atonce.go
)

// landedShown is how long the ring around the foe stays after a skill took effect.
const landedShown = time.Second

// ringed reports whether the ring around the foe has something to show. It leaves the
// basic attack to the clock, unless a perfect finish of it would parry.
func ringed(hero, foe *core.Fighter) bool {
	l := hero.Last
	return !hero.Strikes() || hero.MayParry(foe) || l.Move != nil && l.Move.Skill.Slot != core.Auto && !l.Move.Skill.Instant() && l.Age < landedShown
}

func (h *hud) clock(f, foe *core.Fighter) {
	refused := time.Duration(0)
	for i, c := range f.Chains[1:] {
		if energy, _ := f.Ahead(i + 1); energy+f.Price(c.Next()) < 0 {
			refused = max(refused, c.Refused)
		}
	}
	c, waits, bar, basic := f.Chains[0], !f.Strikes(), f.Bar, f.Basic()
	owner, both := laneOf(f, f.ClockOf())
	if both { // it belongs to the one who lands next
		waits, bar, basic = !owner.Strikes, owner.Bar, owner.Basic
		if owner.Strikes {
			c.Stage = bar.Move.Stage
		}
	}
	hot := bar.InZone() && !bar.Missed && foe.Alive()
	clockY, clockR, around := float32(clockY), float32(clockR), float32(20)
	if h.low {
		clockY, clockR, around = lowClockY, lowClockR, 16
	}
	at := rl.Vector2{X: clockX, Y: clockY}
	if hot {
		h.shine(clockX, clockY, 6*clockR, 6*clockR, rl.White)
	}
	rl.DrawCircleV(at, clockR+around, ink)
	notches(clockX, clockY, clockR+around-7, f.Energy)

	color, tint := hue(c.Skill.Color), rl.White
	gate := with(ivory, 0.55)
	switch {
	case hot:
		gate = rl.White
	case c.Refused > 0: // too early
		gate = bad
	case bar.Missed:
		gate = locked
	}
	if waits { // a skill has its place in the bar
		color, tint = locked, rl.Color{R: 150, G: 144, B: 164, A: 255}
	}
	d := dial{x: clockX, y: clockY, r: clockR + 2.5}
	d.arc(d.r, 0, 1, 5, rl.Color{R: 74, G: 58, B: 78, A: 255})
	d.arc(d.r, float32(max(bar.Threshold(), 0))/100, 1, 5, gate)
	if both { // each bar at the foe shows it as well
		if bar.Move != nil && f.MayParry(foe) {
			d.arc(d.r, float32(max(bar.Threshold(), 0))/100, 1, 8, gold)
		}
	} else if !waits {
		h.parry(d, f, foe)
	}
	d.arc(d.r, 0, basic, 5, color)
	h.round(c.Skill, c.Stage, clockX+refusal(c.Refused), clockY, 2*(clockR-1), tint)
	if l := f.Last; l.Move != nil && l.Move.Skill == c.Skill && l.Age < buttonFlash {
		q := 1 - float32(l.Age)/float32(buttonFlash)
		h.shine(clockX, clockY, 4*clockR, 4*clockR, with(color, q))
		rl.DrawCircleV(at, clockR-1, with(rl.White, 0.5*q*q))
	}

	if h.keys {
		h.key(keyNames[core.KeyA], clockX+clockR*0.85, clockY-clockR*0.85)
	}
	x, y, edge := clockX+clockR*0.85+refusal(refused), float32(clockY+clockR), with(ivory, 0.8)
	if h.low { // or it leaves the screen
		x, y = x+12, y-6
	}
	if refused > 0 {
		edge = rl.White
	}
	diamond(x, y, 22, ink)
	diamond(x, y, 19, edge)
	diamond(x, y, 17, force)
	if f.Energy < 10 {
		h.text(strconv.Itoa(f.Energy), x, y-10, 3, 0.5, rl.White)
	} else { // or it hides the crystal
		h.text(strconv.Itoa(f.Energy), x, y-7, 2, 0.5, rl.White)
	}
	if h.low {
		return
	}
	h.pips(c.Skill, c.Stage, clockX, clockY+clockR+31, 1)
	h.text(core.TextAuto, clockX, clockY+clockR+42, 2, 0.5, ivory)
}

// notches are the energy as steps on a circle.
func notches(x, y, r float32, energy int) {
	const width, gap = 6, 5 // the gap in degrees
	for i := range core.MaxEnergy {
		from := float32(i)/core.MaxEnergy*360 - 90 + gap/2.0
		to := from + 360/float32(core.MaxEnergy) - gap
		c := rl.Color{R: 60, G: 52, B: 80, A: 255}
		if i < energy {
			c = rl.Color{R: 116, G: 164, B: 255, A: 255}
		}
		rl.DrawRing(rl.Vector2{X: x, Y: y}, r-width/2, r+width/2, from, to, 8, c)
	}
}
