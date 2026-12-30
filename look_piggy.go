package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "piggy" looks. Its rules lie in core/piggy.go.

func init() {
	show(showPiggy)
	nursery := scenery{
		layers: "nursery", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 218, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 240, G: 156, B: 184, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 216, A: 255}, soul: rl.Color{R: 255, G: 248, B: 236, A: 255},
		stands: nurseryStands, stairs: "On the Bed",
		fars: []string{"home"},                                                                                                            // in the evening, one lamp burns
		air:  []weather{{count: 12, vx: -3, vy: -3, size: 3, color: rl.Color{R: 255, G: 240, B: 208, A: 255}, glows: true, flicker: 1.2}}, // dust
	}
	bed := nursery
	bed.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Small Room": nursery, "Under the Bed": nursery, "On the Bed": bed},
		looks: map[string]look{
			"Clink":       white("clink"),
			"Tin Soldier": white("tinsoldier"), "Bravest Soldier": white("tinsoldier_big"),
			"Jack-in-the-Box": white("jackinthebox"), "Oldest Joke": white("jackinthebox_big"),
		},
		rings:   map[string]float32{"clink": 118},
		figures: map[string][]string{"Clink": {"clink_half", "clink_empty"}},
		icons:   map[string]string{"clink_clink": "nursery_marbles", "clink_full_weight": "nursery_horse"},
		steps:   []mapStep{{"nestborough", "a_place_nobody_looks", "map_nestborough_2"}},
	}.join()
}

// coinFalls is how long a coin that was just shaken out is in the air.
const coinFalls = 450 * time.Millisecond

// coinPlaces are where the coins come to lie, between the two, in the order in which they fall.
var coinPlaces = [core.CoinsInside]rl.Vector2{
	{X: 312, Y: 280}, {X: 286, Y: 280}, {X: 338, Y: 278}, {X: 260, Y: 278}, {X: 298, Y: 262},
	{X: 326, Y: 260}, {X: 272, Y: 262}, {X: 312, Y: 244}, {X: 284, Y: 246}, {X: 340, Y: 242},
}

// showPiggy lets one see how full Clink is: it gets thinner from half of its coins on, hops in
// its last quarter, and every coin that is out lies on the floor. A fresh one still falls out of
// the slot while Clink shakes.
func showPiggy(p *core.Piggy, r *core.Run) display {
	var d display
	switch {
	case p.Light:
		d.form = "_empty"
	case p.Out >= core.CoinsInside/2:
		d.form = "_half"
	}
	fresh, age := 0, coinFalls
	if last := r.Hero.Last; last.Reached() && last.Move.Skill.Slot != core.Auto && last.Age < coinFalls {
		fresh, age = 1, last.Age
		if last.Move.Energy < 0 {
			fresh = 2
		}
		if r.Enemy.Bar.Move == nil && r.Enemy.Alive() {
			d.pose = "shaken"
		}
	}
	d.below = func(h *hud) {
		for i := range p.Out {
			at := coinPlaces[i]
			if i >= p.Out-fresh { // out of the slot and in an arc to its place
				q := float32(age) / float32(coinFalls)
				at.X = foeX + (at.X-foeX)*q
				at.Y = 180 + (at.Y-180)*q*q - 80*q*(1-q)
			}
			x, y := 2*round(at.X/2), 2*round(at.Y/2)
			if i == core.CoinsInside-1 {
				h.goldenThread(x, y)
				continue
			}
			box(x-10, y-2, 20, 4, with(ink, 0.35))
			h.mark("coin", x, y, 1.5, solid, gold)
		}
	}
	return d
}

// goldenThread is the last thing in Clink: a spool, and its thread lies loose on the floor.
func (h *hud) goldenThread(x, y float32) {
	h.shine(x, y-10, 70, 50, with(gold, 0.35+0.25*pulse(1)))
	wood := rl.Color{R: 150, G: 100, B: 60, A: 255}
	box(x-12, y-22, 24, 24, ink)
	box(x-10, y-20, 20, 4, wood)
	box(x-8, y-16, 16, 12, gold)
	for row := range 3 {
		box(x-8, y-14+float32(4*row), 16, 2, rl.Color{R: 184, G: 128, B: 32, A: 255})
	}
	box(x-10, y-4, 20, 4, wood)
	for i, dy := range [...]float32{-6, -4, -2, -2, -4, -6, -6, -4} {
		box(x+12+float32(6*i), y+dy, 6, 2, gold)
	}
}
