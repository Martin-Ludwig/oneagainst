package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "beak" looks. Its rules lie in core/beak.go.

func init() {
	quay := scenery{
		layers: "pier", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 238, B: 212, A: 255}, {R: 255, G: 240, B: 216, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 252, G: 248, B: 232, A: 255}, {R: 144, G: 216, B: 216, A: 255}},
		bloom: rl.Color{R: 224, G: 248, B: 240, A: 255}, soul: rl.Color{R: 236, G: 252, B: 248, A: 255},
		stands: pierStands,
		freed:  true,                                                                                                        // the pier stands again
		air:    []weather{{count: 14, vx: -8, vy: 2, size: 3, color: rl.Color{R: 232, G: 248, B: 248, A: 255}, flicker: 1}}, // spray
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Missing Pier": quay},
		looks: map[string]look{
			"Captain Bill": white("captainbill"),
			"Buoy":         white("buoy"), "First Penguin": {"penguin", rl.Color{R: 255, G: 232, B: 180, A: 255}},
			"Fish Crate": white("fishcrate"), "Ripest Crate": white("fishcrate_big"),
		},
		rings: map[string]float32{"captainbill": 118},
		icons: map[string]string{"bill_peck": "pier_oar", "bill_big_bill": "pier_plank"},
		steps: []mapStep{{"favours", "mind_your_step", "map_favours_3"}, {"favours", "pier", "map_favours_4"}},
	}.join()
}
