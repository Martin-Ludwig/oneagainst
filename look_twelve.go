package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "twelve" looks. Its rules lie in core/twelve.go.

func init() {
	stairs := scenery{
		layers: "lastminute", stands: lastminuteStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 236, G: 232, B: 255, A: 255}, {R: 240, G: 236, B: 255, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "cog", petals: [2]rl.Color{{R: 255, G: 248, B: 232, A: 255}, {R: 216, G: 184, B: 120, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		air: []weather{{count: 14, vx: -3, vy: 4, size: 3, color: rl.Color{R: 232, G: 240, B: 255, A: 255}, flicker: 1}},
	}
	pile := stairs
	pile.layers, pile.stands = "timepile", timepileStands
	clock := stairs
	clock.layers, clock.stands = "rushhour", rushhourStands
	clock.fars = []string{"near", "twelve"} // half a minute to go, and midnight

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Eleven Fifty-Nine": stairs, "The Pile": pile, "The Clock Room": clock},
		looks: map[string]look{
			"Snooze": white("snooze"), "Deepest Snooze": white("snooze_big"),
			"Leftover Minute": white("leftoverminute"), "Oldest Minute": white("leftoverminute_big"),
			"Hardest Egg": white("eggtimer_big"), "Lidless Jar": white("jamjar_big"),
			"Eleven Fifty-Nine": white("elevenfiftynine"), "The Pile": white("thepile"),
		},
		rings:   map[string]float32{"elevenfiftynine": 118, "thepile": 118},
		figures: map[string][]string{"Eleven Fifty-Nine": {"handseat"}, "The Pile": {"turn"}, "Rush Hour": {"moment"}},
		icons: map[string]string{
			"eleven_fifty_nine_tick": "basic_jab", "eleven_fifty_nine_nearly_over": "lastminute_twelve",
			"the_pile_me_first": "basic_jab", "the_pile_everybody_first": "timepile_luggage",
			"rush_hour_now": "basic_jab", "rush_hour_everything_now": "timepile_queue",
		},
		// Only one of the three minutes ever hangs, see art/galley.py.
		hangs: map[string]rl.Vector2{"twice_landing": {X: 588, Y: 250}, "twice_breakfast": {X: 588, Y: 250}, "twice_feast": {X: 588, Y: 250}},
	}.join()
}
