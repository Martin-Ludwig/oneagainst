package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "bottle" looks. Its rules lie in core/bottle.go.

func init() {
	left := scenery{
		layers: "bottleneck", fars: []string{"1", "2", "3"}, // the ship with one, two and three more parts
		stands: bottleneckStands, stairs: "Right Rail", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 216, A: 255}, {R: 255, G: 242, B: 222, A: 255}},
		},
		night:  rl.Color{R: 56, G: 76, B: 112, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "rime", petals: [2]rl.Color{{R: 232, G: 255, B: 244, A: 255}, {R: 112, G: 188, B: 164, A: 255}},
		bloom: rl.Color{R: 224, G: 255, B: 232, A: 255}, soul: rl.Color{R: 244, G: 255, B: 240, A: 255},
		air:   []weather{{count: 14, vx: -3, vy: 4, size: 3, color: rl.Color{R: 240, G: 216, B: 160, A: 255}, flicker: 1}}, // sawdust
		drift: drift{light: rl.Color{R: 255, G: 240, B: 204, A: 255}, dark: rl.Color{R: 160, G: 136, B: 116, A: 255}},      // the right side is sticky and angry
	}
	right := left
	right.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Bottleneck": left, "Right Rail": right},
		looks: map[string]look{
			"Tweezers": white("tweezers"), "Finest Tweezers": white("tweezers_big"),
			"Glue Pot": white("gluepot"), "Stickiest Pot": white("gluepot_big"),
			"Finnick": white("finnick"),
		},
		icons: map[string]string{"finnick_snip": "bottleneck_tweezers", "finnick_out_you_go": "bottleneck_cork"},
		rings: map[string]float32{"finnick": 118},
	}.join()
}
