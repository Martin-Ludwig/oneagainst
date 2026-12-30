package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "ball" looks. Its rules lie in core/ball.go.

func init() {
	floor := scenery{
		layers: "cheapfloor", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 218, A: 255}},
		},
		night:  rl.Color{R: 60, G: 44, B: 104, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 176, G: 220, B: 204, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 216, A: 255}, soul: rl.Color{R: 255, G: 248, B: 236, A: 255},
		stands: cheapfloorStands, stairs: "The Dance Floor",
		air: []weather{{count: 14, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 240, B: 208, A: 255}, glows: true, flicker: 1.2}}, // dust in the candlelight
	}
	lower := floor
	lower.stairs = ""
	gallery := floor
	gallery.layers, gallery.stands, gallery.stairs = "gallery", galleryStands, "Big Stairs"
	gallery.fars = []string{"empty"} // the hall after the ball
	upper := gallery
	upper.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Cheap Floor": lower, "The Dance Floor": floor, "The Gallery": upper, "Big Stairs": gallery},
		looks: map[string]look{
			"The Wallflower": white("wallflower"), "The Highest Bidder": white("bidder"),
			"Canapé": white("canape"), "Finest Canapé": white("canape_big"),
			"Dance Card": white("dancecard"), "Fullest Card": white("dancecard_big"),
			"Chandelier Arm": white("chandelierarm"), "Brightest Arm": white("chandelierarm_big"),
			"Proudest Rabbit": white("rabbit_big"),
		},
		icons: map[string]string{
			"wallflower_no,_thanks": "cheapfloor_shoes", "wallflower_i_lead": "cheapfloor_waltz",
			"bidder_fifty_more": "gallery_bid", "bidder_going,_going": "gallery_fan",
		},
	}.join()
}
