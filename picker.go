package main

import (
	"slices"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// slotNames are what the four slots are for.
var slotNames = [...]string{"Attack", "Heal", "Free", "Free"}

// picker is the screen for a loadout: the four slots on top, one set of skills
// below and in words what the chosen skill does.
func (h *hud) picker(g *core.Game, p *core.Picker, view *scene) {
	view.drawMenu(0.25, false)
	h.leave(0.9)

	loadout := p.Loadout()
	for i, id := range loadout {
		a := p.Buttons[i].Area
		s, x := core.SkillByID(id), float32(a.X)+float32(a.W)/2
		c, tint, edge := hue(s.Color), rl.Color{R: 150, G: 144, B: 160, A: 255}, float32(2)
		if i == p.Slot {
			box(float32(a.X), 0, float32(a.W), 98, with(ivory, 0.22))
			c, tint, edge = rl.White, rl.White, 4
		}
		h.framed(s, 0, x, 44, 72, edge, c, tint)
		h.text(slotNames[i], x, 84, 2, 0.5, ivory)
	}

	set := p.Set()
	for i, sign := range [...]string{"door", "onward"} {
		a := p.Buttons[len(loadout)+i].Area
		h.mark(sign, float32(a.X+a.W/2), float32(a.Y)+54, 3, solid, ivory)
	}
	h.text(set.Name, 320, 112, 4, 0.5, rl.ColorLerp(hue(set.Color), rl.White, 0.25))
	const gap = 14
	for i := range p.Pages() {
		c := rl.Color{R: 109, G: 99, B: 120, A: 255}
		if i == p.Page {
			c = rl.White
		}
		box(320+(float32(i)-float32(p.Pages()-1)/2)*gap-3, 150, 6, 6, c)
	}

	for i, s := range p.Cells {
		a := p.Buttons[core.FirstCell+i].Area
		x, y := float32(a.X)+float32(a.W)/2, float32(236)
		equipped, usable := loadout[p.Slot] == s.ID, p.Usable(s)
		c, tint, edge := hue(s.Color), rl.White, float32(2)
		if !usable {
			c, tint = rl.Color{R: 84, G: 76, B: 98, A: 255}, rl.Color{R: 70, G: 66, B: 84, A: 255}
		}
		if s == p.Focus {
			c, edge = rl.White, 4
		}
		h.framed(s, 0, x, y, min(88, float32(a.W)-12), edge, c, tint)
		if !usable {
			h.mark("lock", x, y+22, 2, solid, ivory)
		}
		switch { // a tab, not only a color
		case equipped:
			box(x-24, 285, 48, 6, rl.White)
		case slices.Contains(loadout[:], s.ID):
			box(x-12, 285, 24, 6, locked)
		}
	}
	h.describe(p.Focus, p.Usable(p.Focus))
	if i := loadout.Blocked(p.Slot, p.Focus.ID); i >= 0 {
		h.text("In your "+slotNames[i]+" slot", 16, 460, 2, 0, gold)
	} else if core.SideHeal(p.Focus, p.Slot) && p.Usable(p.Focus) {
		h.text("Heals only half in a free slot", 16, 460, 2, 0, gold)
	}
	h.selection(g, p.ButtonList)
}

// describe says what a skill does, in the lower part of the screen.
func (h *hud) describe(s *core.Skill, usable bool) {
	box(0, 298, screenWidth, screenHeight-298, with(ink, 0.86))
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

	y := h.paragraph(s.Text, 16, 346, 3, 0, 600, rl.White)
	if s.Passive != nil {
		h.mark("star", 25, y+22, 2, solid, light)
		h.paragraph(s.Passive.Text, 46, y+4, 2, 0, 580, light)
	}
	if !usable {
		h.mark("lock", 27, 474, 1, solid, ivory)
		where := "Scouts find it in " + setOf(s).Place
		if s.Rare() {
			where = "Rare. " + where
		}
		h.text(where, 46, 460, 2, 0, gold)
		return
	}
	if len(s.Stages) > 1 { // the way of the combo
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
