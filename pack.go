package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// pack shows a booster pack: closed, or with its skills coming out one after
// the other.
func (h *hud) pack(g *core.Game, p *core.Pack, view *scene) {
	view.drawMenu(0.3, false)
	set := setOf(p.Skills[0])
	color := hue(set.Color)
	if !p.Open {
		h.text(core.TextPack, 320, 24, 5, 0.5, rl.White)
		h.text(set.Place, 320, 70, 3, 0.5, rl.ColorLerp(color, rl.White, 0.3))
		h.shine(320, 250, 460, 520, with(color, 0.5+0.3*pulse(0.7)))
		h.mark("booster", 320, 250+27*9/2+4*pulse(0.7), 9, solid, color)
		h.action(p.Buttons[0].Label, core.Rect{X: 190, Y: 392, W: 260, H: 88}, true)
		return
	}

	h.text(core.TextNewSkills, 320, 18, 5, 0.5, rl.White)
	const apart = 200 * time.Millisecond
	left := 320 - float32(len(p.Skills))*103
	for i, s := range p.Skills {
		in := smooth(float32(p.Age-time.Duration(i)*apart) / float32(350*time.Millisecond))
		if in <= 0 {
			continue
		}
		x := left + float32(i)*206 + 5
		h.shine(x+98, 224, 400, 520, with(hue(s.Color), 0.8*(1-in)+0.25))
		h.card(s, x, 64+(1-in)*60, 196, 316)
	}
	for i, b := range p.Buttons {
		if !b.Disabled {
			h.action(b.Label, b.Area, i == 0)
		}
	}
	h.selection(g, p.ButtonList)
}

// card describes a skill on a card of its own.
func (h *hud) card(s *core.Skill, x, y, w, height float32) {
	const edge = 3
	mid, light := x+w/2, rl.ColorLerp(hue(s.Color), rl.White, 0.3)
	box(x-edge, y-edge, w+2*edge, height+2*edge, hue(s.Color))
	box(x, y, w, height, rl.Color{R: 24, G: 18, B: 34, A: 255})
	h.framed(s, 0, mid, y+62, 96, 2, hue(s.Color), rl.White)
	h.pips(s, -1, mid, y+126, 1)
	h.text(s.Name, mid, y+140, 2, 0.5, light)
	next := h.paragraph(s.Text, mid, y+166, 2, 0.5, w-12, ivory)
	if s.Passive != nil {
		h.paragraph(s.Passive.Text, mid, next+6, 2, 0.5, w-12, light)
	}
}

// action is a button in words, a light one for the usual next step.
func (h *hud) action(label string, a core.Rect, usual bool) {
	x, y, w, height := float32(a.X), float32(a.Y)+6, float32(a.W), float32(a.H)-12
	if usual {
		box(x, y, w, height, ivory)
		h.write(label, x+w/2, y+24, 4, 0.5, 0, ink)
		return
	}
	box(x, y, w, height, with(ink, 0.8))
	h.text(label, x+w/2, y+24, 4, 0.5, ivory)
}
