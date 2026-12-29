package main

import (
	"math"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "hats" looks. Its rules lie in core/hats.go.

func init() {
	showHats()
	slope := scenery{
		layers: "slope", stands: slopeStands, stairs: "Upper Path", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 228, A: 255}, {R: 255, G: 236, B: 230, A: 255}},
		},
		night:  rl.Color{R: 60, G: 64, B: 120, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "rime", petals: [2]rl.Color{{R: 216, G: 244, B: 255, A: 255}, {R: 112, G: 176, B: 224, A: 255}},
		bloom: rl.Color{R: 224, G: 240, B: 255, A: 255}, soul: rl.Color{R: 244, G: 250, B: 255, A: 255},
		air: []weather{{count: 18, vx: -5, vy: 8, size: 3, color: rl.Color{R: 244, G: 250, B: 255, A: 255}, flicker: 1}}, // snow
	}
	upper := slope
	upper.stairs = ""
	cable := slope
	cable.layers, cable.stands, cable.stairs = "cable", cableStands, "Tilted Cabin"
	cable.air = nil // inside the cabin
	tilted := cable
	tilted.stairs = ""
	huts := slope
	huts.layers, huts.stands, huts.stairs = "huts", hutsStands, "Deep Drift"
	drift := huts
	drift.stairs = ""
	ridge := slope
	ridge.layers, ridge.stands, ridge.stairs = "ridge", ridgeStands, ""
	ridge.night = rl.Color{R: 56, G: 52, B: 108, A: 255}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		over: "hushmount",
		steps: []mapStep{
			{"hushmount", "slope", "map_hushmount_lit_1"}, {"hushmount", "cable", "map_hushmount_lit_2"}, {"hushmount", "huts", "map_hushmount_lit_3"},
			{floor, "ridge", "map_low_2"}, // Drydock has been put to bed, act 33 wakes it up
		},
		life: mapLife{lights: []mapLight{ // the ship and the lower station of the cabin
			{56, 316, 100, 0.3, rl.Color{R: 255, G: 224, B: 160, A: 255}},
			{524, 306, 110, 0.3, rl.Color{R: 255, G: 210, B: 140, A: 255}},
		}},
		places: map[string]scenery{
			"Quiet Slope": slope, "Upper Path": upper,
			"The Last Gondola": cable, "Tilted Cabin": tilted,
			"Three Huts": huts, "Deep Drift": drift,
			"The Ridge": ridge,
		},
		icons: map[string]string{
			"rescuer_pat_pat": "cable_mitten", "rescuer_big_rescue": "slope_barrel",
			"sentry_pebble_toss": "slope_axe", "sentry_loud_whistle": "slope_breath",
			"letterbox_flap": "cable_card", "letterbox_full_load": "huts_slide",
			"winter_tuck_in": "huts_stool", "winter_thick_quilt": "huts_light",
		},
		looks: map[string]look{
			"Snow Globe": white("snowglobe"), "Fullest Globe": white("snowglobe_big"),
			"Icicle": white("icicle"), "Hole Punch": white("holepunch"), "Hungriest Punch": white("holepunch_big"),
			"Boot Rack": white("bootrack"), "Tidiest Rack": white("bootrack_big"),
			"The Rescuer": white("rescuer"), "The Sentry": white("sentry"),
			"Big Letterbox": white("doorbox"), "Aunt Winter": white("auntwinter"),
			// The other champions are old friends under a cold light.
			"Quietest Hare":       {"snowhare", rl.Color{R: 210, G: 226, B: 255, A: 255}},
			"Most Patient Fisher": {"icefisher", rl.Color{R: 220, G: 232, B: 255, A: 255}},
			"Heaviest Letterbox":  {"letterbox", rl.Color{R: 214, G: 228, B: 255, A: 255}},
		},
		rings:   map[string]float32{"rescuer": 118, "sentry": 104, "doorbox": 118, "auntwinter": 100}, // the snow lies on the ring: above the head of the Sentry, below the chin of Aunt Winter
		figures: map[string][]string{"Aunt Winter": {"latch", "tucked"}},                              // Latch walks in the back, the blanket lies on Tau
	}.join()
}

// The signs of the rules. Times of bosses are bars in the gap between the two sides.
const gapX, gapY = 320, 262

var (
	snowWhite = rl.Color{R: 240, G: 246, B: 252, A: 255}
	snowShade = rl.Color{R: 148, G: 174, B: 216, A: 255}
)

// quilt remembers whose blanket lies, so that one sees it being pulled off.
var quilt struct {
	of    *core.AuntWinter
	lies  bool
	since time.Duration // when it was pulled off
	view  *scene        // where the fight is drawn, for what lies behind the fighters
}

func showHats() {
	show(func(s *core.Snow, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) {
			if !h.greeting {
				h.snow(view, s, r)
			}
		}}
	})
	show(func(d *core.Rescuer, r *core.Run) display {
		out := display{draw: func(h *hud, view *scene) {
			switch {
			case d.Protects > 0:
				// He lies on the two. His own place is empty meanwhile: what the scene does
				// in the next frame leaves him beyond the right edge.
				view.foe.x = 560
				fig := view.foe.fig
				f := at(fig.anim("cover"), float32(core.DogProtects-time.Duration(d.Protects))/float32(400*time.Millisecond))
				drawFrame(fig.base, f, 236, 300, rl.White)
				h.timer(gapX, gapY, float32(d.Protects)/float32(core.DogProtects), gold)
			case d.Ears > 0:
				h.timer(gapX, gapY, float32(d.Ears)/float32(core.EarsStay), amber)
			}
		}}
		if d.Ears > 0 {
			out.pose = "listen"
		}
		return out
	})
	show(func(s *core.Sentry, r *core.Run) display {
		out := display{draw: func(h *hud, view *scene) {
			switch {
			case s.Hidden > 0:
				h.timer(gapX, gapY, float32(s.Hidden)/float32(core.HidesFor), snowShade)
			case s.Out > 0: // he takes more
				h.shine(gapX, gapY+3, 110, 40, with(gold, 0.4+0.3*pulse(3)))
				h.timer(gapX, gapY, float32(s.Out)/float32(core.ComesOut), gold)
			}
		}}
		switch {
		case s.Hidden > 0:
			out.pose = "hidden"
			if core.HidesFor-time.Duration(s.Hidden) < 400*time.Millisecond {
				out.pose = "dive"
			}
		case core.ComesOut-time.Duration(s.Out) < 500*time.Millisecond:
			out.pose = "pop"
		}
		return out
	})
	show(func(w *core.AuntWinter, r *core.Run) display {
		return display{
			below: func(h *hud) { latch(quilt.view, w) },
			draw: func(h *hud, view *scene) {
				quilt.view = view
				h.tucked(view, w)
				h.door(w)
			},
		}
	})
}

// timer is a short bar for a time that runs out.
func (h *hud) timer(x, y, share float32, c rl.Color) {
	box(x-32, y-2, 64, 12, ink)
	box(x-30, y, 60, 8, hollow)
	box(x-30, y, 2*round(30*min(max(share, 0), 1)), 8, c)
}

// heap draws snow with an outline, two pixels at a time, blue at its lower side.
func heap(x0, y0, x1, y1 float32, in func(x, y float32) bool) {
	x0, y0 = 2*round(x0/2)-4, 2*round(y0/2)-4
	cols, rows := int(x1-x0)/2+4, int(y1-y0)/2+4
	m := make([]bool, cols*rows)
	for j := range rows {
		for i := range cols {
			m[j*cols+i] = in(x0+float32(2*i)+1, y0+float32(2*j)+1)
		}
	}
	is := func(i, j int) bool { return i >= 0 && j >= 0 && i < cols && j < rows && m[j*cols+i] }
	for j := range rows {
		from, was := 0, rl.Color{}
		for i := range cols + 1 {
			var c rl.Color
			switch {
			case is(i, j) && !is(i, j+3):
				c = snowShade
			case is(i, j):
				c = snowWhite
			case is(i-1, j) || is(i+1, j) || is(i, j-1) || is(i, j+1):
				c = ink
			}
			if c != was {
				if was.A > 0 {
					box(x0+float32(2*from), y0+float32(2*j), float32(2*(i-from)), 2, was)
				}
				from, was = i, c
			}
		}
	}
}

// snow shows the edge on the ring, over whom it trickles and where it has fallen.
func (h *hud) snow(view *scene, s *core.Snow, r *core.Run) {
	d := view.dial()
	t := float32(view.now.Seconds())
	flake := func(x, y, size float32) {
		x, y = 2*round(x/2), 2*round(y/2)
		box(x-2, y, size, size+2, rl.Color{R: 92, G: 120, B: 180, A: 255})
		box(x, y, size, size, rl.White)
	}
	// drip lets fine snow fall from a place, always over the same height.
	drip := func(x, y, wide, deep float32, n int) {
		for i := range n {
			k := float32(i)
			fall := float32(math.Mod(float64(t*0.45+k*0.618), 1))
			flake(x+wide*sin(k*2.4)+3*sin(t*2+k), y+deep*fall, float32(2+2*min(i%3, 1)))
		}
	}
	if n := s.Rim; n > 0 && r.Enemy.Alive() {
		last := n == core.SnowSteps-1
		wide, thick := float64(15*n), float32(6+3.4*float32(n))
		outer := d.r + 8 + thick
		heap(d.x-outer, d.y-outer, d.x+outer, d.y, func(x, y float32) bool {
			dx, dy := float64(x-d.x), float64(y-d.y)
			a := math.Atan2(dx, -dy) * 180 / math.Pi
			if math.Abs(a) >= wide {
				return false
			}
			q := 1 - math.Abs(a)/wide
			phase := 0.0
			if n%2 == 0 {
				phase = math.Pi / 2
			}
			lump := math.Abs(math.Sin(a*math.Pi/30 + phase))
			low := d.r + 4
			if last && lump > 0.7 { // it hangs over
				low -= float32(8 * math.Sqrt(q))
			}
			far := float32(math.Hypot(dx, dy))
			return far > low && far < d.r+8+thick*float32(math.Pow(q, 0.45)*(0.62+0.38*lump))
		})
		if last { // and crumbles
			drip(d.x, d.y-d.r, d.r*0.7, 40, 7)
		}
	}
	switch s.Last {
	case core.LoudDuo: // a small cloud between the two, never on a head
		const x, y = 150, 112
		drip(x, y+6, 44, 60, 16)
		oval := func(px, py, cx, cy, a, b float32) bool {
			return (px-cx)*(px-cx)/(a*a)+(py-cy)*(py-cy)/(b*b) < 1
		}
		heap(x-36, y-28, x+36, y+2, func(px, py float32) bool {
			return oval(px, py, x, y-6, 34, 7) || oval(px, py, x-12, y-13, 15, 10) || oval(px, py, x+10, y-15, 18, 13)
		})
	case core.LoudFoe:
		if r.Enemy.Alive() {
			drip(d.x, d.y-d.r+6, 56, 70, 22)
		}
	}
	// The avalanche: it stays on the two as long as their bar stands.
	const lands = 900 * time.Millisecond
	if s.Buried > 0 || s.Fell < lands {
		x, w, tall := float32(150), float32(96), float32(74)
		if s.OnFoe {
			x, w, tall = foeX, 108, 92
		}
		if s.Buried == 0 || s.OnFoe { // it sinks away
			tall *= min(1, 3*float32(lands-s.Fell)/float32(lands))
		}
		if tall > 2 {
			heap(x-w, 296-tall-12, x+w, 298, func(px, py float32) bool {
				q := 1 - (px-x)*(px-x)/(w*w)
				lumps := (6*sin(px/13) + 4*sin(px/7+1)) * min(max(2*q, 0), 1)
				return q > 0 && py > 296-tall*float32(math.Sqrt(float64(q)))-lumps && py < 296
			})
		}
		if q := float32(s.Fell) / float32(500*time.Millisecond); q < 1 {
			for i := range 26 {
				k := float32(i)
				angle := 0.1 + 2.94*float32(math.Mod(float64(k)*0.618, 1))
				far := 0.9 + q*(0.4+0.2*sin(k*3))
				px, py := 2*round((x+far*w*cos(angle))/2), 2*round((284-far*(tall+24)*sin(angle)+40*q*q)/2)
				size := 3 + float32(i%5)
				rl.DrawCircleV(rl.Vector2{X: px, Y: py}, size+2, ink)
				rl.DrawCircleV(rl.Vector2{X: px, Y: py}, size, snowWhite)
			}
		}
	}
}

// pairAt says where Tau and Riva stand, whoever is in front.
func pairAt(view *scene) (tau, riva rl.Vector2) {
	front := rl.Vector2{X: view.hero.home + view.hero.x - view.hero.knock*view.hero.dir, Y: groundY}
	back := rl.Vector2{X: heroX - view.pair.apart + view.pair.x + view.hero.adrift, Y: groundY - 6}
	if view.pair.ahead {
		return back, front
	}
	return front, back
}

// tucked lays the quilt over Tau. When Riva takes it off, it slips away.
func (h *hud) tucked(view *scene, w *core.AuntWinter) {
	if quilt.of != w {
		quilt.of, quilt.lies, quilt.since = w, false, -time.Hour
	}
	if quilt.lies && w.Quilt == 0 {
		quilt.since = view.now
	}
	quilt.lies = w.Quilt > 0
	fig := view.figures["tucked"]
	if fig == nil {
		return
	}
	const slips = 400 * time.Millisecond
	tau, _ := pairAt(view)
	switch off := view.now - quilt.since; {
	case w.Quilt > 0:
		drawFrame(fig.base, fig.anim("idle")[0], tau.X-5, tau.Y+2, rl.White)
		h.timer(150, 148, float32(w.Quilt)/float32(core.QuiltStays), amber)
	case off < slips:
		drawFrame(fig.base, at(fig.anim("slip"), float32(off)/float32(slips)), tau.X-5, tau.Y+2, with(rl.White, 1-float32(off)/float32(slips)))
	}
}

// latch shows Colonel Latch on his way to the third hut, small and behind the fighters. He
// starts beside Aunt Winter and goes up to the door.
func latch(view *scene, w *core.AuntWinter) {
	if view == nil || !w.Walks && !w.Arrived {
		return
	}
	fig := view.figures["latch"]
	if fig == nil {
		return
	}
	from, to := rl.Vector2{X: 334, Y: 242}, rl.Vector2{X: 318, Y: 214}
	share := min(float32(w.Walked)/float32(core.LatchWalks), 1)
	at, anim := rl.Vector2Lerp(from, to, share), "run"
	switch {
	case w.Arrived:
		anim = "lock"
	case w.Held > 0:
		anim = "stuck"
	}
	drawAround(view.shadow, at.X, at.Y+1, 40, 9, 0, white(0.6))
	drawSized(fig.base, loop(fig.anim(anim), view.now, 130*time.Millisecond), at.X, at.Y, 1, pixel/2, rl.White)
}

// door says how far it still is for him.
func (h *hud) door(w *core.AuntWinter) {
	if !w.Walks {
		return
	}
	c := amber
	if w.Held > 0 {
		c = snowShade
	}
	h.timer(320, 254, float32(w.Walked)/float32(core.LatchWalks), c)
	box(276, 250, 10, 14, ink)
	box(278, 254, 6, 8, gold)
}
