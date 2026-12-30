package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "sink" looks. Its rules lie in core/sink.go.

func init() {
	islands := scenery{
		layers: "plates", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}},
		},
		night:  rl.Color{R: 56, G: 60, B: 116, A: 255},
		rays:   [2]float32{0.3, 0.45},
		fars:   []string{"down"}, // the washing-up
		flower: "bubble", petals: [2]rl.Color{{R: 240, G: 248, B: 255, A: 255}, {R: 140, G: 168, B: 216, A: 255}},
		bloom: rl.Color{R: 224, G: 240, B: 255, A: 255}, soul: rl.Color{R: 244, G: 250, B: 255, A: 255},
		stands: platesStands,
		drift:  drift{dims: rl.Color{R: 176, G: 188, B: 220, A: 255}},                                            // the gravy
		air:    []weather{{count: 10, vx: -5, vy: -6, size: 4, color: rl.Color{R: 224, G: 236, B: 255, A: 255}}}, // foam
	}
	drain := islands
	drain.layers, drain.stands, drain.fars = "whirl", whirlStands, []string{"low"} // the sea runs out

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Plate Islands": islands, "The Whirl": drain},
		looks: map[string]look{
			"Soap Bubble": white("soapbubble"), "Proudest Bubble": white("soapbubble_big"),
			"Fork Pirate": white("forkpirate"), "Pirate Aunt": white("forkpirate_big"),
			"Bottle Brush": white("bottlebrush"), "Stiffest Brush": white("bottlebrush_big"),
			"Second Mate": white("deckhand"),
			"The Sponge":  white("spongeboss"), "The Plug": white("plugboss"),
		},
		rings: map[string]float32{"spongeboss": 110, "plugboss": 110},
		icons: map[string]string{
			"sponge_wet_hug": "basic_jab", "sponge_wring_out": "plates_wave",
			"plug_bump": "basic_jab", "plug_get_up": "basic_heavy",
		},
		steps: []mapStep{{"stove", "thats_the_sea", "map_stove_2"}, {"stove", "the_lighthouse", "map_stove_2_lit"}},
	}.join()
}
