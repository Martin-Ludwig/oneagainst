package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "plank" looks. Its rules lie in core/plank.go. The second sky "low" of every
// place is the low tide.

func init() {
	harbour := scenery{
		layers: "fullharbour", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 244, B: 226, A: 255}, {R: 255, G: 246, B: 230, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "white", petals: [2]rl.Color{{R: 255, G: 250, B: 240, A: 255}, {R: 148, G: 208, B: 224, A: 255}},
		bloom: rl.Color{R: 232, G: 248, B: 255, A: 255}, soul: rl.Color{R: 240, G: 252, B: 255, A: 255},
		stands: fullharbourStands, stairs: "The Wet Way", fars: []string{"low"},
	}
	wet := harbour
	wet.stairs = ""

	seats := harbour
	seats.layers, seats.stands, seats.stairs = "frontseats", frontseatsStands, "Row One"
	rowOne := seats
	rowOne.stairs = ""

	ramp := harbour
	ramp.layers, ramp.stands, ramp.stairs = "bucketchain", bucketchainStands, ""
	ramp.day = [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}}}
	ramp.rays = [2]float32{0.45, 0.6}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Full Harbour": harbour, "The Wet Way": wet,
			"The Front Seats": seats, "Row One": rowOne,
			"The Beach": ramp,
		},
		looks: map[string]look{
			"Lifebuoy": white("lifebuoy"), "Keenest Buoy": white("lifebuoy_big"),
			"Ticket Gull": white("ticketgull"), "Gull in Charge": white("ticketgull_big"), "Second Loudest": white("ticketgull_big"),
			"Bucket": white("slosh"), "Heaviest Bucket": white("slosh_big"),
			"The Tide Table": white("thetidetable"), "Loudest Gull": white("loudestgull"), "The Bucket Chain": white("bucketchain"),
		},
		rings: map[string]float32{"thetidetable": 130, "loudestgull": 118, "bucketchain": 150},
		figures: map[string][]string{
			"The Tide Table": {"tide_sign", "crossed_out"}, "Loudest Gull": {"tide_sign"},
			"The Bucket Chain": {"tide_sign", "pass_dot", "pail"},
		},
		icons: map[string]string{
			"tide_table_low_number": "basic_jab", "tide_table_high_water": "fullharbour_wave",
			"loudest_gull_peck": "basic_jab", "loudest_gull_good_seats": "frontseats_program",
			"bucket_chain_pass_it_on": "basic_jab", "bucket_chain_eight_buckets": "frontseats_bucket",
		},
	}.join()
}
