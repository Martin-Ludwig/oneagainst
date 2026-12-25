package main

import (
	"fmt"
	"slices"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// states are the words for how far the player has come with a skill.
var states = [...]string{
	core.Unfound: core.TextUnfound, core.Found: core.TextFound, core.Imprinted: core.TextImprinted, core.InUse: core.TextInUse,
}

// imprint is the screen for the skills of one piece of equipment.
func (h *hud) imprint(g *core.Game, m *core.Imprint, view *scene) {
	view.drawMenu(0.25, false)
	h.leave(0.9)
	h.piece(m.Slot, 114, 40, 1)
	h.text(core.Pieces[m.Slot].Name, 162, 16, 3, 0, ivory)
	p := &g.Profile
	if !m.Practice { // the training costs nothing
		h.scrap(172, 58, 1, rl.White)
		h.text(strconv.Itoa(p.Scrap), 190, 50, 2, 0, ivory)
	}
	if gem := core.GemOf(m.Focus.Set); gem != nil && m.Focus.Kind() == core.Elite && !m.Practice {
		h.rough(gem, 236, 58, 1, rl.White)
		h.text(strconv.Itoa(p.Raw[gem.ID]), 254, 50, 2, 0, ivory)
	}
	if m.Pages() > 1 {
		for i, sign := range [...]string{"door", "onward"} {
			a := m.Buttons[len(m.Cells)+i].Area
			h.mark(sign, float32(a.X+a.W/2), 50, 3, solid, ivory)
		}
		h.text(strconv.Itoa(m.Page+1)+"/"+strconv.Itoa(m.Pages()), 450, 32, 2, 0.5, ivory)
	}

	for i, s := range m.Cells {
		a := m.Buttons[i].Area
		x, y, w, height := float32(a.X), float32(a.Y), float32(a.W), float32(a.H)
		if s == m.Focus {
			box(x, y, w, height, rl.White)
			box(x+3, y+3, w-6, height-6, rl.Color{R: 78, G: 64, B: 92, A: 255})
		} else {
			box(x, y, w, height, with(ink, 0.6))
		}
		state := m.State(s)
		c, tint, words, note := hue(s.Color), rl.White, ivory, locked
		switch state {
		case core.Unfound:
			c, tint, words = rl.Color{R: 84, G: 76, B: 98, A: 255}, rl.Color{R: 70, G: 66, B: 84, A: 255}, locked
		case core.Found:
			note = good
		case core.InUse:
			note = gold
		}
		h.framed(s, 0, x+36, y+50, 48, 2, c, tint)
		if state == core.Unfound {
			h.mark("lock", x+36, y+62, 2, solid, ivory)
		}
		at := y + 28
		if len(lines(s.Name, 2, w-74)) > 1 {
			at -= 9
		}
		at = h.paragraph(s.Name, x+70, at, 2, 0, w-74, words)
		word := states[state]
		if m.Practice && state != core.InUse {
			word = setOf(s).Name
		}
		h.text(word, x+70, at+6, 2, 0, note)
	}

	h.describe(m.Focus, m.State(m.Focus))
	if i := m.PriceButton(); i >= 0 {
		scrap, raw := core.ImprintPrice(m.Focus)
		h.price(m.Buttons[i], scrap, raw, core.GemOf(m.Focus.Set))
		now := core.SkillByID(m.Loadout()[m.Slot])
		h.text(fmt.Sprintf(core.TextKeeps, now.Name), 16, 456, 2, 0, gold)
	}
	h.selection(g, m.ButtonList)
}

// describe says what a skill does, in the lower part of the screen.
func (h *hud) describe(s *core.Skill, state core.Known) {
	box(0, 292, screenWidth, screenHeight-292, with(ink, 0.88))
	light := rl.ColorLerp(hue(s.Color), rl.White, 0.3)
	h.text(s.Name, 16, 308, 4, 0, light)

	// Its price on the right: energy for all stages and the cooldown.
	x := float32(620)
	if s.Cooldown > 0 {
		label := strconv.Itoa(int(s.Cooldown.Seconds()))
		h.text(label+"s", x, 312, 3, 1, ivory)
		x -= textWidth(label+"S", 3) + 16
		h.mark("slow", x, 334, 2, solid, ivory)
		x -= 24
	}
	for i := len(s.Stages) - 1; i >= 0; i-- {
		n := s.Stages[i].Energy
		if n == 0 {
			continue
		}
		text, c := strconv.Itoa(max(n, -n)), force
		if n > 0 {
			text, c = "+"+text, rl.Color{R: 70, G: 160, B: 110, A: 255}
		}
		diamond(x-16, 322, 21, ink)
		diamond(x-16, 322, 18, c)
		h.text(text, x-16, 315, 2, 0.5, rl.White)
		x -= 40
	}

	z, width := float32(3), float32(600)
	if state == core.Found { // the button to imprint it needs room
		z, width = 2, 420
	}
	y := h.paragraph(s.Text, 16, 346, z, 0, width, rl.White)
	if s.Passive != nil {
		h.mark("star", 25, y+22, 2, solid, light)
		h.paragraph(s.Passive.Text, 46, y+4, 2, 0, width-30, light)
	}
	if state == core.Unfound {
		h.mark("lock", 27, 474, 1, solid, ivory)
		where := "Scouts find it in " + setOf(s).Place
		if s.Rare() {
			where = "Rare. " + where
		}
		h.text(where, 46, 460, 2, 0, gold)
		return
	}
	if state != core.Found && len(s.Stages) > 1 { // the way of the combo
		at := float32(608)
		for i := len(s.Stages) - 1; i >= 0; i-- {
			h.framed(s, i, at, 452, 32, 2, hue(s.Color), rl.White)
			at -= 44
		}
	}
}

// setOf is the set that s belongs to. There is always one.
func setOf(s *core.Skill) *core.Set {
	i := slices.IndexFunc(core.Sets, func(set *core.Set) bool { return set.ID == s.Set })
	return core.Sets[i]
}
