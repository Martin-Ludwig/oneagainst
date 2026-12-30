package main

import (
	"strconv"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "jail" looks. Its rules lie in core/jail.go.

const (
	cellX, cellY   = 320, 300 // the two cells, on the floor above the ring
	aheadX, aheadY = 612, 88  // what the Warden does next, below the pause
	locksX, locksY = 584, 68  // the places for the locks of Tumbler
)

// cells draws the two cells: empty, or with the sign of the stolen move behind bars.
func (h *hud) cells(view *scene, c *core.Cells) {
	fig := view.figures["jailcell"]
	if fig == nil || h.greeting {
		return
	}
	for i := range core.CellsMost {
		x := float32(cellX + 40*i - 20*(core.CellsMost-1))
		drawSized(fig.base, fig.anim("idle")[0], x, cellY, 1, 1, rl.White) // small: half the size of the figures
		if i < len(c.Held) {
			h.picture(c.Held[i].Move.Skill, 0, x, cellY-18, 24, rl.White)
			drawSized(fig.base, fig.anim("bars")[0], x, cellY, 1, 1, white(0.55)) // the sign has to show through
		}
	}
}

// ahead shows the next two moves of the Warden, the first one larger. With both big ones
// locked up, he is in a hurry.
func (h *hud) ahead(w *core.Wicket) {
	if h.greeting {
		return
	}
	for i, m := range w.Ahead {
		if m == nil {
			return
		}
		y, size := float32(aheadY+38*i), float32(32-8*i)
		h.framed(m.Skill, 0, aheadX, y, size, 2, hue(m.Skill.Color), rl.White)
	}
	if w.Fast {
		h.status(core.Haste, aheadX, aheadY+74, 32, rl.White)
	}
}

// locks has a place for every lock that fits on the ball, and a bar until the next one.
func (h *hud) locks(u *core.Tumbler) {
	if h.greeting {
		return
	}
	for i := range core.LocksMost {
		x, c := float32(locksX-36+18*i), hollow
		if i < u.Locks {
			c = gold
		}
		box(x-8, locksY, 16, 14, ink)
		box(x-6, locksY+2, 12, 10, c)
	}
	if u.Locks < core.LocksMost {
		h.timer(locksX, locksY+18, float32(u.Clock)/float32(core.LockEvery), amber)
	}
}

func init() {
	show(func(c *core.Cells, _ *core.Run) display {
		return display{draw: func(h *hud, view *scene) { h.cells(view, c) }}
	})
	show(func(w *core.Wicket, _ *core.Run) display {
		return display{draw: func(h *hud, _ *scene) { h.ahead(w) }}
	})
	show(func(u *core.Tumbler, _ *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) { h.locks(u) }}
		if u.Locks > 0 {
			d.form = "_" + strconv.Itoa(u.Locks)
		}
		return d
	})

	lawn := scenery{
		layers: "outerdoors", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 218, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 252, G: 244, B: 208, A: 255}, {R: 216, G: 180, B: 240, A: 255}},
		bloom: rl.Color{R: 240, G: 250, B: 216, A: 255}, soul: rl.Color{R: 248, G: 255, B: 236, A: 255},
		stands: outerdoorsStands, stairs: "Better Doors",
		fars: []string{"empty"}, // they have gone home
		air:  []weather{{count: 14, vx: -6, vy: 3, size: 4, color: rl.Color{R: 252, G: 244, B: 208, A: 255}, flicker: 1}},
	}
	better := lawn
	better.stairs = ""
	cell := lawn
	cell.layers, cell.stands, cell.stairs = "innercell", innercellStands, "Wide Hall"
	cell.fars = []string{"open"} // a door stands open
	cell.night = rl.Color{R: 48, G: 56, B: 108, A: 255}
	cell.petals = [2]rl.Color{{R: 216, G: 240, B: 232, A: 255}, {R: 176, G: 200, B: 224, A: 255}}
	cell.bloom, cell.soul = rl.Color{R: 216, G: 240, B: 232, A: 255}, rl.Color{R: 232, G: 248, B: 255, A: 255}
	cell.air = []weather{{count: 14, vx: -10, vy: -1, size: 3, color: rl.Color{R: 216, G: 240, B: 232, A: 255}, glows: true, flicker: 1.2}} // the draught
	wide := cell
	wide.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Outer Doors": lawn, "Better Doors": better, "The Innermost Cell": cell, "Wide Hall": wide},
		looks: map[string]look{
			"Warden Wicket": white("wardenwicket"), "Tumbler": white("tumbler"),
			"Door Knob": white("doorknob"), "Oldest Knob": white("doorknob_big"),
			"Ball and Chain": white("ballchain"), "Angriest Pair": white("ballchain_big"),
			"Master Key": white("masterkey"), "Loneliest Key": white("masterkey_big"),
			"Tallest Ladder": {"rolling_ladder", rl.Color{R: 255, G: 226, B: 196, A: 255}},
		},
		rings:   map[string]float32{"wardenwicket": 113, "tumbler": 118},
		figures: map[string][]string{"Warden Wicket": {"jailcell"}, "Tumbler": {"tumbler_1", "tumbler_2", "tumbler_3", "tumbler_4", "tumbler_5", "jailcell"}},
		icons: map[string]string{
			"wicket_slam": "outerdoors_knocker", "wicket_roll_call": "outerdoors_bars",
			"wicket_closing_time": "innercell_bolt", "wicket_lights_out": "innercell_breakout",
			"tumbler_pick": "innercell_hairpin", "tumbler_roll_the_ball": "outerdoors_chain", "tumbler_skeleton_key": "innercell_bolt",
		},
		steps: []mapStep{{"favours", "back_for_lunch", "map_favours_2"}},
	}.join()
}
