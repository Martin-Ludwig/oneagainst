package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "alone" looks. Its rules lie in core/alone.go.

func init() {
	boats := scenery{
		layers: "ringboats", stands: ringboatsStands, stairs: "Soup Boats", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 220, A: 255}, {R: 255, G: 236, B: 226, A: 255}},
		},
		night:  rl.Color{R: 70, G: 72, B: 130, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rime", petals: [2]rl.Color{{R: 255, G: 248, B: 240, A: 255}, {R: 120, G: 168, B: 208, A: 255}},
		bloom: rl.Color{R: 255, G: 236, B: 216, A: 255}, soul: rl.Color{R: 255, G: 246, B: 236, A: 255},
		air: []weather{{count: 12, vx: -3, vy: -5, size: 4, color: rl.Color{R: 255, G: 248, B: 240, A: 255}, flicker: 1}}, // steam from the pots
	}
	soup := boats
	soup.stairs = ""
	room := boats
	room.layers, room.stands, room.stairs = "oneroom", oneroomStands, "The Bushes"
	room.fars = []string{"philippa"} // the same room without the piano
	room.petals = [2]rl.Color{{R: 248, G: 255, B: 236, A: 255}, {R: 112, G: 164, B: 132, A: 255}}
	room.bloom, room.soul = rl.Color{R: 255, G: 232, B: 180, A: 255}, rl.Color{R: 255, G: 244, B: 214, A: 255}
	room.air = []weather{{count: 10, vx: -2, vy: -3, size: 3, color: rl.Color{R: 255, G: 232, B: 176, A: 255}, glows: true, flicker: 1}} // dust in the lamplight
	bushes := room
	bushes.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Ring of Boats": boats, "Soup Boats": soup,
			"One Room": room, "The Bushes": bushes,
		},
		looks: map[string]look{
			"Casserole": white("casserole"), "Hottest Casserole": white("casserole_big"),
			"Get-Well Card": white("card"), "Loudest Card": white("card_big"),
			"Metronome": white("metronome"), "Strictest Metronome": white("metronome_big"),
			"House Plant": white("houseplant"), "Last Windup": white("windup"),
			"The Concerned Goose": white("goose"), "Philippa": white("philippa"),
		},
		rings: map[string]float32{"goose": 113, "philippa": 113},
		icons: map[string]string{
			"goose_pat_pat": "ringboats_oar", "goose_sit_down": "ringboats_casserole",
			"philippa_scales": "oneroom_lid", "philippa_second_movement": "oneroom_piano",
		},
		figures: map[string][]string{"The Concerned Goose": {"potring"}},
		steps:   []mapStep{{"quietside", "number_31", "map_quietside_2"}},
	}.join()
}
