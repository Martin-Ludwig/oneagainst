package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The picture of the mould, painted by art/act_yard.py: with something in it, and empty below.
const (
	mouldW, mouldH = 202, 91
	mouldY         = 92
	hollowX        = 90  // the middle of a hollow, from the edge of its half
	hollowSize     = 104 // of the skill in it
)

// caster is the screen on which one skill gives what it leaves behind to another.
func (h *hud) caster(c *core.Caster, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	h.text(core.TextMould, 100, 18, 4, 0, ivory)
	h.shine(320, 180, 620, 380, with(amber, 0.25))
	left := float32(screenWidth-2*mouldW) / 2
	if fetch([]string{"mould"}); have("mould") {
		if h.mould.ID == 0 {
			h.mould = loadTexture("mould", rl.FilterPoint)
		}
		src := rl.Rectangle{Width: mouldW, Height: mouldH}
		if c.From == nil {
			src.Y = mouldH
		}
		rl.DrawTexturePro(h.mould, src, rl.Rectangle{X: left, Y: mouldY, Width: 2 * mouldW, Height: 2 * mouldH}, rl.Vector2{}, 0, rl.White)
	}
	for i, s := range [...]*core.Skill{c.From, c.Into} {
		x, name, color := left+hollowX, c.Buttons[i].Label, locked
		if i == 1 {
			x = screenWidth - left - hollowX
		}
		if s != nil {
			h.round(s, 0, x, mouldY+mouldH-2, hollowSize, rl.White)
			name, color = s.Name, rl.ColorLerp(hue(s.Color), rl.White, 0.3)
		} else if !c.Buttons[i].Disabled {
			color = ivory
			h.text("+", x, mouldY+mouldH-24, 6, 0.5, with(ivory, 0.6+0.4*pulse(1)))
		}
		h.text(name, x, mouldY+2*mouldH+8, 3, 0.5, color)
	}
	color := ivory
	if c.Poured() {
		color = gold
	}
	h.paragraph(c.Text(), screenWidth/2, 324, 2, 0.5, 600, color)
	for i, b := range c.Buttons[2:4] {
		if b.Disabled {
			h.shutAction(b)
			continue
		}
		h.action(b.Label, b.Area, i == 1)
	}
	h.selection(c.ButtonList)
}

// mouldSign is the mould, small: one full half and an empty one, and the way between them.
func mouldSign(x, y float32) {
	x, y = round(x), round(y)
	for i, c := range [...]rl.Color{amber, ink} {
		left := x - 30 + float32(i)*34
		box(left-2, y-15, 30, 30, ink)
		box(left, y-13, 26, 26, ivory)
		box(left+5, y-8, 16, 16, c)
	}
	box(x-12, y-4, 24, 8, ink)
	box(x-10, y-2, 20, 4, amber)
}

// moulds is the list for one half of the mould.
func (h *hud) moulds(g *core.Game, m *core.Moulds, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	h.text(m.Title(), 100, 24, 3, 0, ivory)
	h.pager(m.Page, m.Pages(), m.ButtonList)
	for i, s := range m.Cells {
		x, y := h.slab(m.Buttons[i].Area, s == m.Focus)
		s = g.Profile.Upgraded(s)
		h.framed(s, 0, x+36, y+50, 48, 2, hue(s.Color), rl.White)
		h.labels(s.Name, "", x, y-13, ivory, ivory)
		h.costs(costs(s), x+67, y+80, 0, ivory)
	}
	s := m.Plain()
	h.panel()
	h.text(s.Name, 16, 304, 4, 0, rl.ColorLerp(hue(s.Color), rl.White, 0.3))
	h.effects(s, 349, 420)
	b := m.Buttons[len(m.Cells)]
	h.action(b.Label, b.Area, true)
	h.selection(m.ButtonList)
}

// pouredSign is what the mould has put into a skill, on its button. It is grey as long as it
// does not come again.
func (h *hud) pouredSign(f *core.Fighter, m *core.Move, x, y float32) {
	if m.From == nil {
		return
	}
	c, tint := gold, rl.White
	if f.Poured > 0 {
		c, tint = locked, rl.Color{R: 90, G: 86, B: 104, A: 255}
	}
	h.framed(m.From, 0, x, y, 26, 2, c, tint)
}
