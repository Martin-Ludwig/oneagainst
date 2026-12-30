package main

import rl "github.com/gen2brain/raylib-go/raylib"

// How the act "jar" looks. Its rules lie in core/jar.go.

func init() {
	house := scenery{
		layers: "cuckoohouse", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 238, B: 218, A: 255}, {R: 255, G: 242, B: 224, A: 255}},
		},
		night:  rl.Color{R: 72, G: 52, B: 92, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 240, B: 200, A: 255}, {R: 240, G: 168, B: 88, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 168, A: 255}, soul: rl.Color{R: 255, G: 244, B: 220, A: 255},
		stands: cuckoohouseStands, stairs: "The Mondays",
		air: []weather{{count: 14, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 232, B: 184, A: 255}, glows: true, flicker: 1.2}}, // little moments that got out
	}
	mondays := house
	mondays.stairs = ""
	shelves := house
	shelves.layers, shelves.stands, shelves.stairs = "notneeded", notneededStands, ""
	shelves.night = rl.Color{R: 56, G: 48, B: 104, A: 255}
	tower := shelves
	tower.layers, tower.stands = "towerdoor", towerdoorStands

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Cuckoo House": house, "The Mondays": mondays, "The Shelves": shelves, "The Tower Door": tower},
		looks: map[string]look{
			"Jam Jar": white("jamjar"), "Sweetest Jar": white("jamjar_big"),
			"Longest Name": {"label", rl.Color{R: 255, G: 200, B: 190, A: 255}},
			"Fullest Jar":  white("fullestjar"), "Nearly": white("nearlyboss"), "Rush Hour": white("rushhour"),
		},
		rings: map[string]float32{"fullestjar": 118, "nearlyboss": 118, "rushhour": 118},
		icons: map[string]string{
			"fullest_jar_clink": "cuckoohouse_hammer", "fullest_jar_whole_wedding": "cuckoohouse_shelf",
			"nearly_almost": "basic_jab", "nearly_deep_breath": "basic_heavy",
		},
	}.join()
}
