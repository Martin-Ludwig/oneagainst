package main

import (
	"math"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "sock" looks. Its rules lie in core/sock.go.

const (
	fluffBallsX = 616 // the column of balls of dust, at the right edge
	fluffBallsY = 74  // its top, below the pause
)

// fluffForms are the beginnings of his animations by size, the smallest first.
var fluffForms = [...]string{"s1_", "", "s3_", "s4_"}

// fluffMoves are the animations that every size of Old Fluff has pictures of, and what stands
// in for them: a second blow of his basic attack is drawn like the first.
var fluffMoves = [...][2]string{
	{"idle", "idle"}, {"wind", "wind"}, {"draw", "wind"}, {"slash", "slash"}, {"stab", "slash"},
	{"raise", "raise"}, {"final", "final"}, {"hurt", "hurt"},
}

func init() {
	show(func(o *core.OldFluff, r *core.Run) display {
		won := r.Outcome == core.Won
		d := display{draw: func(h *hud, view *scene) {
			if fig := view.foe.fig; fig != nil {
				sized(fig, o.Size, won)
			}
			if !won && !h.greeting {
				h.fluffBalls(o)
			}
		}}
		if won {
			d.far = "edge"
		}
		return d
	})

	rug := scenery{
		layers: "rug", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 212, A: 255}, {R: 255, G: 236, B: 218, A: 255}},
		},
		night:  rl.Color{R: 68, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.35, 0.5},
		fars:   []string{"edge"}, // where the wool ends, after the boss
		flower: "dandelion", petals: [2]rl.Color{{R: 244, G: 232, B: 252, A: 255}, {R: 140, G: 92, B: 160, A: 255}},
		bloom: rl.Color{R: 244, G: 228, B: 255, A: 255}, soul: rl.Color{R: 250, G: 242, B: 255, A: 255},
		stands: rugStands,
		drift:  drift{dims: rl.Color{R: 188, G: 172, B: 212, A: 255}},                                            // the two ends of the thread
		air:    []weather{{count: 12, vx: -5, vy: -3, size: 3, color: rl.Color{R: 236, G: 220, B: 244, A: 255}}}, // fluff
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Rug": rug},
		looks: map[string]look{
			"Dust Bunny":   white("dustbunny"),
			"Loose Thread": white("loosethread"), "Longest Thread": white("loosethread_big"),
			"Tallest Hopper": {"hopper", rl.Color{R: 255, G: 232, B: 190, A: 255}},
			"Old Fluff":      white("oldfluff"),
		},
		rings: map[string]float32{"oldfluff": 130},
		icons: map[string]string{"fluff_puff": "basic_jab", "fluff_roll_over": "basic_heavy"},
		steps: []mapStep{{"stove", "over_the_rug", "map_stove_5"}},
	}.join()
}

// sized shows Old Fluff as big as the rule says, whatever he does. Beaten at the size he
// began with he rolls aside, at another one he stays as big as he was.
func sized(fig *figure, size int, won bool) {
	ending := fluffForms[size-1]
	for _, m := range fluffMoves {
		worn(fig, ending != "", fig.anims[ending+m[1]], m[0])
	}
	down := "rolls"
	if ending != "" {
		down = ending + "hurt"
	}
	worn(fig, won, fig.anims[down], "down")
}

// fluffBalls are his four sizes as balls of dust, the one he has is lit. A hit of the basic
// attack fills the lower half of the next one.
func (h *hud) fluffBalls(o *core.OldFluff) {
	dust, lit := rl.Color{R: 112, G: 96, B: 136, A: 255}, rl.Color{R: 244, G: 232, B: 252, A: 255}
	y := float32(fluffBallsY)
	for size := 1; size <= len(fluffForms); size++ {
		r := float32(4 + 2*size)
		y += r
		c := dust
		if size == o.Size {
			c = lit
			h.shine(fluffBallsX, y, 6*r, 6*r, with(gold, 0.5))
		}
		ball(fluffBallsX, y, r+2, -r-2, ink)
		ball(fluffBallsX, y, r, -r, c)
		if size == o.Size+1 && o.Hits > 0 {
			ball(fluffBallsX, y, r, 0, with(lit, 0.7+0.3*pulse(2)))
		}
		y += r + 6
	}
}

// ball is a round blot of pixels around x, y, from the row from down.
func ball(x, y, r, from float32, c rl.Color) {
	for dy := from; dy < r; dy += 2 {
		if dy < -r {
			continue
		}
		mid := dy + 1
		w := 2 * round(float32(math.Sqrt(float64(r*r-mid*mid)))/2)
		box(x-w, y+dy, 2*w, 2, c)
	}
}
