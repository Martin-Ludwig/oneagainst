package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// holdings says what everything is for that the player collects, one row for each.
func (h *hud) holdings(m *core.Purse, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	h.text(core.TextPurse, 84, 24, 4, 0, ivory)
	const step = 56
	for i, o := range m.Holdings {
		y := 80 + float32(i)*step
		box(8, y, 624, step-4, with(ink, 0.78))
		mid := y + step/2 - 2
		switch o.Key {
		case core.HoldsScrap:
			h.scrap(40, mid, 1.5, rl.White)
		case core.HoldsShards:
			h.rough(&core.Gems[0], 40, mid, 1.5, rl.White)
		case core.HoldsCrumbs:
			h.crumb(40, mid, 1.5, rl.White)
		default:
			h.sign(guideMarks[o.Key], 40, mid, 2, ivory)
		}
		h.text(o.Name, 72, y+8, 2, 0, gold)
		h.text(o.Amount, 72, y+29, 2, 0, ivory)
		text := lines(o.Text, 2, holdingWidth)
		at := mid - float32(len(text))*10
		for _, line := range text {
			h.text(line, holdingText, at+2, 2, 0, ivory)
			at += 20
		}
	}
	h.selection(m.ButtonList)
}

// Where the text of a row begins and how wide it may be.
const (
	holdingText  = 204
	holdingWidth = 416
)

// standing shows the rank, how far the next one is and the time of day in one line below
// the coins. It keeps to the upper edge, because places lie right below it.
func (h *hud) standing(p *core.Profile, y float32) {
	h.daytime(p.Day, 620, y+15)
	h.rankLine(p, 620-4*18-10, y)
}

// rankLine is the rank with a bar towards the next one, up to x.
func (h *hud) rankLine(p *core.Profile, x, y float32) {
	const wide = 48
	box(x-wide-4, y+3, wide+4, 12, ink)
	box(x-wide-2, y+5, wide, 8, groove)
	box(x-wide-2, y+5, round(wide*float32(p.XP)/float32(p.NextRankXP())), 8, gold)
	text := rankText(p)
	x -= wide + 12
	h.text(text, x, y, 2, 1, ivory)
	h.mark("badge", x-textWidth(text, 2)-12, y+16, 1, solid, rl.White)
}
