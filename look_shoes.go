package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "shoes" looks. Its rules lie in core/shoes.go.

const (
	strokesX, strokesY   = 334, 292 // on the floor in front of her, above the knot
	shoeseatX, shoeseatY = 262, 236 // the fifteenth pair of shoes, far back between the two
)

// shoesSeen is the scene of the last picture, for what has to change the Candle before she is drawn.
var shoesSeen *scene

func shoesRules() {
	show(func(c *core.HourCandle, r *core.Run) display {
		d := display{below: func(h *hud) {
			v := shoesSeen
			if v == nil {
				return
			}
			if seat := v.figures["shoeseat"]; seat != nil {
				drawSized(seat.base, at(seat.anim("idle"), float32(int(rl.GetTime()*3)%6)/6), shoeseatX, shoeseatY, 1, 1, rl.White)
			}
			// How far she has burned down.
			if v.foe.fig != nil {
				prefix := ""
				switch {
				case c.Harder >= core.CandleHot:
					prefix = "b3_"
				case c.Harder >= core.CandleWarm:
					prefix = "b2_"
				case r.Enemy.HP*5 < r.Enemy.MaxHP*4:
					prefix = "b1_"
				}
				arrayed(v.foe.fig, prefix)
			}
		}, draw: func(h *hud, view *scene) {
			shoesSeen = view
			if !h.greeting {
				h.hourStrokes(c, view)
			}
		}}
		switch {
		case c.Harder >= core.CandleHot:
			d.pose = "enjoys"
		case c.Burned == 0: // she has bent down to see who is there
			d.pose = "bends"
		}
		return d
	})
}

// hourStrokes is the small candle beside her: every percent that she burns takes one of its
// nine strokes, and it turns grey once the challenge is gone. A flame per step of her force says
// that she hits harder.
func (h *hud) hourStrokes(c *core.HourCandle, view *scene) {
	if fig := view.figures["hours"]; fig != nil {
		pictures := fig.anim("idle")
		tint := rl.White
		if c.Burned > core.CandleLow {
			tint = rl.Color{R: 128, G: 116, B: 152, A: 255}
		}
		drawSized(fig.base, pictures[min(c.Burned, len(pictures)-1)], strokesX, strokesY, 1, 2, tint)
	}
	steps := 0
	switch {
	case c.Harder >= core.CandleHot:
		steps = 2
	case c.Harder >= core.CandleWarm:
		steps = 1
	}
	for i := range steps {
		h.status(core.Rage, foeX+66+float32(28*i), 300, 24*(1+0.12*pulse(2)), rl.White)
	}
}

func init() {
	shoesRules()
	quiet := scenery{
		layers: "underneath", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 236, B: 216, A: 255}, {R: 255, G: 240, B: 222, A: 255}},
		},
		night:  rl.Color{R: 72, G: 44, B: 84, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 240, B: 200, A: 255}, {R: 240, G: 168, B: 88, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 168, A: 255}, soul: rl.Color{R: 255, G: 244, B: 220, A: 255},
		stands: underneathStands, stairs: "The Dancing Shoes",
		air: []weather{{count: 12, vx: -3, vy: 5, size: 3, color: rl.Color{R: 252, G: 224, B: 160, A: 255}, flicker: 1}}, // crumbs
	}
	dancing := quiet
	dancing.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Underneath": quiet, "The Dancing Shoes": dancing},
		looks: map[string]look{
			"Dropped Fork": white("droppedfork"), "Cleanest Fork": white("droppedfork_big"),
			"Table Leg": white("tableleg"), "Most Kicked Leg": white("tableleg_big"),
			"The Hour Candle": white("hourcandle"),
		},
		rings:   map[string]float32{"hourcandle": 118},
		figures: map[string][]string{"The Hour Candle": {"shoeseat", "hours"}},
		icons:   map[string]string{"hour_candle_hot_drip": "underneath_wax", "hour_candle_bright_hour": "underneath_feast"},
		steps:   []mapStep{{"backstage", "two_pairs_of_eyes", "map_backstage_4"}},
		planets: []mapStep{{"backstage", "two_pairs_of_eyes", "backstage_4"}},
	}.join()
}
