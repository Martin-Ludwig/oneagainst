package main

import (
	"slices"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "table" looks. Its rules lie in core/content_table.go.

// The middle of the Maître's sign from his feet, see spot in art/maitre.py.
// While he knows, he holds it higher.
const maitreSignX, maitreSignY, maitreSignUp = 38 * pixel, 108 * pixel, 12 * pixel

var (
	agreedFrame = rl.Color{R: 255, G: 208, B: 72, A: 255}
	goneFrame   = rl.Color{R: 176, G: 168, B: 200, A: 255}
)

// buttonMarks are small strokes on top of the button of skill i, of which the first n are lit.
func (h *hud) buttonMarks(f *core.Fighter, i, n, of int, w float32, c rl.Color) {
	const gap, y = 4, skillY - skillSize/2 - 4 // in the frame, below the HP
	left := skillX[f.Place(i)] - (float32(of)*(w+gap)-gap)/2
	for k := range of {
		x := 2 * round((left+float32(k)*(w+gap))/2)
		box(x-2, y-2, w+4, 10, ink)
		fill := hollow
		if k < n {
			fill = c
		}
		box(x, y, w, 6, fill)
	}
}

// agreement frames the skill that glows, with a stroke for every time it was agreed to. A
// forgotten one has a grey frame that runs out, and a stroke for every other skill since.
func (h *hud) agreement(a *core.Agreement, f *core.Fighter) {
	switch {
	case a.Forgotten > 0:
		h.frameShare(f, a.Forgotten, float32(a.Left)/float32(core.AgreeForgets), goneFrame)
		h.buttonMarks(f, a.Forgotten, a.Others, core.AgreeOthers, 22, rl.White)
	case a.Lit > 0:
		h.frameShare(f, a.Lit, 1, agreedFrame)
		h.buttonMarks(f, a.Lit, a.Level, core.AgreeFull, 12, agreedFrame)
	}
}

// foretold puts the skill that the Maître expects on his sign, with the time it stays there.
func (h *hud) foretold(m *core.Maitre, r *core.Run, view *scene) {
	a := &view.foe
	if m.Shows == 0 || a.fig == nil || !r.Enemy.Alive() {
		return
	}
	// The sign is only empty of its question mark in his idle pictures; wherever it moves to
	// for a moment, the skill stays in its place.
	x, y := 2*round((a.home+a.x+maitreSignX)/2), float32(groundY-maitreSignY)
	if slices.Contains(a.fig.anim("knows"), view.picture(a, &r.Enemy.Fighter, &r.Hero)) {
		y -= maitreSignUp
	} else {
		x = 2 * round((a.home+maitreSignX)/2)
	}
	c := r.Hero.Chains[m.Shows]
	h.framed(c.Skill, c.Stage, x, y, 40, 2, ivory, rl.White)
	w := 2 * round(22*float32(m.Side.Left())/float32(core.MaitreShows))
	box(x-24, y+30, 48, 10, ink)
	box(x-22, y+32, 44, 6, hollow)
	box(x-w/2, y+32, w, 6, amber)
}

func init() {
	show(func(a *core.Agreement, r *core.Run) display {
		return display{draw: func(h *hud, _ *scene) {
			if !h.greeting && !h.closed && r.Enemy.Alive() {
				h.agreement(a, &r.Hero)
			}
		}}
	})
	show(func(m *core.Maitre, r *core.Run) display {
		s := display{pose: "write", draw: func(h *hud, view *scene) {
			if !h.greeting {
				h.foretold(m, r, view)
			}
		}}
		if m.Shows > 0 {
			s.pose = "knows"
		}
		return s
	})
	show(func(t *core.Toast, r *core.Run) display {
		switch {
		case t.Lost > 0:
			return display{pose: "lost"}
		case t.Speaking:
			return display{pose: [...]string{"speak", "speak2", "speak1"}[min(t.Sheets, 2)]}
		}
		return display{}
	})
	show(func(a *core.Agreeable, r *core.Run) display {
		s := display{peace: a.Arguing, below: func(h *hud) {
			if a.Arguing {
				h.closed = true // no skills and no clock behind the one button
			}
		}}
		switch {
		case a.Arguing && a.Answers == core.Disagreements:
			s.pose = "contradict"
			if !a.Talking {
				s.pose = "joy"
			}
		case a.Arguing:
			s.pose = "ask"
		case a.Open > 0:
			s.pose = "lost"
		}
		return s
	})

	hall := scenery{
		layers: "concord", stands: concordStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 236, B: 206, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 92, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 240, B: 214, A: 255}, {R: 236, G: 200, B: 150, A: 255}},
		bloom: rl.Color{R: 255, G: 236, B: 200, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
	}
	table := hall
	table.layers, table.stands, table.flower = "longtable", longtableStands, "rose"
	head := hall
	head.layers, head.stands = "tablehead", tableheadStands

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Long Hallway": hall, "The Table of Everybody": table, "The Head of the Table": head,
		},
		icons: map[string]string{
			"toast_clink": "table_glass", "toast_speech": "table_speech", "maitre_little_bow": "concord_spoon", "agreeable_please_stay": "concord_coat",
			"agreeable_soft_napkin": "concord_napkin", "maitre_house_rule": "concord_nothanks",
		},
		looks: map[string]look{
			"Napkin Ring": white("napkinring"), "Tightest Ring": white("napkinring_big"), "Slowest Applause": white("applause_big"),
			"Coaster": white("coaster"), "Cleanest Coaster": white("coaster_big"),
			"Centerpiece": white("centerpiece"), "Tallest Centerpiece": white("centerpiece_big"),
			"The Maître": white("maitre"), "The Toast": white("thetoast"), "Agreeable": white("hostess"),
		},
		hangs: map[string]rl.Vector2{"second_bell": {X: 50, Y: 150}}, // on the wall of the galley, see art/galley.py
		steps: []mapStep{{"ships", "tablehead", "map_ships_3"}},
	}.join()
}
