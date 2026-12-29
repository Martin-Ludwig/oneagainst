package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "carriage" looks. Its rules lie in core/carriage.go.

func init() {
	aisle := scenery{
		layers: "carfour", stands: carfourStands, stairs: "Luggage Rack", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 238, B: 220, A: 255}, {R: 255, G: 240, B: 224, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "rime", petals: [2]rl.Color{{R: 232, G: 240, B: 255, A: 255}, {R: 124, G: 156, B: 224, A: 255}},
		bloom: rl.Color{R: 224, G: 236, B: 255, A: 255}, soul: rl.Color{R: 244, G: 248, B: 255, A: 255},
		air:   []weather{{count: 10, vx: -3, vy: 2, size: 3, color: rl.Color{R: 255, G: 232, B: 184, A: 255}, glows: true, flicker: 1}}, // dust under the lamps
		drift: drift{light: rl.Color{R: 224, G: 232, B: 255, A: 255}, dark: rl.Color{R: 120, G: 128, B: 176, A: 255}},
	}
	rack := aisle
	rack.stairs = ""
	last := aisle
	last.layers, last.stands, last.stairs = "carnine", carnineStands, "Talkers' Side"
	last.fars = []string{"tunnel"} // the same car while the train is in the tunnel
	talkers := last
	talkers.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	sleepers := []string{"sleeper0", "sleeper1", "sleeper2", "bench"} // behind the ring in every fight of the night train
	actLook{
		steps: []mapStep{{"tracks", "no_whistle", "map_tracks_2"}, {"dusk", "count_the_windows", "map_dusk_1"}},
		places: map[string]scenery{
			"Car Four": aisle, "Luggage Rack": rack,
			"Car Nine": last, "Talkers' Side": talkers,
		},
		looks: map[string]look{
			"Tea Trolley": white("teatrolley"), "Shyest Trolley": white("teatrolley_big"),
			"Sleep Mask": white("sleepmask"),
			"Snore":      white("snoreling"), "Deepest Snore": white("snoreling_big"),
			"The Squeaky Door": white("squeakydoor"), "The Conductor": white("conductor"),
			// old friends who ride along
			"Left and Right":  white("slipper_big"),
			"Quietest Cuckoo": {"cuckoo", rl.Color{R: 196, G: 212, B: 255, A: 255}},
		},
		icons: map[string]string{
			"squeaky_creak": "carfour_squeak", "squeaky_wide_open": "carfour_oil",
			"conductor_ticket_snip": "bottleneck_tweezers", "conductor_last_stop": "carnine_brake",
		},
		rings:   map[string]float32{"squeakydoor": 118, "conductor": 100},
		figures: map[string][]string{"The Squeaky Door": sleepers, "The Conductor": sleepers},
		hangs:   map[string]rl.Vector2{"timetable": {X: 396, Y: 94}}, // beside the hatch, above the number, see art/galley.py
	}.join()
}
