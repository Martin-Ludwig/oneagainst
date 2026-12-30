package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "rusk" looks. Its rules lie in core/rusk.go.

const (
	hoistStep = 130 * time.Millisecond // of one picture of King Ant
	hoisting  = 4 * hoistStep          // he gets it up
	letting   = 3 * hoistStep          // and it leaves his hands, or falls on him
	hoistX    = 578                    // beside his head, under the pause
	hoistY    = 100
)

// hoists name what he holds, as the animations of his figure end.
var hoists = map[core.Hoist]string{core.LiftsCrumb: "crumb", core.LiftsSugar: "cube", core.LiftsRiva: "riva"}

// What the last picture showed of King Ant, to see the moment in which something changes.
var hoisted struct {
	ant       *core.KingAnt
	lifts     int
	left      time.Duration
	whole     time.Duration // the longest that was seen left of this one
	up        core.Hoist
	since, at float64
	after     string
}

func init() {
	show(func(k *core.KingAnt, _ *core.Run) display {
		now := rl.GetTime()
		if hoisted.ant != k {
			hoisted.ant, hoisted.lifts, hoisted.up, hoisted.after = k, k.Lifts, k.Holds, ""
			hoisted.since, hoisted.at = -10, -10
			hoisted.whole = k.Left
		}
		if k.Lifts > hoisted.lifts {
			hoisted.since, hoisted.whole = now, k.Left
		}
		if hoisted.up != core.LiftsNothing && k.Holds == core.LiftsNothing {
			hoisted.at, hoisted.after = now, "throws"
			if hoisted.left > 100*time.Millisecond { // a costly hit, long before he wanted to
				hoisted.after = "drops"
			}
		}
		hoisted.lifts, hoisted.up, hoisted.left = k.Lifts, k.Holds, k.Left

		// The picture follows the rule and not the bar of the foe, so each one is a pose.
		step := func(since float64, pictures int) int {
			return min(int((now-since)/hoistStep.Seconds()), pictures-1)
		}
		d := display{draw: func(h *hud, view *scene) {
			if fig := view.figures["kingantbig"]; fig != nil {
				for _, what := range hoists {
					stills(fig, "lifts_"+what, "holds_"+what)
				}
				stills(fig, "throws", "drops")
			}
			h.hoist(k)
		}}
		switch {
		case k.Holds != core.LiftsNothing:
			d.away, d.firm = k.Holds == core.LiftsRiva, true // his other pictures have empty hands
			if now-hoisted.since < hoisting.Seconds() {
				d.pose = still("lifts_"+hoists[k.Holds], step(hoisted.since, 4))
			} else {
				d.pose = still("holds_"+hoists[k.Holds], int(now/hoistStep.Seconds())%4)
			}
		case now-hoisted.at < letting.Seconds():
			d.pose, d.firm = still(hoisted.after, step(hoisted.at, 3)), true
		}
		return d
	})

	fields := scenery{
		layers: "crumbs", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}},
		},
		night:  rl.Color{R: 64, G: 52, B: 104, A: 255},
		rays:   [2]float32{0.35, 0.5},
		fars:   []string{"snow"}, // it rains crumbs
		flower: "dandelion", petals: [2]rl.Color{{R: 255, G: 240, B: 200, A: 255}, {R: 216, G: 156, B: 80, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 200, A: 255}, soul: rl.Color{R: 255, G: 248, B: 224, A: 255},
		stands: crumbsStands,
		air:    []weather{{count: 8, vx: -3, vy: 34, size: 4, color: rl.Color{R: 240, G: 200, B: 132, A: 255}}}, // crumbs
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Table Below": fields},
		looks: map[string]look{
			"Raisin": white("raisin"), "Bravest Beetle": white("raisin_big"),
			"Crust": white("crustfoe"), "Darkest Crust": white("crustfoe_big"),
			"King Ant": white("kingantbig"),
		},
		rings: map[string]float32{"kingantbig": 118},
		icons: map[string]string{"antking_six_hundred": "basic_jab", "antking_carry_home": "basic_heavy"},
		steps: []mapStep{{"stove", "the_generous", "map_stove_3"}},
	}.join()
}

// hoist is a ring that runs down until he throws what he holds. The crystal of a costly skill
// inside it says that a hit makes him drop it, which does not work with Riva.
func (h *hud) hoist(k *core.KingAnt) {
	if k.Holds == core.LiftsNothing {
		return
	}
	d := dial{x: hoistX, y: hoistY, r: 20}
	rl.DrawCircle(hoistX, hoistY, 26, ivory)
	rl.DrawCircle(hoistX, hoistY, 24, ink)
	d.arc(d.r, 0, float32(k.Left)/float32(max(hoisted.whole, 1)), 5, amber)
	if k.Holds != core.LiftsRiva {
		h.shine(hoistX, hoistY, 80, 80, with(gold, 0.3+0.3*pulse(3)))
		h.costSign("", false, hoistX, hoistY, rl.White)
	}
}
