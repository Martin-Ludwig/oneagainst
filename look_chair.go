package main

import (
	"slices"
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "chair" looks. Its rules lie in core/chair.go.

func init() {
	showChair()
	white := scenery{
		layers: "whitepage", stands: whitepageStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 236, G: 240, B: 255, A: 255}, {R: 240, G: 244, B: 255, A: 255}},
		},
		night:  rl.Color{R: 92, G: 104, B: 168, A: 255},
		rays:   [2]float32{0.3, 0.4},
		flower: "rime", petals: [2]rl.Color{{R: 252, G: 252, B: 255, A: 255}, {R: 140, G: 164, B: 212, A: 255}},
		bloom: rl.Color{R: 236, G: 242, B: 255, A: 255}, soul: rl.Color{R: 248, G: 250, B: 255, A: 255},
		drift: snowed, stairs: "Deeper White",
		air:  []weather{{count: 30, vx: -8, vy: 14, size: 3, color: rl.Color{R: 252, G: 254, B: 255, A: 255}, flicker: 0.4}}, // snow
		fars: []string{"1", "2"},                                                                                             // the own track has grown
	}
	deeper := white
	deeper.stairs = ""

	wall := white
	wall.layers, wall.stands, wall.stairs, wall.fars = "windows", windowsStands, "In the Light", nil
	wall.night = rl.Color{R: 56, G: 64, B: 124, A: 255}
	wall.petals = [2]rl.Color{{R: 255, G: 232, B: 168, A: 255}, {R: 200, G: 140, B: 72, A: 255}}
	wall.bloom, wall.soul = rl.Color{R: 255, G: 224, B: 160, A: 255}, rl.Color{R: 255, G: 244, B: 208, A: 255}
	wall.drift = drift{light: rl.Color{R: 255, G: 236, B: 196, A: 255}, dark: rl.Color{R: 168, G: 140, B: 176, A: 255}, speed: 40}
	wall.air = []weather{{count: 16, vx: -4, vy: 10, size: 3, color: rl.Color{R: 220, G: 232, B: 255, A: 255}, flicker: 0.4}}
	lit := wall
	lit.stairs = ""

	bench := white
	bench.layers, bench.stands, bench.stairs, bench.drift = "saynothing", saynothingStands, "", drift{}

	figure := func(name string) look { return look{name, rl.White} }
	actLook{
		places: map[string]scenery{
			"The White Page": white, "Deeper White": deeper,
			"Everybody's Window": wall, "In the Light": lit,
			"The Bench": bench,
		},
		looks: map[string]look{
			"Footprint": figure("footprint"), "Snowdrift": figure("snowdrift"), "Deepest Drift": figure("snowdrift_big"), "Kindest Lamp": figure("lamplighter_big"),
			"Curtain": figure("curtain"), "Window Seat": figure("windowseat"), "Heaviest Curtain": figure("curtain_big"), "Warmest Seat": figure("windowseat_big"),
			"The Eraser": figure("eraser"), "The Reflection": figure("reflection"), "Colonel Latch": figure("colonel"),
		},
		figures: map[string][]string{"The Reflection": {"reflection_post", "reflection_wool", "reflection_none"}},
		icons: map[string]string{
			"eraser_rub": "whitepage_sweep", "eraser_clean_sweep": "whitepage_out",
			"reflection_tip_of_the_hat": "windows_hat", "reflection_post_horn_call": "windows_trumpet",
			"latch_key_rattle": "house_key", "latch_shut_and_locked": "corridor_door",
		},
		steps: []mapStep{
			{"quietside", "lunch", "map_quietside_4"},
			{"green", "the_other_half", "map_green"}, {"dusk", "the_other_half", "map_dusk"}, {floor, "the_other_half", "map_low_1"},
		},
	}.join()
}

const (
	chairBarX, chairBarY = 236, 20 // the clock of a boss, at the top between the HP
	chairBarW            = 168
	rubbed               = 800 * time.Millisecond
	lockHeld             = 900 * time.Millisecond // he holds the lock out
	buried               = 700 * time.Millisecond // the snow comes down
)

func showChair() {
	show(func(t *core.Tracks, _ *core.Run) display {
		d := display{below: func(h *hud) { h.ownTrack(t.Here) }}
		if t.Here >= 4 { // the own track in the back has grown
			d.far = "2"
		} else if t.Here >= 2 {
			d.far = "1"
		}
		return d
	})
	show(func(*core.Costs, *core.Run) display { return display{} }) // it only counts
	show(func(e *core.Eraser, r *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) { h.plow(e, tracksOf(r), r.Enemy.Alive()) }}
		switch {
		case e.Wiped < rubbed:
			d.pose = "rubs"
		case e.Braked:
			d.pose = "lifts" // it has given up
		case e.Lowers:
			d.pose = "lowers"
		}
		return d
	})
	show(func(f *core.Reflection, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) { h.hats(f, view.dial().top) }}
		switch {
		case r.Enemy.HP <= 0:
			d.form = "_none"
		case f.Hat == core.HornHat:
			d.form = "_post"
			if f.Raised {
				d.pose = "post"
			}
		case f.Hat == core.BobbleHat:
			d.form = "_wool"
			if f.Ready || f.Caught < 500*time.Millisecond {
				d.pose = "bobble"
			}
		}
		return d
	})
	show(func(l *core.Latch, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) { h.latched(l, r) }}
		if l.Doors > 0 { // they open in the sky
			d.far = strconv.Itoa(l.Doors)
		}
		switch {
		case l.Still > 0:
			d.pose = "snowed"
		case slices.ContainsFunc(r.Hero.Chains, func(c core.Chain) bool { return c.Shut > core.LocksFor-lockHeld }):
			d.pose = "locks"
		}
		return d
	})
}

var trackPrint = [...]string{
	".ww.",
	"wwww",
	"wwww",
	".ww.",
	"....",
	".ww.",
	".ww.",
}

func tracksOf(r *core.Run) int {
	for _, t := range r.Enemy.Tricks {
		if t, ok := t.(*core.Tracks); ok {
			return t.Here
		}
	}
	return 0
}

// print draws one track, its shoe pointing up.
func footPrint(x, y float32, c rl.Color) {
	for j, row := range trackPrint {
		for k, dot := range row {
			if dot == 'w' {
				box(x+float32(k*2), y+float32(j*2), 2, 2, c)
			}
		}
	}
}

// ownTrack are the prints in the snow between the two, one for every track of this fight.
func (h *hud) ownTrack(n int) {
	blue := rl.Color{R: 76, G: 100, B: 168, A: 255}
	for i := range min(n, core.TracksSlow) {
		x, y := float32(238+22*i), float32(groundY-30+14*(i%2))
		for j, row := range trackPrint {
			for k, dot := range row {
				if dot == 'w' { // turned, so that it walks to the foe
					box(x+float32(j*2), y+float32(k*2), 2, 2, blue)
				}
			}
		}
	}
}

// chairClock is a bar at the top that fills until a boss does its thing.
func chairClock(share float32, c rl.Color) {
	box(chairBarX-2, chairBarY-2, chairBarW+4, 16, ink)
	box(chairBarX, chairBarY, chairBarW, 12, hollow)
	box(chairBarX, chairBarY, 2*round(chairBarW/2*min(share, 1)), 12, c)
}

// plow shows when the Eraser wipes, and how many tracks it still needs to brake.
func (h *hud) plow(e *core.Eraser, tracks int, alive bool) {
	if h.greeting || !alive {
		return
	}
	for i := range core.TracksSlow {
		x := float32(320 - 10*core.TracksSlow + 20*i + 6)
		c := hollow
		switch {
		case e.Braked:
			c = gold
		case i < tracks:
			c = rl.White
		}
		box(x-4, chairBarY+18, 16, 18, ink)
		footPrint(x, chairBarY+20, c)
	}
	if e.Braked {
		return
	}
	c := rl.Color{R: 240, G: 148, B: 172, A: 255}
	if e.Lowers {
		c = rl.ColorLerp(c, rl.White, pulse(4))
		h.shine(chairBarX+chairBarW/2, chairBarY+6, 260, 60, with(c, 0.6))
	}
	chairClock(float32(e.Clock)/float32(core.WipesEvery), c)
}

// hats is the clock of the horn or of the bobble.
func (h *hud) hats(f *core.Reflection, top float32) {
	if h.greeting || f.Hat == core.GreenHat {
		return
	}
	if f.Hat == core.HornHat {
		c := gold
		if f.Raised {
			c = rl.ColorLerp(gold, rl.White, pulse(4))
			h.shine(chairBarX+chairBarW/2, chairBarY+6, 260, 60, with(c, 0.6))
		}
		share := float32(f.Clock) / float32(core.HornEvery)
		if f.Raised && f.Clock < core.HornEvery/2 { // the call loads
			share = 1
		}
		chairClock(share, c)
		return
	}
	pink := rl.Color{R: 228, G: 156, B: 208, A: 255}
	share := float32(f.Clock) / float32(core.BobbleEvery)
	if f.Ready {
		share, pink = 1, rl.ColorLerp(pink, rl.White, pulse(2))
		h.shine(foeX, max(top, 120), 130, 90, with(pink, 0.5+0.3*pulse(2)))
	}
	chairClock(share, pink)
}

// latched hangs the locks on the skills, lets the snow down on the Colonel and counts the
// hits towards the next one.
func (h *hud) latched(l *core.Latch, r *core.Run) {
	if h.greeting {
		return
	}
	for i, c := range r.Hero.Chains {
		if c.Shut <= 0 {
			continue
		}
		x := float32(skillX[r.Hero.Place(i)])
		at := rl.Vector2{X: x, Y: skillY}
		rl.DrawCircleV(at, 36, with(ink, 0.75))
		rl.DrawRing(at, 28, 34, -90, -90+360*min(float32(c.Shut)/float32(core.LocksFor), 1), 40, gold)
		h.mark("lock", x, skillY+18, 2, solid, ivory)
	}
	if l.Part == 2 { // so many hits are still missing
		for i := range core.SlideNeeds {
			x := float32(320 - 12*core.SlideNeeds + 24*i + 4)
			c := hollow
			if i < l.Loud {
				c = rl.White
			}
			box(x-2, chairBarY-2, 20, 16, ink)
			box(x, chairBarY, 16, 12, c)
		}
	}
	if l.Fell < buried {
		q := float32(l.Fell) / float32(buried)
		for i := range 40 {
			x := float32(foeX - 90 + (i*47)%180)
			y := 40 + (groundY-60)*min(q*1.6, 1) - float32((i*31)%90)
			size := float32(6 + 2*(i%4))
			box(2*round(x/2), 2*round(y/2), size, size, with(rl.White, 1-q*q))
		}
	}
}

// underSandwich is the button on the bread of a tin, and the note that lay under it.
func (h *hud) underSandwich(p *core.Pack) {
	for _, b := range p.Buttons {
		if b.Label == core.TextNote {
			h.corners(b.Area) // the bread itself is the button
			if h.keys {
				h.key("X", float32(b.Area.X+b.Area.W-12), float32(b.Area.Y+12))
			}
		}
	}
	if p.Note == "" {
		return
	}
	rows := lines(p.Note, 2, 300)
	height := float32(20*len(rows) + 14)
	x, y := float32(218), 298-height
	box(x-2, y-2, 312, height+4, ink)
	box(x, y, 308, height, ivory)
	for i, row := range rows {
		h.write(row, x+154, y+10+float32(20*i), 2, 0.5, 0, ink)
	}
}
