package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "chair" looks. Its rules lie in core/chair.go.

func init() {
	white := scenery{
		layers: "whitepage", stands: whitepageStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 236, G: 240, B: 255, A: 255}, {R: 240, G: 244, B: 255, A: 255}},
		},
		night:  rl.Color{R: 92, G: 104, B: 168, A: 255},
		rays:   [2]float32{0.3, 0.4},
		flower: "rime", petals: [2]rl.Color{{R: 252, G: 252, B: 255, A: 255}, {R: 140, G: 164, B: 212, A: 255}},
		bloom: rl.Color{R: 236, G: 242, B: 255, A: 255}, soul: rl.Color{R: 248, G: 250, B: 255, A: 255},
		drift: snowed, stairs: "Deeper White",
		air:  []weather{{count: 30, vx: -8, vy: 14, size: 3, color: rl.Color{R: 252, G: 254, B: 255, A: 255}, flicker: 0.4}}, // snow
		fars: []string{"1", "2"},                                                                                             // the own track has grown
	}
	deeper := white
	deeper.stairs, deeper.fars = "", nil

	wall := white
	wall.layers, wall.stands, wall.stairs, wall.fars = "windows", windowsStands, "In the Light", nil
	wall.night = rl.Color{R: 56, G: 64, B: 124, A: 255}
	wall.petals = [2]rl.Color{{R: 255, G: 232, B: 168, A: 255}, {R: 200, G: 140, B: 72, A: 255}}
	wall.bloom, wall.soul = rl.Color{R: 255, G: 224, B: 160, A: 255}, rl.Color{R: 255, G: 244, B: 208, A: 255}
	wall.drift = drift{light: rl.Color{R: 255, G: 236, B: 196, A: 255}, dark: rl.Color{R: 168, G: 140, B: 176, A: 255}, speed: 40}
	wall.air = []weather{{count: 16, vx: -4, vy: 10, size: 3, color: rl.Color{R: 220, G: 232, B: 255, A: 255}, flicker: 0.4}}
	lit := wall
	lit.stairs = ""

	bench := white
	bench.layers, bench.stands, bench.stairs, bench.drift = "saynothing", saynothingStands, "", drift{}

	figure := func(name string) look { return look{name, rl.White} }
	actLook{
		places: map[string]scenery{
			"The White Page": white, "Deeper White": deeper,
			"Everybody's Window": wall, "In the Light": lit,
			"The Bench": bench,
		},
		looks: map[string]look{
			"Footprint": figure("footprint"), "Snowdrift": figure("snowdrift"), "Deepest Drift": figure("snowdrift_big"), "Kindest Lamp": figure("lamplighter_big"),
			"Curtain": figure("curtain"), "Window Seat": figure("windowseat"), "Heaviest Curtain": figure("curtain_big"), "Warmest Seat": figure("windowseat_big"),
			"The Eraser": figure("eraser"), "The Reflection": figure("reflection"), "Colonel Latch": figure("colonel"),
		},
		figures: map[string][]string{"reflection": {"reflection_post", "reflection_wool", "reflection_none"}},
		icons: map[string]string{
			"eraser_rub": "whitepage_sweep", "eraser_clean_sweep": "whitepage_out",
			"reflection_tip_of_the_hat": "windows_hat", "reflection_post_horn_call": "windows_trumpet",
			"latch_key_rattle": "house_key", "latch_shut_and_locked": "corridor_door",
		},
		steps: []mapStep{
			{"quietside", "lunch", "map_quietside_4"},
			{"green", "the_other_half", "map_green"}, {"dusk", "the_other_half", "map_dusk"}, {floor, "the_other_half", "map_low_1"},
		},
	}.join()
}
