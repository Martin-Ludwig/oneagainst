package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "piggy" looks. Its rules lie in core/piggy.go.

func init() {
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
