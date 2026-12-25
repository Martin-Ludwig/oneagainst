package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// lesson explains something new after a boss was beaten: what it is called, what it
// does and which skills have it.
func (h *hud) lesson(g *core.Game, l *core.Lesson, view *scene) {
	view.drawMenu(0.3, nil)
	in := smooth(float32(l.Age) / float32(500*time.Millisecond))
	y := 142 + (1-in)*40
	color, head := gold, core.TextNewEffect
	if c, ok := statusColors[l.Status]; ok {
		color = c
	}
	if l.Gem != nil {
		color, head = rl.ColorLerp(hue(l.Gem.Color), rl.White, 0.3), core.TextNewGems
	}
	h.text(head, 320, 24, 4, 0.5, ivory)
	h.shine(320, y, 420, 380, with(color, 0.35+0.1*pulse(0.4)))
	if l.Gem != nil {
		h.stone(l.Gem, 320, y, 5, rl.White)
	} else {
		h.status(l.Status, 320, y, 112, rl.White)
	}

	const top = 262
	box(0, top, screenWidth, screenHeight-top, with(ink, 0.9))
	box(0, top, screenWidth, 3, color)
	h.text(l.Name, 20, top+16, 5, 0, color)
	below := h.paragraph(l.Text, 20, top+64, 2, 0, 600, rl.White)
	h.text(l.Hint, 20, below+8, 2, 0, gold)
	const most = 4 // as many as there is room for
	for i, s := range l.Skills[:min(len(l.Skills), most)] {
		x := 52 + float32(i)*102
		h.framed(s, 0, x, 410, 48, 2, hue(s.Color), rl.White)
		h.paragraph(s.Name, x, 442, 2, 0.5, 98, ivory)
	}
	if b := l.Buttons[0]; !b.Disabled {
		h.action(b.Label, b.Area, true)
		h.selection(l.ButtonList)
	}
}
