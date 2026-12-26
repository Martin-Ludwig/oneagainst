package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// parry lets the gate of the ring glow while a perfect finish would parry the big move of
// the foe.
func (h *hud) parry(d dial, hero, foe *core.Fighter) {
	if hero.Bar.Move == nil || !hero.MayParry(foe) {
		return
	}
	gate := float32(max(hero.Bar.Threshold(), 0)) / 100
	width := d.r * 0.14
	d.arc(d.r, gate-0.01, 1.01, width+10, with(gold, 0.35+0.35*pulse(3)))
	d.arc(d.r, gate, 1, width, gold)
}

// heavy is how large the big move of a foe flies at the hero, and the color around it. A
// parried one has shrunk and is pale.
func heavy(foe *core.Fighter, c rl.Color) (size float32, edge rl.Color) {
	switch {
	case foe.Weight == 0:
		return 56, c
	case foe.Parried:
		return 40, locked
	}
	return 72, c
}

// difficulty asks how hard the fights shall be.
func (h *hud) difficulty(m *core.Menu, view *scene) {
	view.drawMenu(0.45, nil)
	h.text(m.Heading, 320, 34, 4, 0.5, ivory)
	for i, text := range [...]string{core.TextEasyIs, core.TextNormalIs} {
		b := m.Buttons[i]
		y := float32(b.Area.Y)
		h.plate(b.Area)
		h.text(b.Label, 320, y+30, 4, 0.5, ivory)
		h.text(text, 320, y+86, 2, 0.5, ivory)
	}
	h.text(core.TextChangeLater, 320, 420, 2, 0.5, ivory)
}
