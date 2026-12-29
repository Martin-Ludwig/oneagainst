package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "slice" looks. Its rules lie in core/slice.go.

// How long Nibs holds out the plate after a hit, and how long the slice is on its way.
const (
	sorryShown = 1500 * time.Millisecond
	sliceFlies = 700 * time.Millisecond
)

func init() {
	show(func(n *core.Nibs, r *core.Run) display {
		d := display{pose: "hides", draw: func(h *hud, _ *scene) { h.nibs(n) }}
		bar := &r.Enemy.Bar
		switch {
		case n.Since < sorryShown:
			d.pose = "sorry"
		case n.Startled > 0:
			d.pose = "startled"
		case bar.Move != nil && bar.Progress() > 0.5: // she looks before she does something
			d.pose = "peeps"
		}
		return d
	})

	bridge := scenery{
		layers: "cakebridge", stands: cakebridgeStands, stairs: "The Slide", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 236, B: 232, A: 255}, {R: 255, G: 240, B: 236, A: 255}},
		},
		night:  rl.Color{R: 72, G: 68, B: 128, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rime", petals: [2]rl.Color{{R: 255, G: 248, B: 252, A: 255}, {R: 184, G: 132, B: 192, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 240, A: 255}, soul: rl.Color{R: 255, G: 246, B: 248, A: 255},
		air: []weather{{count: 16, vx: -4, vy: 6, size: 3, color: rl.Color{R: 255, G: 252, B: 255, A: 255}, flicker: 1}}, // powdered sugar
	}
	slide := bridge
	slide.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Cakebridge": bridge, "The Slide": slide},
		looks: map[string]look{
			"Cake Fork": white("cakefork"), "Sharpest Fork": white("cakefork_big"),
			"Doily": white("doily"), "Whitest Doily": white("doily_big"),
			"Nibs": white("nibs"),
		},
		icons: map[string]string{"nibs_oops": "cakebridge_knife", "nibs_it_was_me": "cakebridge_plate"},
	}.join()
}

// nibs shows next to her HP how long she stays startled and loads faster, and how many perfect
// moves she can still take calmly. Both eyes are crossed out after one
// too many. What she gives back flies over to the two.
func (h *hud) nibs(n *core.Nibs) {
	if h.greeting {
		return
	}
	for i := range core.CalmMost { // two eyes, each perfect move opens one wide
		x := float32(520 + 24*i)
		box(x+4, 24, 12, 20, ink) // a round patch of her mask
		box(x+2, 26, 16, 16, ink)
		box(x, 28, 20, 12, ink)
		if i < n.Perfects {
			box(x+4, 28, 12, 12, rl.White)
			box(x+2, 30, 16, 8, rl.White)
			box(x+8, 30, 6, 8, ink)
		} else { // closed, with lashes
			box(x+4, 32, 2, 4, ivory)
			box(x+6, 34, 8, 2, ivory)
			box(x+14, 32, 2, 4, ivory)
		}
	}
	if n.Perfects > core.CalmMost {
		for i := range core.CalmMost {
			x := float32(530 + 24*i)
			for _, side := range [...]float32{-1, 1} {
				a, b := rl.Vector2{X: x - 8, Y: 34 - 8*side}, rl.Vector2{X: x + 8, Y: 34 + 8*side}
				rl.DrawLineEx(a, b, 7, ink)
				rl.DrawLineEx(a, b, 3, rl.Color{R: 236, G: 72, B: 64, A: 255})
			}
		}
	}
	if n.Startled > 0 {
		left := float32(n.Startled) / float32(core.StartledFor)
		h.status(core.Haste, 428, 32, 28*pop(core.StartledFor-time.Duration(n.Startled)), rl.White)
		box(446, 26, 60, 12, ink)
		box(448, 28, 56, 8, hollow)
		box(448, 28, 2*round(28*left), 8, gold)
	}
	if n.Gave > 0 && n.Since < sliceFlies {
		q := smooth(float32(n.Since) / float32(sliceFlies))
		x, y := round(440-280*q), round(230-220*q*(1-q))
		h.shine(x, y, 70, 70, with(gold, 0.6))
		slice(x, y)
	}
}

// slice is a small piece of cake on the way.
func slice(x, y float32) {
	cream, jam := rl.Color{R: 255, G: 240, B: 208, A: 255}, rl.Color{R: 232, G: 104, B: 140, A: 255}
	box(x-14, y-12, 28, 24, ink)
	box(x-12, y-10, 24, 20, cream)
	box(x-12, y-2, 24, 4, jam)
	box(x-12, y-10, 24, 4, rl.Color{R: 255, G: 184, B: 204, A: 255})
	box(x-2, y-16, 6, 6, ink)
	box(x, y-14, 2, 2, jam)
}
