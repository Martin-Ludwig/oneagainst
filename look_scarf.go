package main

import (
	"fmt"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "scarf" looks. Its rules lie in core/scarf.go.

const (
	coalX, coalY = 556, 96 // beside the head of the boss, under the pause
	shovelling   = 500 * time.Millisecond
	whistling    = time.Second // of the time she stands still
)

// scarfSeen is what the last picture showed: the scene, for what has to change the foe before it
// is drawn, and when the last shovel went in.
var scarfSeen struct {
	view    *scene
	shovels int
	at      float64
}

func scarfRules() {
	show(func(o *core.Overtime, r *core.Run) display {
		if o.Shovels != scarfSeen.shovels {
			scarfSeen.shovels, scarfSeen.at = o.Shovels, rl.GetTime()
		}
		d := display{down: "home", below: func(*hud) {
			if v := scarfSeen.view; v != nil && v.foe.fig != nil {
				// She glows from below, more with every shovel.
				prefix := ""
				if o.Shovels > 0 {
					prefix = fmt.Sprintf("c%d_", o.Shovels)
				}
				arrayed(v.foe.fig, prefix)
			}
		}, draw: func(h *hud, view *scene) {
			scarfSeen.view = view
			if !h.greeting {
				h.coal(o)
			}
		}}
		since := rl.GetTime() - scarfSeen.at
		switch {
		case o.Still > 0:
			d.pose, d.firm = "stands", true
			if time.Duration(core.WhistleStops)-time.Duration(o.Still) < whistling {
				d.pose = "whistles"
			}
		case o.Shovels > 0 && since < shovelling.Seconds() && r.Enemy.Bar.Move == nil:
			d.pose = once("overtime", "shovels", since, shovelling)
		}
		return d
	})
}

// coal shows how many shovels are in and when the next one comes. While the whistle blows, a
// golden bar says how long she stands still.
func (h *hud) coal(o *core.Overtime) {
	hot := rl.Color{R: 255, G: 152, B: 56, A: 255}
	for i := range core.ShovelsMost {
		x := float32(coalX - 44 + 18*i)
		box(x, coalY, 16, 16, ink)
		c := hollow
		if i < o.Shovels {
			c = hot
			if o.Still > 0 {
				c = rl.ColorLerp(hot, gold, pulse(3))
			}
		}
		box(x+2, coalY+2, 12, 12, c)
		if i < o.Shovels {
			box(x+4, coalY+4, 4, 4, ivory)
		}
	}
	if o.Still > 0 {
		h.timeLeft(coalX, coalY+24, float32(o.Still)/float32(core.WhistleStops), gold)
		return
	}
	h.timeLeft(coalX, coalY+24, float32(o.Shovel.Clock)/float32(o.Shovel.Every), hot)
}

func init() {
	scarfRules()
	foundry := scenery{
		layers: "shifts", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 236, B: 220, A: 255}, {R: 255, G: 240, B: 224, A: 255}},
		},
		night:  rl.Color{R: 72, G: 48, B: 92, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "cog", petals: [2]rl.Color{{R: 255, G: 240, B: 216, A: 255}, {R: 240, G: 160, B: 88, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 176, A: 255}, soul: rl.Color{R: 255, G: 244, B: 224, A: 255},
		stands: shiftsStands, stairs: "Past the Furnace",
		air: []weather{{count: 14, vx: -3, vy: -5, size: 3, color: rl.Color{R: 255, G: 184, B: 96, A: 255}, glows: true, flicker: 1.2}}, // sparks
	}
	furnace := foundry
	furnace.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Between Shifts": foundry, "Past the Furnace": furnace},
		looks: map[string]look{
			"Punch Card": white("punchcard"), "Holiest Card": white("punchcard_big"),
			"Lunch Pail": white("lunchpail"), "Heaviest Pail": white("lunchpail_big"),
			"Overtime": white("overtime"),
		},
		rings:   map[string]float32{"overtime": 118},
		icons:   map[string]string{"overtime_hiss_of_steam": "basic_jab", "overtime_one_more_thing": "shifts_shovel"},
		steps:   []mapStep{{"backstage", "a_very_good_hiding_place", "map_backstage_2"}},
		planets: []mapStep{{"backstage", "a_very_good_hiding_place", "backstage_2"}},
	}.join()
}
