package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "inside" looks. Its rules lie in core/inside.go.

func init() {
	carpet := scenery{
		layers: "carpet", stands: carpetStands, stairs: "Warmer Way", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 212, A: 255}, {R: 255, G: 236, B: 218, A: 255}},
		},
		night:  rl.Color{R: 72, G: 56, B: 112, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "rime", petals: [2]rl.Color{{R: 255, G: 244, B: 220, A: 255}, {R: 232, G: 180, B: 120, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 192, A: 255}, soul: rl.Color{R: 255, G: 246, B: 224, A: 255},
		air: []weather{{count: 12, vx: -2, vy: 3, size: 3, color: rl.Color{R: 255, G: 232, B: 196, A: 255}, glows: true, flicker: 1.2}}, // dust in the lamplight
	}
	warmer := carpet
	warmer.stairs = ""
	costumes := carpet
	costumes.layers, costumes.stands, costumes.stairs = "costumes", costumesStands, "The Costumes"
	dresses := costumes
	dresses.stairs = ""
	porch := carpet
	porch.layers, porch.stands, porch.stairs = "porch", porchStands, "The Umbrellas"
	porch.freed, porch.frees = true, "halfopen" // after the finale the door has a gap
	porch.night = rl.Color{R: 56, G: 64, B: 124, A: 255}
	porch.air = nil
	umbrellas := porch
	umbrellas.stairs = ""
	door := porch
	door.layers, door.stands, door.stairs = "halfopen", halfopenStands, ""
	door.freed, door.frees = false, ""
	door.fars = []string{"1", "2", "3", "4"} // how far the front door is open

	white := func(figure string) look { return look{figure, rl.White} }
	blanket := []string{"bedding"} // on the two, in the air and on the foe
	actLook{
		over:  "inside",
		steps: []mapStep{{"green", "soup_for_two", "map_green_1"}}, // Highbough is locked, act 33 opens it
		places: map[string]scenery{
			"The Warm Corridor": carpet, "Warmer Way": warmer,
			"The Dressing Room": costumes, "The Costumes": dresses,
			"The Porch": porch, "The Umbrellas": umbrellas,
			"The Front Door": door,
		},
		looks: map[string]look{
			"Hot Water Bottle": white("waterbottle"), "Warmest Bottle": white("waterbottle_big"),
			"Tea Cosy": white("teacosy"), "Coat Hanger": white("coathanger"), "Widest Hanger": white("coathanger_big"),
			"Costume 212": white("costume212"), "Bravest Costume": white("costume212_big"),
			"Umbrella Stand": white("umbrellastand"), "Fullest Stand": white("umbrellastand_big"),
			"The Armchair": white("armchair"), "The Tailor's Doll": white("tailorsdoll"), "Sausage": white("sausage"),
			// The other champions are old friends in warm lamplight.
			"Crispest Toast": {"toast", rl.Color{R: 255, G: 228, B: 204, A: 255}},
			"Politest Hare":  {"snowhare", rl.Color{R: 255, G: 232, B: 214, A: 255}},
		},
		icons: map[string]string{
			"armchair_small_change": "carpet_beater", "armchair_long_story": "carpet_story",
			"doll_pin_prick": "costumes_patch", "doll_full_costume": "costumes_disguise",
			"sausage_cold_nose": "porch_ears", "sausage_roll_over": "porch_tail",
			"housekeeper_tuck_in": "carpet_coat", "housekeeper_shut_the_door": "porch_gap",
		},
		rings: map[string]float32{"armchair": 118, "tailorsdoll": 112, "sausage": 118},
		figures: map[string][]string{
			"Hot Water Bottle": blanket, "Warmest Bottle": blanket, "Tea Cosy": blanket, "Coat Hanger": blanket, "Widest Hanger": blanket,
			"Costume 212": blanket, "Bravest Costume": blanket, "Umbrella Stand": blanket, "Fullest Stand": blanket,
			"Slipper": blanket, "Toast": blanket, "Crispest Toast": blanket, "Patchwork": blanket, "Draught": blanket, "Snowhare": blanket, "Politest Hare": blanket,
			"The Armchair": {"bedding", "stool"}, "The Tailor's Doll": blanket, "Sausage": blanket,
		},
	}.join()
}
