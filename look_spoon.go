package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "spoon" looks. Its rules lie in core/spoon.go.

// behind are what the two wear while they fight behind the stove.
var behind = [...]string{"hero_hood", "partner_thimble"}

// hooded reports whether the fight takes place behind the stove.
func hooded(g *core.Game) bool {
	r, ok := g.Screen.(*core.Run)
	return ok && r.Area.Set != nil && behindTheStove(r.Area.ID)
}

func behindTheStove(area string) bool {
	w := core.WorldOf(core.Area{Set: &core.Set{ID: area}})
	return w != nil && (w.ID == "stove" || w.ID == "oldsun")
}

// streetWindows are dark ones in Match Street on the map. So many are lit as Lord Matchbox had
// matches left.
var streetWindows = [...]rl.Vector2{{X: 236, Y: 148}, {X: 204, Y: 152}, {X: 227, Y: 149}, {X: 245, Y: 155}, {X: 240, Y: 148}, {X: 236, Y: 154}}

func (h *hud) streetLight(p *core.Profile) {
	for _, at := range streetWindows[:min(p.Counts[core.WindowsKey], len(streetWindows))] {
		x, y := at.X*pixel, at.Y*pixel
		h.shine(x+2, y+3, 26, 26, with(gold, 0.3))
		box(x, y, 4, 6, rl.Color{R: 255, G: 240, B: 168, A: 255})
	}
}

func init() {
	harbour := scenery{
		layers: "sootport", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}},
		},
		night:  rl.Color{R: 56, G: 60, B: 116, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "buoy", petals: [2]rl.Color{{R: 255, G: 240, B: 208, A: 255}, {R: 136, G: 164, B: 212, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 160, A: 255}, soul: rl.Color{R: 255, G: 244, B: 216, A: 255},
		stands: sootportStands,
		drift:  drift{dims: rl.Color{R: 148, G: 168, B: 208, A: 255}},                                         // the puddle
		air:    []weather{{count: 14, vx: -4, vy: 5, size: 3, color: rl.Color{R: 92, G: 92, B: 124, A: 255}}}, // soot
	}
	street := harbour
	street.layers, street.stands, street.flower = "match", matchStands, "match"
	street.fars = []string{"1", "2", "3"} // more and more lamps are on
	street.drift = drift{dims: rl.Color{R: 120, G: 116, B: 164, A: 255}}
	square := harbour
	square.layers, square.stands, square.flower, square.drift = "kick", kickStands, "cog", drift{}
	square.fars = []string{"foot"}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Soot Harbour": harbour, "Match Street": street, "The Old Sun": square},
		looks: map[string]look{
			"Pepper Guard": white("pepperguard"), "Biggest Sneeze": white("pepperguard_big"),
			"Harbour Pin": white("harbourpin"), "Careful Pin": white("harbourpin_big"),
			"Lamp Reader": white("lampreader"), "Chief Reader": white("lampreader_big"),
			"Holy Tea Egg":   white("teaegg_big"),
			"The Dockmaster": white("dockmaster"), "Lord Matchbox": white("lordmatchbox"), "The Wheel": white("kickwheel"),
			"Speck": white("speck"), "Harbour Child": white("child"), "Old Small": white("old"),
			"Farmer Small": white("farmer"), "Countess Crumb": white("countess"),
		},
		onMap: map[string]func(*hud, *core.Profile){"stove": (*hud).streetLight},
		rings: map[string]float32{"dockmaster": 110, "lordmatchbox": 110, "kickwheel": 118},
		icons: map[string]string{
			"dockmaster_pinch": "basic_jab", "dockmaster_tie_up": "sootport_knot",
			"matchbox_sparks": "basic_jab", "matchbox_bright_speech": "match_lit",
			"wheel_rattle": "basic_jab", "wheel_downhill": "basic_kick",
		},
	}.join()
}
