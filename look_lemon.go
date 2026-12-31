package main

import (
	"slices"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "lemon" looks. Its rules lie in core/calm.go.

func init() {
	calmRules()
	icebox := scenery{
		layers: "icebox", stands: iceboxStands,
		light:  [2]rl.Color{rl.White, rl.White},
		day:    [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {rl.White, rl.White}},
		night:  rl.Color{R: 72, G: 92, B: 148, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "white", petals: [2]rl.Color{{R: 255, G: 255, B: 255, A: 255}, {R: 168, G: 200, B: 232, A: 255}},
		bloom: rl.Color{R: 255, G: 248, B: 216, A: 255}, soul: rl.Color{R: 240, G: 250, B: 255, A: 255},
		air: []weather{{count: 14, vx: -3, vy: 6, size: 3, color: rl.Color{R: 240, G: 250, B: 255, A: 255}, flicker: 0.8}}, // flakes of frost
	}

	figure := func(name string) look { return look{name, rl.White} }
	before := onMaps["sevencourses"] // the roadsides of the first three courses stay
	actLook{
		places: map[string]scenery{"The Icebox": icebox},
		looks: map[string]look{
			"Small Cube": figure("smallcube"), "Chilliest Cube": figure("smallcube_big"),
			"Cold Spoon": figure("coldspoon"), "Stickiest Spoon": figure("coldspoon_big"),
			"Brain Freeze": figure("brainfreeze"),
		},
		icons: map[string]string{"brain_freeze_tingle": "icebox_shiver", "brain_freeze_right_behind_eyes": "icebox_lemon"},
		onMap: map[string]func(*hud, *core.Profile){"sevencourses": func(h *hud, p *core.Profile) {
			if before != nil {
				before(h, p)
			}
			lemonRoadside(p)
		}},
		steps:   []mapStep{{"sevencourses", "it_took_all_day", "map_sevencourses_4"}},
		planets: []mapStep{{"sevencourses", "it_took_all_day", "sevencourses_4"}},
	}.join()
}

// lemonRoadside is the door with the handle on the inside, open once the icebox is done.
func lemonRoadside(p *core.Profile) {
	for i := range core.Worlds {
		w := &core.Worlds[i]
		if w.ID == "sevencourses" && slices.ContainsFunc(p.Areas(w), func(a core.Area) bool { return a.ID == "icebox" }) {
			state := "idle"
			if p.Passed("icebox") {
				state = "open"
			}
			trifle("insidedoor", state, doorX, doorY, 0.5, rl.White)
		}
	}
}

// bowlHopper is the little Hopper with a bowl of his own, at the back. He eats slowly.
func bowlHopper() {
	trifle("lemonhopper", "idle", hopperX, hopperY, 0, rl.White) // only fetches the picture
	if t, ok := trifles["lemonhopper"]; ok {
		at := time.Duration(rl.GetTime() * float64(time.Second))
		drawSized(t, loop(atlas["lemonhopper"]["idle"], at, 420*time.Millisecond), hopperX, hopperY, 1, 1, rl.White)
	}
}

const (
	doorX, doorY     = 216, 236 // on the map, where the door is found
	hopperX, hopperY = 316, 240 // behind the fighters, between the two sides
	calmX, calmY     = 320, 282 // the sign of the calm spot, on the floor above the clock
	dropsX, dropsY   = 580, 72  // below the pause, beside the head of Brain Freeze
)

// lemonView is the last picture, for the figure of the boss.
var lemonView *scene

func calmRules() {
	show(func(c *core.CalmSpot, r *core.Run) display {
		return display{below: func(*hud) {
			if r.Area.ID == "icebox" {
				bowlHopper()
			}
		}, draw: func(h *hud, _ *scene) { h.calmSpot(c) }}
	})
	show(func(z *core.BrainFreeze, r *core.Run) display {
		// He melts: two thirds of his HP are one size, one third the next.
		prefix := ""
		switch e := r.Enemy; {
		case 3*e.HP <= e.MaxHP:
			prefix = "w2_"
		case 3*e.HP <= 2*e.MaxHP:
			prefix = "w1_"
		}
		d := display{
			below: func(*hud) {
				if v := lemonView; v != nil && v.foe.fig != nil {
					arrayed(v.foe.fig, prefix)
				}
			},
			draw: func(h *hud, view *scene) {
				lemonView = view
				h.thaw(z)
			},
			down: "w2_waves",
		}
		if z.Open > 0 {
			d.pose = prefix + "opens"
		}
		return d
	})
}

// calmSpot shows the ring with its wide golden part, iced while a skill is slowed.
func (h *hud) calmSpot(c *core.CalmSpot) {
	if h.greeting {
		return
	}
	state := "idle"
	if c.Cold {
		state = "cold"
		h.shine(calmX, calmY, 120, 120, with(rl.Color{R: 160, G: 220, B: 255, A: 255}, 0.4+0.4*pulse(1.5)))
	}
	trifle("calmring", state, calmX, calmY, 1, rl.White)
}

// thaw shows the drops that Brain Freeze has lost, and how long he stands open.
func (h *hud) thaw(z *core.BrainFreeze) {
	if h.greeting {
		return
	}
	water := rl.Color{R: 132, G: 208, B: 255, A: 255}
	for i := range core.FreezeDrops {
		x := float32(dropsX + 24*(i) - 12*(core.FreezeDrops-1))
		c := hollow
		switch {
		case z.Open > 0:
			c = gold
		case i < z.Drops:
			c = water
		}
		meltDrop(x, dropsY, 2, ink)
		meltDrop(x, dropsY, 0, c)
	}
	if z.Open > 0 {
		left := float32(z.Open) / float32(core.ThawsOpen)
		box(dropsX-46, dropsY+18, 92, 10, ink)
		box(dropsX-44, dropsY+20, 2*round(44*min(left, 1)), 6, gold)
	}
}

// meltDrop is one drop of water around x and y, grown by edge on every side.
func meltDrop(x, y, edge float32, c rl.Color) {
	for i, w := range [...]float32{2, 2, 6, 6, 10, 14, 14, 14, 10} {
		box(x-w/2-edge, y-10+2*float32(i)-edge, w+2*edge, 2+2*edge, c)
	}
}
