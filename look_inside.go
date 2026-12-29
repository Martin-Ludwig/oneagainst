package main

import (
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "inside" looks. Its rules lie in core/inside.go.

func init() {
	showInside()
	// The wave through the wool and the blow of the tail follow the rules, not the clock of
	// the picture: every frame is an animation of its own.
	for _, anim := range []string{"wave", "strike"} {
		for i := range atlas["sausage"][anim] {
			atlas["sausage"][anim+strconv.Itoa(i)] = atlas["sausage"][anim][i : i+1]
		}
	}
	carpet := scenery{
		layers: "carpet", stands: carpetStands, stairs: "Warmer Way", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 212, A: 255}, {R: 255, G: 236, B: 218, A: 255}},
		},
		night:  rl.Color{R: 72, G: 56, B: 112, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "rime", petals: [2]rl.Color{{R: 255, G: 244, B: 220, A: 255}, {R: 232, G: 180, B: 120, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 192, A: 255}, soul: rl.Color{R: 255, G: 246, B: 224, A: 255},
		air: []weather{{count: 12, vx: -2, vy: 3, size: 3, color: rl.Color{R: 255, G: 232, B: 196, A: 255}, glows: true, flicker: 1.2}}, // dust in the lamplight
	}
	warmer := carpet
	warmer.stairs = ""
	costumes := carpet
	costumes.layers, costumes.stands, costumes.stairs = "costumes", costumesStands, "The Costumes"
	dresses := costumes
	dresses.stairs = ""
	porch := carpet
	porch.layers, porch.stands, porch.stairs = "porch", porchStands, "The Umbrellas"
	porch.freed, porch.frees = true, "halfopen" // after the finale the door has a gap
	porch.night = rl.Color{R: 56, G: 64, B: 124, A: 255}
	porch.air = nil
	umbrellas := porch
	umbrellas.stairs = ""
	door := porch
	door.layers, door.stands, door.stairs = "halfopen", halfopenStands, ""
	door.freed, door.frees = false, ""
	door.fars = []string{"1", "2", "3", "4"} // how far the front door is open

	white := func(figure string) look { return look{figure, rl.White} }
	blanket := []string{"bedding"} // on the two, in the air and on the foe
	actLook{
		over:  "inside",
		steps: []mapStep{{"green", "soup_for_two", "map_green_1"}}, // Highbough is locked, act 33 opens it
		places: map[string]scenery{
			"The Warm Corridor": carpet, "Warmer Way": warmer,
			"The Dressing Room": costumes, "The Costumes": dresses,
			"The Porch": porch, "The Umbrellas": umbrellas,
			"The Front Door": door,
		},
		looks: map[string]look{
			"Hot Water Bottle": white("waterbottle"), "Warmest Bottle": white("waterbottle_big"),
			"Tea Cosy": white("teacosy"), "Coat Hanger": white("coathanger"), "Widest Hanger": white("coathanger_big"),
			"Costume 212": white("costume212"), "Bravest Costume": white("costume212_big"),
			"Umbrella Stand": white("umbrellastand"), "Fullest Stand": white("umbrellastand_big"),
			"The Armchair": white("armchair"), "The Tailor's Doll": white("tailorsdoll"), "Sausage": white("sausage"),
			// The other champions are old friends in warm lamplight.
			"Crispest Toast": {"toast", rl.Color{R: 255, G: 228, B: 204, A: 255}},
			"Politest Hare":  {"snowhare", rl.Color{R: 255, G: 232, B: 214, A: 255}},
		},
		icons: map[string]string{
			"armchair_small_change": "carpet_beater", "armchair_long_story": "carpet_story",
			"doll_pin_prick": "costumes_patch", "doll_full_costume": "costumes_disguise",
			"sausage_cold_nose": "porch_ears", "sausage_roll_over": "porch_tail",
			"housekeeper_tuck_in": "carpet_coat", "housekeeper_shut_the_door": "porch_gap",
		},
		rings: map[string]float32{"armchair": 118, "tailorsdoll": 112, "sausage": 118},
		figures: map[string][]string{
			"Hot Water Bottle": blanket, "Warmest Bottle": blanket, "Tea Cosy": blanket, "Coat Hanger": blanket, "Widest Hanger": blanket,
			"Costume 212": blanket, "Bravest Costume": blanket, "Umbrella Stand": blanket, "Fullest Stand": blanket,
			"Slipper": blanket, "Toast": blanket, "Crispest Toast": blanket, "Patchwork": blanket, "Draught": blanket, "Snowhare": blanket, "Politest Hare": blanket,
			"The Armchair": {"bedding", "stool"}, "The Tailor's Doll": blanket, "Sausage": blanket,
			"Aunt Winter": {"latch", "tucked", "bedding"}, // the first two are those of look_hats.go
		},
	}.join()
}

// thrown remembers how many blankets lay on the two, so that one sees them come and go.
var thrown struct {
	of         *core.Blankets
	lies       int
	came, fell time.Duration
	gone       int
	view       *scene // where the fight is drawn, for what lies behind the fighters
}

// How long one sees a blanket fly to the two, and all of them fall down.
const blanketFlies, blanketFalls = 300 * time.Millisecond, 600 * time.Millisecond

var (
	lampLight = rl.Color{R: 255, G: 232, B: 196, A: 255}
	doorLight = rl.Color{R: 224, G: 240, B: 255, A: 255}
)

func showInside() {
	show(func(l *core.Blankets, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) {
			if !h.greeting {
				h.blankets(view, l, r)
			}
		}}
	})
	show(func(a *core.Armchair, r *core.Run) display {
		out := display{
			below: func(h *hud) {
				if a.Sits && thrown.view != nil {
					footrest(thrown.view)
				}
			},
			draw: func(h *hud, view *scene) {
				thrown.view = view
				switch {
				case h.greeting || !r.Enemy.Alive():
				case a.Sits: // until the two slide off by themselves
					h.timer(gapX, gapY, 1-float32(a.Sat)/float32(core.SitsLongest), snowShade)
				default: // until the two sit down
					h.timer(gapX, gapY, float32(a.Idle)/float32(core.SitsAfter), amber)
				}
			},
		}
		if a.Sits {
			out.pose, out.him, out.her = "tells", "sit", "sit"
		}
		return out
	})
	show(func(d *core.TailorsDoll, r *core.Run) display {
		out := display{}
		switch {
		case d.Dressed > 0:
			out.pose, out.costume = "dresses", "dressed"
		case core.DressEvery-d.Clock < 2*time.Second: // she takes measure
			out.pose = "measures"
		}
		return out
	})
	show(func(s *core.Sausage, r *core.Run) display {
		out := display{draw: func(h *hud, view *scene) {
			if h.greeting || !r.Enemy.Alive() {
				return
			}
			// The bar of the tail, above it.
			const x, y = 440, 134
			c := amber
			if s.Wave > 0 {
				c = lampLight
			}
			box(x-62, y-2, 124, 16, ink)
			box(x-60, y, 120, 12, hollow)
			box(x-60, y, 2*round(60*min(float32(s.Tail)/float32(core.TailEvery), 1)), 12, c)
		}}
		const swings = 500 * time.Millisecond
		switch {
		case s.Swung < swings/2:
			out.pose = "strike1"
		case s.Swung < swings:
			out.pose = "strike0"
		case s.Wave > 0:
			share := 1 - float32(s.Wave)/float32(core.WaveNeeds)
			out.pose = "wave" + strconv.Itoa(min(int(share*8), 7))
		case r.Enemy.HP*2 <= r.Enemy.MaxHP:
			out.pose = "wag"
		}
		return out
	})
	show(func(k *core.Housekeeper, r *core.Run) display {
		out := display{draw: func(h *hud, view *scene) {
			if !h.greeting {
				h.frontDoor(k, r)
			}
		}}
		if k.Door > 0 {
			out.far = strconv.Itoa(k.Door)
		}
		switch {
		case k.Open > 0:
			out.pose = "kind"
		case k.Part == core.DoorAt:
			out.pose = "hold"
		}
		return out
	})
}

// blankets draws what lies on the two, what is on its way and what lies on the foe.
func (h *hud) blankets(view *scene, l *core.Blankets, r *core.Run) {
	if thrown.of != l {
		thrown.of, thrown.lies, thrown.came, thrown.fell, thrown.gone = l, l.Lies, -time.Hour, -time.Hour, 0
	}
	switch {
	case l.Off && thrown.lies > 0:
		thrown.fell, thrown.gone = view.now, thrown.lies
	case l.Lies > thrown.lies:
		thrown.came = view.now
	}
	thrown.lies = l.Lies
	fig := view.figures["bedding"]
	if fig == nil {
		return
	}
	tau, riva := pairAt(view)
	both := []rl.Vector2{riva, tau} // the one in front last
	if view.pair.ahead {
		both = []rl.Vector2{tau, riva}
	}
	foe := rl.Vector2{X: view.foe.home + view.foe.x, Y: groundY}
	on := func(name string, p rl.Vector2) {
		drawFrame(fig.base, fig.anim(name)[0], p.X, p.Y, rl.White)
	}
	if r.Hero.Alive() {
		if off := view.now - thrown.fell; off < blanketFalls {
			for _, p := range both {
				drawFrame(fig.base, at(fig.anim("off"), float32(off)/float32(blanketFalls)), p.X, p.Y, rl.White)
			}
		}
		if l.Lies > 0 {
			most, sink := 3, float32(0)
			if sitting(r) { // their heads are lower, the third would lie over the faces
				most, sink = 2, 34
			}
			name := [...]string{"one", "two", "three"}[min(l.Lies, most)-1]
			for _, p := range both {
				on(name, rl.Vector2{X: p.X, Y: p.Y + sink})
			}
		}
		if since := view.now - thrown.came; since < blanketFlies && r.Enemy.Alive() { // from the foe
			p := rl.Vector2Lerp(foe, tau, float32(since)/float32(blanketFlies))
			drawFrame(fig.base, fig.anim("fly")[2], p.X, p.Y, rl.White)
		}
	}
	if l.Slowed == 0 || !r.Enemy.Alive() {
		return
	}
	const lands, slides = 250 * time.Millisecond, 400 * time.Millisecond
	switch age, left := core.ThrownFor-time.Duration(l.Slowed), time.Duration(l.Slowed); {
	case age < blanketFlies:
		drawFrame(fig.base, at(fig.anim("fly"), float32(age)/float32(blanketFlies)), foe.X, foe.Y, rl.White)
	case left < slides:
		drawFrame(fig.base, at(fig.anim("off"), 1-float32(left)/float32(slides)), foe.X, foe.Y, rl.White)
	default:
		drawFrame(fig.base, at(fig.anim("over"), float32(age-blanketFlies)/float32(lands)), foe.X, foe.Y, rl.White)
	}
}

// sitting reports whether the two sit on the footrest of the Armchair.
func sitting(r *core.Run) bool {
	for _, t := range r.Enemy.Tricks {
		if a, ok := t.(*core.Armchair); ok {
			return a.Sits
		}
	}
	return false
}

// footrest is what the Armchair pushes behind the two while they sit.
func footrest(view *scene) {
	if fig := view.figures["stool"]; fig != nil {
		tau, riva := pairAt(view)
		drawFrame(fig.base, fig.anim("idle")[0], 2*round((tau.X+riva.X)/4), groundY, rl.White)
	}
}

// frontDoor shows who is faster while they argue, and then how far the door is open.
func (h *hud) frontDoor(k *core.Housekeeper, r *core.Run) {
	switch {
	case k.Part == core.ArgueAt && r.Enemy.Alive():
		x := float32(574) // she is
		for _, t := range r.Enemy.Tricks {
			if l, ok := t.(*core.Blankets); ok && l.Lies <= 1 {
				x = 66 // the two are
			}
		}
		h.shine(x, 126, 90, 90, with(gold, 0.3+0.3*pulse(2)))
		h.status(core.Haste, x, 126, 32, rl.White)
	case k.Part == core.DoorAt:
		for i := range core.DoorSteps { // above what is called out
			x, c := float32(152+38*i), hollow
			if i < k.Door {
				c = doorLight
				h.shine(x+14, 31, 60, 50, with(doorLight, 0.35))
			}
			edge := ink
			if k.Held > 0 {
				edge = gold
			}
			box(x-2, 20, 32, 22, edge)
			box(x, 22, 28, 18, c)
		}
	}
}
