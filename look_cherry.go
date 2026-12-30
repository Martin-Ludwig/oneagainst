package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "cherry" looks. Its rules lie in core/cherry.go.

func init() {
	village := scenery{
		layers: "villagebefore", stands: villagebeforeStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 248, B: 232, A: 255}, {R: 255, G: 250, B: 236, A: 255}},
		},
		night:  rl.Color{R: 88, G: 104, B: 152, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "dandelion", petals: [2]rl.Color{{R: 255, G: 240, B: 244, A: 255}, {R: 240, G: 160, B: 184, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 200, A: 255}, soul: rl.Color{R: 255, G: 250, B: 232, A: 255},
		air: []weather{{count: 14, vx: -5, vy: 3, size: 4, color: rl.Color{R: 255, G: 232, B: 240, A: 255}, flicker: 1}}, // blossom in the morning
	}
	row := village
	row.layers, row.stands = "firstrow", firstrowStands
	ring := village
	ring.layers, ring.stands = "notmet", notmetStands

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Village Before": village, "The First Row": row, "The Chalk Ring": ring},
		looks: map[string]look{
			"Bunting": white("bunting"), "Longest Bunting": white("bunting_big"),
			"Rolling Pin": white("rollingpin"), "Straightest Line": white("chalk_big"),
			"Bench": white("bench_foe"), "Front Bench": white("bench_big"),
			"Cheer": white("cheer"), "Hoarsest Cheer": white("cheer_big"),
			"The First Rule": white("firstrule"), "The Crowd": white("thecrowd"),
		},
		rings: map[string]float32{"firstrule": 118, "thecrowd": 130},
		icons: map[string]string{
			"first_rule_point_one": "basic_jab", "first_rule_final_word": "villagebefore_pin",
			"the_crowd_boo": "basic_jab", "the_crowd_forty_hands": "firstrow_hats",
			"auntie_once_again_splish_again": "basic_jab", "auntie_once_again_have_we_met": "backmeadow_tea",
		},
		steps:   []mapStep{{"littledoor", "never_a_case_one", "map_littledoor_3"}},
		planets: []mapStep{{"littledoor", "never_a_case_one", "littledoor_3"}},
	}.join()
}
