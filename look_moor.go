package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "moor" looks. Its rules lie in core/moor.go.

func init() {
	gangway := scenery{
		layers: "gangway", fars: []string{"ours", "hers"}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 236, B: 220, A: 255}, {R: 255, G: 238, B: 224, A: 255}},
		},
		night:  rl.Color{R: 72, G: 72, B: 128, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "buoy", petals: [2]rl.Color{{R: 255, G: 250, B: 236, A: 255}, {R: 150, G: 200, B: 216, A: 255}},
		bloom: rl.Color{R: 236, G: 248, B: 255, A: 255}, soul: rl.Color{R: 240, G: 252, B: 255, A: 255},
		stands: gangwayStands, stairs: "Our Deck",
		air: []weather{{count: 12, vx: -4, vy: 3, size: 3, color: rl.Color{R: 255, G: 250, B: 240, A: 255}, flicker: 1}}, // spray
	}
	ourdeck := gangway
	ourdeck.layers, ourdeck.stands, ourdeck.stairs, ourdeck.fars = "ourdeck", ourdeckStands, "", nil
	ourdeck.night = rl.Color{R: 56, G: 60, B: 104, A: 255}
	ourdeck.drift = drift{light: rl.Color{R: 232, G: 240, B: 252, A: 255}, dark: rl.Color{R: 96, G: 112, B: 150, A: 255}, speed: 30}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Gangway": gangway, "Our Deck": ourdeck},
		looks: map[string]look{
			"The Mooring Rope": white("mooring"),
			"Toast Rack":       white("toastrack"), "Fullest Rack": white("toastrack_big"),
			"Porthole": white("porthole"),
			"Tea Egg":  white("teaegg"), "Strongest Tea Egg": white("teaegg_big"),
		},
		hangs: map[string]rl.Vector2{"ninth_jam": {X: 548, Y: 176}},
		rings: map[string]float32{"mooring": 113}, // the rope is wide
		steps: []mapStep{{queue, "ship_to_ship", "map_smooth_3"}, {queue, "gangway", "map_smooth_4"}},
	}.join()
}
