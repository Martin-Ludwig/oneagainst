package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "sale" looks. Its rules lie in core/sale.go.

func init() {
	receipt := scenery{
		layers: "longreceipt", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 244, B: 222, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 240, G: 208, B: 112, A: 255}},
		bloom: rl.Color{R: 255, G: 248, B: 216, A: 255}, soul: rl.Color{R: 255, G: 252, B: 236, A: 255},
		stands: longreceiptStands, fars: []string{"torn"},
	}
	counting := receipt
	counting.layers, counting.stands, counting.fars = "counting", countingStands, []string{"ship"}
	roof := receipt
	roof.layers, roof.stands, roof.fars = "notforsale", notforsaleStands, []string{"slid", "empty"}

	white := func(figure string) look { return look{figure, rl.White} }
	// The three things that may have been kept are one thing on the wall.
	kept := rl.Vector2{X: 176, Y: 236}
	actLook{
		places: map[string]scenery{
			"The Long Receipt": receipt, "The Counting House": counting, "The Auction": roof,
		},
		looks: map[string]look{
			"The Real Uncle Carat": white("real_carat"), "Late Fee": white("latefee"), "Latest Fee": white("latefee_big"),
			"Emptiest Gun": white("pricegun_big"), "The Exact Change": white("exactchange"), "Abacus": white("abacus"),
			"Surest Abacus": white("abacus_big"), "Longest Measure": {"tapemeasure", rl.Color{R: 255, G: 190, B: 190, A: 255}},
			"Grandmother Magpie": white("grandmother_magpie"),
		},
		rings: map[string]float32{"exactchange": 118},
		icons: map[string]string{
			"realcarat_not_short": "basic_jab", "realcarat_pay_up": "longreceipt_sticker",
			"change_one_coin": "basic_jab", "change_two_back": "counting_plate",
			"grandmother_teaspoon": "basic_jab", "grandmother_eleven_rings": "counting_gavel",
		},
		hangs: map[string]rl.Vector2{
			"kept_mitten": kept, "kept_spoon": kept, "kept_bell": kept,
			"cape_on_hook": {X: 36, Y: 232}, "blank_tag": {X: 88, Y: 232},
		},
		steps: []mapStep{{"nestborough", "fourteen_presents", "map_nestborough_5"}},
	}.join()
}
