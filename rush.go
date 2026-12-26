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
		box(x-width/2+2, 92, width-4, 148, with(ink, 0.78))
		box(x-width/2+4, 94, width-8, 144, with(c, 0.6))
		h.portrait(&core.Entry{Known: true, Foe: &a.Boss}, x, 206, width-12, 104)
		if m.Outcome != core.Fighting && i < m.Beaten {
			h.mark("check", x, 234, 1.5, solid, gold)
		}
	}

	h.text(fmt.Sprintf(core.TextRushRules, len(m.Bosses), core.RushHeals), 320, 256, 2, 0.5, ivory)
	if text := m.Result(); text != "" {
		c := ivory
		if m.Outcome == core.Won {
			c = gold
		}
		h.text(text, 320, 290, 4, 0.5, c)
		h.text(core.Clock(m.Time), 320, 338, 3, 0.5, ivory)
	} else if best := g.Profile.BestRush(m.World); best > 0 {
		h.mark("trophy", 320-textWidth(core.TextRushBest, 3)/2-24, 338, 2, solid, gold)
		h.text(fmt.Sprintf(core.TextRushBest, core.Clock(best)), 320, 310, 3, 0.5, gold)
	}
	h.action(m.Buttons[0].Label, m.Buttons[0].Area, true)
	h.action(m.Buttons[1].Label, m.Buttons[1].Area, false)
	if h.keys {
		h.key("X", 306, 400)
	}
	h.selection(m.ButtonList)
}
