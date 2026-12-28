package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rule of the boss in front of the open door, see core/queue.go: when he
// lets the heroes go first, when one can push in, and how long he cannot believe it.

const (
	stripes   = 20 // on a whole ring
	insideHis = 14 // his own bar lies so far inside the ring of the hero
)

// striped is the color of a stripe. Light and dark can be told apart without colors.
func striped(i int) rl.Color {
	if i%2 == 0 {
		return rl.Color{R: 255, G: 250, B: 232, A: 255}
	}
	return ink
}

// queuePose names what the Doorman does that others do not.
func queuePose(e *core.Enemy) string {
	switch m := e.Manners; {
	case m.Outraged():
		return "shock"
	case e.Bar.Move != nil:
		return ""
	case m.Waits > 0:
		return "wait"
	case e.HP*2 < e.MaxHP:
		return "sulk"
	}
	return ""
}

// queued draws what one needs to know about his manners.
func (h *hud) queued(d dial, foe *core.Fighter) {
	m := foe.Manners
	if m == nil {
		return
	}
	if m.Outraged() {
		h.outraged(d, m)
		return
	}
	for i := range m.Steps { // his next move is harder
		x, y := d.x+0.95*d.r+38, d.top+4-float32(16*i)
		for _, edge := range [...]float32{4, 0} {
			c := ink
			if edge == 0 {
				c = gold
			}
			for side := range 2 {
				s := float32(side*2 - 1)
				rl.DrawLineEx(rl.Vector2{X: x, Y: y - 5}, rl.Vector2{X: x + 11*s, Y: y + 5}, 4+edge, c)
			}
		}
	}
	d.r -= insideHis
	if m.Waits > 0 { // an empty ring: he does nothing until a skill lands
		d.arc(d.r, 0, 1, 7, with(ink, 0.45))
		d.arc(d.r, 0, 1, 3, with(ivory, 0.45+0.35*pulse(1.5)))
		return
	}
	if !foe.MayPush() {
		return
	}
	d.arc(d.r, 0, 1, 7, with(ink, 0.5))
	for i := stripes / 2; i < stripes; i++ { // here one can push in, also while it fills up
		d.arc(d.r, float32(i)/stripes, float32(i+1)/stripes, 7, striped(i))
	}
	p := foe.Bar.Progress()
	d.arc(d.r, 0, min(p, 0.5), 3, lightOf(foe.Bar.Move))
	x, y := d.at(p, d.r)
	if p >= 0.5 {
		h.shine(x, y, 70, 70, with(gold, 0.6+0.4*pulse(4)))
	}
	diamond(x, y, 9, ink)
	diamond(x, y, 6, rl.White)
}

// outraged says how long he stands there with his mouth open.
func (h *hud) outraged(d dial, m *core.Manners) {
	const wide, high = 112, 10
	z := float32(3)
	if m.Since < 200*time.Millisecond {
		z *= pop(m.Since)
	}
	top := max(d.top-38, 24)
	h.text(core.TextOutraged, d.x, top, z, 0.5, gold)
	x, y := d.x-wide/2, top+34
	box(x-3, y-3, wide+6, high+6, ink)
	left := wide * float32(m.Shocked) / float32(max(m.Whole, 1))
	for i := range stripes / 2 {
		at, w := float32(i)*wide/(stripes/2), float32(wide)/(stripes/2)
		if at < left {
			c := gold
			if i%2 == 0 {
				c = striped(0)
			}
			box(x+at, y, min(w, left-at), high, c)
		}
	}
}
