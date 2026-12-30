package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "bill" looks. Its rules lie in core/bill.go.

func init() {
	drop := scenery{
		layers: "drop", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 218, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 248, B: 180, A: 255}, {R: 216, G: 192, B: 68, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 192, A: 255}, soul: rl.Color{R: 255, G: 250, B: 224, A: 255},
		stands: dropStands, stairs: "Under the Pianos",
		air: []weather{{count: 14, vx: -6, vy: 10, size: 4, color: rl.Color{R: 252, G: 224, B: 140, A: 255}, flicker: 1}}, // golden leaves
	}
	pianos := drop
	pianos.stairs = ""
	ledger := drop
	ledger.layers, ledger.stands, ledger.stairs = "ledger", ledgerStands, "Unpaid Side"
	ledger.petals = [2]rl.Color{{R: 255, G: 250, B: 240, A: 255}, {R: 200, G: 168, B: 140, A: 255}}
	ledger.air = []weather{{count: 10, vx: -5, vy: 4, size: 4, color: rl.Color{R: 255, G: 252, B: 244, A: 255}, flicker: 0.8}} // slips of paper
	unpaid := ledger
	unpaid.stairs = ""
	scale := drop
	scale.layers, scale.stands, scale.stairs = "appraisal", appraisalStands, ""
	scale.fars = []string{"1", "2", "empty"}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		icons: map[string]string{
			"repossessor_many_thanks": "ledger_gloves", "repossessor_everything_must_go": "ledger_tab",
			"carat_ring_finger": "ledger_handprint", "carat_ninety_coins": "ledger_interest",
			"arm_poke": "drop_crowbar", "arm_lift_it_please": "drop_helmet",
		},
		places: map[string]scenery{
			"The Drop": drop, "Under the Pianos": pianos,
			"Ledger Lane": ledger, "Unpaid Side": unpaid,
			"The Scale": scale,
		},
		looks: map[string]look{
			"The Repossessor": white("repossessor"), "Uncle Carat": white("unclecarat"), "The Long Arm": white("grabarm"),
			"Price Gun": white("pricegun"), "Hard Hat": white("tinhelmet"), "Oldest Hard Hat": white("tinhelmet_big"),
			"Fine Print": white("fineprint"), "Smallest Print": white("fineprint_big"),
			"Richest Scrapcat": {"scrapcat", rl.Color{R: 255, G: 226, B: 150, A: 255}},
		},
		rings:   map[string]float32{"grabarm": 118},
		figures: map[string][]string{"The Repossessor": {"repossessor_hat"}},
	}.join()
}
