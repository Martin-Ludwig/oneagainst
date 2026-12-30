package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "shoes" looks. Its rules lie in core/shoes.go.

func init() {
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
		icons:   map[string]string{"hour_candle_hot_drip": "underneath_wax", "hour_candle_bright_hour": "underneath_feast"},
		steps:   []mapStep{{"backstage", "two_pairs_of_eyes", "map_backstage_4"}},
		planets: []mapStep{{"backstage", "two_pairs_of_eyes", "backstage_4"}},
	}.join()
}
