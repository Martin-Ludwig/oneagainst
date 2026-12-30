package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "scarf" looks. Its rules lie in core/scarf.go.

func init() {
	foundry := scenery{
		layers: "shifts", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 236, B: 220, A: 255}, {R: 255, G: 240, B: 224, A: 255}},
		},
		night:  rl.Color{R: 72, G: 48, B: 92, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "cog", petals: [2]rl.Color{{R: 255, G: 240, B: 216, A: 255}, {R: 240, G: 160, B: 88, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 176, A: 255}, soul: rl.Color{R: 255, G: 244, B: 224, A: 255},
		stands: shiftsStands, stairs: "Past the Furnace",
		air: []weather{{count: 14, vx: -3, vy: -5, size: 3, color: rl.Color{R: 255, G: 184, B: 96, A: 255}, glows: true, flicker: 1.2}}, // sparks
	}
	furnace := foundry
	furnace.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Between Shifts": foundry, "Past the Furnace": furnace},
		looks: map[string]look{
			"Punch Card": white("punchcard"), "Holiest Card": white("punchcard_big"),
			"Lunch Pail": white("lunchpail"), "Heaviest Pail": white("lunchpail_big"),
			"Overtime": white("overtime"),
		},
		rings:   map[string]float32{"overtime": 118},
		icons:   map[string]string{"overtime_hiss_of_steam": "basic_jab", "overtime_one_more_thing": "shifts_shovel"},
		steps:   []mapStep{{"backstage", "a_very_good_hiding_place", "map_backstage_2"}},
		planets: []mapStep{{"backstage", "a_very_good_hiding_place", "backstage_2"}},
	}.join()
}
