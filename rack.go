package main

import (
	"fmt"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// rack is the screen with the loadouts that the player has saved, one on every hook.
func (h *hud) rack(g *core.Game, r *core.Rack, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	h.mark("hook", 100, 58, 2, solid, amber)
	h.text(core.TextLoadouts, 124, 18, 4, 0, ivory)
	p := &g.Profile
	for i := range core.Hooks {
		b := r.Buttons[i]
		x, y := h.slab(b.Area, i == r.Hook)
		t := r.Preset(i)
		if t.Name == "" {
			h.mark("hook", x+30, y+56, 2, solid, locked)
			h.text(b.Label, x+56, y+29, 2, 0, locked)
			continue
		}
		c := ivory
		if r.On(i) {
			c = gold
			h.text(core.TextIsOn, x+304, y+9, 2, 1, gold)
		}
		h.text(b.Label, x+12, y+9, 2, 0, c)
		for j, id := range p.Fit(t, r.Practice) {
			s := core.SkillByID(id)
			h.framed(s, 0, x+32+float32(j)*46, y+52, 32, 2, hue(s.Color), rl.White)
		}
	}

	h.panelFrom(322)
	for i, id := range r.Loadout() { // what is on the hook, or what would be
		s, x := core.SkillByID(id), 16+float32(i%2)*318
		y := 330 + float32(i/2)*34
		h.text(pieceNames[i], x, y, 2, 0, locked)
		h.text(s.Name, x+86, y, 2, 0, rl.ColorLerp(hue(s.Color), rl.White, 0.3))
	}
	for i, b := range r.Buttons[r.Action() : len(r.Buttons)-1] {
		if b.Disabled {
			h.shutAction(b)
			continue
		}
		h.action(b.Label, b.Area, i == 0)
	}
	h.selection(r.ButtonList)
}

// shutAction is a button that can do nothing now.
func (h *hud) shutAction(b core.Button) {
	a := b.Area
	box(float32(a.X), float32(a.Y)+6, float32(a.W), float32(a.H)-12, shut)
	h.write(b.Label, float32(a.X+a.W/2), float32(a.Y+a.H/2)-14, 4, 0.5, 0, locked)
}

// panelFrom is the ground for what describes the choice, down from y.
func (h *hud) panelFrom(y float32) {
	box(0, y, screenWidth, screenHeight-y, with(ink, 0.88))
}

// names is the screen with the words that a loadout can be called.
func (h *hud) names(n *core.Names, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	h.text(fmt.Sprintf(core.TextNowNamed, n.Now()), 88, 24, 3, 0, ivory)
	h.pager(n.Page, n.Pages(), n.ButtonList)
	for i, b := range n.Buttons[:len(core.NameTabs)] {
		x, y := h.slab(b.Area, i == n.Tab)
		c := ivory
		if i == n.Tab {
			c = gold
		}
		h.text(b.Label, x+float32(b.Area.W)/2, y+28, 2, 0.5, c)
	}
	if n.Cells() == 0 {
		h.text(core.TextNoNames, 320, 280, 3, 0.5, locked)
	}
	for i := range n.Cells() {
		b := n.Buttons[len(core.NameTabs)+i]
		x, y := h.slab(b.Area, false)
		at, c := x+30, ivory
		if s := core.SkillByID(n.Key(i)); s != nil {
			h.framed(s, 0, at, y+38, 32, 2, hue(s.Color), rl.White)
		} else {
			var s core.Status
			if s.UnmarshalText([]byte(n.Key(i))) == nil {
				h.status(s, at, y+38, 32, rl.White)
				if color, ok := statusColors[s]; ok {
					c = color
				}
			}
		}
		rows := lines(b.Label, 2, 148)
		h.paragraph(b.Label, x+54, y+38-float32(len(rows))*10, 2, 0, 148, c)
	}
	h.selection(n.ButtonList)
}
