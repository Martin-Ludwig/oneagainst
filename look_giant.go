package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "giant" looks. Its rules lie in core/giant.go.

func init() {
	sleeve := scenery{
		layers: "tallorder", stands: tallorderStands, fars: []string{"sleeps", "down", "half"}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 220, A: 255}, {R: 255, G: 236, B: 224, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rime", petals: [2]rl.Color{{R: 255, G: 248, B: 232, A: 255}, {R: 148, G: 196, B: 168, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 216, A: 255}, soul: rl.Color{R: 255, G: 250, B: 236, A: 255},
	}
	elbow := sleeve
	sleeve.stairs = "The Elbow"

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		steps:  []mapStep{{"tracks", "high_street", "map_tracks_4"}},
		places: map[string]scenery{"Tall Order": sleeve, "The Elbow": elbow},
		looks: map[string]look{
			"Shoehorn": white("shoehorn"), "Longest Shoehorn": white("shoehorn_big"),
			"Doorstep": white("doorstep"), "Proudest Doorstep": white("doorstep_big"),
			"Little": white("little"),
		},
		icons: map[string]string{"little_one_finger": "tallorder_thumb", "little_little_wave": "tallorder_wave"},
		rings: map[string]float32{"little": 118},
	}.join()
}
