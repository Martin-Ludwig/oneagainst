package main

import "oneagainst/core"

// tip shows what would help after a defeat, in one or two lines with the middle at y.
func (h *hud) tip(t core.Advice, y, alpha float32) {
	if !t.On() {
		return
	}
	const z, room, side = 2, 500, 56
	text := lines(t.Text, z, room)
	width := textWidth(core.TextTip, z)
	for _, line := range text {
		width = max(width, textWidth(line, z))
	}
	height := float32(20*len(text)) + 32
	x, top := 320-(width+side+14)/2, y-height/2
	box(x-2, top-2, width+side+18, height+4, with(gold, alpha))
	box(x, top, width+side+14, height, with(ink, alpha))
	h.mark(t.Sign, x+28, y+14, 2, solid, with(gold, alpha))
	h.text(core.TextTip, x+side, top+6, z, 0, with(gold, alpha))
	for i, line := range text {
		h.text(line, x+side, top+26+20*float32(i), z, 0, with(ivory, alpha))
	}
}
