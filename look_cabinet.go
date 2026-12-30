package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "cabinet" looks. Its rules lie in core/cabinet.go.

func init() {
	coats := scenery{
		layers: "coatcheck", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 244, B: 222, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 240, G: 208, B: 112, A: 255}},
		bloom: rl.Color{R: 255, G: 248, B: 216, A: 255}, soul: rl.Color{R: 255, G: 252, B: 236, A: 255},
		stands: coatcheckStands,
	}
	hall := coats
	hall.layers, hall.stands, hall.fars = "favourites", favouritesStands, []string{"back"}
	shelf := coats
	shelf.layers, shelf.stands, shelf.fars = "topshelf", topshelfStands, []string{"gone"}
	room := coats
	room.layers, room.stands, room.fars = "weighed", weighedStands, []string{"taken"}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Coat Check": coats, "The Hall of Favourites": hall, "The Top Shelf": shelf, "The Cabinet": room,
		},
		looks: map[string]look{
			"Night Porter": white("nightporter"), "Head Porter": white("nightporter_big"), "Smartest Hanger": white("coathanger_big"),
			"Display Light": white("displaylight"), "Vainest Light": white("displaylight_big"),
			"Favourite Toy": white("favouritetoy"), "Oldest Toy": white("favouritetoy_big"),
			"Glass Pane": white("glasspane"), "Clearest Pane": white("glasspane_big"), "Quietest Windup": white("windup"),
			"The Cloakroom Attendant": white("cloakroom"), "Grandfather Clause": white("grandfatherclause"),
			"The Cabinet Door": white("cabinetdoor"), "Mr. Tare": white("tare_fight"),
		},
		figures: map[string][]string{
			"The Cloakroom Attendant": {"call_bell"}, "Grandfather Clause": {"call_bell"},
			"The Cabinet Door": {"call_bell"}, "Mr. Tare": {"big_scale", "call_bell"},
		},
		icons: map[string]string{
			"attendant_number,_please": "coatcheck_number", "attendant_hang_it_up": "coatcheck_hook",
			"clause_tick": "basic_jab", "clause_midnight": "topshelf_ladder",
			"door_pane": "topshelf_cutter", "door_slam_shut": "topshelf_collapse",
			"tare_small_weight": "basic_jab", "tare_full_pound": "basic_heavy",
		},
		steps: []mapStep{{"nestborough", "as_if_we_owned_it", "map_nestborough_4"}},
	}.join()
}
