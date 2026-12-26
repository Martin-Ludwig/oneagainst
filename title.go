package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// cloth is the red of the scarf.
var cloth = rl.Color{R: 176, G: 44, B: 52, A: 255}

// opening shows the title above the hero in the meadow.
func (h *hud) opening(o *core.Opening, view *scene) {
	view.drawMenu(1, func() {})
	h.shade()
	in := smooth(float32(o.Age) / float32(500*time.Millisecond))
	h.shine(320, 118, 620, 230, with(amber, 0.3*in))
	h.banner(core.TitleLead, 320, 42-20*(1-in), in)
	h.text(core.TitleName, 320, 96, 10, 0.5, with(ivory, in))
	h.text(core.TextStart, 320, 416, 4, 0.5, with(ivory, in*(0.55+0.45*pulse(0.5))))
	h.text("v"+core.Version, 628, 452, 2, 1, with(ivory, 0.7*in))
	if h.keys {
		h.key("A", 320+textWidth(core.TextStart, 4)/2+26, 430)
	}
}

// banner writes s on a strip of red cloth with forked ends, with its middle at x.
func (h *hud) banner(s string, x, y, alpha float32) {
	const z, tall, tail = 3, 38, 30
	half := round(textWidth(s, z)/2) + 16
	dark := rl.Color{R: 104, G: 22, B: 42, A: 255}
	for row := float32(0); row < tall; row += 2 { // the ends hang a little lower
		notch := round(min(row, tall-1-row)*0.7/2) * 2
		for _, end := range [...]float32{x - half - tail + notch, x + half - 8} {
			box(end-2, y+row+8, tail+12-notch, 2, with(ink, alpha))
			box(end, y+row+8, tail+8-notch, 2, with(dark, alpha))
		}
	}
	box(x-half-2, y-2, 2*half+4, tall+4, with(ink, alpha))
	box(x-half, y, 2*half, tall, with(cloth, alpha))
	box(x-half, y+2, 2*half, 2, with(rl.Color{R: 226, G: 92, B: 78, A: 255}, alpha))
	h.write(s, x, y+8, z, 0.5, 0, with(ivory, alpha))
}
