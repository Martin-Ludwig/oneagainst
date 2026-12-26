package main

import (
	"fmt"
	"math"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// aim tells above the ship what the whole game is about.
func (h *hud) aim(p *core.Profile) {
	rl.DrawRectangleGradientV(0, 0, screenWidth, 44, with(ink, 0.75), with(ink, 0))
	h.text(p.Aim(), 84, 10, 2, 0, ivory)
	if p.Complete() {
		return
	}
	x, y := 84+textWidth(p.Aim(), 2)+18, float32(10)
	if x+textWidth(p.PartCount(), 2) > 440 { // the purse begins there
		x, y = 84, 32
	}
	h.text(p.PartCount(), x, y, 2, 0, gold)
}

// ship shows the parts of a world and what is known about the chosen one.
func (h *hud) ship(g *core.Game, s *core.Ship, view *scene) {
	view.drawMenu(0.3, nil)
	p := &g.Profile
	h.leave(0.9)
	h.title(s.ButtonList, s.Heading, 24)
	h.text(p.PartCount(), 620, 28, 3, 1, gold)
	for i, part := range s.Parts {
		x, y := h.slab(s.Buttons[i].Area, part == s.Focus)
		color, word, how := locked, "Missing", locked
		if p.Has(part) {
			color, word, how = ivory, "Found", gold
			h.shine(x+56, y+62, 130, 130, with(amber, 0.3))
		}
		h.partSign(p, part, x+56, y+110, 1)
		name := y + 44
		if textWidth(part.Name, 2) > 88 {
			name = y + 24
		}
		left := x + 102
		for _, line := range lines(part.Name, 2, 88) { // a long word begins above the sign
			left = min(left, x+190-textWidth(line, 2))
		}
		h.paragraph(part.Name, left, name, 2, 0, 88, color)
		h.text(word, x+102, y+66, 2, 0, how)
	}
	if at := len(s.Parts) + 2; at < len(s.Buttons) && s.Buttons[at].Label == core.TextBowl {
		h.bowl(s.Buttons[at])
	}
	h.tale(p, s.Focus)
	h.action(s.Buttons[len(s.Parts)].Label, s.Buttons[len(s.Parts)].Area, true)
	h.selection(s.ButtonList)
}

// tale tells what is known about a part.
func (h *hud) tale(p *core.Profile, part *core.Part) {
	const wide = 380 // the equipment is next to it
	box(16, 336, wide+28, 136, with(ink, 0.78))
	if !p.Has(part) {
		h.text(part.Name, 32, 350, 3, 0, locked)
		h.paragraph(part.Whereabouts(), 32, 380, 2, 0, wide, ivory)
		return
	}
	h.text(part.Name, 32, 344, 3, 0, gold)
	y := h.paragraph(part.Clue, 32, 374, 2, 0, wide, ivory)
	y = h.paragraph(part.Speaker+": "+part.Line, 32, y+3, 2, 0, wide, rl.ColorLerp(ivory, locked, 0.4))
	h.text(part.Log, 32, y+3, 2, 0, locked)
}

// partSign shows a part, only its shape as long as it is missing.
func (h *hud) partSign(p *core.Profile, part *core.Part, x, y, z float32) {
	tint := rl.White
	if !p.Has(part) {
		tint = rl.Color{R: 74, G: 66, B: 96, A: 255}
	}
	drawPart(h.parts, part.Key, x, y, z, tint)
}

// found is the scene after the first victory over a boss. The part is the
// brightest thing in it.
func (h *hud) found(g *core.Game, d *core.Discovery, view *scene) {
	p, part := &g.Profile, d.Part
	recorded := part.Key == "core" // Mainframe shows what it saw instead of itself
	view.drawFind(part, !recorded)
	if recorded {
		h.recording(360, 60, 248, 216)
	}
	in := smooth(float32(d.Age) / float32(500*time.Millisecond))
	drawAround(view.shadow, heroX, groundY+1, 220, 34, 0, white(0.8))
	h.shine(heroX, 204, 420, 380, with(gold, 0.42*in+0.08*pulse(0.4)))
	h.partSign(p, part, heroX, groundY, pixel)
	if core.WorldOf(part.Place()).After == "" { // only the first ones were to be auctioned
		h.lot(fmt.Sprintf(core.TextLot, p.PartsFound()), heroX+80, 222, sin(float32(view.now.Seconds())*1.6)*3, in)
	}

	box(0, 326, screenWidth, 154, with(ink, 0.9))
	box(0, 326, screenWidth, 3, gold)
	h.text(part.Name, 20, 342, 4, 0, gold)
	h.text(p.PartCount(), 620, 348, 3, 1, ivory)
	y := h.paragraph(part.Clue, 20, 384, 2, 0, 420, rl.White)
	h.paragraph(part.Speaker+": "+part.Line, 20, y+6, 2, 0, 420, rl.ColorLerp(ivory, locked, 0.4))
	if b := d.Buttons[0]; !b.Disabled {
		r := b.Area
		box(float32(r.X)+2, float32(r.Y)+4, float32(r.W)-10, float32(r.H)-12, ivory)
		h.write(b.Label, float32(r.X)+float32(r.W)/2-3, float32(r.Y)+31, 3, 0.5, 0, ink)
		h.selection(d.ButtonList)
	}
}

// recording is what a camera of Mainframe saw in the rain: Another, who carries
// the core.
func (h *hud) recording(x, y, w, height float32) {
	dark, green := rl.Color{R: 10, G: 40, B: 40, A: 255}, rl.Color{R: 150, G: 255, B: 220, A: 255}
	box(x-9, y-9, w+18, height+18, ink)
	box(x-6, y-6, w+12, height+12, rl.Color{R: 84, G: 78, B: 112, A: 255})
	rl.DrawRectangleGradientV(int32(x), int32(y), int32(w), int32(height), rl.Color{R: 30, G: 92, B: 84, A: 255}, dark)
	rl.BeginScissorMode(int32(x), int32(y), int32(w), int32(height))
	box(x, y+height-34, w, 34, rl.Color{R: 8, G: 30, B: 34, A: 255})
	const z = 3
	f, mid, foot := carrier, x+w/2+8, y+height-20
	h.shine(mid-40, foot-90, 200, 220, with(rl.Color{R: 120, G: 255, B: 210, A: 255}, 0.45))
	rl.DrawTexturePro(h.parts, f.source(), rl.Rectangle{X: mid + f.Left*z, Y: foot + f.Top*z, Width: f.W * z, Height: f.H * z}, rl.Vector2{}, 0, green)
	t := float32(rl.GetTime())
	for i := range 40 { // rain
		k := float32(i)
		at := y - 20 + mod(k*53+t*(300+k*4), height+40)
		box(x+mod(k*71-t*30, w), at, 2, 10+mod(k*7, 12), with(green, 0.22))
	}
	for row := float32(0); row < height; row += 4 {
		box(x, y+row, w, 2, with(ink, 0.28))
	}
	rl.EndScissorMode()
	if pulse(0.8) > 0.3 {
		box(x+12, y+12, 10, 10, rl.Color{R: 255, G: 64, B: 96, A: 255})
	}
	h.text("Rec", x+28, y+10, 2, 0, green)
	h.text("23:59", x+w-10, y+10, 2, 1, green)
}

func mod(a, b float32) float32 { return a - b*float32(math.Floor(float64(a/b))) }

// drawFind shows the place where a part was and, if it is there, the boss that
// had it.
func (s *scene) drawFind(part *core.Part, boss bool) {
	area := part.Place()
	s.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	s.visit(area.Set)
	s.fights = nil // the next fight starts afresh
	s.sway, s.rise, s.push, s.hush, s.flash = 0, 0, 0, 0, 0
	calm := rl.Color{R: 168, G: 164, B: 190, A: 255}
	sky, land := s.here.lit(1)
	sky, land = times(sky, calm), times(land, calm)
	s.drawBackdrop(sky, land, 1)
	s.drawTufts(land, true)
	if boss {
		look := lookOf(area.Boss.Name)
		fig := s.figure(look.figure)
		f := loop(fig.anim("idle"), s.now, 130*time.Millisecond)
		drawAround(s.shadow, foeX, groundY+1, 160, 30, 0, white(0.75))
		drawShadow(fig.base, f, foeX, groundY, 1, 0.46)
		drawFrame(fig.base, f, foeX, groundY, times(look.tint, rl.Color{R: 196, G: 190, B: 210, A: 255}))
	}
	s.light(func() { s.drawMotes(true) })
	s.drawMotes(false)
	s.drawTufts(land, false)
	s.layer(s.backdrop().near, 0, 292, 200, land)
}
