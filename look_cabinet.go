package main

import (
	"math"
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "cabinet" looks. Its rules lie in core/cabinet.go.

const (
	clapperX, clapperY = 34, 92 // the two bells, left and right of the middle, below the way to the boss
	clauseSignY        = 134    // the lower edge of the sign of Grandfather Clause
	scaleY             = 292    // the foot of the big scale, between the two
	panX               = 47     // from the middle to the numbers below the pans
	weightY            = 260    // their upper edge: above the flowers, which are the HP
)

// weighed is the scene in which the big scale stands, see pans.
var weighed *scene

// bellFigure draws one picture of the figure that has the small signs of the cabinet.
func bellFigure(view *scene, anim string, x, y, size float32) {
	fig := view.figures["call_bell"]
	if fig == nil {
		return
	}
	frames := fig.anim(anim)
	drawSized(fig.base, frames[int(rl.GetTime()*10)%len(frames)], x, y, 1, size, rl.White)
}

// bells hang over the ring. With both of them ringing a guard is on the way.
func (h *hud) bells(view *scene, l *core.Bells) {
	for i := range core.BellsMost {
		x, anim := float32(320+clapperX*(2*i-1)), "idle"
		switch {
		case i < l.Rung:
			anim = "rings"
			c := gold
			if l.Rung == core.BellsMost {
				c = bad
			}
			h.shine(x, clapperY-22, 76, 76, with(c, 0.35+0.25*pulse(3)))
		case i == l.Rung && l.Stopped:
			anim = "stopped"
		}
		if (i == l.Rung-1 && !l.Stopped || i == l.Rung && l.Stopped) && l.Since < 500*time.Millisecond {
			h.shine(x, clapperY-22, 160, 160, with(rl.White, 1-float32(l.Since)/float32(500*time.Millisecond)))
		}
		box(x-2, clapperY-50, 4, 8, ink) // what it hangs on
		bellFigure(view, anim, x, clapperY, 1)
	}
}

// numbers hangs the number of the Attendant where the skill was, with the time until it
// comes back.
func (h *hud) numbers(view *scene, a *core.Attendant, f *core.Fighter) {
	if a.Taken == 0 || h.greeting {
		return
	}
	x := skillX[f.Place(a.Taken)]
	if !a.Hung { // she has chosen it, it still loads
		bellFigure(view, "tag", x-34, 378, 1)
		return
	}
	bellFigure(view, "tag", x, 428, 2)
	h.timer(x, 444, float32(a.Left)/float32(core.HandsInFor), amber)
}

// rule shows the rule of Grandfather Clause above the ring, and which buttons are the
// exception now.
func (h *hud) rule(view *scene, c *core.Clause, f *core.Fighter) {
	if h.greeting {
		return
	}
	anim := "rule" + strconv.Itoa(c.Rule+1)
	for i, golden := range c.Golden {
		if !golden || !f.CanPress(i) {
			continue
		}
		anim = "rule" + strconv.Itoa(c.Rule+1) + "_gold"
		x, y := skillX[f.Place(i)], float32(skillY)
		h.shine(x, y, 190, 190, with(gold, 0.35+0.25*pulse(2)))
		const out, wide = skillSize/2 + 8, 6
		box(x-out, y-out, 2*out, wide, gold)
		box(x-out, y+out-wide, 2*out, wide, gold)
		box(x-out, y-out, wide, 2*out, gold)
		box(x+out-wide, y-out, wide, 2*out, gold)
	}
	bellFigure(view, anim, 320, clauseSignY, 1)
	h.backing(lines(c.Sign(), 2, 190), 320, clauseSignY+4, 1)
	h.paragraph(c.Sign(), 320, clauseSignY+4, 2, 0.5, 190, ivory)
}

// pans are the big scale between the two, behind them: it leans to the heavier side, and
// below each pan stands how many weights lie in it.
func (h *hud) pans(view *scene, t *core.Tare) {
	fig := view.figures["big_scale"]
	if fig == nil {
		return
	}
	anim, lean := "idle", t.Ours-t.His
	switch {
	case lean > 0:
		anim = "ship" // the pan of the heroes
	case lean < 0:
		anim, lean = "baron", -lean
	case t.Ours > 0:
		anim = "level"
	}
	frames := fig.anim(anim)
	at := int(rl.GetTime()*6) % len(frames)
	if anim == "ship" || anim == "baron" {
		at = min(lean, len(frames)) - 1
	}
	drawSized(fig.base, frames[at], 320, scaleY, 1, 1, rl.White)
}

// weights stand below the pans, the heavier side in red as it takes more. While he reaches
// for the beam, two arrows turn above it until the pans change sides.
func (h *hud) weights(t *core.Tare) {
	if h.greeting {
		return
	}
	for i, n := range [...]int{t.Ours, t.His} {
		x, c := float32(320+panX*(2*i-1)), hollow
		if n > [...]int{t.His, t.Ours}[i] {
			c = bad
		}
		box(x-17, weightY, 34, 24, ink)
		box(x-15, weightY+2, 30, 20, c)
		h.text(strconv.Itoa(min(n, 99)), x, weightY+2, 3, 0.5, rl.White)
	}
	if t.Turning > 0 {
		at := rl.Vector2{X: 320, Y: 158}
		turn := float32(int(rl.GetTime()*180) % 360)
		h.shine(at.X, at.Y, 100, 100, with(gold, 0.4+0.3*pulse(3)))
		for _, from := range [...]float32{turn, turn + 180} {
			rl.DrawRing(at, 14, 24, from-4, from+124, 20, ink)
			rl.DrawRing(at, 16, 22, from, from+120, 20, gold)
			a := float64(from+120) * math.Pi / 180
			dx, dy := float32(math.Cos(a)), float32(math.Sin(a))
			tip := rl.Vector2{X: at.X + 19*dx - 13*dy, Y: at.Y + 19*dy + 13*dx}
			rl.DrawTriangle(tip, rl.Vector2{X: at.X + 28*dx, Y: at.Y + 28*dy}, rl.Vector2{X: at.X + 10*dx, Y: at.Y + 10*dy}, gold)
		}
		h.timer(320, 188, float32(t.Turning)/float32(core.SwapShows), amber)
	}
}

func init() {
	show(func(l *core.Bells, _ *core.Run) display {
		return display{draw: func(h *hud, view *scene) { h.bells(view, l) }}
	})
	show(func(a *core.Attendant, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) { h.numbers(view, a, &r.Hero) }}
		switch {
		case a.Hung:
			d.pose = "holds"
		case a.Taken > 0:
			d.pose = "takes"
		}
		return d
	})
	show(func(c *core.Clause, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) { h.rule(view, c, &r.Hero) }}
	})
	show(func(t *core.Tare, r *core.Run) display {
		d := display{
			below: func(h *hud) {
				if weighed != nil {
					h.pans(weighed, t)
				}
			},
			draw: func(h *hud, view *scene) {
				weighed = view // below gets no scene
				h.weights(t)
			},
		}
		if t.Turning > 0 {
			d.pose = "weighs"
		}
		return d
	})

	coats := scenery{
		layers: "coatcheck", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 244, B: 222, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 240, G: 208, B: 112, A: 255}},
		bloom: rl.Color{R: 255, G: 248, B: 216, A: 255}, soul: rl.Color{R: 255, G: 252, B: 236, A: 255},
		stands: coatcheckStands,
	}
	hall := coats
	hall.layers, hall.stands, hall.fars = "favourites", favouritesStands, []string{"back"}
	shelf := coats
	shelf.layers, shelf.stands, shelf.fars = "topshelf", topshelfStands, []string{"gone"}
	room := coats
	room.layers, room.stands, room.fars = "weighed", weighedStands, []string{"taken"}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Coat Check": coats, "The Hall of Favourites": hall, "The Top Shelf": shelf, "The Cabinet": room,
		},
		looks: map[string]look{
			"Night Porter": white("nightporter"), "Head Porter": white("nightporter_big"), "Smartest Hanger": white("coathanger_big"),
			"Display Light": white("displaylight"), "Vainest Light": white("displaylight_big"),
			"Favourite Toy": white("favouritetoy"), "Oldest Toy": white("favouritetoy_big"),
			"Glass Pane": white("glasspane"), "Clearest Pane": white("glasspane_big"), "Quietest Windup": white("windup"),
			"The Cloakroom Attendant": white("cloakroom"), "Grandfather Clause": white("grandfatherclause"),
			"The Cabinet Door": white("cabinetdoor"), "Mr. Tare": white("tare_fight"),
		},
		figures: map[string][]string{
			"The Cloakroom Attendant": {"call_bell"}, "Grandfather Clause": {"call_bell"},
			"The Cabinet Door": {"call_bell"}, "Mr. Tare": {"big_scale", "call_bell"},
		},
		icons: map[string]string{
			"attendant_number,_please": "coatcheck_number", "attendant_hang_it_up": "coatcheck_hook",
			"clause_tick": "basic_jab", "clause_midnight": "topshelf_ladder",
			"door_pane": "topshelf_cutter", "door_slam_shut": "topshelf_collapse",
			"tare_small_weight": "basic_jab", "tare_full_pound": "basic_heavy",
		},
		steps: []mapStep{{"nestborough", "as_if_we_owned_it", "map_nestborough_4"}},
	}.join()
}
