package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "crank" looks. Its rules lie in core/crank.go.

const (
	bandX, bandY = 320, 314               // the rubber band, on the floor between the two sides
	bandAside    = 24                     // how far it leans to whoever it would snap at
	bandSnaps    = 500 * time.Millisecond // one sees it snap back
	bandJump     = 60                     // how far it flies meanwhile
	knotBarX     = foeX                   // the time of the Knot, in the air above it
	knotBarY     = 36
	coachLantern = foeX - 78              // at the left of the Sugar Coach
	clipFalls    = 900 * time.Millisecond // one sees a clip come off
	keyBreaks    = 600 * time.Millisecond
	knotLetsSeen = 600 * time.Millisecond
)

// crankMoves are the animations that Spare Key and the Sugar Coach have in another shape, and
// what stands in for them.
var crankMoves = [...][2]string{
	{"idle", "idle"}, {"wind", "wind"}, {"draw", "wind"}, {"slash", "slash"}, {"stab", "slash"},
	{"raise", "raise"}, {"gather", "raise"}, {"final", "final"}, {"cast", "final"}, {"hurt", "hurt"},
}

// What the last pictures showed, to see how long something has been so.
var (
	bandWas struct {
		yardMoment
		whole time.Duration
	}
	knotWas struct {
		of          *core.KnotOfBands
		thin        bool
		whole, open time.Duration
		let         float64
	}
	keyWas struct {
		of     *core.SpareKey
		whole  time.Duration
		broken float64
		had    bool
	}
	coachWas struct {
		of    *core.SugarCoach
		fig   *figure // of the clips, which are drawn behind the fighters
		now   time.Duration
		clips int
		fell  [4]float64
	}
)

func init() {
	show(func(t *core.Bands, r *core.Run) display {
		stretched := 0
		if t.Left > 0 {
			stretched = 1
		}
		since := bandWas.held(t, stretched)
		if stretched == 0 || t.Left > bandWas.whole {
			bandWas.whole = t.Left
		}
		whole := bandWas.whole
		return display{draw: func(h *hud, view *scene) {
			if r.Outcome != core.Won && !h.greeting {
				h.band(view, t, since, whole)
			}
		}}
	})
	show(func(k *core.KnotOfBands, r *core.Run) display {
		now := rl.GetTime()
		if knotWas.of != k {
			knotWas.of, knotWas.thin, knotWas.let = k, false, -10
		}
		if k.Thin > 0 && (!knotWas.thin || time.Duration(k.Thin) > knotWas.whole) {
			knotWas.whole = time.Duration(k.Thin)
		}
		if knotWas.thin && k.Thin == 0 && k.Open == 0 {
			knotWas.let = now
		}
		if time.Duration(k.Open) > knotWas.open {
			knotWas.open = time.Duration(k.Open)
		}
		knotWas.thin = k.Thin > 0
		won := r.Outcome == core.Won
		d := display{draw: func(h *hud, view *scene) {
			if fig := view.foe.fig; fig != nil {
				worn(fig, won, fig.anims["holds"], "down")
			}
			switch {
			case won || h.greeting:
			case k.Thin > 0:
				timeBar(knotBarX, knotBarY, 120, float32(k.Thin)/float32(knotWas.whole), gold)
			case k.Open > 0:
				timeBar(knotBarX, knotBarY, 120, float32(k.Open)/float32(knotWas.open), rl.Color{R: 120, G: 224, B: 196, A: 255})
			}
		}}
		switch {
		case won:
		case k.Open > 0:
			d.pose, d.firm = "opens", true
		case k.Thin > 0:
			d.pose, d.firm = "stretches", true
		case now-knotWas.let < knotLetsSeen.Seconds():
			d.pose, d.firm = "lets_go", true
		}
		return d
	})
	show(func(k *core.SpareKey, r *core.Run) display {
		now := rl.GetTime()
		if keyWas.of != k {
			keyWas.of, keyWas.had, keyWas.broken, keyWas.whole = k, k.Broken, -10, 0
		}
		if k.Broken && !keyWas.had {
			keyWas.had, keyWas.broken = true, now
		}
		turning, left := k.Turning(), k.Side.Left()
		if !turning {
			keyWas.whole = 0
		} else if left > keyWas.whole {
			keyWas.whole = left
		}
		form := ""
		switch k.Bit() {
		case core.Riva:
			form = "her_"
		case core.Nobody:
			form = "bare_"
		}
		won := r.Outcome == core.Won
		d := display{draw: func(h *hud, view *scene) {
			fig := view.foe.fig
			if fig == nil {
				return
			}
			stills(fig, "turns", "her_turns", "breaks")
			for _, m := range crankMoves {
				worn(fig, form != "", fig.anims[form+m[1]], m[0])
			}
			worn(fig, won, fig.anims["steps_aside"], "down")
		}}
		switch {
		case won:
			d.far = "crank" // it lies behind the keys
		case now-keyWas.broken < keyBreaks.Seconds():
			d.pose, d.firm = still("breaks", int((now-keyWas.broken)/keyBreaks.Seconds()*2)), true
		case turning:
			anim := form + "turns"
			share := 1 - float32(left)/float32(max(keyWas.whole, 1))
			d.pose = still(anim, min(int(share*float32(len(atlas["sparekey"][anim]))), len(atlas["sparekey"][anim])-1))
		}
		return d
	})
	show(func(c *core.SugarCoach, r *core.Run) display {
		now := rl.GetTime()
		if coachWas.of != c {
			coachWas.of, coachWas.clips, coachWas.fig = c, c.Clips, nil
			for i := range coachWas.fell {
				coachWas.fell[i] = -10
			}
		}
		for i := c.Clips; i < coachWas.clips && i < len(coachWas.fell); i++ {
			coachWas.fell[i] = now
		}
		coachWas.clips = c.Clips
		won := r.Outcome == core.Won
		d := display{draw: func(h *hud, view *scene) {
			if fig := view.foe.fig; fig != nil {
				for _, m := range crankMoves {
					shape := "gap_" + m[1]
					if c.Stands && (m[0] == "idle" || m[0] == "hurt") {
						shape = "stands"
					}
					worn(fig, c.Sweet || c.Stands, fig.anims[shape], m[0])
				}
				worn(fig, won, fig.anims["locked"], "down")
			}
			coachWas.fig, coachWas.now = view.figures["coach_clip"], view.now
		}, below: func(h *hud) {
			if !h.greeting {
				h.clips(c, won)
			}
		}}
		if won {
			d.far = "shut" // the small door
		}
		return d
	})

	bands := scenery{
		layers: "bands", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 208, A: 255}, {R: 255, G: 236, B: 214, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "floss", petals: [2]rl.Color{{R: 255, G: 232, B: 196, A: 255}, {R: 216, G: 120, B: 80, A: 255}},
		bloom: rl.Color{R: 255, G: 228, B: 184, A: 255}, soul: rl.Color{R: 255, G: 244, B: 220, A: 255},
		stands: bandsStands,
		air:    []weather{{count: 12, vx: -4, vy: 3, size: 3, color: rl.Color{R: 220, G: 196, B: 164, A: 255}}}, // dust of the drawer
	}
	keys := bands
	keys.layers, keys.stands, keys.flower = "keys", keysStands, "cog"
	keys.fars = []string{"crank"} // behind them lies the crank
	coach := bands
	coach.layers, coach.stands = "coach", coachStands
	coach.fars = []string{"shut"} // the small door

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Rubber Bands": bands, "Lost Keys": keys, "The Edge": coach},
		looks: map[string]look{
			"Battery": white("battery"), "Fullest Battery": white("battery_big"),
			"Dried Pen": white("driedpen"), "Final Line": white("driedpen_big"),
			"Old Manual": white("oldmanual"), "Thickest Manual": white("oldmanual_big"),
			"Rustiest Key":      white("masterkey_big"),
			"The Knot of Bands": white("knotofbands"), "Spare Key": white("sparekey"), "Sugar Coach": white("sugarcoach"),
		},
		figures: map[string][]string{"The Knot of Bands": {"ring_band"}, "Spare Key": {"ring_band"}, "Sugar Coach": {"ring_band", "coach_clip"}},
		rings:   map[string]float32{"knotofbands": 124, "sugarcoach": 116},
		icons: map[string]string{
			"knotofbands_twang": "basic_jab", "knotofbands_let_go": "bands_tangle",
			"sparekey_click": "basic_jab", "sparekey_wrong_lock": "keys_scratch",
			"sugarcoach_clatter": "basic_jab", "sugarcoach_shut_the_lid": "basic_guard",
		},
	}.join()
}

// timeBar is how long something still lasts.
func timeBar(x, y, w, share float32, c rl.Color) {
	box(x-w/2-2, y-2, w+4, 12, ink)
	box(x-w/2, y, w, 8, hollow)
	box(x-w/2, y, 2*round(w/2*min(share, 1)), 8, c)
}

// band is the rubber band at the ring. It leans to whoever was hit last and points at them,
// and while it is stretched a bar says how long that holds.
func (h *hud) band(view *scene, t *core.Bands, since, whole time.Duration) {
	fig := view.figures["ring_band"]
	if fig == nil {
		return
	}
	side := float32(1)
	if t.AtUs {
		side = -1
	}
	x := float32(bandX) + side*bandAside
	f := fig.anim("calm")[0]
	switch {
	case t.Snapped < bandSnaps:
		share := float32(t.Snapped) / float32(bandSnaps)
		f = at(fig.anim("snaps"), share)
		x += side * 2 * round(bandJump/2*smooth(2*share))
		h.shine(x+side*40, bandY-30, 110, 90, with(gold, 1-share))
	case t.Shakes():
		f = loop(fig.anim("trembles"), since, 60*time.Millisecond)
	case t.Left > 0:
		f = at(fig.anim("tight"), float32(since)/float32(300*time.Millisecond))
	}
	drawFrame(fig.base, f, x, bandY, rl.White)
	if t.Left == 0 {
		return
	}
	c := amber
	if t.Shakes() {
		c = rl.ColorLerp(amber, rl.White, pulse(5))
	}
	timeBar(x, bandY-64, 56, float32(t.Left)/float32(max(whole, 1)), c)
	for n := range 2 { // where it will go
		tip := x + side*float32(40+10*n)
		for i := range 4 {
			k := float32(i)
			box(tip-side*2*k-2, bandY-60-2*k-2, 4, 4*k+4, c)
		}
	}
}

// clips pull the Sugar Coach, two behind each other in two rows. One that is knocked off
// falls, and those that are left run free once she is stopped.
func (h *hud) clips(c *core.SugarCoach, won bool) {
	fig := coachWas.fig
	if fig == nil {
		return
	}
	now := rl.GetTime()
	// the back row first, the first to come off last
	for _, i := range [...]int{2, 0, 3, 1} {
		x, y := float32(coachLantern-32), float32(groundY)
		if i >= 2 {
			x -= 32
		}
		if i%2 == 0 { // the back row
			x, y = x+20, groundY-52
		}
		anim := "runs"
		switch {
		case i >= c.Clips:
			since := now - coachWas.fell[i]
			if since < clipFalls.Seconds() {
				drawFrame(fig.base, at(fig.anim("off"), float32(since/clipFalls.Seconds())), x, y, rl.White)
			}
			continue
		case won:
			anim = "free"
		case c.Stands:
			anim = "idle"
		}
		drawFrame(fig.base, loop(fig.anim(anim), coachWas.now+time.Duration(i)*130*time.Millisecond, 130*time.Millisecond), x, y, rl.White)
	}
}
