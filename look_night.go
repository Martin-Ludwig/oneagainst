package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "night" looks. Its rules lie in core/night.go.

func init() {
	corridor := scenery{
		layers: "corridor", stands: corridorStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{{R: 176, G: 172, B: 212, A: 255}, {R: 176, G: 172, B: 212, A: 255}},
			{{R: 206, G: 202, B: 232, A: 255}, {R: 206, G: 202, B: 232, A: 255}},
			{{R: 255, G: 240, B: 222, A: 255}, {R: 255, G: 242, B: 226, A: 255}}, // brighter at the end
		},
		night:  rl.Color{R: 56, G: 52, B: 96, A: 255},
		rays:   [2]float32{0.3, 0.5},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 246, B: 228, A: 255}, {R: 200, G: 190, B: 232, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 226, A: 255}, soul: rl.Color{R: 250, G: 246, B: 255, A: 255},
		air: []weather{{count: 10, vx: -2, vy: 2, size: 3, color: rl.Color{R: 250, G: 248, B: 255, A: 255}, flicker: 1}}, // feathers in the air
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Corridor": corridor},
		icons: map[string]string{
			"pillow_flop": "corridor_feathers", "pillow_big_flop": "corridor_swing",
		},
		looks: map[string]look{
			"Slipper": white("slipper"), "Left Slipper": white("slipper_big"),
			"Draught": white("draught"), "Coldest Draught": white("draught_big"),
			"The Pillow": white("thepillow"),
		},
		rings: map[string]float32{"thepillow": 110}, // it is wide, its ring needs this radius
	}.join()
}
