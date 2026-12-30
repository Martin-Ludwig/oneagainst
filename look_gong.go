package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "gong" looks. Its rules lie in core/gong.go.

func init() {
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
