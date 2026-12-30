package main

import (
	"strings"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "broom" looks. Its rules lie in core/broom.go.

const (
	sweepBarX, sweepBarY = 578, 64 // the time until the next sweep, in the air right of the handle, below the pause
	sweepBarW            = 80
	shadowX, shadowY     = 320, groundY + 4 // the shadow, on the floor between the two sides
	riderX, riderY       = 560, groundY - 22
	swingStep            = 130 * time.Millisecond // a picture of the swing
	gustSpeed            = 700                    // of the wind over the floor, in pixels each second
)

// broomMoves are the animations that the broom has with bent bristles as well.
var broomMoves = [...]string{"idle", "wind", "slash", "raise", "final", "hurt"}

// What the last pictures showed: how long the wait for a sweep began with, and the splinter
// that is getting up.
var (
	sweepWas struct {
		of    *core.Broom
		left  time.Duration
		whole time.Duration
	}
	// The shadow and the rider are drawn behind the fighters, where there is no scene.
	shadowFig, riderFig *figure
	riderNow            time.Duration
	splinterWas         struct {
		fig   *figure
		whole time.Duration
	}
)

func init() {
	show(func(t *core.Broom, r *core.Run) display {
		if sweepWas.of != t || t.Left > sweepWas.left {
			sweepWas.of, sweepWas.whole = t, t.Left
		}
		sweepWas.left = t.Left
		whole := sweepWas.whole
		won := r.Outcome == core.Won
		bent := ""
		if t.Bent > 0 {
			bent = "b" + string(rune('0'+min(t.Bent, 2))) + "_"
		}
		// What is shown while the rule runs, not before it or after it.
		on := func(h *hud) bool { return r.Outcome == core.Fighting && !h.greeting && r.Enemy.Alive() }
		d := display{far: "fenna", below: func(h *hud) {
			if on(h) {
				rider()
				sweepShadow(t)
			}
		}, draw: func(h *hud, view *scene) {
			shadowFig, riderFig, riderNow = view.figures["broom_shadow"], view.figures["tall_hopper"], view.now
			if fig := view.foe.fig; fig != nil {
				broomShape(fig, bent, t.Skips > 0, won)
			}
			if on(h) {
				h.sweepTime(t, whole)
				h.gust(t)
			}
		}}
		switch {
		case won:
			d.far = "night"
		case t.Kneels:
			d.far = "kneel"
		}
		if !won && t.Sweeping() { // it swings, whatever else it does
			d.pose, d.firm = still(bent+"final", min(int(t.Swept/swingStep), 3)), true
		}
		return d
	})
	// A splinter lies flat until it gets up, as it comes into the ring.
	show(func(_ *core.Knot, r *core.Run) display {
		if !strings.HasSuffix(r.Enemy.Name, "Splinter") {
			return display{}
		}
		d := display{draw: func(_ *hud, view *scene) {
			if fig := view.foe.fig; fig != nil {
				stills(fig, "rises")
				splinterWas.fig = fig
			}
		}}
		if fig := splinterWas.fig; r.Intro > 0 && fig != nil && len(fig.anims["rises"]) > 0 {
			splinterWas.whole = max(splinterWas.whole, r.Intro)
			n := len(fig.anims["rises"])
			share := 1 - float32(r.Intro)/float32(splinterWas.whole)
			d.pose, d.firm = still("rises", min(int(share*1.4*float32(n)), n-1)), true
		}
		return d
	})

	boards := scenery{
		layers: "floor", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 208, A: 255}, {R: 255, G: 236, B: 214, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.35, 0.5},
		fars:   []string{"fenna", "kneel", "night"}, // she sweeps, she kneels, and afterwards
		flower: "dandelion", petals: [2]rl.Color{{R: 244, G: 236, B: 224, A: 255}, {R: 168, G: 140, B: 128, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 196, A: 255}, soul: rl.Color{R: 255, G: 244, B: 220, A: 255},
		stands: floorStands,
		air:    []weather{{count: 12, vx: -5, vy: 3, size: 3, color: rl.Color{R: 220, G: 212, B: 228, A: 255}}}, // dust
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Long Floor": boards},
		looks: map[string]look{
			"Splinter": white("splinter"), "Tallest Splinter": white("splinter_big"),
			"Fastest Bunny": white("dustbunny_big"),
			"The Broom":     white("thebroom"),
		},
		// The shadow of the broom, and the little Hopper who rides on its handle.
		figures: map[string][]string{"The Broom": {"broom_shadow", "tall_hopper"}},
		rings:   map[string]float32{"thebroom": 130},
		icons:   map[string]string{"broom_stray_bristle": "basic_jab", "broom_dust_storm": "floor_gust"},
		steps:   []mapStep{{"oldsun", "were_down_here", "map_oldsun_2"}},
		planets: []mapStep{{"oldsun", "were_down_here", "oldsun_2"}},
	}.join()
}

// broomShape shows the broom with as many bent bristles as it has. It stands still while the
// next sweep will fall out, and topples over like a tree at the end.
func broomShape(fig *figure, bent string, rests, won bool) {
	stills(fig, "final", "b1_final", "b2_final")
	for _, name := range broomMoves {
		worn(fig, bent != "" || rests && name == "idle", broomPictures(fig, bent, name, rests), name)
	}
	worn(fig, won, fig.anims["falls"], "down")
}

// broomPictures are those of one animation. There is no picture of the broom resting with
// bent bristles, so it holds its first one still.
func broomPictures(fig *figure, bent, name string, rests bool) []frame {
	switch {
	case !rests || name != "idle":
		return fig.anims[bent+name]
	case bent == "":
		return fig.anims["rests"]
	}
	return fig.anims[bent+"idle"][:1]
}

// sweepShadow is the shadow over the ring, darker and wider with every stage.
func sweepShadow(t *core.Broom) {
	if n, fig := t.Shadow(), shadowFig; n > 0 && fig != nil {
		for range 2 { // once is too faint on the dark boards
			drawFrame(fig.base, fig.anim([...]string{"far", "near", "here"}[n-1])[0], shadowX, shadowY, rl.White)
		}
	}
}

// rider is the little Hopper behind the broom, who holds on to a handle of his own.
func rider() {
	if fig := riderFig; fig != nil {
		drawFrame(fig.base, loop(fig.anim("rides"), riderNow, swingStep), riderX, riderY, rl.White)
	}
}

// sweepTime is the bar that runs down until the broom sweeps, with a small broom in front. It
// turns violet with the shadow, gold as long as a costly hit bends a bristle, and it is
// crossed out while the next sweep falls out.
func (h *hud) sweepTime(t *core.Broom, whole time.Duration) {
	c, brush := ivory, rl.Color{R: 216, G: 176, B: 88, A: 255}
	switch {
	case t.Skips > 0:
		c, brush = rl.Color{R: 112, G: 128, B: 140, A: 255}, rl.Color{R: 132, G: 128, B: 140, A: 255}
	case t.Ripe():
		c = rl.ColorLerp(gold, rl.White, pulse(4))
		h.shine(sweepBarX, sweepBarY+4, 170, 70, with(gold, 0.5+0.4*pulse(4)))
		h.shine(foeX-10, groundY-44, 220, 120, with(gold, 0.3+0.4*pulse(4)))
		box(sweepBarX-sweepBarW/2-6, sweepBarY-6, sweepBarW+12, 20, c)
	case t.Shadow() > 0:
		c = rl.Color{R: 176, G: 136, B: 244, A: 255}
	}
	timeBar(sweepBarX, sweepBarY, sweepBarW, float32(t.Left)/float32(max(whole, 1)), c)
	x, y := float32(sweepBarX-sweepBarW/2-22), float32(sweepBarY-14)
	box(x+6, y-2, 8, 18, ink)
	box(x+8, y, 4, 14, rl.Color{R: 120, G: 200, B: 208, A: 255})
	box(x-2, y+12, 24, 18, ink)
	box(x, y+14, 20, 4, brush)
	for n := range 5 {
		i := float32(n)
		box(x+4*i, y+18, 2, 10, brush)
	}
	if t.Skips > 0 {
		for n := range 10 {
			i := float32(n)
			for _, at := range [...]float32{2 * i, 18 - 2*i} {
				box(x+at-2, y+8+2*i-2, 8, 8, ink)
			}
		}
		for n := range 10 {
			i := float32(n)
			for _, at := range [...]float32{2 * i, 18 - 2*i} {
				box(x+at, y+8+2*i, 4, 4, rl.Color{R: 240, G: 96, B: 96, A: 255})
			}
		}
	}
	if t.Ripe() { // two arrows onto the bristles
		drop := 2 * round(3*pulse(4))
		for _, at := range [...]float32{foeX - 70, foeX + 40} {
			downArrow(at, groundY-170+drop, c)
		}
	}
}

// downArrow points down at x, y, which is its upper edge.
func downArrow(x, y float32, c rl.Color) {
	box(x-8, y-2, 16, 18, ink)
	box(x-6, y, 12, 16, c)
	for n := range 8 {
		i := float32(n)
		box(x-16+2*i, y+14+2*i, 32-4*i, 4, ink)
		box(x-14+2*i, y+14+2*i, 28-4*i, 2, c)
	}
}

// gust is the wind of a sweep, streaks that run from the broom over the floor to the heroes.
func (h *hud) gust(t *core.Broom) {
	if !t.Sweeping() {
		return
	}
	run := float32(t.Swept.Seconds()) * gustSpeed
	for i := range 9 {
		k := float32(i)
		x := 2 * round((foeX-40-run+37*float32(i%4))/2)
		y := groundY - 92 + 12*k
		w := float32(48 + 16*(i%3))
		box(x-2, y-2, w+4, 8, with(ink, 0.6))
		box(x, y, w, 4, rl.White)
	}
}
