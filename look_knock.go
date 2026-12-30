package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "knock" looks. Its rules lie in core/knock.go.

func init() {
	ship := scenery{
		layers: "sleepingship", stands: sleepingshipStands, fars: []string{"lit1", "lit2", "lit3"}, // so many windows are bright
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{rl.White, rl.White},
		},
		night:  rl.Color{R: 72, G: 76, B: 132, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "candle", petals: [2]rl.Color{{R: 232, G: 240, B: 255, A: 255}, {R: 136, G: 160, B: 208, A: 255}},
		bloom: rl.Color{R: 220, G: 232, B: 255, A: 255}, soul: rl.Color{R: 244, G: 248, B: 255, A: 255},
		air: []weather{{count: 10, vx: -2, vy: -3, size: 3, color: rl.Color{R: 200, G: 214, B: 255, A: 255}, glows: true, flicker: 1}}, // dust in the moonlight
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Sleeping Ship": ship},
		looks: map[string]look{
			"Floorboard": white("floorboard"), "Loudest Board": white("floorboard_big"),
			"Soup Pot": white("souppot"), "Proudest Pot": white("souppot_big"),
			"The Night Light": white("nightlight"),
		},
		figures: map[string][]string{"The Night Light": {"windows"}},
		icons: map[string]string{
			"night_light_shh": "basic_jab", "night_light_lights_on": "sleepingship_candle",
		},
		steps:   []mapStep{{"littledoor", "the_pipe_isnt", "map_littledoor_2"}},
		planets: []mapStep{{"littledoor", "the_pipe_isnt", "littledoor_2"}},
	}.join()
}
