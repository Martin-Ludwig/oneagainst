package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "slice" looks. Its rules lie in core/slice.go.

func init() {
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
