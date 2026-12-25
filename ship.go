package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// aim tells next to the ship what the whole game is about.
func (h *hud) aim(p *core.Profile) {
	h.text(p.Aim(), 84, 18, 2, 0, ivory)
	h.text(p.PartCount(), 84, 40, 2, 0, gold)
}

// ship shows the six parts and what is known about the chosen one.
func (h *hud) ship(g *core.Game, s *core.Ship, view *scene) {
	view.drawMenu(0.3, nil)
	p := &g.Profile
	h.leave(0.9)
	h.text(s.Heading, 84, 24, 4, 0, ivory)
	h.text(p.PartCount(), 620, 28, 3, 1, gold)
	for i := range core.Parts {
		part := &core.Parts[i]
		x, y := h.slab(s.Buttons[i].Area, part == s.Focus)
		mid, color, word := x+98, locked, "Missing"
		if p.Has(part) {
			color, word = ivory, "Found"
		}
		h.partSign(p, part, mid, y+70, 0.7)
		h.text(part.Name, mid, y+74, 2, 0.5, color)
		h.text(word, mid, y+96, 2, 0.5, color)
	}
	h.tale(p, s.Focus)
	h.selection(s.ButtonList)
}

// tale tells what is known about a part.
func (h *hud) tale(p *core.Profile, part *core.Part) {
	box(16, 336, 608, 136, with(ink, 0.78))
	if !p.Has(part) {
		h.text(part.Name, 32, 350, 3, 0, locked)
		h.paragraph(part.Whereabouts(), 32, 384, 2, 0, 576, ivory)
		return
	}
	h.text(part.Name, 32, 350, 3, 0, gold)
	y := h.paragraph(part.Clue, 32, 384, 2, 0, 576, ivory)
	h.paragraph(part.Speaker+": "+part.Line, 32, y+8, 2, 0, 576, rl.ColorLerp(ivory, locked, 0.4))
}

// partSign shows a part, only its shape as long as it is missing.
func (h *hud) partSign(p *core.Profile, part *core.Part, x, y, z float32) {
	tint := rl.White
	if !p.Has(part) {
		tint = rl.Color{R: 60, G: 52, B: 78, A: 255}
	}
	drawPart(h.parts, part.Key, x, y, z, tint)
}

// found is the scene after the first victory over a boss.
func (h *hud) found(g *core.Game, d *core.Discovery, view *scene) {
	p, part := &g.Profile, d.Part
	view.drawFind(part)
	in := smooth(float32(d.Age) / float32(500*time.Millisecond))
	h.shine(heroX, 220, 300, 300, with(gold, 0.6*in))
	h.partSign(p, part, heroX, groundY, pixel)

	box(0, 330, screenWidth, 150, with(ink, 0.78))
	h.text(part.Name, 20, 342, 4, 0, gold)
	h.text(p.PartCount(), 620, 348, 3, 1, ivory)
	y := h.paragraph(part.Clue, 20, 384, 2, 0, 420, rl.White)
	h.paragraph(part.Speaker+": "+part.Line, 20, y+4, 2, 0, 420, ivory)
	if b := d.Buttons[0]; !b.Disabled {
		h.action(b.Label, b.Area, true)
		h.selection(d.ButtonList)
	}
}

// drawFind shows the boss that had a part, at home.
func (s *scene) drawFind(part *core.Part) {
	area := part.Place()
	s.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	s.visit(area.Set)
	s.fights = nil // the next fight starts afresh
	s.sway, s.rise, s.push, s.hush, s.flash = 0, 0, 0, 0, 0
	sky, land := s.here.lit(1)
	s.drawBackdrop(sky, land, 1)
	s.drawTufts(land, true)
	look := lookOf(area.Boss.Name)
	fig := s.figure(look.figure)
	f := loop(fig.anim("idle"), s.now, 130*time.Millisecond)
	drawAround(s.shadow, foeX, groundY+1, 160, 30, 0, white(0.75))
	drawShadow(fig.base, f, foeX, groundY, 0.46)
	drawFrame(fig.base, f, foeX, groundY, look.tint)
	s.light(func() { s.drawMotes(true) })
	s.drawMotes(false)
	s.drawTufts(land, false)
	s.layer(s.backdrop().near, 0, 292, 200, land)
}
