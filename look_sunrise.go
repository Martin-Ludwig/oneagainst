package main

import (
	"math"
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "sunrise" looks. Its rules lie in core/sunrise.go.

const (
	lampPivotY = -20                    // the chain begins above the screen
	lampGlides = 300 * time.Millisecond // from one side to the other
	lampLeans  = time.Second            // before it goes over, it hangs straight
	dayBarY    = 46                     // the daylight that is left, in the air above the Soot King
	helmetOff  = 1200 * time.Millisecond
	sorryFor   = 1500 * time.Millisecond
	blowsFor   = 700 * time.Millisecond
	holeAside  = 90 // from the place of the Countess to the hole behind her
)

// sunriseMoves are the animations that Flint, the Soot King and the Countess have in another
// shape, and what stands in for them.
var sunriseMoves = [...][2]string{
	{"idle", "idle"}, {"wind", "wind"}, {"draw", "wind"}, {"slash", "slash"}, {"stab", "slash"},
	{"raise", "raise"}, {"gather", "raise"}, {"final", "final"}, {"cast", "final"}, {"hurt", "hurt"},
}

// eyeSpots are where the eyes of a foe are, from the point between its feet, and half of the
// way from one to the other.
var eyeSpots = map[string]struct{ x, y, half float32 }{
	"matchguard": {4, -148, 8}, "matchguard_big": {4, -148, 8},
	"pepperguard": {16, -112, 14}, "pepperguard_big": {16, -112, 14},
	"wick": {14, -60, 6}, "wick_big": {14, -60, 6}, "toast": {8, -62, 11},
	"sootmite": {18, -90, 27}, "sootmite_big": {18, -90, 27}, "sootowl": {34, -74, 12},
	"bellows": {-8, -91, 6}, "bellows_big": {-8, -91, 6},
	"captainflint": {16, -164, 14}, "sootking": {14, -155, 27},
}

// sunriseSeen is what the last pictures showed.
var sunriseSeen struct {
	view *scene // for what is drawn behind the fighters, where there is none

	flint  *core.Flint
	bared  float64 // when the helmet came off
	soot   *core.SootKing
	halved bool
	sorry  float64
	day    time.Duration
	lit    *core.Countess
	out    bool
	blew   float64
	push   float32
}

// arrayed shows fig in the shape whose animations begin with prefix.
func arrayed(fig *figure, prefix string) {
	for _, m := range sunriseMoves {
		worn(fig, prefix != "", fig.anims[prefix+m[1]], m[0])
	}
}

// once is the picture of an animation that runs once in whole, since so long.
func once(name, anim string, since float64, whole time.Duration) string {
	n := len(atlas[name][anim])
	return still(anim, min(int(since/whole.Seconds()*float64(n)), n-1))
}

// reshaped changes the foe that is there. It belongs into below: that is drawn before the foe
// is, and also while somebody talks and after the fight, where draw is left out.
func reshaped(change func(fig *figure)) {
	if v := sunriseSeen.view; v != nil && v.foe.fig != nil {
		change(v.foe.fig)
	}
}

func sunriseRules() {
	show(func(s *core.Swing, r *core.Run) display {
		won := r.Outcome == core.Won
		asked := *s
		asked.Side.Other = true
		counts := asked.Dark() // until there are enough lamps to see by
		return display{dark: !won && s.Dark(), below: func(h *hud) {
			if !won {
				h.swingLamp(s)
			}
		}, draw: func(h *hud, view *scene) {
			sunriseSeen.view = view
			if won || h.greeting {
				return
			}
			if eyes := view.figures["glow_eyes"]; eyes != nil && s.Eyes > 0 {
				h.glowEyes(view, eyes, lookOf(r.Enemy.Name).figure, s.Eyes)
			}
			if lamp := view.figures["ring_lamp"]; lamp != nil && counts && s.Lamps > 0 {
				drawSized(lamp.base, lamp.anim("idle")[0], 598, 92, 1, 1, rl.White)
				h.text(strconv.Itoa(s.Lamps), 612, 72, 2, 0, ivory)
			}
		}}
	})
	show(func(f *core.Flint, r *core.Run) display {
		seen, now, won := &sunriseSeen, rl.GetTime(), r.Outcome == core.Won
		if seen.flint != f {
			seen.flint, seen.bared = f, -10
		} else if f.Helmet && seen.bared < 0 {
			seen.bared = now
		}
		d := display{below: func(h *hud) {
			if !won && !h.greeting {
				flintRing(f.Sparks)
			}
			reshaped(func(fig *figure) {
				stills(fig, "helmet_off")
				prefix := ""
				if f.Helmet {
					prefix = "bare_"
				}
				arrayed(fig, prefix)
				worn(fig, won, fig.anims["ladder"], "down")
			})
		}, draw: func(_ *hud, view *scene) { sunriseSeen.view = view }}
		if since := now - seen.bared; !won && since < helmetOff.Seconds() {
			d.pose, d.firm = once("captainflint", "helmet_off", since, helmetOff), true
		}
		return d
	})
	show(func(s *core.SootKing, r *core.Run) display {
		seen, now, won := &sunriseSeen, rl.GetTime(), r.Outcome == core.Won
		halved := 2*r.Enemy.HP <= r.Enemy.MaxHP
		if seen.soot != s {
			seen.soot, seen.halved, seen.sorry = s, halved, -10
		}
		if halved && !seen.halved {
			seen.halved, seen.sorry = true, now
		}
		left := time.Duration(s.Day)
		seen.day = max(seen.day, left) // a whole moment of daylight
		d := display{below: func(*hud) {
			reshaped(func(fig *figure) {
				stills(fig, "sorry")
				prefix := ""
				if left > 0 && !won {
					prefix = "day_"
				}
				arrayed(fig, prefix)
				worn(fig, won, fig.anims["smiles"], "down")
			})
		}, draw: func(h *hud, view *scene) {
			sunriseSeen.view = view
			if left > 0 && !won && !h.greeting {
				h.daylight(float32(left) / float32(max(seen.day, 1)))
			}
		}}
		switch since := now - seen.sorry; {
		case left > 0 || won:
			if left > 0 {
				d.far = "day"
			}
		case since < sorryFor.Seconds():
			d.pose, d.firm = once("sootking", "sorry", since, sorryFor), true
		}
		return d
	})
	show(func(c *core.Countess, r *core.Run) display {
		seen, now, won := &sunriseSeen, rl.GetTime(), r.Outcome == core.Won
		if seen.lit != c {
			seen.lit, seen.out, seen.blew, seen.push = c, c.Out, -10, 0
		}
		if c.Out && !seen.out {
			seen.blew = now
		}
		seen.out = c.Out
		seen.push = approach(seen.push, holeAside*c.Near, 6, rl.GetFrameTime())
		prefix := ""
		switch {
		case c.Phase == 3:
			prefix = "tiny_"
		case c.Out:
			prefix = "dark_"
		}
		d := display{dark: c.Out && !won, push: 2 * round(seen.push/2), below: func(h *hud) {
			if c.Phase == 3 {
				hole(foeX + holeAside)
			}
			reshaped(func(fig *figure) {
				stills(fig, "blows")
				arrayed(fig, prefix)
				worn(fig, won && c.Phase == 3, fig.anims["tiny_down"], "down")
			})
		}, draw: func(_ *hud, view *scene) { sunriseSeen.view = view }}
		if c.Phase >= 2 {
			d.far = "lights"
		}
		if since := now - seen.blew; !won && c.Phase < 3 && since < blowsFor.Seconds() {
			d.pose, d.firm = once("crumbboss", "blows", since, blowsFor), true
		}
		return d
	})
}

// backdropFigure is a figure that is drawn behind the fighters, nil while it is not loaded.
func backdropFigure(name string) *figure {
	if v := sunriseSeen.view; v != nil {
		return v.figures[name]
	}
	return nil
}

// swingLamp is the lamp over the ring with its light, which falls on whoever it helps or hurts.
// It glides over as the side changes, and hangs straight shortly before it goes back.
func (h *hud) swingLamp(s *core.Swing) {
	lamp, cone := backdropFigure("swing_lamp"), backdropFigure("lamp_cone")
	if lamp == nil || cone == nil {
		return
	}
	side := float32(1) // on the foe
	if s.Side.Other {
		side = -1
	}
	anim, i := "foe", 0
	if s.Side.Other {
		anim = "heroes"
	}
	at := side
	switch since := s.Side.Every - s.Side.Left(); {
	case s.Side.Left() < lampLeans:
		anim, i = "idle", 2
	case since < lampGlides && (s.Side.Other || since > 0):
		q := float32(since) / float32(lampGlides)
		at = -side + 2*side*smooth(q)
		anim, i = "idle", 2
	}
	// The light starts at the bulb and ends on the ground below the lit one.
	bulbX, bulbY := 320+48*at, float32(100)
	if s.Side.Left() < lampLeans {
		bulbX, bulbY = 320, 108
	}
	f := cone.anim("idle")[0]
	target := 320 + at*(foeX-320)
	const step = 2
	tall := (groundY - 2 - bulbY) / -f.Top
	for row := float32(0); row < f.H; row += step {
		q := min(row/-f.Top, 1)
		x := bulbX + (target-bulbX)*q
		rl.DrawTexturePro(cone.base, rl.Rectangle{X: f.X, Y: f.Y + row, Width: f.W, Height: min(step, f.H-row)},
			rl.Rectangle{X: x + f.Left*1.5, Y: bulbY + row*tall, Width: f.W * 1.5, Height: min(step, f.H-row) * tall}, rl.Vector2{}, 0, white(0.5))
	}
	rl.DrawEllipse(int32(target), groundY+2, 116, 14, with(gold, 0.3)) // where it falls
	h.shine(target, groundY-2, 300, 70, with(gold, 0.6))
	frames := lamp.anim(anim)
	drawFrame(lamp.base, frames[min(i, len(frames)-1)], 320, lampPivotY, rl.White)
}

// glowEyes lie over the eyes of a foe whose bar is in the dark, wider when a big move comes.
func (h *hud) glowEyes(view *scene, eyes *figure, name string, glow int) {
	spot, ok := eyeSpots[name]
	if !ok {
		return
	}
	anim := "glows"
	if glow == core.EyesBright {
		anim = "bright"
	}
	x, y := view.foe.home+view.foe.x+spot.x, groundY+spot.y
	size := max(spot.half/11, 1)
	strength := float32(0.5)
	if glow == core.EyesBright {
		strength = 0.9
		h.shine(x, y, 90*size, 50*size, with(gold, 0.5+0.4*pulse(4)))
	}
	h.shine(x, y, 70*size, 36*size, with(amber, strength))
	drawSized(eyes.base, loop(eyes.anim(anim), view.now, 130*time.Millisecond), x, y, 1, size, rl.White)
}

// flintRing are the lamps at the edge of his ring, the lit ones from below.
func flintRing(lit int) {
	lamp := backdropFigure("ring_lamp")
	if lamp == nil {
		return
	}
	for i := range core.SparksMost {
		anim := "out"
		if i < lit {
			anim = "idle"
		}
		a := (float64(0.63+0.07*float32(i))*2 - 0.5) * math.Pi
		const r = 126
		drawFrame(lamp.base, lamp.anim(anim)[0], 2*round((foeX+r*cos(float32(a)))/2), 2*round((groundY+4-108+r*sin(float32(a)))/2)+28, rl.White)
	}
}

// daylight is the bar that runs down while the light is in, with a small sun in front.
func (h *hud) daylight(share float32) {
	sun := rl.Color{R: 255, G: 232, B: 140, A: 255}
	h.shine(foeX, dayBarY+4, 180, 50, with(sun, 0.5))
	timeBar(foeX, dayBarY, 100, share, sun)
	x, y := float32(foeX-70), float32(dayBarY+4)
	box(x-8, y-8, 16, 16, ink)
	box(x-6, y-6, 12, 12, sun)
	for _, at := range [...]rl.Vector2{{X: -14, Y: -2}, {X: 10, Y: -2}, {X: -2, Y: -14}, {X: -2, Y: 10}} {
		box(x+at.X, y+at.Y, 4, 4, sun)
	}
}

// hole is where the crank goes in, behind the Countess.
func hole(x float32) {
	for _, l := range [...]struct {
		w, h float32
		c    rl.Color
	}{{30, 10, gold}, {26, 8, ink}} {
		rl.DrawEllipse(int32(x), groundY+2, l.w, l.h, l.c)
	}
}

// shroud is the dark over something that cannot be seen, a flat cloud of half w and h
// with a soft edge.
func shroud(x, y, w, h float32) {
	x, y = 2*round(x/2), 2*round(y/2)
	dark := rl.Color{R: 40, G: 32, B: 76, A: 255}
	for _, grow := range [...]float32{8, 4, 0} {
		c := with(dark, 0.45)
		if grow == 0 {
			c = with(dark, 0.95)
		}
		gw, gh := w+grow, h+grow
		rl.DrawEllipse(int32(x), int32(y), gw, gh*0.8, c)
		rl.DrawEllipse(int32(x-gw/2), int32(y+2), gw/2, gh*0.75, c)
		rl.DrawEllipse(int32(x+gw/3), int32(y-4), gw/2, gh*0.8, c)
	}
}

func init() {
	sunriseRules()
	iron := scenery{
		layers: "ovendoor", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 208, A: 255}, {R: 255, G: 236, B: 214, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "match", petals: [2]rl.Color{{R: 255, G: 232, B: 196, A: 255}, {R: 216, G: 120, B: 80, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 160, A: 255}, soul: rl.Color{R: 255, G: 244, B: 216, A: 255},
		stands: ovendoorStands,
		air:    []weather{{count: 10, vx: -4, vy: 5, size: 3, color: rl.Color{R: 92, G: 92, B: 124, A: 255}}}, // soot
	}
	flue := iron
	flue.layers, flue.stands, flue.flower = "flue", flueStands, "cog"
	flue.fars = []string{"day"} // daylight falls in
	flue.air = []weather{{count: 18, vx: -2, vy: 6, size: 3, color: rl.Color{R: 80, G: 80, B: 112, A: 255}}}

	sun := iron
	sun.layers, sun.stands, sun.flower = "hob", hobStands, "cog"
	sun.fars = []string{"lights", "red", "gold"} // the lamps below, then it glows, then it is on

	white := func(figure string) look { return look{figure, rl.White} }
	// What hangs and glows over every fight of the act.
	lamps := []string{"swing_lamp", "lamp_cone", "ring_lamp", "glow_eyes"}
	actLook{
		places: map[string]scenery{"The Oven Door": iron, "The Chimney": flue, "The Stove Top": sun},
		looks: map[string]look{
			"Match Guard": white("matchguard"), "Reddest Hat": white("matchguard_big"), "Second Helper": white("pepperguard_big"),
			"Soot Mite": white("sootmite"), "Oldest Mite": white("sootmite_big"),
			"Loudest Owl":   {"sootowl", rl.Color{R: 255, G: 206, B: 186, A: 255}},
			"Captain Flint": white("captainflint"), "The Soot King": white("sootking"), "Countess Crumb": white("crumbboss"),
		},
		figures: map[string][]string{"Captain Flint": lamps, "The Soot King": lamps, "Countess Crumb": lamps},
		rings:   map[string]float32{"captainflint": 108, "sootking": 130, "crumbboss": 108},
		icons: map[string]string{
			"flint_scrape": "basic_jab", "flint_one_good_moment": "ovendoor_sparks",
			"sootking_smudge": "basic_jab", "sootking_lights_out": "flue_cough",
			"countess_crank_handle": "basic_jab", "countess_curtsy": "basic_guard",
		},
		onMap: map[string]func(*hud, *core.Profile){"stove": func(h *hud, p *core.Profile) {
			h.streetLight(p)
			h.spoonBoats(p)
		}},
		steps: []mapStep{
			{"oldsun", "from_his_scarf", "map_oldsun_3"}, {"oldsun", "six_o_clock", "map_oldsun_3_lit"},
			{"stove", "six_o_clock", "map_stove_5_lit"},
		},
		planets: []mapStep{
			{"oldsun", "from_his_scarf", "oldsun_3"}, {"oldsun", "six_o_clock", "oldsun_lit"},
			{"stove", "six_o_clock", "stove_lit"},
		},
	}.join()
}

// spoonBoats lie at the shore above the harbour, one for every spoon that was laid out behind the stove.
func (h *hud) spoonBoats(p *core.Profile) {
	dark, silver := rl.Color{R: 28, G: 24, B: 44, A: 255}, rl.Color{R: 220, G: 230, B: 246, A: 255}
	for i := range min(p.Counts[core.SpoonsKey], 3) {
		x, y := float32(424+38*i), float32(250+6*(i%2))
		box(x-2, y-2, 30, 10, dark)
		box(x, y, 26, 6, silver)
		box(x+10, y-20, 4, 20, dark)
		box(x+14, y-18, 10, 12, []rl.Color{{R: 52, G: 160, B: 160, A: 255}, {R: 232, G: 160, B: 48, A: 255}, {R: 140, G: 88, B: 176, A: 255}}[i])
	}
}
