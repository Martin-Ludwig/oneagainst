package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The table with the words that a skill uses: a sign, the name and what it means.
const (
	termRow   = 52
	termName  = 60
	termText  = 212
	termWidth = 412
)

// termMarks are the signs of the words that are no status.
var termMarks = map[string]string{
	"combo": "swords", "follow": "onward", "link": "hook", "passive": "star", "lasting": "onward", "interrupt": "kick", "early": "check",
	"big": "steelBig", "debuff": "venom", "buff": "steel", "energy": "", "cooldown": "recharge", "load": "cast",
}

// info explains a skill and below it all the words it uses.
func (h *hud) info(m *core.Info, view *scene) {
	view.drawMenu(0.2, nil)
	s := m.Skill
	h.leave(0.9)
	h.framed(s, 0, 104, 38, 48, 2, hue(s.Color), rl.White)
	h.text(s.Name, 142, 11, 4, 0, rl.ColorLerp(hue(s.Color), rl.White, 0.3))
	h.text("For "+pieceNames[core.PieceFor(s)], 142, 52, 2, 0, locked)
	h.pager(m.Page, m.Pages(), m.ButtonList)

	box(0, 76, screenWidth, screenHeight-76, with(ink, 0.88))
	x := float32(16)
	for _, f := range m.Facts { // the signs that stand alone elsewhere are explained here
		h.costSign(termMarks[f.Key], s.Energy() > 0, x+costSign/2, 95, ivory)
		h.text(f.Text, x+22, 88, 2, 0, gold)
		x += 22 + textWidth(f.Text, 2) + 26
	}
	z := float32(3)
	if len(m.Terms) > 3 { // the table needs the room
		z = 2
	}
	y := h.effects(s, 112, z, 600) + 10
	if len(m.Terms) > 0 {
		box(16, y, screenWidth-32, 2, with(locked, 0.5))
	}
	y += 14
	for _, t := range m.Terms {
		h.term(t, y)
		y += termRow
	}
	h.selection(m.ButtonList)
}

// term is one row of the table, with its upper edge at y.
func (h *hud) term(t core.Term, y float32) {
	const x, mid = 32, 18
	name := t.Name
	color := ivory
	if t.Status != 0 {
		h.status(t.Status, x, y+mid, 32, rl.White)
		if c, ok := statusColors[t.Status]; ok {
			color = c
		}
	} else {
		h.sign(termMarks[t.Key], x, y+mid, 2, ivory)
	}
	h.text(name, termName, y, 2, 0, color)
	h.text(t.Most, termName, y+20, 2, 0, locked)
	h.paragraph(t.Text, termText, y, 2, 0, termWidth, rl.White)
}

// sign draws a mark with its middle at x, y, a large one smaller. Without a name it is
// energy, which is a crystal everywhere.
func (h *hud) sign(name string, x, y, z float32, c rl.Color) {
	if name == "" {
		diamond(x, y, 7*z+3, ink)
		diamond(x, y, 7*z, force)
		return
	}
	m := marks[name]
	if m.h > 17 || m.w > 19 && z > 2 {
		z--
	}
	h.mark(name, x, y+m.h*z/2, z, solid, c)
}

// infoSign is an i in a circle around x, y: there is more to read.
func (h *hud) infoSign(x, y, r float32) {
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, r+2, ink)
	rl.DrawCircleV(at, r, ivory)
	w := round(r / 3)
	box(round(x-w/2), round(y-r*0.62), w, w, ink)
	box(round(x-w/2), round(y-r*0.12), w, round(r*0.75), ink)
}
