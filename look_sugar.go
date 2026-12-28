package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "sugar" looks. Its rules lie in core/sugar.go.

func init() {
	avenue := scenery{
		layers: "avenue", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 224, A: 255}, {R: 255, G: 242, B: 228, A: 255}},
		},
		night:  rl.Color{R: 72, G: 68, B: 132, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rose", petals: [2]rl.Color{{R: 255, G: 224, B: 240, A: 255}, {R: 180, G: 148, B: 232, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		stands: avenueStands, stairs: "Shouting Side",
		air: []weather{{count: 16, vx: -6, vy: 5, size: 4, color: rl.Color{R: 255, G: 214, B: 232, A: 255}, flicker: 1}}, // confetti for everybody
	}
	shouting := avenue
	shouting.layers, shouting.stands, shouting.stairs = "shouting", shoutingStands, ""
	shelves := avenue
	shelves.layers, shelves.stands, shelves.stairs = "shelves", shelvesStands, "Past the Ovens"
	shelves.flower, shelves.petals = "candle", [2]rl.Color{{R: 255, G: 224, B: 160, A: 255}, {R: 236, G: 192, B: 156, A: 255}}
	shelves.night = rl.Color{R: 56, G: 56, B: 112, A: 255}
	shelves.air = []weather{{count: 12, vx: -3, vy: -5, size: 3, color: rl.Color{R: 224, G: 252, B: 252, A: 255}, flicker: 1.2}} // soap bubbles
	ovens := shelves
	ovens.layers, ovens.stands, ovens.stairs = "ovens", ovensStands, ""
	ovens.night = rl.Color{R: 80, G: 44, B: 88, A: 255}
	baking := avenue
	baking.layers, baking.stands, baking.stairs = "baking", bakingStands, ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"Compliment Avenue": avenue, "Shouting Side": shouting,
			"The Back Kitchen": shelves, "Past the Ovens": ovens,
			"The Market Square": baking,
		},
		looks: map[string]look{
			"The Portrait": white("portrait"), "Bouquet": white("bouquet"), "Biggest Bouquet": white("bouquet_big"),
			"Applause": white("applause"), "Longest Applause": white("applause_big"),
			"The Seventh Layer": white("seventhlayer"), "Bitter Almond": white("bitteralmond"),
			"Most Honest Almond": white("bitteralmond_big"), "Day-Old Dumpling": white("dumpling_old"),
			"The Baker": white("baker"),
		},
		rings: map[string]float32{"portrait": 113, "portrait_pale": 113, "seventhlayer": 113, "seventhlayer_6": 113,
			"seventhlayer_5": 113, "seventhlayer_4": 113},
		steps: []mapStep{{queue, "baking", "map_smooth_2"}},
		figures: map[string][]string{
			"The Portrait": {"portrait_pale"},
			"The Seventh Layer": {"seventhlayer_6", "seventhlayer_5", "seventhlayer_4", "seventhlayer_3",
				"seventhlayer_2", "seventhlayer_1"},
		},
	}.join()
}
