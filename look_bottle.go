package main

import (
	"strconv"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "bottle" looks. Its rules lie in core/bottle.go.

// shipwright shows what Finnick is up to: the ship behind him grows with every part, his pose
// says that he reaches for the rope, builds, is cross or has finished, and above him is one
// plank for every part, of which the one that he builds now fills.
func shipwright(w *core.Shipwright, r *core.Run) display {
	d := display{draw: func(h *hud, view *scene) { h.planks(w) }}
	if w.Parts > 0 {
		d.far = strconv.Itoa(w.Parts)
	}
	switch {
	case w.Parts >= core.PartsOfShip:
		d.pose = "done" // he has put his tools down
	case w.Building > 0 && !w.Spoiled:
		d.pose = "build"
	case w.Cross: // also while he goes on with a part that will be nothing
		d.pose = "cross"
	case w.Reaching:
		d.pose = "reach"
	}
	return d
}

const planksLeft, planksY, plankW = 520, 56, 36 // under the pause, beside the big move

// planks is the ship in parts, a finished one is wood. One that is spoiled is crossed out, and
// he stays red until the stronger move has landed.
func (h *hud) planks(w *core.Shipwright) {
	wood, shade := rl.Color{R: 224, G: 160, B: 92, A: 255}, rl.Color{R: 164, G: 104, B: 64, A: 255}
	red := rl.Color{R: 236, G: 72, B: 64, A: 255}
	left := float32(planksLeft)
	for i := range core.PartsOfShip {
		x := left + float32(i*plankW)
		box(x, planksY, plankW-2, 18, ink)
		box(x+2, planksY+2, plankW-6, 14, hollow)
		switch {
		case i < w.Parts:
			box(x+2, planksY+2, plankW-6, 14, wood)
			box(x+2, planksY+12, plankW-6, 4, shade)
			box(x+6, planksY+6, 2, 2, ink)
			box(x+plankW-10, planksY+6, 2, 2, ink)
		case i == w.Parts && w.Building > 0:
			full := 1 - float32(w.Building)/float32(core.BuildsFor)
			c := gold
			if w.Spoiled {
				c = red
			}
			h.shine(x+plankW/2, planksY+9, 70, 40, with(c, 0.3+0.3*pulse(2)))
			box(x+2, planksY+2, 2*round((plankW-6)/2*full), 14, c)
			if w.Spoiled {
				cross := rl.Vector2{X: x + plankW/2 - 1, Y: planksY + 9}
				for _, side := range [...]float32{-1, 1} {
					a := rl.Vector2{X: cross.X - 8, Y: cross.Y - 8*side}
					b := rl.Vector2{X: cross.X + 8, Y: cross.Y + 8*side}
					rl.DrawLineEx(a, b, 7, ink)
					rl.DrawLineEx(a, b, 3, ivory)
				}
			}
		}
	}
	if w.Cross {
		h.status(core.Rage, left+(core.PartsOfShip-0.5)*plankW, planksY+38, 28*(1+0.12*pulse(2)), rl.White)
	}
}

func init() {
	show(shipwright)

	left := scenery{
		layers: "bottleneck", fars: []string{"1", "2", "3"}, // the ship with one, two and three more parts
		stands: bottleneckStands, stairs: "Right Rail", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 216, A: 255}, {R: 255, G: 242, B: 222, A: 255}},
		},
		night:  rl.Color{R: 56, G: 76, B: 112, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "rime", petals: [2]rl.Color{{R: 232, G: 255, B: 244, A: 255}, {R: 112, G: 188, B: 164, A: 255}},
		bloom: rl.Color{R: 224, G: 255, B: 232, A: 255}, soul: rl.Color{R: 244, G: 255, B: 240, A: 255},
		air:   []weather{{count: 14, vx: -3, vy: 4, size: 3, color: rl.Color{R: 240, G: 216, B: 160, A: 255}, flicker: 1}}, // sawdust
		drift: drift{light: rl.Color{R: 255, G: 240, B: 204, A: 255}, dark: rl.Color{R: 160, G: 136, B: 116, A: 255}},      // the right side is sticky and angry
	}
	right := left
	right.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Bottleneck": left, "Right Rail": right},
		looks: map[string]look{
			"Tweezers": white("tweezers"), "Finest Tweezers": white("tweezers_big"),
			"Glue Pot": white("gluepot"), "Stickiest Pot": white("gluepot_big"),
			"Finnick": white("finnick"),
		},
		icons: map[string]string{"finnick_snip": "bottleneck_tweezers", "finnick_out_you_go": "bottleneck_cork"},
		rings: map[string]float32{"finnick": 118},
	}.join()
}
