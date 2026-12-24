package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// chain hangs the skills of a loadout on a chain across the top.
func (h *hud) chain(p *core.Profile, l *core.Loadout, chosen int, buttons []core.Button) {
	const up = 44 // so much higher than it was painted
	h.piece(rl.Rectangle{X: 0, Y: 168, Width: 320, Height: 27}, 320, 77-up, pixel, rl.White)
	h.mark("door", 30, 66, 2, solid, with(ivory, 0.9)) // the way out, below the chain
	for i, id := range l {
		a := buttons[i].Area
		x := float32(a.X) + float32(a.W)/2
		u := (x - 320) / 320
		y := 62 + 26*(1-u*u) - up
		h.piece(rl.Rectangle{X: 320, Y: 168, Width: 20, Height: 39}, x, y+32, pixel, rl.White)
		s := core.SkillByID(id)
		if i == chosen {
			h.shine(x, y+118, 260, 260, with(hue(s.Color), 0.6))
		}
		h.ringed(p, s, i, x, y+118, i == chosen)
	}
}

// equipment shows the loadout and what the chosen skill does.
func (h *hud) equipment(g *core.Game, r *core.Rings, view *scene) {
	view.drawMenu(0.3, false)
	p := &g.Profile
	h.chain(p, r.Loadout(), r.Slot, r.Buttons)

	s := core.SkillByID(r.Loadout()[r.Slot])
	light := rl.ColorLerp(hue(s.Color), rl.White, 0.3)
	box(0, 262, screenWidth, screenHeight-262, with(ink, 0.88))
	h.text(s.Name, 16, 274, 4, 0, light)
	z := float32(3)
	if s.Passive != nil || len(lines(s.Text, z, 420)) > 4 { // there is more to say
		z = 2
	}
	y := h.paragraph(s.Text, 16, 314, z, 0, 420, rl.White)
	if core.SideHeal(s, r.Slot) {
		y = h.paragraph("Heals only half in a free slot", 16, y+4, 2, 0, 420, gold)
	}
	if s.Passive != nil {
		y = h.paragraph(s.Passive.Text, 16, y+4, 2, 0, 420, light)
	}
	if gem := p.GemIn(s.ID); gem != nil {
		h.stone(gem, 26, y+18, 1, rl.White)
		h.paragraph(gem.Describe(r.Slot), 46, y+11, 2, 0, 390, rl.ColorLerp(hue(gem.Color), rl.White, 0.3))
	}
	for i, b := range r.Buttons[r.Skills : len(r.Buttons)-1] {
		if i > 0 {
			a := b.Area
			box(float32(a.X)-2, float32(a.Y)+4, float32(a.W)+4, float32(a.H)-8, locked)
			box(float32(a.X), float32(a.Y)+6, float32(a.W), float32(a.H)-12, ink)
		}
		h.action(b.Label, b.Area, i == 0)
	}
	h.selection(g, r.ButtonList)
}
