package main

import (
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "jar" looks. Its rules lie in core/jar.go.

func init() {
	jarRules()

	house := scenery{
		layers: "cuckoohouse", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 238, B: 218, A: 255}, {R: 255, G: 242, B: 224, A: 255}},
		},
		night:  rl.Color{R: 72, G: 52, B: 92, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 240, B: 200, A: 255}, {R: 240, G: 168, B: 88, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 168, A: 255}, soul: rl.Color{R: 255, G: 244, B: 220, A: 255},
		stands: cuckoohouseStands, stairs: "The Mondays",
		air: []weather{{count: 14, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 232, B: 184, A: 255}, glows: true, flicker: 1.2}}, // little moments that got out
	}
	mondays := house
	mondays.stairs = ""
	shelves := house
	shelves.layers, shelves.stands, shelves.stairs = "notneeded", notneededStands, ""
	shelves.night = rl.Color{R: 56, G: 48, B: 104, A: 255}
	tower := shelves
	tower.layers, tower.stands = "towerdoor", towerdoorStands

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Cuckoo House": house, "The Mondays": mondays, "The Shelves": shelves, "The Tower Door": tower},
		looks: map[string]look{
			"Jam Jar": white("jamjar"), "Sweetest Jar": white("jamjar_big"),
			"Longest Name": {"label", rl.Color{R: 255, G: 200, B: 190, A: 255}},
			"Fullest Jar":  white("fullestjar"), "Nearly": white("nearlyboss"), "Rush Hour": white("rushhour"),
		},
		rings:   map[string]float32{"fullestjar": 118, "nearlyboss": 118, "rushhour": 118},
		figures: map[string][]string{"Fullest Jar": {"borrowed"}, "Nearly": {"hushjar"}},
		icons: map[string]string{
			"fullest_jar_clink": "cuckoohouse_hammer", "fullest_jar_whole_wedding": "cuckoohouse_shelf",
			"nearly_almost": "basic_jab", "nearly_deep_breath": "basic_heavy",
		},
	}.join()
}

const (
	glassX, glassY = 34, 226 // at the left edge, above the HP of the two
	theirsX        = 606     // at the right edge, beside the foe
	jarBesideX     = 556     // beside the head of the boss, under the pause
	throngX        = 196     // the bars of Rush Hour, above the two and beside the numbers of its ring
	outFor         = 500 * time.Millisecond
)

// jarSeen is what the last picture showed: the scene, for what has to change the foe before
// it is drawn, and what the door of Nearly did, to see that he was knocked out.
var jarSeen struct {
	view *scene
	shut time.Duration // of the door
	out  time.Duration // how long one still sees that he was knocked out
}

// jarFoe is the figure of the foe that is there, once a picture was drawn.
func jarFoe() *figure {
	if v := jarSeen.view; v != nil {
		return v.foe.fig
	}
	return nil
}

// step lets the foe keep the one picture of anim that share asks for, under the name "step".
func holdAt(anim string, share float32) {
	if fig := jarFoe(); fig != nil && len(fig.anims[anim]) > 0 {
		a := fig.anims[anim]
		i := min(max(int(share*float32(len(a))), 0), len(a)-1)
		fig.anims["step"] = a[i : i+1]
	}
}

func jarRules() {
	show(func(b *core.Borrow, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) {
			jarSeen.view = view
			if r.Outcome == core.Fighting && !h.greeting {
				h.borrowed(b)
			}
		}}
	})
	show(func(j *core.FullestJar, r *core.Run) display {
		return display{below: func(*hud) {
			if fig := jarFoe(); fig != nil {
				for _, name := range []string{"idle", "wind", "slash", "raise", "final", "hurt"} {
					worn(fig, j.Open > 0, fig.anims["open_"+name], name)
				}
			}
		}, draw: func(h *hud, view *scene) {
			jarSeen.view = view
			if h.greeting || r.Outcome != core.Fighting {
				return
			}
			if j.Open > 0 {
				h.timeLeft(jarBesideX, 104, float32(j.Open)/float32(core.JarOpens), gold)
			}
			// A lid in the color of the one whose skill opens it next.
			switch j.Last {
			case core.Tau:
				h.lid(jarBesideX, 126, rl.Orange)
			case core.Riva:
				h.lid(jarBesideX, 126, rl.Color{R: 200, G: 160, B: 112, A: 255})
			}
		}}
	})
	show(func(n *core.Nearly, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			jarSeen.view = view
			if h.greeting || r.Outcome != core.Fighting {
				return
			}
			if !r.Paused {
				frame := time.Duration(rl.GetFrameTime() * float32(time.Second))
				jarSeen.out = max(jarSeen.out-frame, 0)
				if n.Shut == 0 && jarSeen.shut > 100*time.Millisecond { // it did not just swing open
					jarSeen.out = outFor
				}
				jarSeen.shut = time.Duration(n.Shut)
			}
			h.nearlySigns(n)
		}}
		switch {
		case n.Cough > 0:
			d.pose, d.firm = "cough", true
		case n.Open > 0:
			d.pose, d.firm = "open", true
			if n.Open > core.Pause(core.BreathOpen-time.Second) {
				d.pose = "cuh" // all that came out
			}
		case n.Breath > 0: // his chest grows
			holdAt("breath", float32(n.Breath)/float32(core.BreathTakes))
			d.pose = "step"
		case n.Flying > 0:
			d.pose, d.firm = "throws", true
		case jarSeen.out > 0:
			d.pose = "out"
		case n.Shut > 0:
			d.pose = "shut"
		}
		return d
	})
	show(func(x *core.RushHour, r *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) {
			if !h.greeting && !x.Over {
				h.throngBars(&x.Throng)
			}
		}}
		i := x.Strikes - 1
		switch {
		case x.Over: // both go down, and it stays where it is
			d.him, d.her, d.stays = "sit", "sit", true
		case i >= 0 && x.Bars[i].Charged < time.Second:
			d.pose, d.firm = "now"+strconv.Itoa(i), true
		case x.Clock < time.Second:
			d.pose = "up"
		}
		return d
	})
}

// borrowed shows both glasses: a stroke for each move that counts, a glow if the next one is
// borrowed, and two clocks if the next one loads twice as long.
func (h *hud) borrowed(b *core.Borrow) {
	for i, g := range [...]core.Glass{b.Ours, b.Theirs} {
		x := float32([...]int{glassX, theirsX}[i])
		n := g.Moves
		if g.Full() {
			n = 3
			h.shine(x, glassY, 90, 54, with(gold, 0.35+0.35*pulse(2)))
		}
		if fig := h.borrowedGlass(); fig != nil {
			a := fig.anim("idle")
			drawSized(fig.base, a[min(n, len(a)-1)], x, glassY, 1, 1, rl.White)
		}
		if g.Twice {
			for k := range 2 {
				cx := x - 9 + 18*float32(k)
				box(cx-8, glassY+18, 16, 18, ink)
				h.costSign("cast", false, cx, glassY+20, rl.White)
			}
		}
	}
}

// borrowedGlass is the picture of the glass, once a picture of the scene was drawn.
func (h *hud) borrowedGlass() *figure {
	if v := jarSeen.view; v != nil {
		return v.figures["borrowed"]
	}
	return nil
}

// lid is a small lid of a jar.
func (h *hud) lid(x, y float32, c rl.Color) {
	box(x-16, y-4, 32, 12, ink)
	box(x-8, y-10, 16, 8, ink)
	box(x-14, y-2, 28, 8, c)
	box(x-6, y-8, 12, 6, c)
}

// nearlySigns are the times of Nearly and his flying jar.
func (h *hud) nearlySigns(n *core.Nearly) {
	switch {
	case n.Cough > 0:
		h.timeLeft(jarBesideX, 104, float32(n.Cough)/float32(core.CoughStops), rl.Color{R: 140, G: 200, B: 184, A: 255})
	case n.Open > 0:
		h.timeLeft(jarBesideX, 104, float32(n.Open)/float32(core.BreathOpen), gold)
	case n.Breath > 0:
		h.timeLeft(jarBesideX, 104, float32(n.Breath)/float32(core.BreathTakes), rl.Color{R: 124, G: 184, B: 244, A: 255})
		if n.Tried { // costly hits make him cough
			for i := range core.BreathHits {
				x := float32(jarBesideX - 20 + 28*i)
				box(x-2, 118, 16, 16, ink)
				c := hollow
				if i < n.Hits {
					c = gold
				}
				box(x, 120, 12, 12, c)
			}
		}
	}
	if n.Shut > 0 { // his door, the basic attack does half
		h.timeLeft(jarBesideX, 150, float32(n.Shut)/float32(core.DoorShuts), rl.Color{R: 176, G: 128, B: 80, A: 255})
	}
	if v := jarSeen.view; n.Flying > 0 && v != nil {
		if fig := v.figures["hushjar"]; fig != nil {
			q := 1 - float32(n.Flying)/float32(core.JarFlies)
			x := foeX - 50 + (heroX+40-foeX+50)*q
			y := 210 + 30*q - 110*4*q*(1-q)
			h.shine(x, y-20, 80, 80, with(gold, 0.4+0.3*pulse(3)))
			drawSized(fig.base, fig.anim("idle")[0], round(x), round(y), 1, 1, rl.White)
		}
	}
}

// throngBars are the four bars of Rush Hour, which all load at the same time.
func (h *hud) throngBars(t *core.Throng) {
	for i, bar := range t.Bars {
		x, y := float32(throngX), float32(8+11*i)
		box(x-2, y-2, 100, 10, ink)
		box(x, y, 96, 6, hollow)
		box(x, y, 2*round(48*bar.Progress()), 6, amber)
	}
}
