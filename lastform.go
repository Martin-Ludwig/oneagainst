package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows what is done by hand in the last world of the first saga: a form, a
// search among boxes and a bowl of soup. See core/form.go.

// form is a sheet with three boxes to tick. It is right when none of them is.
func (h *hud) form(f *core.Form, view *scene) {
	view.drawMenu(0.25, nil)
	const x, y, w, tall = 104, 16, 432, 376
	box(x+8, y+8, w, tall, with(ink, 0.6))
	box(x, y, w, tall, paper)
	box(x+10, y+10, w-20, 2, with(ink, 0.35))
	h.write(core.TextFormAsks, 320, y+30, 3, 0.5, 0, ink)
	box(x+40, y+66, w-80, 2, with(inkRed, 0.7))
	for i, label := range core.FormBoxes {
		r := f.Buttons[i].Area
		at := float32(r.Y)
		left := float32(r.X) + 24
		box(left, at+20, 36, 36, ink)
		box(left+3, at+23, 30, 30, rl.White)
		if f.Ticked[i] {
			h.stampMark("check", left+18, at+38, 2, inkRed)
		}
		h.write(label, left+60, at+24, 4, 0, 0, ink)
	}
	if f.Line != "" {
		h.write(f.Line, 320, 364, 2, 0.5, 0, inkRed)
	}
	b := f.Buttons[len(core.FormBoxes)]
	h.action(b.Label, b.Area, true) // the A stands at what is selected
	h.selection(f.ButtonList)
}

// boxSearch shows the shelf with one sea after the other.
func (h *hud) boxSearch(s *core.BoxSearch, view *scene) {
	view.drawMenu(0.2, nil)
	h.text(core.TextAllSeas, 320, 84, 3, 0.5, ivory)
	box(0, 348, screenWidth, 16, rl.Color{R: 74, G: 54, B: 60, A: 255})
	box(0, 348, screenWidth, 3, rl.Color{R: 132, G: 100, B: 88, A: 255})
	for i, open := range s.Opened {
		x, y := float32(10+124*i), float32(208)
		h.crate(x+4, y, 112, 140, open)
		if s.Found && open && i == s.At() {
			h.shine(x+60, y+30, 260, 260, with(highWater, 0.6+0.3*pulse(0.8)))
			h.mark("wave", x+60, y+44, 3, solid, highWater)
		}
	}
	box(0, 380, screenWidth, 100, with(ink, 0.85))
	y := float32(412)
	if textWidth(s.Line, 3) > 600 {
		y = 398
	}
	h.paragraph(s.Line, 320, y, 3, 0.5, 600, ivory)
	if s.Found {
		h.mark("onward", 610, 466+3*pulse(0.7), 2, solid, ivory)
		return
	}
	h.leave(0.9)
	h.selection(s.ButtonList)
}

// crate is a wooden box with a label.
func (h *hud) crate(x, y, w, tall float32, open bool) {
	wood, dark := rl.Color{R: 176, G: 128, B: 88, A: 255}, rl.Color{R: 122, G: 84, B: 66, A: 255}
	box(x-3, y-3, w+6, tall+6, ink)
	box(x, y, w, tall, wood)
	for i := range 4 {
		box(x, y+float32(i+1)*tall/5, w, 3, dark)
	}
	box(x, y, 10, tall, dark)
	box(x+w-10, y, 10, tall, dark)
	if open {
		box(x+8, y+4, w-16, 38, ink)
		box(x-3, y-14, w+6, 12, ink) // the lid leans behind it
		box(x, y-12, w, 8, dark)
	}
	box(x+22, y+62, w-44, 46, paper)
	box(x+30, y+74, w-60, 4, with(ink, 0.6))
	box(x+30, y+84, w-60, 4, with(ink, 0.6))
	box(x+30, y+94, (w-60)/2, 4, with(inkRed, 0.8))
}

// bowl is the second one on the table, which nobody uses now.
func (h *hud) bowl(b core.Button) {
	x, y := h.slab(b.Area, false)
	mid, foot := x+56, y+86
	h.shine(mid, foot-20, 120, 90, with(amber, 0.3))
	clay, light := rl.Color{R: 206, G: 96, B: 84, A: 255}, rl.Color{R: 242, G: 150, B: 122, A: 255}
	for i, half := range [...]float32{36, 36, 32, 28, 20} {
		at := foot - 30 + float32(i)*6
		box(mid-half-2, at-2, 2*half+4, 10, ink)
	}
	for i, half := range [...]float32{36, 36, 32, 28, 20} {
		at := foot - 30 + float32(i)*6
		box(mid-half, at, 2*half, 6, clay)
		box(mid-half, at, 8, 6, light)
	}
	box(mid-32, foot-32, 64, 4, rl.Color{R: 246, G: 206, B: 130, A: 255})
	for i := range 3 {
		q := mod(float32(rl.GetTime())*0.4+float32(i)/3, 1)
		box(2*round((mid-14+14*float32(i)+4*sin(q*7))/2), foot-40-26*q, 4, 8, with(ivory, 0.5*(1-q)))
	}
	h.text(b.Label, x+110, y+50, 2, 0, ivory)
}
