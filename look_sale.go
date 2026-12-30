package main

import (
	"maps"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "sale" looks. Its rules lie in core/sale.go.

func init() {
	showSale()
	receipt := scenery{
		layers: "longreceipt", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 244, B: 222, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 240, G: 208, B: 112, A: 255}},
		bloom: rl.Color{R: 255, G: 248, B: 216, A: 255}, soul: rl.Color{R: 255, G: 252, B: 236, A: 255},
		stands: longreceiptStands, fars: []string{"torn"},
	}
	counting := receipt
	counting.layers, counting.stands, counting.fars = "counting", countingStands, []string{"ship"}
	counting.frees = "notforsale" // after the finale somebody has drawn a ship on the desk
	roof := receipt
	roof.layers, roof.stands, roof.fars = "notforsale", notforsaleStands, []string{"slid", "empty"}

	white := func(figure string) look { return look{figure, rl.White} }
	// The three things that may have been kept are one thing on the wall.
	kept := rl.Vector2{X: 176, Y: 236}
	actLook{
		places: map[string]scenery{
			"The Long Receipt": receipt, "The Counting House": counting, "The Auction": roof,
		},
		looks: map[string]look{
			"The Real Uncle Carat": white("real_carat"), "Late Fee": white("latefee"), "Latest Fee": white("latefee_big"),
			"Emptiest Gun": white("pricegun_big"), "The Exact Change": white("exactchange"), "Abacus": white("abacus"),
			"Surest Abacus": white("abacus_big"), "Longest Measure": {"tapemeasure", rl.Color{R: 255, G: 190, B: 190, A: 255}},
			"Grandmother Magpie": white("grandmother_magpie"),
		},
		rings: map[string]float32{"exactchange": 118},
		icons: map[string]string{
			"realcarat_not_short": "basic_jab", "realcarat_pay_up": "longreceipt_sticker",
			"change_one_coin": "basic_jab", "change_two_back": "counting_plate",
			"grandmother_teaspoon": "basic_jab", "grandmother_eleven_rings": "counting_gavel",
		},
		hangs: map[string]rl.Vector2{
			"kept_mitten": kept, "kept_spoon": kept, "kept_bell": kept,
			"cape_on_hook": {X: 36, Y: 232}, "blank_tag": {X: 88, Y: 232},
		},
		figures: map[string][]string{"Grandmother Magpie": {"gift"}},
		steps:   []mapStep{{"nestborough", "fourteen_presents", "map_nestborough_5"}},
	}.join()
}

// showSale says what the rules of the bosses look like. The price tags and the hat of the two
// places are drawn where they come from, and so is the knot.
func showSale() {
	showCarat()
	showChange()
	showGrandmother()
	// Every place of the act has the knot, so it can tell what the sky of the counting house is.
	ship := false
	show(func(_ *core.Knot, r *core.Run) display {
		d := display{draw: func(_ *hud, view *scene) {
			if r.Area.Set != nil && r.Area.ID == "counting" {
				ship = view.freed
			}
		}}
		if ship && r.Area.Set != nil && r.Area.ID == "counting" {
			d.far = "ship"
		}
		return d
	})
}

func showCarat() {
	show(func(c *core.RealCarat, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			if r.Outcome == core.Fighting && !h.greeting && r.Enemy.Alive() {
				h.shineOfRealCarat(c, view.dial())
			}
		}}
		switch {
		case c.Stumble > 0:
			d.pose = "trips"
		case c.Dull > 0:
			d.pose = "dull"
		case r.Enemy.HP*2 <= r.Enemy.MaxHP:
			d.pose = "proud"
		}
		return d
	})
}

// shineOfRealCarat shows a price tag for every one that he still has to lose, how long he
// stays dull and how long he stands after the dance step.
func (h *hud) shineOfRealCarat(c *core.RealCarat, d dial) {
	x, y := float32(betweenX), float32(betweenY)
	if c.Shines() {
		for i, at := range [...]rl.Vector2{{X: -44, Y: 14}, {X: 40, Y: -8}, {X: 30, Y: 40}} {
			glint(round(d.x+at.X), round(d.y+at.Y), 2*round(5*max(sin(float32(rl.GetTime())*4+2*float32(i)), 0)))
		}
		for i := range core.CaratNeeds {
			at := x + float32(34*i) - float32(17*(core.CaratNeeds-1))
			paper := rl.Color{R: 252, G: 236, B: 192, A: 255}
			if i < c.Tags { // that one he has lost
				paper = hollow
			}
			box(at-16, y-12, 32, 24, ink)
			box(at-14, y-10, 28, 20, paper)
			box(at-10, y-3, 6, 6, ink) // the hole for its string
		}
	} else {
		gauge(x, y, float32(c.Dull)/float32(core.CaratDull), locked)
	}
	if c.Stumble > 0 {
		h.timer(x, y+20, float32(c.Stumble)/float32(core.CaratStumble), gold)
	}
}

// The bars of the two towers lie across their feet, each on its own tower.
const towersY, towersApart = 272, 56

func showChange() {
	// struck remembers when the right tower has hit, which one sees from its bar running empty.
	var struck struct {
		of       *core.ExactChange
		progress float64
		at       time.Duration
	}
	const slashes = 400 * time.Millisecond
	show(func(x *core.ExactChange, r *core.Run) display {
		if struck.of != x {
			struck.of, struck.progress, struck.at = x, 0, -time.Hour
		}
		if now := x.Progress(); now != struck.progress {
			if now == 0 && struck.progress > 0.8 {
				struck.at = r.Time
			}
			struck.progress = now
		}
		d := display{draw: func(h *hud, _ *scene) {
			if r.Outcome == core.Fighting && !h.greeting && r.Enemy.Alive() {
				h.towers(x, &r.Enemy.Fighter)
			}
		}}
		switch {
		case x.Toppled > 0:
			d.pose = "knocked"
		case r.Time-struck.at < slashes:
			d.pose = "slash_right"
		case x.Progress() > 0.7:
			d.pose = "wind_right"
		}
		return d
	})
}

// towers shows how far each of the two is with its hit, a big one of the right tower in red.
// While both lie, the bars are grey and run out, and while nothing heals them, a coin between
// them is struck through.
func (h *hud) towers(x *core.ExactChange, e *core.Fighter) {
	left, big := float32(0), false
	if e.Bar.Move != nil {
		left, big = e.Bar.Progress(), e.Bar.Move.Big
	}
	for i, t := range [...]struct {
		share float32
		big   bool
	}{{left, big}, {float32(x.Progress()), x.BigNext()}} {
		at := float32(foeX - towersApart + 2*towersApart*i)
		c, tall := amber, float32(8)
		if t.big {
			c, tall = bad, 12
		}
		if x.Toppled > 0 {
			t.share, c = float32(x.Toppled)/float32(core.ChangeFalls), locked
		}
		box(at-34, towersY-tall/2-2, 68, tall+4, ink)
		box(at-32, towersY-tall/2, 64, tall, hollow)
		box(at-32, towersY-tall/2, 2*round(32*min(t.share, 1)), tall, c)
	}
	if x.Dry > 0 {
		const cx, cy = foeX + 1, towersY - 30
		diamond(cx, cy, 11, ink)
		diamond(cx, cy, 8, locked)
		rl.DrawLineEx(rl.Vector2{X: cx - 9, Y: cy + 9}, rl.Vector2{X: cx + 9, Y: cy - 9}, 4, bad)
		box(cx-12, cy+14, 24, 6, ink)
		box(cx-10, cy+16, 2*round(10*float32(x.Dry)/float32(core.ChangeDry)), 2, bad)
	}
}

func showGrandmother() {
	// seen remembers what she held, so that one sees what she takes and what comes back.
	var seen struct {
		of    *core.Grandmother
		held  []core.Status
		moved core.Status
		took  bool
		at    time.Duration
	}
	const flies = 700 * time.Millisecond
	show(func(g *core.Grandmother, r *core.Run) display {
		if seen.of != g {
			seen.of, seen.held, seen.at = g, nil, -time.Hour
		}
		if n, had := len(g.Held), len(seen.held); n > had {
			seen.moved, seen.took, seen.at = g.Held[n-1], true, r.Time
		} else if n < had && r.Enemy.Alive() {
			seen.moved, seen.took, seen.at = seen.held[had-1], false, r.Time
		}
		seen.held = append(seen.held[:0], g.Held...)
		since := r.Time - seen.at
		d := display{draw: func(h *hud, view *scene) {
			bareMagpie(view)
			if r.Outcome != core.Fighting || h.greeting || !r.Enemy.Alive() {
				return
			}
			h.gifts(g, view)
			if since < flies {
				q := smooth(float32(since) / float32(flies))
				if !seen.took {
					q = 1 - q
				}
				x, y := heroX+(foeX-heroX)*q, 190-70*sin(q*rl.Pi)
				h.shine(x, y, 100, 100, with(gold, 0.7))
				h.status(seen.moved, x, y, 40, rl.White)
			}
		}}
		if g.Part == 3 {
			d.far = "slid"
		}
		if g.Part == 3 || !r.Enemy.Alive() {
			d.form = "_bare"
		}
		switch {
		case g.Writing > 0:
			d.pose = "writes"
		case seen.took && since < flies:
			d.pose = "takes"
		}
		return d
	})
}

// bareMagpie makes the figure that she is at last: she has only a pencil left, and she is not
// knocked over but sits down and counts.
func bareMagpie(view *scene) {
	const name = "grandmother_magpie"
	of := view.figures[name]
	if of == nil || view.figures[name+"_bare"] != nil {
		return
	}
	anims := maps.Clone(of.anims)
	for anim, bare := range map[string]string{
		"idle": "idle", "wind": "wind", "slash": "slash", "raise": "raise", "final": "final", "hurt": "hurt",
		"draw": "wind", "stab": "slash", "gather": "raise", "cast": "raise",
	} {
		if a := of.anims[bare+"_bare"]; a != nil {
			anims[anim] = a
		}
	}
	anims["down"], anims["straight"] = of.anims["sits"], of.anims["counts"]
	view.figures[name+"_bare"] = &figure{base: of.base, light: of.light, anims: anims}
}

// gifts throws what the friends send in from the right, shows how long she writes it down and
// lets one more wait beside her.
func (h *hud) gifts(g *core.Grandmother, view *scene) {
	const lands = 500 * time.Millisecond
	fig := view.figures["gift"]
	if g.Writing > 0 {
		gauge(foeX, 50, float32(g.Writing)/float32(core.MagpieWrites), gold)
		if since := core.MagpieWrites - time.Duration(g.Writing); fig != nil && since < lands {
			q := float32(since) / float32(lands)
			drawFrame(fig.base, loop(fig.anim([...]string{"flies", "flies_2", "flies_3"}[int(q*6)%3]), view.now, 130*time.Millisecond),
				660+(500-660)*q, 210-90*sin(q*rl.Pi), rl.White)
		}
	}
	if g.Waiting && fig != nil {
		drawFrame(fig.base, fig.anim("idle")[0], 590, 120+2*round(2*sin(float32(rl.GetTime())*3)), rl.White)
	}
}
