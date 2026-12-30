package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "title" looks. Its rules lie in core/title.go.

func init() {
	gate := scenery{
		layers: "pins", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}},
		},
		night:  rl.Color{R: 64, G: 52, B: 104, A: 255},
		rays:   [2]float32{0.3, 0.45},
		fars:   []string{"dark"}, // afterwards
		flower: "dandelion", petals: [2]rl.Color{{R: 255, G: 240, B: 208, A: 255}, {R: 200, G: 72, B: 96, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		stands: pinsStands,
		drift:  drift{dims: rl.Color{R: 188, G: 172, B: 212, A: 255}},                                           // the back stairs
		air:    []weather{{count: 8, vx: -3, vy: -5, size: 3, color: rl.Color{R: 255, G: 224, B: 168, A: 255}}}, // specks in the candlelight
	}
	hall := gate
	hall.layers, hall.stands = "ribbons", ribbonsStands
	hall.petals = [2]rl.Color{{R: 255, G: 232, B: 240, A: 255}, {R: 88, G: 176, B: 168, A: 255}}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Pincushion Gate": gate, "The Ribbon Room": hall},
		looks: map[string]look{
			"Needle Guard": white("needleguard"), "Needle the Second": white("needleguard_big"),
			"Hook and Eye": white("hookandeye"), "Oldest Couple": white("hookandeye_big"),
			"Ribbon": white("ribbonfoe"), "Deepest Bow": white("ribbonfoe_big"),
			"Strictest Tape": {"tapemeasure", rl.Color{R: 255, G: 190, B: 190, A: 255}},
			"Duke Bodkin":    white("dukebodkin"), "Madam Pinking": white("madampinking"),
		},
		figures: map[string][]string{"dukebodkin": {"title_sash"}},
		rings:   map[string]float32{"dukebodkin": 110, "madampinking": 110},
		icons: map[string]string{
			"bodkin_prick": "basic_jab", "bodkin_family_business": "basic_heavy",
			"pinking_snippet": "basic_jab", "pinking_cut_it_off": "ribbons_shears",
		},
		steps: []mapStep{{"stove", "tea_is_at_four", "map_stove_4"}, {"stove", "the_tea", "map_stove_4_dark"}},
	}.join()
}
