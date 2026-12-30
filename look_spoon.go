package main

import (
	"math"
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "spoon" looks. Its rules lie in core/spoon.go.

// behind are what the two wear while they fight behind the stove.
var behind = [...]string{"hero_hood", "partner_thimble"}

// hooded reports whether the fight takes place behind the stove.
func hooded(g *core.Game) bool {
	r, ok := g.Screen.(*core.Run)
	return ok && r.Area.Set != nil && behindTheStove(r.Area.ID)
}

func behindTheStove(area string) bool {
	w := core.WorldOf(core.Area{Set: &core.Set{ID: area}})
	return w != nil && (w.ID == "stove" || w.ID == "oldsun")
}

// streetWindows are dark ones in Match Street on the map. So many are lit as Lord Matchbox had
// matches left. All are left of the sign for the fight, which hides the houses behind it.
var streetWindows = [...]rl.Vector2{{X: 204, Y: 152}, {X: 227, Y: 149}, {X: 215, Y: 149}, {X: 208, Y: 147}, {X: 220, Y: 154}, {X: 220, Y: 150}}

func (h *hud) streetLight(p *core.Profile) {
	for _, at := range streetWindows[:min(p.Counts[core.WindowsKey], len(streetWindows))] {
		x, y := at.X*pixel, at.Y*pixel
		h.shine(x+2, y+3, 26, 26, with(gold, 0.3))
		box(x, y, 4, 6, rl.Color{R: 255, G: 240, B: 168, A: 255})
	}
}

// matchesLook shows the hat with the matches that are left, a burning one above it, and him
// looking for a light once all are gone.
func matchesLook(l *core.LordMatchbox, _ *core.Run) display {
	d := display{pose: "idle_" + strconv.Itoa(l.Matches)}
	if l.Out() {
		d.pose = "bare"
	}
	d.draw = func(h *hud, view *scene) {
		if fig := view.figures["lordmatchbox"]; fig != nil && fig.anims["bare"] == nil {
			fig.anims["bare"] = fig.anims["no_light"] // the other bare_ animations follow by their names
		}
		if !l.Burns || h.greeting {
			return
		}
		x, y := float32(foeX), float32(62)
		h.shine(x, y, 100, 100, with(amber, 0.45+0.3*pulse(3)))
		h.status(core.Burn, x, y, 36+4*pulse(3), rl.White)
	}
	return d
}

// The clamp is two legs of wood that bite the top of a button.
var (
	wood      = rl.Color{R: 220, G: 164, B: 92, A: 255}
	woodLight = rl.Color{R: 252, G: 216, B: 140, A: 255}

	soleEdge = rl.Color{R: 196, G: 208, B: 255, A: 255} // around the shadow of the shoe
)

// peg draws it with its spring at x, y. open is how far the jaws stand apart.
func peg(x, y, open float32) {
	x, y, open = 2*round(x/2), 2*round(y/2), 2*round(open/2)
	for _, side := range [...]float32{-1, 1} {
		for i := range 8 {
			k := float32(i)
			px := x + side*(6+2*round(k*open/14)) - 6
			box(px-2, y+4*k-2, 16, 8, ink)
		}
		for i := range 8 {
			k := float32(i)
			px := x + side*(6+2*round(k*open/14)) - 6
			box(px, y+4*k, 12, 4, wood)
			box(px, y+4*k, 4, 4, woodLight)
		}
	}
	box(x-14, y+6, 28, 8, ink)
	box(x-12, y+8, 24, 4, locked)
}

func dockmasterLook(m *core.Dockmaster, r *core.Run) display {
	var d display
	if m.Held > 0 {
		d.pose = "holds"
		if m.Since < 500*time.Millisecond {
			d.pose = "clamp"
		}
	}
	d.draw = func(h *hud, _ *scene) {
		if h.greeting || r.Paused {
			return
		}
		over := func(i int) float32 { return skillX[r.Hero.Place(i)] }
		if i := m.Wiggles; i > 0 {
			shake := float32(math.Sin(rl.GetTime()*32)) * 8
			h.shine(over(i), 356, 130, 70, with(rl.Red, 0.35+0.25*pulse(4)))
			peg(over(i)+shake, 332, 16)
		}
		if i := m.Held; i > 0 { // it stays below the HP of the foe
			x := over(i)
			peg(x, 334, 4)
			left := max(1-float32(m.Since)/float32(core.ClampStays), 0)
			box(x-42, 368, 84, 10, ink)
			box(x-40, 370, 80, 6, hollow)
			box(x-40, 370, 2*round(40*left), 6, ivory)
			for n := range core.ClampNeeds { // other skills that are still needed
				px := x - float32(8*core.ClampNeeds) + float32(16*n)
				c := hollow
				if n < m.Loose {
					c = gold
				}
				box(px, 380, 14, 14, ink)
				box(px+2, 382, 10, 10, c)
			}
		}
		if i := m.Doubled; i > 0 {
			x := over(i)
			h.shine(x, 350, 130, 60, with(gold, 0.35+0.25*pulse(2)))
			box(x-22, 334, 44, 26, ink)
			box(x-20, 336, 40, 22, gold)
			h.write("x2", x, 335, 2, 0.5, 0, ink) // without an edge, it would fill the letters
		}
	}
	return d
}

// oval is a flat shadow on the floor, made of rows.
func oval(x, y, w, height float32, c rl.Color) {
	for dy := -height / 2; dy < height/2; dy += 4 {
		k := (dy + 2) / (height / 2)
		half := 2 * round(w/4*float32(math.Sqrt(float64(max(1-k*k, 0)))))
		box(2*round(x/2)-half, 2*round((y+dy)/2), 2*half, 4, c)
	}
}

// rimmed is an oval with a bright edge: a dark one alone is lost on the dark floors here.
func rimmed(x, y, w, height float32, edge, c rl.Color) {
	oval(x, y, w+12, height+8, edge)
	oval(x, y, w, height, c)
}

// stepsLook is the shadow of a shoe over the ring and the dust that trickles down. When the
// foot comes down (Steps.Stepped) the bars are seen to slip back.
func stepsLook(s *core.Steps, _ *core.Run) display {
	if !s.Dust {
		return display{}
	}
	return display{
		below: func(*hud) {
			edge, c := with(soleEdge, 0.6+0.4*pulse(2)), with(ink, 0.9)
			rimmed(290, 290, 180, 40, edge, c) // sole
			rimmed(424, 290, 60, 32, edge, c)  // heel
		},
		draw: func(*hud, *scene) {
			t := float32(s.Since.Seconds())
			for i := range 36 {
				k := float32(i)
				x := 150 + float32((i*83)%340)
				y := float32(math.Mod(float64(k*47+t*(90+float32(i%5)*16)), 250)) + 40
				box(2*round(x/2), 2*round(y/2), 4, 6, with(rl.Color{R: 214, G: 196, B: 164, A: 255}, 0.85))
			}
		},
	}
}

// wheelLook shows its ropes, the shadow before it rolls and the foot above with its bar.
func wheelLook(w *core.Wheel, _ *core.Run) display {
	var d display
	if w.Ropes > 0 {
		d.pose = "held_" + strconv.Itoa(w.Ropes)
	}
	if w.Rolls > 0 && w.Next > core.RollEvery-500*time.Millisecond {
		d.pose = "roll"
	}
	if w.Foot {
		d.far = "foot"
	}
	if w.Shadow() {
		d.below = func(h *hud) {
			near := 1 - max(float32(w.Next)/float32(core.RollShows), 0)
			width := 150 + 250*near
			right := float32(foeX + 80)
			edge := with(rl.Red, 0.6+0.4*pulse(4))
			if w.Still > 0 { // held: the shadow waits
				edge = with(gold, 0.6+0.4*pulse(3))
			}
			rimmed(right-width/2, 296, width, 36, edge, with(ink, 0.9))
		}
	}
	d.draw = func(h *hud, _ *scene) {
		if h.greeting {
			return
		}
		if w.Still > 0 {
			h.shine(320, 262, 90, 90, with(gold, 0.5))
			h.mark("lock", 320, 250, 3, solid, gold)
		}
		if w.Foot { // the bar of the next kick, it never gets full
			box(510, 82, 104, 14, ink)
			box(512, 84, 100, 10, hollow)
			box(512, 84, 2*round(50*w.Kick), 10, amber)
			box(606, 84, 2, 10, ivory)
		}
	}
	return d
}

func init() {
	show(matchesLook)
	show(dockmasterLook)
	show(stepsLook)
	show(wheelLook)
	show(func(l *core.Lamps, _ *core.Run) display {
		if l.Lit == 0 {
			return display{}
		}
		return display{far: strconv.Itoa(min((l.Lit+1)/2, 3))}
	})

	harbour := scenery{
		layers: "sootport", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}},
		},
		night:  rl.Color{R: 56, G: 60, B: 116, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "buoy", petals: [2]rl.Color{{R: 255, G: 240, B: 208, A: 255}, {R: 136, G: 164, B: 212, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 160, A: 255}, soul: rl.Color{R: 255, G: 244, B: 216, A: 255},
		stands: sootportStands,
		drift:  drift{dims: rl.Color{R: 148, G: 168, B: 208, A: 255}},                                         // the puddle
		air:    []weather{{count: 14, vx: -4, vy: 5, size: 3, color: rl.Color{R: 92, G: 92, B: 124, A: 255}}}, // soot
	}
	street := harbour
	street.layers, street.stands, street.flower = "match", matchStands, "match"
	street.fars = []string{"1", "2", "3"} // more and more lamps are on
	street.drift = drift{dims: rl.Color{R: 120, G: 116, B: 164, A: 255}}
	square := harbour
	square.layers, square.stands, square.flower, square.drift = "kick", kickStands, "cog", drift{}
	square.fars = []string{"foot"}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Soot Harbour": harbour, "Match Street": street, "The Old Sun": square},
		looks: map[string]look{
			"Pepper Guard": white("pepperguard"), "Biggest Sneeze": white("pepperguard_big"),
			"Harbour Pin": white("harbourpin"), "Careful Pin": white("harbourpin_big"),
			"Lamp Reader": white("lampreader"), "Chief Reader": white("lampreader_big"),
			"Holy Tea Egg":   white("teaegg_big"),
			"The Dockmaster": white("dockmaster"), "Lord Matchbox": white("lordmatchbox"), "The Wheel": white("kickwheel"),
			"Speck": white("speck"), "Harbour Child": white("child"), "Old Small": white("old"),
			"Farmer Small": white("farmer"), "Countess Crumb": white("countess"),
		},
		onMap: map[string]func(*hud, *core.Profile){"stove": (*hud).streetLight},
		rings: map[string]float32{"dockmaster": 110, "lordmatchbox": 110, "kickwheel": 118},
		icons: map[string]string{
			"dockmaster_pinch": "basic_jab", "dockmaster_tie_up": "sootport_knot",
			"matchbox_sparks": "basic_jab", "matchbox_bright_speech": "match_lit",
			"wheel_rattle": "basic_jab", "wheel_downhill": "basic_kick",
		},
	}.join()
}
