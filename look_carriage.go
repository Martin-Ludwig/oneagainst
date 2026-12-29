package main

import (
	"math"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "carriage" looks. Its rules lie in core/carriage.go.

// aboard is the scene of the last frame, for what is drawn behind the fighters.
var aboard *scene

var (
	sleeperTint = rl.Color{R: 219, G: 230, B: 255, A: 255}
	benchTint   = rl.Color{R: 204, G: 214, B: 245, A: 255}
	bubbleWhite = rl.Color{R: 252, G: 244, B: 224, A: 255}
)

// sleepersBehind sit on their bench behind the ring, in half the size of the fighters.
func (h *hud) sleepersBehind(view *scene, p *core.Passengers) {
	night := rl.ColorLerp(rl.White, view.here.night, 0.6*view.hush)
	if fig := view.figures["bench"]; fig != nil {
		drawSized(fig.base, fig.anim("idle")[0], 300, 232, 1, 1, times(benchTint, night))
	}
	for i := range core.InTheCar {
		fig := view.figures["sleeper"+string(rune('0'+i))]
		if fig == nil {
			continue
		}
		name := "idle"
		switch {
		case p.Hiss > 0:
			name = "hiss"
		case i < p.Awake:
			name = "awake"
		}
		f := loop(fig.anim(name), view.now+time.Duration(i)*300*time.Millisecond, 220*time.Millisecond)
		drawSized(fig.base, f, float32(250+48*i), 226, 1, 1, times(sleeperTint, night))
	}
}

// glimpse is the bubble with the next move of the foe: three strokes, a star or a shield.
func glimpse(x, y float32, g core.Glimpse) {
	for row := -13; row < 17; row++ {
		for col := -13; col < 13; col++ {
			X, Y := float32(2*col+1), float32(2*row+1)
			r2, tail := X*X+Y*Y, Y > 14 && Y < 32 && abs(X) < 12-(Y-16)*0.8
			if r2 >= 25*25 && !tail {
				continue
			}
			c := ink
			if r2 < 22*22 || Y > 14 && Y < 28 && abs(X) < 9-(Y-16)*0.8 {
				c = bubbleWhite
				switch g {
				case core.GlimpseBlow:
					for _, k := range [...]float32{-10, 0, 10} {
						if abs(X-k+Y*0.45) < 3.2-abs(Y)*0.10 && abs(Y) < 14 {
							c = rl.Color{R: 76, G: 92, B: 144, A: 255}
						}
					}
				case core.GlimpseBig:
					point := abs(X) < 2 && abs(Y) < 17 || abs(Y) < 2 && abs(X) < 17 || abs(abs(X)-abs(Y)) < 2 && abs(X) < 12
					switch {
					case r2 < 7*7:
						c = rl.Color{R: 252, G: 228, B: 136, A: 255}
					case r2 < 10*10 || point:
						c = rl.Color{R: 224, G: 144, B: 32, A: 255}
					}
				case core.GlimpseShield:
					wide := float32(12)
					if Y >= 2 {
						q := min((Y-2)/15, 1)
						wide = 12 * float32(math.Sqrt(float64(1-q*q)))
					}
					if abs(X) < wide && Y > -12 && Y < 17 {
						switch {
						case abs(X) < 1.6:
						case X < 0:
							c = rl.Color{R: 92, G: 180, B: 176, A: 255}
						default:
							c = rl.Color{R: 44, G: 116, B: 128, A: 255}
						}
					}
				}
			}
			box(x+X-1, y+Y-1, 2, 2, c)
		}
	}
}

// nextMove puts the bubble over the foe.
func (h *hud) nextMove(p *core.Passengers, r *core.Run, view *scene) {
	a := &view.foe
	if p.Sees == core.NoGlimpse || a.fig == nil || !r.Enemy.Alive() {
		return
	}
	x, top := a.home, groundY+a.fig.anim("idle")[0].Top*pixel
	y := max(top-30, 66)
	switch a.fig { // both bosses reach up to the top, so the bubble is beside them
	case view.figures["squeakydoor"]:
		x, y = a.home-116, 82
	case view.figures["conductor"]:
		x, y = a.home-84, 112
	}
	glimpse(2*round(x/2), 2*round(y/2), p.Sees)
}

// squeak are the strokes beside a door that is about to change.
func (h *hud) squeak(view *scene) {
	x := 2 * round(view.foe.home/2)
	nudge := 2 * round(2*pulse(6))
	for _, side := range [...]float32{-1, 1} {
		for i, at := range [...]rl.Vector2{{X: 62, Y: 130}, {X: 68, Y: 158}, {X: 62, Y: 186}} {
			from := rl.Vector2{X: x + side*(at.X+nudge), Y: at.Y}
			to := rl.Vector2{X: from.X + side*16, Y: from.Y + float32(i-1)*8}
			rl.DrawLineEx(from, to, 8, ink)
			rl.DrawLineEx(from, to, 4, gold)
		}
	}
}

func init() {
	show(func(p *core.Passengers, r *core.Run) display {
		return display{
			below: func(h *hud) {
				if aboard != nil && !p.Gone {
					h.sleepersBehind(aboard, p)
				}
			},
			draw: func(h *hud, view *scene) {
				aboard = view
				if !h.greeting {
					h.nextMove(p, r, view)
				}
			},
		}
	})
	show(func(d *core.SqueakyDoor, r *core.Run) display {
		s := display{draw: func(h *hud, view *scene) {
			if fig := view.figures["squeakydoor"]; fig != nil && fig.anims["straight"] == nil {
				fig.anims["straight"] = fig.anims["soft"] // oiled, she stays after her fight
			}
			if !h.greeting && d.Shakes() && r.Enemy.Alive() {
				h.squeak(view)
			}
		}}
		switch {
		case d.Side.Other:
			s.pose = "ajar"
		case d.Shakes():
			s.pose = "tremble"
		}
		return s
	})
	show(func(c *core.Conductor, r *core.Run) display {
		s := display{draw: func(h *hud, _ *scene) {
			if !h.greeting && c.Busy > 0 && r.Enemy.Alive() {
				h.timer(298, 170, float32(c.Busy)/float32(core.BusyFor), gold)
			}
		}}
		switch {
		case c.Tunnel:
			s.far = "tunnel"
			s.below = func(*hud) { box(-40, -40, screenWidth+80, groundY+40, rl.Color{R: 16, G: 20, B: 56, A: 110}) }
		case c.Busy > 0:
			s.pose = "tuck"
		case c.Dodged < 500*time.Millisecond:
			s.pose = "dodge"
		case c.Dodged < 1500*time.Millisecond:
			s.pose = "ears"
		}
		return s
	})

	aisle := scenery{
		layers: "carfour", stands: carfourStands, stairs: "Luggage Rack", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 238, B: 220, A: 255}, {R: 255, G: 240, B: 224, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "rime", petals: [2]rl.Color{{R: 232, G: 240, B: 255, A: 255}, {R: 124, G: 156, B: 224, A: 255}},
		bloom: rl.Color{R: 224, G: 236, B: 255, A: 255}, soul: rl.Color{R: 244, G: 248, B: 255, A: 255},
		air:   []weather{{count: 10, vx: -3, vy: 2, size: 3, color: rl.Color{R: 255, G: 232, B: 184, A: 255}, glows: true, flicker: 1}}, // dust under the lamps
		drift: drift{light: rl.Color{R: 224, G: 232, B: 255, A: 255}, dark: rl.Color{R: 120, G: 128, B: 176, A: 255}},
	}
	rack := aisle
	rack.stairs = ""
	last := aisle
	last.layers, last.stands, last.stairs = "carnine", carnineStands, "Talkers' Side"
	last.fars = []string{"tunnel"} // the same car while the train is in the tunnel
	talkers := last
	talkers.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	sleepers := []string{"sleeper0", "sleeper1", "sleeper2", "bench"} // behind the ring in every fight of the night train
	actLook{
		steps: []mapStep{{"tracks", "no_whistle", "map_tracks_2"}, {"dusk", "count_the_windows", "map_dusk_1"}},
		places: map[string]scenery{
			"Car Four": aisle, "Luggage Rack": rack,
			"Car Nine": last, "Talkers' Side": talkers,
		},
		looks: map[string]look{
			"Tea Trolley": white("teatrolley"), "Shyest Trolley": white("teatrolley_big"),
			"Sleep Mask": white("sleepmask"),
			"Snore":      white("snoreling"), "Deepest Snore": white("snoreling_big"),
			"The Squeaky Door": white("squeakydoor"), "The Conductor": white("conductor"),
			// old friends who ride along
			"Left and Right":  white("slipper_big"),
			"Quietest Cuckoo": {"cuckoo", rl.Color{R: 196, G: 212, B: 255, A: 255}},
		},
		icons: map[string]string{
			"squeaky_creak": "carfour_squeak", "squeaky_wide_open": "carfour_oil",
			"conductor_ticket_snip": "bottleneck_tweezers", "conductor_last_stop": "carnine_brake",
		},
		rings:   map[string]float32{"squeakydoor": 118, "conductor": 100},
		figures: map[string][]string{"The Squeaky Door": sleepers, "The Conductor": sleepers},
		hangs:   map[string]rl.Vector2{"timetable": {X: 396, Y: 94}}, // beside the hatch, above the number, see art/galley.py
	}.join()
}
