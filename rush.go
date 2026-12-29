package main

import (
	"fmt"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// rush shows all bosses of a world, how many of them fell and what the best time is.
func (h *hud) rush(g *core.Game, m *core.Rush, view *scene) {
	view.drawMenu(0.3, nil)
	h.leave(0.9)
	h.text(core.TextRush, 84, 24, 4, 0, ivory)
	h.text(m.World.Name, 620, 32, 3, 1, gold)

	for _, b := range m.Buttons[3:] {
		i := int(b.Area.X) / 206
		rule := &core.RushRules[i]
		x, y := h.slab(b.Area, rule == m.Rule)
		h.text(b.Label, x+float32(b.Area.W)/2, y+24, 3, 0.5, ivory)
		if g.Profile.BestRush(m.World, rule) > 0 {
			h.mark("trophy", x+float32(b.Area.W)-16, y+24, 1, solid, gold)
		}
	}

	names := make([]string, len(m.Bosses))
	for i, a := range m.Bosses {
		names[i] = lookOf(a.Boss.Name).figure
	}
	h.keepPortraits(names)
	width := min(608/float32(len(m.Bosses)), 150)
	left := 320 - width*float32(len(m.Bosses))/2
	for i, a := range m.Bosses {
		x := left + width*(float32(i)+0.5)
		c := rl.Color{R: 78, G: 64, B: 92, A: 255}
		if m.Outcome == core.Lost && i == m.Beaten { // here it ended
			c = rl.Color{R: 122, G: 46, B: 62, A: 255}
		}
		box(x-width/2+2, 156, width-4, 116, with(ink, 0.78))
		box(x-width/2+4, 158, width-8, 112, with(c, 0.6))
		h.portrait(&core.Entry{Known: true, Foe: &a.Boss}, x, 248, width-12, 86)
		if m.Outcome != core.Fighting && i < m.Beaten {
			h.mark("check", x, 268, 1, solid, gold)
		}
	}

	if m.Outcome == core.Lost && m.Tip.On() {
		h.text(m.Result()+", "+core.Clock(m.Time), 320, 278, 3, 0.5, ivory)
		h.tip(m.Tip, 346, 1)
	} else {
		h.text(m.Rule.Text, 320, 278, 2, 0.5, ivory)
		h.text(fmt.Sprintf(core.TextRushHeals, m.Rule.Heals), 320, 298, 2, 0.5, ivory)
	}
	if text := m.Result(); m.Outcome == core.Lost && m.Tip.On() {
		// it stands above the tip
	} else if text != "" {
		c := ivory
		if m.Outcome == core.Won {
			c = gold
		}
		h.text(text, 320, 322, 3, 0.5, c)
		h.text(core.Clock(m.Time), 320, 350, 3, 0.5, ivory)
	} else if best := g.Profile.BestRush(m.World, m.Rule); best > 0 {
		h.mark("trophy", 320-textWidth(core.TextRushBest, 3)/2-28, 354, 2, solid, gold)
		h.text(fmt.Sprintf(core.TextRushBest, core.Clock(best)), 320, 338, 3, 0.5, gold)
	}
	h.action(m.Buttons[0].Label, m.Buttons[0].Area, true)
	h.action(m.Buttons[1].Label, m.Buttons[1].Area, false)
	if h.keys {
		h.key("X", 306, 400)
	}
	h.selection(m.ButtonList)
}
