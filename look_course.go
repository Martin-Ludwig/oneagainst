package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "course" looks. Its rules lie in core/course.go.

func init() {
	market := scenery{
		layers: "tasteless", stands: tastelessStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 222, A: 255}},
		},
		night:  rl.Color{R: 80, G: 84, B: 128, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "white", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 168, G: 164, B: 148, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 216, A: 255}, soul: rl.Color{R: 255, G: 250, B: 232, A: 255},
		fars: []string{"fresh"},                                                                                              // once the taste is back
		air:  []weather{{count: 10, vx: -5, vy: -3, size: 3, color: rl.Color{R: 255, G: 252, B: 236, A: 255}, flicker: 0.8}}, // steam of the stalls
	}
	shelf := market
	shelf.layers, shelf.stands = "larder", larderStands
	shelf.night = rl.Color{R: 60, G: 48, B: 108, A: 255}
	shelf.day[2] = [2]rl.Color{{R: 255, G: 226, B: 196, A: 255}, {R: 255, G: 230, B: 204, A: 255}}
	shelf.flower = "violet"
	shelf.petals = [2]rl.Color{{R: 232, G: 220, B: 248, A: 255}, {R: 140, G: 116, B: 176, A: 255}}
	shelf.air = []weather{{count: 14, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 240, B: 208, A: 255}, glows: true, flicker: 1.2}} // dust on the glass
	door := market
	door.layers, door.stands, door.fars = "somebodytoeatit", somebodytoeatitStands, nil
	door.night = rl.Color{R: 56, G: 52, B: 112, A: 255}
	door.day = [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {rl.White, rl.White}}
	door.air = shelf.air

	figure := func(name string) look { return look{name, rl.White} }
	actLook{
		places: map[string]scenery{"The Tasteless Market": market, "The Larder": shelf, "The Back Door": door},
		looks: map[string]look{
			"Runner-Up Radish": figure("radish"), "Proudest Radish": figure("radish_big"),
			"Price Sticker": figure("pricesticker"),
			"Stall Awning":  figure("stallawning"), "Fullest Awning": figure("stallawning_big"),
			"Glass Bell": figure("glassbell"), "Loudest Bell": figure("glassbell_big"),
			"Prize Pea": figure("prizepea"), "Roundest Pea": figure("prizepea_big"),
			"Old Onion": figure("oldonion"), "The Crust": figure("thecrust"), "Miss Thyme": figure("missthyme"),
		},
		icons: map[string]string{
			"old_onion_peel": "tasteless_apple", "old_onion_everybody_cries": "tasteless_coats",
			"the_crust_crunch": "larder_cover", "the_crust_golden_minute": "larder_minute",
			"miss_thyme_handbag": "tasteless_price", "miss_thyme_last_on_the_list": "larder_list",
		},
	}.join()
}
