package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "told" looks. Its rules lie in core/told.go.

// toldSkies are what has changed on the plan by the time of each fight, see Telling.Fight.
var toldSkies = [...]string{"asleep", "nobells", "nochair", "nochair"}

// toldLooks are drawn figures of foes who live elsewhere as well, see lookIn.
var toldLooks = map[string]string{"Night Porter": "told_porter", "Applause": "told_applause"}

// toldDown is the bar over the uncle while he lies over his ring, it says for how long.
func toldDown(left float32) {
	const w, y = 96, 112
	box(foeX-w/2-3, y-2, w+4, 12, ink)
	box(foeX-w/2-1, y, w, 8, hollow)
	box(foeX-w/2-1, y, 2*round(w/2*left), 8, gold)
}

// toldHeld circles the HP of the heroes twice, as in crayon: the Baron says that they win,
// so nothing takes the last one.
func toldHeld(h *hud) {
	at := rl.Vector2{X: heroX, Y: 320}
	h.shine(at.X, at.Y, 80, 60, with(gold, 0.25+0.2*pulse(1)))
	rl.DrawRing(at, 15, 19, 0, 360, 40, ink)
	rl.DrawRing(at, 16, 18, 0, 360, 40, gold)
	rl.DrawRing(rl.Vector2{X: at.X + 2, Y: at.Y - 2}, 18, 20, 200, 410, 40, gold)
}

func init() {
	// The last picture of his fall stays, which the pose "fallen" can do.
	atlas["told_carat"]["fallen"] = atlas["told_carat"]["trips"]
	down := atlas["told_carat"]["trips"]
	atlas["told_carat"]["fallen_hurt"] = down[len(down)-1:] // a hit does not put him back on his feet
	show(func(t *core.Telling, _ *core.Run) display {
		d := display{far: toldSkies[min(t.Fight, len(toldSkies)-1)], his: "hero_told", hers: "partner_told"}
		if t.Stumble > 0 {
			d.pose = "fallen"
		}
		d.draw = func(h *hud, view *scene) {
			if t.Winning {
				toldHeld(h)
			}
			if t.Stumble > 0 {
				since := core.ToldStumbles - time.Duration(t.Stumble)
				view.fallen = min(float32(since)/float32(500*time.Millisecond), 0.99)
				toldDown(float32(t.Stumble) / float32(core.ToldStumbles))
			}
		}
		return d
	})

	plan := scenery{
		layers: "toldplan", fars: []string{"asleep", "nobells", "nochair"}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 244, B: 222, A: 255}, {R: 255, G: 246, B: 226, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 240, G: 208, B: 112, A: 255}},
		bloom: rl.Color{R: 255, G: 248, B: 216, A: 255}, soul: rl.Color{R: 255, G: 252, B: 236, A: 255},
		stands: toldplanStands,
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Plan": plan},
		looks: map[string]look{
			"Night Porter": white("told_porter"), "Velvet Rope": white("told_rope"),
			"Tiny Uncle Carat": white("told_carat"),
		},
		icons: map[string]string{"told_tiny_slap": "ledger_handprint", "told_ring_too_big": "ledger_interest"},
		steps: []mapStep{{"nestborough", "how_we_steal_it", "map_nestborough_3"}},
	}.join()
}
