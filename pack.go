package main

import (
	"fmt"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// pack shows a booster pack, which is a lunch tin: closed, or with its rivets
// rolling out one after the other.
func (h *hud) pack(g *core.Game, p *core.Pack, view *scene) {
	if !p.Open {
		h.closedTin(p, view)
		return
	}
	view.drawMenu(0.25, nil)
	h.text(core.TextPack, 16, 8, 4, 0, rl.White)
	h.openTin(p)
	if p.Age < p.Plan.End {
		return
	}
	if len(p.Cards) == 0 { // from an older game
		h.text(core.TextMaterialFor, 320, 326, 2, 0.5, ivory)
		h.action(p.Buttons[0].Label, p.Buttons[0].Area, true)
		h.selection(p.ButtonList)
		return
	}

	c := p.Cards[p.Focus]
	s, state := c.Skill, p.State(c.Skill)
	h.describe(&g.Profile, s, state, false)
	switch {
	case state == core.InUse:
		h.text(fmt.Sprintf(core.TextInPiece, core.Pieces[core.PieceFor(s)].Name), 16, 456, 2, 0, gold)
	case state == core.Found:
		h.text(core.TextUnlockAt, 16, 456, 2, 0, gold)
	case c.Parts > 0:
		h.text(core.TextKnown, 16, 456, 2, 0, amber)
	}
	b := p.Buttons[len(p.Cards)]
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y)+4, float32(b.Area.W)-8, float32(b.Area.H)-30
	box(x, y, w, height, ivory)
	h.write(b.Label, x+w/2, y+11, 3, 0.5, 0, ink)
	h.underSandwich(p)
	h.selection(p.ButtonList)
}

// action is a button in words, a light one for the usual next step.
func (h *hud) action(label string, a core.Rect, usual bool) {
	x, y, w, height := float32(a.X), float32(a.Y)+6, float32(a.W), float32(a.H)-12
	z, face, c, edge := float32(4), with(ink, 0.8), ivory, float32(2)
	if usual {
		face, c, edge = ivory, ink, 0
	}
	box(x, y, w, height, face)
	rows := lines(label, z, w-16)
	if len(rows) > 1 || textWidth(label, z) > w-16 {
		z = 3
		rows = lines(label, z, w-6)
	}
	if len(rows) > 2 {
		z = 2
		rows = lines(label, z, w-16)
	}
	at := y + height/2 - (float32(len(rows))*10-3)*z/2
	for _, row := range rows {
		h.write(row, x+w/2, at, z, 0.5, edge, c)
		at += 10 * z
	}
}

// steps shows how far the task of the scouts in a is, with its middle at x. now
// makes the last step stand out, because it was just done.
func (h *hud) steps(done int, x, y, size, alpha float32, now bool) {
	gap := size + 8
	left := x - gap*float32(core.ScoutSteps-1)/2 - size/2
	for i := range core.ScoutSteps {
		at, c := left+float32(i)*gap, rl.Color{R: 72, G: 64, B: 84, A: 255}
		if i < done {
			c = amber
		}
		if now && i == done-1 {
			c = rl.ColorLerp(amber, rl.White, pulse(1.5))
		}
		box(at-2, y-2, size+4, size+4, with(ink, alpha))
		box(at, y, size, size, with(c, alpha))
	}
}
