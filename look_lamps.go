package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "lamps" looks. Its rules lie in core/lamps.go.

func init() {
	show(func(v *core.Vigil, _ *core.Run) display {
		switch {
		case v.Resting:
			d := display{peace: true}
			if v.RivaSits {
				d.her = "sit"
			}
			if v.TauSits {
				d.him = "sit"
			}
			return d
		case v.Leaning:
			return display{pose: "before"}
		case v.Flipper:
			return display{pose: "table"}
		}
		return display{}
	})

	harbour := scenery{
		layers: "lamps", stands: lampsStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 220, A: 255}, {R: 255, G: 236, B: 224, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rime", petals: [2]rl.Color{{R: 232, G: 240, B: 255, A: 255}, {R: 124, G: 156, B: 224, A: 255}},
		bloom: rl.Color{R: 224, G: 236, B: 255, A: 255}, soul: rl.Color{R: 244, G: 248, B: 255, A: 255},
		air:   []weather{{count: 14, vx: -4, vy: 6, size: 3, color: rl.Color{R: 236, G: 242, B: 255, A: 255}}}, // a little snow
		drift: snowed, freed: true,
	}
	ice := harbour
	harbour.stairs = "Over the Ice"

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		steps:  []mapStep{{"tracks", "he_is_late", "map_tracks_3"}},
		places: map[string]scenery{"Lamp Harbour": harbour, "Over the Ice": ice},
		looks: map[string]look{
			"Lantern Fish": white("lanternfish"), "Brightest Fish": white("lanternfish_big"),
			"Bollard": white("bollard"), "Firmest Bollard": white("bollard_big"),
			"Old Tusk": white("oldtusk"),
		},
		icons: map[string]string{"tusk_flipper": "lamps_hook", "tusk_heavy_sigh": "lamps_foghorn"},
		rings: map[string]float32{"oldtusk": 118},
	}.join()
}
