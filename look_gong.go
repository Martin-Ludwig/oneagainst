package main

import (
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "gong" looks. Its rules lie in core/gong.go.

func init() {
	show(func(c *core.Chalkmark, r *core.Run) display {
		bar := r.Enemy.Bar
		d := display{far: "the_gong", draw: func(h *hud, view *scene) { h.chalked(c, bar.Progress()) }}
		if bar.Move != nil {
			d.pose = "swing" // he draws back in three parts
		}
		return d
	})

	ring := scenery{
		layers: "ringroom", stands: ringroomStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 232, G: 236, B: 255, A: 255}, {R: 236, G: 240, B: 255, A: 255}},
		},
		night:  rl.Color{R: 64, G: 68, B: 128, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rime", petals: [2]rl.Color{{R: 252, G: 252, B: 255, A: 255}, {R: 120, G: 136, B: 180, A: 255}},
		bloom: rl.Color{R: 228, G: 236, B: 255, A: 255}, soul: rl.Color{R: 244, G: 248, B: 255, A: 255},
		air:  []weather{{count: 10, vx: -2, vy: 3, size: 3, color: rl.Color{R: 200, G: 220, B: 255, A: 255}, glows: true, flicker: 1}}, // chalk dust in the moonlight
		fars: []string{"the_gong"},                                                                                                     // the same room without him, for his own fight
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Ring Room": ring},
		looks: map[string]look{
			"Skipping Rope": white("skippingrope"), "Longest Rope": white("skippingrope_big"),
			"Quietest Polisher": white("polisher"),
			"The Gong":          white("thegong"),
		},
		rings: map[string]float32{"thegong": 113},
		icons: map[string]string{"gong_slow_swing": "ringroom_gong"},
		steps: []mapStep{{"quietside", "one_too_many", "map_quietside_3"}},
	}.join()
}

const (
	swingX, swingY = 170, 16 // left of his bar, at the top between the HP
	swingPart      = 50      // wide is each of the three parts
	changeShown    = 900 * time.Millisecond
)

// chalked draws the bar of the Gong in its three parts. The part with the cross is dull,
// the two others have a mark that points up.
func (h *hud) chalked(c *core.Chalkmark, progress float32) {
	if h.greeting {
		return
	}
	chalk := rl.Color{R: 244, G: 244, B: 236, A: 255}
	dull := rl.Color{R: 112, G: 112, B: 140, A: 255}
	box(swingX-4, swingY-4, 3*swingPart+8, 28, ink)
	full := 2 * round(3*swingPart/2*min(progress, 1))
	for i := range 3 {
		x := float32(swingX + swingPart*i)
		back, fill := hollow, amber
		if c.Cross == i+1 {
			back, fill = rl.Color{R: 72, G: 68, B: 92, A: 255}, dull
		}
		box(x, swingY, swingPart, 20, back)
		box(x, swingY, max(0, min(full-float32(swingPart*i), swingPart)), 20, fill)
		if c.Part == i+1 {
			box(x, swingY+24, swingPart, 4, ink)
			box(x+2, swingY+24, swingPart-4, 2, rl.White)
		}
	}
	for i := 1; i < 3; i++ { // the strokes of chalk
		x := float32(swingX + swingPart*i)
		box(x-4, swingY-8, 8, 36, ink)
		box(x-2, swingY-6, 4, 32, chalk)
	}
	if c.Cross == 0 {
		return
	}
	for i := range 3 {
		x := float32(swingX + swingPart*i + swingPart/2)
		if c.Cross != i+1 {
			chevron(x, swingY+6, -1, gold)
			continue
		}
		y := float32(swingY + 10)
		if c.Crossed < 300*time.Millisecond {
			h.shine(x, y, 90, 90, with(chalk, 1-float32(c.Crossed)/float32(300*time.Millisecond)))
		}
		for _, color := range [...]rl.Color{ink, chalk} {
			grow := float32(0)
			if color == ink {
				grow = 2
			}
			for n := -6; n <= 6; n += 2 {
				k := float32(n)
				box(x+k-2-grow, y+k-2-grow, 4+2*grow, 4+2*grow, color)
				box(x-k-2-grow, y+k-2-grow, 4+2*grow, 4+2*grow, color)
			}
		}
	}
	if c.Change != 0 && c.Changed < changeShown { // the last hit, more or less than usual
		color, s := gold, "+"+strconv.Itoa(c.Change)+"%"
		if c.Change < 0 {
			color, s = rl.Color{R: 176, G: 176, B: 208, A: 255}, strconv.Itoa(c.Change)+"%"
		}
		h.text(s, swingX+3*swingPart/2, swingY+52, 3*pop(c.Changed), 0.5, color)
	}
}

// chevron is a small mark that points up with dir -1.
func chevron(x, y, dir float32, c rl.Color) {
	for i := range 3 {
		k := float32(2 * i)
		box(x-2-k, y-dir*k, 4, 4, ink)
		box(x-2+k, y-dir*k, 4, 4, ink)
	}
	for i := range 3 {
		k := float32(2 * i)
		box(x-2-k, y-dir*k, 2, 2, c)
		box(x+k, y-dir*k, 2, 2, c)
	}
}
