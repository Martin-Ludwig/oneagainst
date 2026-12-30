package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "minute" looks. Its rules lie in core/minute.go.

func init() {
	mill := scenery{
		layers: "millworks", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 236, G: 232, B: 255, A: 255}, {R: 240, G: 236, B: 255, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "cog", petals: [2]rl.Color{{R: 255, G: 248, B: 232, A: 255}, {R: 216, G: 184, B: 120, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		stands: millworksStands, stairs: "The Loud Cogs",
		air: []weather{{count: 18, vx: -3, vy: 4, size: 3, color: rl.Color{R: 255, G: 252, B: 244, A: 255}, flicker: 1}}, // flour
	}
	loud := mill
	loud.stairs = ""

	meadow := mill
	meadow.layers, meadow.stands, meadow.stairs, meadow.flower = "backmeadow", backmeadowStands, "Past the Sun", "white"
	meadow.day = [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 220, A: 255}}}
	meadow.air = nil
	sun := meadow
	sun.stairs = ""

	evening := mill
	evening.layers, evening.stands, evening.stairs, evening.flower = "goodevening", goodeveningStands, "", "candle"
	evening.air = nil

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Millworks": mill, "The Loud Cogs": loud,
			"Behind the Meadow": meadow, "Past the Sun": sun,
			"Sixty Hooks": evening,
		},
		looks: map[string]look{
			"Egg Timer": white("eggtimer"), "Softest Egg": white("eggtimer_big"),
			"Loose Spring": white("loosespring"), "Tightest Spring": white("loosespring_big"),
			"Stagehand": white("stagehand"), "Head Stagehand": white("stagehand_big"),
			"Second Thought": white("secondthought"), "Third Thought": white("secondthought_big"),
			"The Millstone": white("themillstone"), "The Prompter": white("theprompter"), "Auntie Once": white("auntieonce"),
		},
		rings: map[string]float32{"themillstone": 130, "theprompter": 118, "auntieonce": 113},
		icons: map[string]string{
			"millstone_grind": "basic_jab", "millstone_whole_round": "millworks_turn",
			"the_prompter_hiss": "basic_jab", "the_prompter_wrong_page": "backmeadow_cue",
			"auntie_once_splish": "basic_jab", "auntie_once_pleased_to_meet": "backmeadow_tea",
		},
	}.join()
}
