package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "yard" looks. Its rules lie in core/yard.go.

func init() {
	base := scenery{
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 226, B: 196, A: 255}, {R: 255, G: 230, B: 200, A: 255}},
		},
		night: rl.Color{R: 64, G: 56, B: 96, A: 255},
		rays:  [2]float32{0.4, 0.55},
		air:   []weather{{count: 12, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 200, B: 120, A: 255}, glows: true, flicker: 1}}, // sparks of the works
	}
	slag := base
	slag.layers, slag.stands = "slag_heap", slag_heapStands
	slag.flower, slag.tufts = "match", "slag" // sparks fly from a fallen foe
	slag.petals = [2]rl.Color{{R: 255, G: 190, B: 80, A: 255}, {R: 226, G: 70, B: 30, A: 255}}
	slag.bloom, slag.soul = rl.Color{R: 255, G: 200, B: 120, A: 255}, rl.Color{R: 255, G: 236, B: 200, A: 255}
	loft := base
	loft.layers, loft.stands = "pattern_loft", pattern_loftStands
	loft.flower = "candle"
	loft.petals = [2]rl.Color{{R: 255, G: 224, B: 160, A: 255}, {R: 236, G: 192, B: 156, A: 255}}
	loft.bloom, loft.soul = rl.Color{R: 255, G: 226, B: 170, A: 255}, rl.Color{R: 255, G: 240, B: 210, A: 255}
	cooling := base
	cooling.layers, cooling.stands = "cooling_yard", cooling_yardStands
	cooling.flower, cooling.tufts = "cog", "parts" // iron that has cooled down
	cooling.petals = [2]rl.Color{{R: 252, G: 224, B: 128, A: 255}, {R: 154, G: 90, B: 44, A: 255}}
	cooling.bloom, cooling.soul = rl.Color{R: 252, G: 232, B: 180, A: 255}, rl.Color{R: 240, G: 244, B: 252, A: 255}
	furnace := base
	furnace.layers, furnace.stands, furnace.lava = "furnace", furnaceStands, [2]float32{0.4, 0.8}
	furnace.night = rl.Color{R: 96, G: 48, B: 64, A: 255}
	furnace.flower, furnace.tufts = "match", "slag"
	furnace.petals = slag.petals
	furnace.bloom, furnace.soul = rl.Color{R: 255, G: 180, B: 100, A: 255}, rl.Color{R: 255, G: 236, B: 200, A: 255}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Slag Heap": slag, "The Pattern Loft": loft,
			"The Cooling Yard": cooling, "The Big Furnace": furnace,
		},
		looks: map[string]look{
			"Offcut": white("offcut"), "Biggest Offcut": white("offcut_big"),
			"Tongs":    white("tongs"),
			"Sawhorse": white("sawhorse"), "Fastest Sawhorse": white("sawhorse_big"),
			"Knothole": white("knothole"), "Oldest Knothole": white("knothole_big"),
			"Sandbag": white("sandbag"), "Heaviest Sandbag": white("sandbag_big"),
			"Old Clinker": white("clinker"), "The Blueprint": white("blueprint"),
			"The Night Watch": white("nightwatch"),
			"Loudest Bellows": white("bellows_big"), "Brightest Wick": white("wick_big"),
		},
		hangs:   map[string]rl.Vector2{"bent_spoon": {X: 116, Y: 146}}, // on the bare wall below the lifebelt
		rings:   map[string]float32{"blueprint": 122},                  // it is wide, its ring needs this radius
		figures: map[string][]string{"Foundry Mother": {"mother_at_home"}},
	}.join()
}
