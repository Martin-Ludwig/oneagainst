package main

import (
	"oneagainst/core"
)

// arena shows the areas whose boss may be fought in a mode, what the mode is about and how
// the last fight went.
func (h *hud) arena(m *core.Arena, view *scene) {
	view.drawMenu(0.3, nil)
	h.leave(0.9)
	h.text(m.Mode.Name, 84, 24, 4, 0, ivory)

	names := make([]string, len(m.Areas))
	for i, a := range m.Areas {
		names[i] = lookOf(a.Boss.Name).figure
	}
	h.keepPortraits(names)
	first := len(m.Buttons) - len(m.Areas)
	for _, b := range m.Buttons[3:first] {
		h.text(b.Label, float32(b.Area.X+b.Area.W/2), 22, 5, 0.5, ivory)
	}
	for i, b := range m.Buttons[first:] {
		a := m.Areas[i]
		x, y := h.slab(b.Area, a.ID == m.Area.ID)
		w, height := float32(b.Area.W), float32(b.Area.H)
		h.portrait(&core.Entry{Known: true, Foe: &a.Boss}, x+w/2, y+height-10, w-14, height-22)
		if m.Outcome == core.Won && a.ID == m.Area.ID {
			h.mark("check", x+w-16, y+24, 1, solid, gold)
		}
	}

	h.text(m.Area.Place+": "+m.Area.Boss.Name, 320, 222, 3, 0.5, gold)
	if m.Outcome == core.Lost && m.Tip.On() {
		h.text(m.Result()+", "+core.Clock(m.Time), 320, 262, 3, 0.5, ivory)
		h.tip(m.Tip, 336, 1)
	} else {
		h.paragraph(m.Mode.Text, 320, 256, 2, 0.5, 520, ivory)
	}
	if text := m.Result(); m.Outcome == core.Lost && m.Tip.On() {
		// it stands above the tip
	} else if text != "" {
		c := ivory
		if m.Outcome == core.Won {
			c = gold
		}
		h.text(text, 320, 312, 3, 0.5, c)
		h.text(core.Clock(m.Time), 320, 344, 3, 0.5, ivory)
	}
	h.action(m.Buttons[0].Label, m.Buttons[0].Area, true)
	h.action(m.Buttons[1].Label, m.Buttons[1].Area, false)
	if h.keys {
		h.key("X", 306, 400)
	}
	h.selection(m.ButtonList)
}

// before says how many foes there are until the boss, left of the way to it.
func (h *hud) before(r *core.Run) {
	if n := r.Before(); n > 0 {
		h.text(core.BeforeBoss(n), 244, 21, 2, 1, ivory)
	}
}
