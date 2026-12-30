package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "sunrise" looks. Its rules lie in core/sunrise.go.

func init() {
	iron := scenery{
		layers: "ovendoor", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 208, A: 255}, {R: 255, G: 236, B: 214, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "match", petals: [2]rl.Color{{R: 255, G: 232, B: 196, A: 255}, {R: 216, G: 120, B: 80, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 160, A: 255}, soul: rl.Color{R: 255, G: 244, B: 216, A: 255},
		stands: ovendoorStands,
		air:    []weather{{count: 10, vx: -4, vy: 5, size: 3, color: rl.Color{R: 92, G: 92, B: 124, A: 255}}}, // soot
	}
	flue := iron
	flue.layers, flue.stands, flue.flower = "flue", flueStands, "cog"
	flue.fars = []string{"day"} // daylight falls in
	flue.air = []weather{{count: 18, vx: -2, vy: 6, size: 3, color: rl.Color{R: 80, G: 80, B: 112, A: 255}}}

	sun := iron
	sun.layers, sun.stands, sun.flower = "hob", hobStands, "cog"
	sun.fars = []string{"lights", "red", "gold"} // the lamps below, then it glows, then it is on

	white := func(figure string) look { return look{figure, rl.White} }
	// What hangs and glows over every fight of the act.
	lamps := []string{"swing_lamp", "lamp_cone", "ring_lamp", "glow_eyes"}
	actLook{
		places: map[string]scenery{"The Oven Door": iron, "The Chimney": flue, "The Stove Top": sun},
		looks: map[string]look{
			"Match Guard": white("matchguard"), "Reddest Hat": white("matchguard_big"), "Second Helper": white("pepperguard_big"),
			"Soot Mite": white("sootmite"), "Oldest Mite": white("sootmite_big"),
			"Loudest Owl":   {"sootowl", rl.Color{R: 255, G: 206, B: 186, A: 255}},
			"Captain Flint": white("captainflint"), "The Soot King": white("sootking"), "Countess Crumb": white("crumbboss"),
		},
		figures: map[string][]string{"Captain Flint": lamps, "The Soot King": lamps, "Countess Crumb": lamps},
		rings:   map[string]float32{"captainflint": 108, "sootking": 130, "crumbboss": 108},
		icons: map[string]string{
			"flint_scrape": "basic_jab", "flint_one_good_moment": "ovendoor_sparks",
			"sootking_smudge": "basic_jab", "sootking_lights_out": "flue_cough",
			"countess_crank_handle": "basic_jab", "countess_curtsy": "basic_guard",
		},
		steps: []mapStep{
			{"oldsun", "from_his_scarf", "map_oldsun_3"}, {"oldsun", "six_o_clock", "map_oldsun_3_lit"},
			{"stove", "six_o_clock", "map_stove_5_lit"},
		},
		planets: []mapStep{
			{"oldsun", "from_his_scarf", "oldsun_3"}, {"oldsun", "six_o_clock", "oldsun_lit"},
			{"stove", "six_o_clock", "stove_lit"},
		},
	}.join()
}
