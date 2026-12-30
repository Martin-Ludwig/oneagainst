package main

import (
	"slices"
	"strconv"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "knock" looks. Its rules lie in core/knock.go.

const (
	portholesX, portholesY = 516, 34 // at the top, beside the pause
	portholesApart         = 40      // from one porthole of the sign to the next
)

// knockSeen is the scene of the last picture: the sign with the windows hangs behind the fighters.
var knockSeen *scene

// portholes draws the three windows as they are now, and under each bright one how long it stays
// so. While somebody turns over, one bar says how long both stand still.
func (h *hud) portholes(l *core.NightLight) {
	if h.greeting || knockSeen == nil {
		return
	}
	fig := knockSeen.figures["windows"]
	if fig == nil {
		return
	}
	lit := l.Bright()
	if l.Turning > 0 {
		h.shine(portholesX, portholesY, 220, 100, with(gold, 0.3+0.3*pulse(2)))
	}
	drawSized(fig.base, fig.anim("idle")[lit], portholesX, portholesY, 1, 2, rl.White)
	if l.Turning > 0 {
		h.timeLeft(portholesX, portholesY+22, float32(l.Turning)/float32(core.WindowStops), gold)
		return
	}
	left := l.Lit // the sign fills from the left, so the one that lasts longest comes first
	slices.SortFunc(left[:], func(a, b core.Pause) int { return int(b - a) })
	for i := range lit {
		x := float32(portholesX + portholesApart*(i-1))
		box(x-18, portholesY+20, 36, 10, ink)
		box(x-16, portholesY+22, 32, 6, hollow)
		box(x-16, portholesY+22, 2*round(16*float32(left[i])/float32(core.WindowStays)), 6, gold)
	}
}

func init() {
	show(func(l *core.NightLight, r *core.Run) display {
		d := display{
			below: func(h *hud) {
				if r.Outcome == core.Fighting { // the result is written there
					h.portholes(l)
				}
			},
			draw: func(_ *hud, view *scene) { knockSeen = view },
		}
		if n := l.Bright(); n > 0 {
			d.far = "lit" + strconv.Itoa(n)
		}
		switch {
		case l.Turning > 0:
			d.pose, d.firm = "still", true
		case l.Bright() == 2 && r.Enemy.Bar.Move == nil: // one more and somebody wakes
			d.pose = "hush"
		}
		return d
	})

	ship := scenery{
		layers: "sleepingship", stands: sleepingshipStands, fars: []string{"lit1", "lit2", "lit3"}, // so many windows are bright
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{rl.White, rl.White},
		},
		night:  rl.Color{R: 72, G: 76, B: 132, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "candle", petals: [2]rl.Color{{R: 232, G: 240, B: 255, A: 255}, {R: 136, G: 160, B: 208, A: 255}},
		bloom: rl.Color{R: 220, G: 232, B: 255, A: 255}, soul: rl.Color{R: 244, G: 248, B: 255, A: 255},
		air: []weather{{count: 10, vx: -2, vy: -3, size: 3, color: rl.Color{R: 200, G: 214, B: 255, A: 255}, glows: true, flicker: 1}}, // dust in the moonlight
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Sleeping Ship": ship},
		looks: map[string]look{
			"Floorboard": white("floorboard"), "Loudest Board": white("floorboard_big"),
			"Soup Pot": white("souppot"), "Proudest Pot": white("souppot_big"),
			"The Night Light": white("nightlight"),
		},
		figures: map[string][]string{"The Night Light": {"windows"}},
		icons: map[string]string{
			"night_light_shh": "basic_jab", "night_light_lights_on": "sleepingship_candle",
		},
		steps:   []mapStep{{"littledoor", "the_pipe_isnt", "map_littledoor_2"}},
		planets: []mapStep{{"littledoor", "the_pipe_isnt", "littledoor_2"}},
	}.join()
}
