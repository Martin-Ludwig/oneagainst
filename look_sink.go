package main

import (
	"strconv"
	"strings"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "sink" looks. Its rules lie in core/sink.go.

const (
	drainX, drainY   = 320, 292               // on the floor between the two sides
	spongeX, spongeY = 578, 100               // beside his head, under the pause
	gulping          = 350 * time.Millisecond // the Sponge is seen to swallow
	pulling          = 600 * time.Millisecond // the energy goes down the drain
	dropping         = 600 * time.Millisecond // the Plug sits down
)

// What the last picture showed, to see the moment in which something changes.
var (
	drainLeft time.Duration
	pulledAt  = -10.0
	gulps     int
	gulpedAt  = -10.0
)

func init() {
	show(func(d *core.Drain, r *core.Run) display {
		return display{below: func(h *hud) { h.drain(d, r) }}
	})
	show(func(s *core.Sponge, _ *core.Run) display {
		if s.Gulps > gulps {
			gulpedAt = rl.GetTime()
		}
		gulps = s.Gulps
		d := display{draw: func(h *hud, _ *scene) { h.soaked(s) }}
		switch {
		case s.Wringing > 0:
			d.pose = "wrings"
		case rl.GetTime()-gulpedAt < gulping.Seconds():
			d.pose = "swallows"
		case s.Gulps > 0:
			d.pose = "fat_" + strconv.Itoa(s.Gulps)
		}
		return d
	})
	show(func(p *core.Plug, _ *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) { h.plugUp(p) }}
		switch {
		case p.Up:
			d.pose = "stands"
		case p.Rising:
			d.pose = "rises"
		case p.Left > core.PlugSits-dropping: // only just after he sat down
			d.pose = "drops"
		}
		return d
	})

	islands := scenery{
		layers: "plates", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}},
		},
		night:  rl.Color{R: 56, G: 60, B: 116, A: 255},
		rays:   [2]float32{0.3, 0.45},
		fars:   []string{"down"}, // the washing-up
		flower: "bubble", petals: [2]rl.Color{{R: 240, G: 248, B: 255, A: 255}, {R: 140, G: 168, B: 216, A: 255}},
		bloom: rl.Color{R: 224, G: 240, B: 255, A: 255}, soul: rl.Color{R: 244, G: 250, B: 255, A: 255},
		stands: platesStands,
		drift:  drift{dims: rl.Color{R: 176, G: 188, B: 220, A: 255}},                                            // the gravy
		air:    []weather{{count: 10, vx: -5, vy: -6, size: 4, color: rl.Color{R: 224, G: 236, B: 255, A: 255}}}, // foam
	}
	drain := islands
	drain.layers, drain.stands, drain.fars = "whirl", whirlStands, []string{"low"} // the sea runs out

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Plate Islands": islands, "The Whirl": drain},
		looks: map[string]look{
			"Soap Bubble": white("soapbubble"), "Proudest Bubble": white("soapbubble_big"),
			"Fork Pirate": white("forkpirate"), "Pirate Aunt": white("forkpirate_big"),
			"Bottle Brush": white("bottlebrush"), "Stiffest Brush": white("bottlebrush_big"),
			"Second Mate": white("deckhand"),
			"The Sponge":  white("spongeboss"), "The Plug": white("plugboss"),
		},
		rings: map[string]float32{"spongeboss": 110, "plugboss": 110},
		icons: map[string]string{
			"sponge_wet_hug": "basic_jab", "sponge_wring_out": "plates_wave",
			"plug_bump": "basic_jab", "plug_get_up": "basic_heavy",
		},
		steps: []mapStep{{"stove", "thats_the_sea", "map_stove_2"}, {"stove", "the_lighthouse", "map_stove_2_lit"}},
	}.join()
}

// swollen reports whether a pose shows how much is in the Sponge. It stays when he strikes or
// is hit, because all his other pictures are thin.
func swollen(pose string) bool {
	return pose == "wrings" || pose == "swallows" || strings.HasPrefix(pose, "fat_")
}

// hoop draws the part of an ellipse from the top clockwise, as a line.
func hoop(x, y, rx, ry, from, to, wide float32, c rl.Color) {
	const steps = 40
	for i := range steps {
		a, b := max(from, float32(i)/steps), min(to, float32(i+1)/steps)
		if b <= a {
			continue
		}
		u, v := (a-0.25)*6.283, (b-0.25)*6.283
		rl.DrawLineEx(rl.Vector2{X: x + rx*cos(u), Y: y + ry*sin(u)}, rl.Vector2{X: x + rx*cos(v), Y: y + ry*sin(v)}, wide, c)
	}
}

// drain is the plug hole on the floor. A rim fills until it pulls, the water turns shortly
// before that, and after it a current runs towards the foe until a costly hit has used it.
func (h *hud) drain(d *core.Drain, r *core.Run) {
	every := core.DrainEvery
	for _, t := range r.Enemy.Tricks {
		if p, ok := t.(*core.Plug); ok && p.Up {
			every = core.PlugDrains
		}
	}
	now := rl.GetTime()
	if d.Left > drainLeft+time.Second && drainLeft > 0 && drainLeft < time.Second {
		pulledAt = now
	}
	drainLeft = d.Left

	pale := rl.Color{R: 224, G: 240, B: 255, A: 255}
	water := rl.Color{R: 120, G: 216, B: 255, A: 255}
	if d.Swirls {
		h.shine(drainX, drainY, 150, 70, with(water, 0.4+0.4*pulse(3)))
	}
	rl.DrawEllipse(drainX, drainY, 36, 17, pale) // the light edge, the floor is dark
	rl.DrawEllipse(drainX, drainY, 34, 15, ink)
	rl.DrawEllipse(drainX, drainY, 24, 9, hollow)
	rl.DrawEllipse(drainX, drainY, 8, 3, ink)
	full := 1 - min(max(float32(d.Left)/float32(every), 0), 1)
	c := water
	if d.Swirls {
		c = rl.ColorLerp(water, rl.White, pulse(3))
		for arm := range 3 {
			turn := float32(now)*1.6 + float32(arm)/3
			turn -= float32(int(turn))
			for k := range 3 {
				wide := 1 - 0.28*float32(k)
				from := turn + 0.09*float32(k)
				hoop(drainX, drainY, 28*wide, 11*wide, from, from+0.12, 3, c)
				hoop(drainX, drainY, 28*wide, 11*wide, from-1, from-0.88, 3, c)
			}
		}
	}
	hoop(drainX, drainY, 29, 12, 0, full, 4, c)

	if d.Flows { // the next costly hit goes with the current
		h.shine(drainX+52, drainY, 130, 50, with(gold, 0.35+0.2*pulse(2)))
		step := float32(now * 1.8)
		step -= float32(int(step))
		for i := range 3 {
			x := round(drainX + 40 + 16*(float32(i)+step))
			arrow(x, drainY, 3, pale)
			arrow(x, drainY, 2, ink)
			arrow(x, drainY, 0, gold)
		}
	}

	if q := float32((now - pulledAt) / pulling.Seconds()); q >= 0 && q < 1 {
		for _, from := range [...]float32{heroX, foeX} {
			x, y := from+(drainX-from)*q, 230+(drainY-230)*q*q
			diamond(x, y, 13, pale)
			diamond(x, y, 10, ink)
			diamond(x, y, 8, force)
		}
	}
}

// arrow points to the right, grown by some pixels for its edges.
func arrow(x, y, grow float32, c rl.Color) {
	for i := range 4 {
		k := float32(i)
		box(x+2*k-grow, y-8+2*k-grow, 4+2*grow, 2+2*grow, c)
		box(x+2*k-grow, y+6-2*k-grow, 4+2*grow, 2+2*grow, c)
	}
}

// soaked counts in drops how much the Sponge has in him. While he wrings himself out a ring
// runs down around the crystal of a costly skill.
func (h *hud) soaked(s *core.Sponge) {
	if s.Wringing > 0 {
		left := float32(s.Wringing) / float32(core.SpillLoads)
		h.shine(spongeX, spongeY, 90, 90, with(gold, 0.4+0.3*pulse(3)))
		d := dial{x: spongeX, y: spongeY, r: 20}
		rl.DrawCircle(spongeX, spongeY, 26, ivory)
		rl.DrawCircle(spongeX, spongeY, 24, ink)
		d.arc(d.r, 0, left, 5, gold)
		h.costSign("", false, spongeX, spongeY, rl.White)
		return
	}
	if s.Gulps == 0 {
		return
	}
	water := rl.Color{R: 96, G: 184, B: 255, A: 255}
	for i := range core.GulpsToSpill {
		x := float32(spongeX - 11*(core.GulpsToSpill-1) + 22*i)
		c := hollow
		if i < s.Gulps {
			c = water
		}
		drop(x, spongeY, 2, ivory)
		drop(x, spongeY, 0, c)
	}
}

// drop is a drop of water around x, y, grown by some pixels for its edge.
func drop(x, y, grow float32, c rl.Color) {
	rows := [...]string{"   w   ", "   w   ", "  www  ", " wwwww ", "wwwwwww", "wwwwwww", " wwwww "}
	if grow == 0 {
		sketch(rows[:], x-7, y-7, c)
		return
	}
	for j, row := range rows {
		if first := strings.IndexByte(row, 'w'); first >= 0 {
			n := strings.Count(row, "w")
			box(x-7+2*float32(first)-2-grow, y-7+2*float32(j)-2-grow, 2*float32(n)+4+2*grow, 6+2*grow, c)
		}
	}
}

// plugUp is what one sees while the Plug stands: a ring until he sits down by himself, and
// the costly hits that sit him down sooner.
func (h *hud) plugUp(p *core.Plug) {
	if !p.Up {
		return
	}
	const y = 104
	d := dial{x: foeX - 40, y: y, r: 14}
	rl.DrawCircle(foeX-40, y, 20, ivory)
	rl.DrawCircle(foeX-40, y, 18, ink)
	d.arc(d.r, 0, float32(p.Left)/float32(core.PlugStands), 5, amber)
	for i := range core.PlugNeeds {
		x := float32(foeX + 24*i)
		diamond(x, y, 14, ivory)
		if i < p.Hits {
			diamond(x, y, 12, ink)
			diamond(x, y, 8, gold)
			continue
		}
		h.costSign("", false, x, y, rl.White)
	}
}

// boatName is painted on the hull of the boat that the player has named.
func (h *hud) boatName(p *core.Profile) {
	words := strings.Fields(p.Answered("boat_name"))
	for i, w := range words {
		if len(w) > 1 {
			words[i] = strings.ToUpper(w[:1]) + w[1:]
		}
	}
	name := strings.Join(words, " ")
	if name == "" {
		name = "Mostly Dry"
	}
	h.write(name, 356, 312, 2, 0.5, 2, ivory)
}
