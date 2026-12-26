package main

import (
	"strings"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The window in which people talk. A line of size 3 may fill three rows, a test counts
// them.
const (
	talkTop  = 342
	talkSize = 3
	talkRows = 3
	talkWide = 584
	talkStep = 34 // from row to row
)

// talk shows as much of a line as has been said. Whoever says it stands on a plate at the
// upper edge. All rows are set at once, so that no word jumps to the next one.
func (h *hud) talk(line string, letters int, all bool) { h.talkAt(talkTop, line, letters, all) }

func (h *hud) talkAt(top float32, line string, letters int, all bool) {
	const height = 480 - talkTop - 6
	who, what := core.Said(line)
	box(4, top, screenWidth-8, height, ink)
	box(6, top+2, screenWidth-12, height-4, with(gold, 0.75))
	box(8, top+4, screenWidth-16, height-8, rl.Color{R: 26, G: 19, B: 37, A: 255})
	if who != "" {
		w := textWidth(who, talkSize) + 28
		box(18, top-22, w+4, 36, ink)
		box(20, top-20, w, 32, voiceColor(who, ivory))
		h.write(who, 34, top-14, talkSize, 0, 0, ink)
	}
	y := top + 26
	for _, row := range lines(what, talkSize, talkWide) {
		n := len([]rune(row))
		h.write(string([]rune(row)[:min(letters, n)]), 28, y, talkSize, 0, 0, ivory)
		if letters -= n + 1; letters <= 0 { // the space at its end counts as well
			break
		}
		y += talkStep
	}
	if all {
		h.mark("onward", 612, top+height-10+3*pulse(0.7), 2, solid, gold)
	}
}

// skip is the way out of a conversation, in the top right corner.
func (h *hud) skip(alpha float32) {
	const label = core.TextSkip
	w := textWidth(label, 2) + 20
	left := 580 - w/2
	box(left, 16, w, 30, with(ink, 0.6*alpha))
	h.text(label, 580, 24, 2, 0.5, with(ivory, alpha))
	if h.keys {
		h.key("B", 624, 31)
	}
}

// chat lays a conversation over a screen.
func (h *hud) chat(t *core.Talk) {
	if !t.Speaking() {
		return
	}
	box(0, 0, screenWidth, screenHeight, with(ink, 0.35))
	box(456, 0, screenWidth-456, 64, with(ink, 0.92)) // the purse stands there
	h.say(t.Words)
	h.skip(1)
}

// say shows the first of the words.
func (h *hud) say(w core.Words) {
	letters, all := core.Heard(w.Lines[0], w.Age)
	h.talk(w.Lines[0], letters, all)
}

// talkFits reports whether a line has room in the window.
func talkFits(line string) bool {
	_, what := core.Said(line)
	return len(lines(strings.TrimSpace(what), talkSize, talkWide)) <= talkRows
}
