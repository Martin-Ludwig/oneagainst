package main

import (
	"slices"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "title" looks. Its rules lie in core/titles.go.

const (
	sashFoot  = 322                    // on the floor between the two sides
	sashAside = 86                     // from the middle of whoever wears it
	sashStep  = 32                     // between the sashes that the Duke still has, one above the other
	givingOne = 600 * time.Millisecond // a sash flies over to the heroes
)

// sashes are the pictures of the titles.
var sashes = map[core.Sash]string{
	core.SashUnmoved: "unmoved", core.SashServed: "served", core.SashPunctual: "punctual", core.SashWellFed: "wellfed",
}

// dukeHas are the beginnings of the animations of the Duke, by how many sashes he has.
var dukeHas = [...]string{"none", "one", "two"}

// What the last picture showed of the Duke, to see the moment in which he loses a sash.
var dukeWore struct {
	duke *core.Bodkin
	had  []core.Sash
	lost core.Sash
	at   float64
}

func init() {
	show(func(t *core.Titles, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) {
			h.sash(view, t.Worn, heroX+sashAside, sashFoot)
			h.sash(view, t.Foe, foeX-sashAside, sashFoot)
			if r.Intro > 0 && t.Foe != core.NoSash && h.hush < core.NoNames { // above its name
				top := max(view.dial().top-46, 43)
				h.text(t.Foe.String(), foeX, top-22, 2, 0.5, with(gold, smooth(float32(r.Intro)/float32(400*time.Millisecond))))
			}
		}}
	})
	show(func(b *core.Bodkin, r *core.Run) display {
		now := rl.GetTime()
		if dukeWore.duke != b {
			dukeWore.duke, dukeWore.had, dukeWore.at = b, b.Wears, -10
		}
		if len(b.Wears) < len(dukeWore.had) { // he loses the first ones first
			dukeWore.lost, dukeWore.at = dukeWore.had[len(dukeWore.had)-len(b.Wears)-1], now
		}
		dukeWore.had = b.Wears
		since := now - dukeWore.at

		d := display{draw: func(h *hud, view *scene) {
			dressed(view.figures["dukebodkin"])
			for i, s := range b.Wears {
				h.sash(view, s, foeX-sashAside, sashFoot-sashStep*float32(len(b.Wears)-1-i))
			}
			if since < givingOne.Seconds() {
				k := smooth(float32(since / givingOne.Seconds()))
				from, to := float32(foeX-sashAside), float32(heroX+sashAside)
				h.sash(view, dukeWore.lost, from+(to-from)*k, sashFoot-120*(1-(2*k-1)*(2*k-1)))
			}
		}}
		switch m := r.Enemy.Bar.Move; {
		case since < givingOne.Seconds() && r.Enemy.Alive():
			d.pose, d.firm = still("gives", int(since/givingOne.Seconds()*4)), true
		case len(b.Wears) >= len(dukeHas):
		case r.Enemy.Last.Move != nil && r.Enemy.Last.Move.Big && r.Enemy.Last.Age < 700*time.Millisecond, m != nil && m.Big:
			d.pose = dukeHas[len(b.Wears)] + "_big"
		default:
			d.pose = dukeHas[len(b.Wears)]
		}
		return d
	})
	show(func(p *core.Pinking, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) { h.pinked(p, r) }}
		switch {
		case p.Snaps > 0:
			d.pose, d.firm = "misses", true
		case p.Aim > 0:
			d.pose, d.firm = "cuts", true
		}
		return d
	})

	gate := scenery{
		layers: "pins", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}},
		},
		night:  rl.Color{R: 64, G: 52, B: 104, A: 255},
		rays:   [2]float32{0.3, 0.45},
		fars:   []string{"dark"}, // afterwards
		flower: "dandelion", petals: [2]rl.Color{{R: 255, G: 240, B: 208, A: 255}, {R: 200, G: 72, B: 96, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		stands: pinsStands,
		drift:  drift{dims: rl.Color{R: 188, G: 172, B: 212, A: 255}},                                           // the back stairs
		air:    []weather{{count: 8, vx: -3, vy: -5, size: 3, color: rl.Color{R: 255, G: 224, B: 168, A: 255}}}, // specks in the candlelight
	}
	hall := gate
	hall.layers, hall.stands = "ribbons", ribbonsStands
	hall.petals = [2]rl.Color{{R: 255, G: 232, B: 240, A: 255}, {R: 88, G: 176, B: 168, A: 255}}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Pincushion Gate": gate, "The Ribbon Room": hall},
		looks: map[string]look{
			"Needle Guard": white("needleguard"), "Needle the Second": white("needleguard_big"),
			"Hook and Eye": white("hookandeye"), "Oldest Couple": white("hookandeye_big"),
			"Ribbon": white("ribbonfoe"), "Deepest Bow": white("ribbonfoe_big"),
			"Strictest Tape": {"tapemeasure", rl.Color{R: 255, G: 190, B: 190, A: 255}},
			"Duke Bodkin":    white("dukebodkin"), "Madam Pinking": white("madampinking"),
		},
		figures: map[string][]string{"Duke Bodkin": {"title_sash"}, "Madam Pinking": {"title_sash"}},
		rings:   map[string]float32{"dukebodkin": 110, "madampinking": 110},
		icons: map[string]string{
			"bodkin_prick": "basic_jab", "bodkin_family_business": "basic_heavy",
			"pinking_snippet": "basic_jab", "pinking_cut_it_off": "ribbons_shears",
		},
		steps: []mapStep{{"stove", "tea_is_at_four", "map_stove_4"}, {"stove", "the_tea", "map_stove_4_dark"}},
	}.join()
}

// dressed gives the Duke the names under which the scene finds his animations with fewer
// sashes, and those of the four pictures in which he hands one over.
func dressed(fig *figure) {
	if fig == nil || fig.anims["two"] != nil {
		return
	}
	stills(fig, "gives")
	for _, has := range slices.Clone(dukeHas[:]) {
		for alias, anim := range map[string]string{
			"": "idle", "_wind": "wind", "_slash": "slash", "_hurt": "hurt",
			"_big": "idle", "_big_wind": "raise", "_big_slash": "final", "_big_hurt": "hurt",
		} {
			fig.anims[has+alias] = fig.anims[has+"_"+anim]
		}
	}
}

// sash draws a title with its foot at x, y.
func (h *hud) sash(view *scene, s core.Sash, x, y float32) {
	fig := view.figures["title_sash"]
	if fig == nil || s == core.NoSash || h.greeting {
		return
	}
	drawFrame(fig.base, fig.anim(sashes[s])[0], round(x), round(y), rl.White)
}

// pinked lays the scissors on the button that she aims at, and pinks the edge of every button
// whose skill she has cut short: half a clock says that it loads in half the time.
func (h *hud) pinked(p *core.Pinking, r *core.Run) {
	for i := 1; i < len(p.Cut) && i <= r.Skills; i++ { // the first chain has no button
		if !p.Cut[i] && p.Aim != i {
			continue
		}
		b := r.Buttons[i-1]
		x, y, w := float32(b.Area.X), float32(b.Area.Y), float32(b.Area.W)
		if p.Cut[i] {
			for k := float32(0); k+12 <= w; k += 12 {
				for n := range 4 {
					in := float32(n)
					box(x+k+2*in, y-6+2*in, 12-4*in, 2, ivory)
				}
			}
			box(x, y-8, w, 2, ink)
		}
		if p.Aim == i {
			cy := y + 8 - 4*pulse(4) // on the upper edge of the button
			h.shine(x+w/2, cy, 90, 90, with(gold, 0.4+0.4*pulse(4)))
			was := h.costume
			h.costume = "ribbons_shears"
			h.picture(r.Hero.Chains[i].Skill, 0, x+w/2, cy, 40, rl.White)
			h.costume = was
		}
	}
}
