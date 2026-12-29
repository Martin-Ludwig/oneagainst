package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "table" looks. Its rules lie in core/content_table.go.

func init() {
	hall := scenery{
		layers: "concord", stands: concordStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 236, B: 206, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 92, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 240, B: 214, A: 255}, {R: 236, G: 200, B: 150, A: 255}},
		bloom: rl.Color{R: 255, G: 236, B: 200, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
	}
	table := hall
	table.layers, table.stands, table.flower = "longtable", longtableStands, "rose"
	head := hall
	head.layers, head.stands = "tablehead", tableheadStands

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Long Hallway": hall, "The Table of Everybody": table, "The Head of the Table": head,
		},
		icons: map[string]string{
			"toast_clink": "table_glass", "toast_speech": "table_speech", "maitre_little_bow": "concord_spoon", "agreeable_please_stay": "concord_coat",
			"agreeable_soft_napkin": "concord_napkin", "maitre_house_rule": "concord_nothanks",
		},
		looks: map[string]look{
			"Napkin Ring": white("napkinring"), "Tightest Ring": white("napkinring_big"), "Slowest Applause": white("applause_big"),
			"Coaster": white("coaster"), "Cleanest Coaster": white("coaster_big"),
			"Centerpiece": white("centerpiece"), "Tallest Centerpiece": white("centerpiece_big"),
			"The Maître": white("maitre"), "The Toast": white("thetoast"), "Agreeable": white("hostess"),
		},
		hangs: map[string]rl.Vector2{"second_bell": {X: 50, Y: 150}}, // on the wall of the galley, see art/galley.py
		steps: []mapStep{{"ships", "tablehead", "map_ships_3"}},
	}.join()
}
