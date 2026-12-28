package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "moor" looks. Its rules lie in core/moor.go.

func init() {
	gangway := scenery{
		layers: "gangway", fars: []string{"ours", "hers"}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 236, B: 220, A: 255}, {R: 255, G: 238, B: 224, A: 255}},
		},
		night:  rl.Color{R: 72, G: 72, B: 128, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "buoy", petals: [2]rl.Color{{R: 255, G: 250, B: 236, A: 255}, {R: 150, G: 200, B: 216, A: 255}},
		bloom: rl.Color{R: 236, G: 248, B: 255, A: 255}, soul: rl.Color{R: 240, G: 252, B: 255, A: 255},
		stands: gangwayStands, stairs: "Our Deck",
		air: []weather{{count: 12, vx: -4, vy: 3, size: 3, color: rl.Color{R: 255, G: 250, B: 240, A: 255}, flicker: 1}}, // spray
	}
	ourdeck := gangway
	ourdeck.layers, ourdeck.stands, ourdeck.stairs, ourdeck.fars = "ourdeck", ourdeckStands, "", nil
	ourdeck.night = rl.Color{R: 56, G: 60, B: 104, A: 255}
	ourdeck.drift = drift{light: rl.Color{R: 232, G: 240, B: 252, A: 255}, dark: rl.Color{R: 96, G: 112, B: 150, A: 255}, speed: 30}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		icons:  map[string]string{"rope_tug": "gangway_heave", "rope_jerk": "gangway_swing"},
		places: map[string]scenery{"The Gangway": gangway, "Our Deck": ourdeck},
		looks: map[string]look{
			"The Mooring Rope": white("mooring"),
			"Toast Rack":       white("toastrack"), "Fullest Rack": white("toastrack_big"),
			"Porthole": white("porthole"),
			"Tea Egg":  white("teaegg"), "Strongest Tea Egg": white("teaegg_big"),
		},
		hangs: map[string]rl.Vector2{"ninth_jam": {X: 548, Y: 176}},
		rings: map[string]float32{"mooring": 113}, // the rope is wide
		steps: []mapStep{{queue, "ship_to_ship", "map_smooth_3"}, {queue, "gangway", "map_smooth_4"}},
	}.join()
}

// The hands at the ends of the rope, painted like those of art/concept/moor.py. In the rows
// w is the hand, d its shade and c the cuff.
var (
	openHand = []string{"   ww ww      ", "ww ww ww ww   ", "ww ww ww ww   ", "ww ww ww ww   ", "ww ww ww ww ww", "wwwwwwwwwww ww", "wwwwwwwwwwwwww", "wwwwwwwwwwwww ", " wwwwwwwwwww  ", "  wwwwwwww    "}
	fist     = []string{" ww ww ww   ", "wwdwwdwwdww ", "wwdwwdwwdwww", "wwdwwdwwdwww", "wwdwwdwwdwww", "dddddddddwww", "wwwwwwwwwwww", "wwwwwwwwwww ", " dddddddddd ", "  cccccccc  ", "  cccccccc  "}

	// skin, its shade and the cuff: Tau holds the left end, Riva the right one
	holders = [2][3]rl.Color{
		{{R: 184, G: 120, B: 72, A: 255}, {R: 124, G: 76, B: 48, A: 255}, {R: 60, G: 120, B: 200, A: 255}},
		{{R: 252, G: 200, B: 160, A: 255}, {R: 192, G: 132, B: 104, A: 255}, {R: 240, G: 140, B: 60, A: 255}},
	}
)

// ropeHand is the hand at one end. An empty one is flat, dark and has a light edge, a
// holding one is larger and in the color of whose it is. The one of Riva is mirrored.
func ropeHand(x, y float32, side int, held bool) {
	rows, k := openHand, float32(2)
	if held {
		rows, k = fist, 3
	}
	x, y = 2*round((x-k*float32(len(rows[0]))/2)/2), 2*round((y-k*float32(len(rows))/2)/2)
	paint := func(grow float32, edge rl.Color) {
		for j, row := range rows {
			for i := range len(row) {
				v := row[i]
				if side == 1 {
					v = row[len(row)-1-i]
				}
				if v == ' ' {
					continue
				}
				c := edge
				if c.A == 0 {
					switch {
					case !held:
						c = rl.Color{R: 76, G: 72, B: 112, A: 255}
					case v == 'd':
						c = holders[side][1]
					case v == 'c':
						c = holders[side][2]
					default:
						c = holders[side][0]
					}
				}
				box(x+k*float32(i)-grow, y+k*float32(j)-grow, k+2*grow, k+2*grow, c)
			}
		}
	}
	if held {
		paint(2, ink)
	} else {
		paint(4, ink)
		paint(2, rl.Color{R: 255, G: 250, B: 240, A: 255})
	}
	paint(0, rl.Color{})
}

// ropeHands puts the hands where the ends of the rope are in the picture that is shown.
func (h *hud) ropeHands(rope *core.Rope, r *core.Run, view *scene) {
	a := &view.foe
	if a.fig == nil || !r.Enemy.Alive() {
		return
	}
	f := view.picture(a, &r.Enemy.Fighter, &r.Hero)
	x, y := a.home+a.x-a.knock*a.dir, float32(groundY)
	ropeHand(x+f.HiltX*pixel, y+f.HiltY*pixel, 0, rope.Left)
	ropeHand(x+f.OffX*pixel, y+f.OffY*pixel, 1, rope.Right)
}

// ropeCalm is the strip above the rope while it rests. It runs from both ends to the middle.
func (h *hud) ropeCalm(left core.Pause) {
	const x, y, w = 456, 60, 132
	half := 2 * round(w/4*float32(left)/float32(core.RopeRests))
	h.shine(x, y, 220, 60, with(gold, 0.25+0.2*pulse(1)))
	box(x-w/2-4, y-8, w+8, 16, ink)
	box(x-w/2, y-4, w, 8, hollow)
	box(x-half, y-4, 2*half, 8, rl.Color{R: 255, G: 244, B: 200, A: 255})
}

// ropeTense is how long before it turns one sees the rope on its way from one to the other.
const ropeTense = 260 * time.Millisecond

func init() {
	show(func(rope *core.Rope, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			h.ropeHands(rope, r, view)
			if rope.Rest > 0 {
				h.ropeCalm(rope.Rest)
			}
		}}
		if rope.Pulling() { // the ship that pulls now, or in a moment
			d.far = "hers"
			if rope.Ours {
				d.far = "ours"
			}
		}
		// What it loads has a picture of its own, only the tug is another one while it hangs.
		switch m := r.Enemy.Bar.Move; {
		case rope.Rest > 0:
			d.pose = "calm"
		case m != nil:
			if rope.Turn.Other && !m.Big {
				d.pose = "slackwind"
			}
		case rope.Left && !rope.Right:
			d.pose = "left"
		case rope.Right && !rope.Left:
			d.pose = "right"
		case rope.Turn.Left() <= ropeTense:
			d.pose = "tense"
		case rope.Turn.Other:
			d.pose = "slack"
		}
		return d
	})
}
