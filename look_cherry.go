package main

import (
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "cherry" looks. Its rules lie in core/cherry.go.

const (
	starFlash = 450 * time.Millisecond // how long it shines that a star is used up or back
	writes    = 900 * time.Millisecond // how long the paper shows that a line was smudged or is dry

	linesX, linesY = 92, 32 // the three lines, at the top beside the way out
	linesApart     = 50

	aboveX, aboveY = 540, 60 // over the boss, between the name of its move and the pause
)

// cherrySeen is what the last pictures showed, for what lasts a moment.
var cherrySeen struct {
	view    *scene
	stars   map[*core.FirstTime][]starred
	rule    *core.FirstRule
	dry     int
	wet     bool
	smudged float64 // when that happened, in seconds
	dried   float64
}

// starred is the star of a button, and since when it is so.
type starred struct {
	lit bool
	at  float64
}

// ago is how long something is over, in seconds since the start of the program.
func ago(at float64) time.Duration { return time.Duration((rl.GetTime() - at) * float64(time.Second)) }

// newStars draws a star on every button whose skill does everything twice, and a dark one where
// it is used up.
func (h *hud) newStars(f *core.FirstTime, r *core.Run) {
	was := cherrySeen.stars[f]
	if len(was) != len(f.Stars) {
		was = make([]starred, len(f.Stars))
		for i, lit := range f.Stars {
			was[i] = starred{lit: lit, at: -1}
		}
		cherrySeen.stars = map[*core.FirstTime][]starred{f: was}
	}
	if h.closed || r.Skills == 0 {
		return
	}
	for i, lit := range f.Stars {
		if i == 0 || !lit && r.Hero.Chains[i].Next().Energy >= 0 { // that never has one
			continue
		}
		if was[i].lit != lit {
			was[i] = starred{lit, rl.GetTime()}
		}
		x, y := skillX[r.Hero.Place(i)], float32(skillY-skillSize/2-2)
		since, star, z := ago(was[i].at), "used", float32(1)
		if lit {
			star, z = "idle", 2
			h.shine(x, y, 70, 70, with(gold, 0.35+0.25*pulse(1.5)))
		}
		if since < starFlash {
			q := 1 - float32(since)/float32(starFlash)
			h.shine(x, y, 200, 200, with(gold, q))
		}
		trifle("fresh", star, x, y, z, rl.White)
	}
}

// ruleLines are the three lines of the First Rule as small papers: a wet one has a drop, its
// time and a stroke for every press that has smudged it, a dry one is white and holds.
func (h *hud) ruleLines(f *core.FirstRule) {
	if h.greeting {
		return
	}
	for i := range core.RuleLines {
		x, y := float32(linesX+linesApart*i), float32(linesY)
		wet, dry := i == f.Dry && f.Wet > 0, i < f.Dry
		paper, sign := rl.Color{R: 96, G: 90, B: 112, A: 150}, with(ink, 0.45)
		switch {
		case dry:
			paper, sign = rl.Color{R: 255, G: 248, B: 228, A: 255}, ink
		case wet:
			paper, sign = rl.Color{R: 168, G: 208, B: 236, A: 255}, rl.Color{R: 40, G: 84, B: 144, A: 255}
			h.shine(x, y, 100, 90, with(rl.Color{R: 120, G: 190, B: 255, A: 255}, 0.4+0.3*pulse(2)))
		}
		if dry && i == f.Dry-1 && ago(cherrySeen.dried) < writes {
			h.shine(x, y, 120, 110, with(gold, 1-float32(ago(cherrySeen.dried))/float32(writes)))
		}
		box(x-20, y-18, 40, 36, with(ink, float32(paper.A)/255))
		box(x-18, y-16, 36, 32, paper)
		switch i {
		case core.LineFreeMoves:
			h.mark("swords", x, y+9, 1, solid, sign)
		case core.LineCostlyMoves: // the crystal that a move costs
			diamond(x, y, 12, sign)
			diamond(x, y, 8, rl.ColorLerp(force, paper, 1-float32(sign.A)/255))
		case core.LineHeals:
			box(x-10, y-3, 20, 6, sign)
			box(x-3, y-10, 6, 20, sign)
		}
		if !wet {
			continue
		}
		for n := range f.Smears {
			box(x-14, y-6+12*float32(n), 28, 4, ink)
		}
		trifle("rowsign", "idle", x+16, y-10, 1, rl.White)
		left := float32(f.Wet) / float32(core.LineWet)
		box(x-20, y+20, 40, 10, ink)
		box(x-18, y+22, 36, 6, hollow)
		box(x-18, y+22, 2*round(18*left), 6, rl.Color{R: 120, G: 190, B: 255, A: 255})
	}
}

// cherryFoe lets what stands on the paper stay there, whatever happens to it.
func cherryFoe(prefix string) {
	if v := cherrySeen.view; v != nil && v.foe.fig != nil {
		arrayed(v.foe.fig, prefix)
	}
}

func cherryRules() {
	show(func(f *core.FirstTime, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) { cherrySeen.view = view; h.newStars(f, r) }}
	})
	show(func(f *core.FirstRule, r *core.Run) display {
		s, wet := &cherrySeen, f.Wet > 0
		switch {
		case s.rule != f:
			s.rule, s.smudged, s.dried = f, -10, -10
		case s.dry != f.Dry:
			s.dried = rl.GetTime()
		case s.wet && !wet:
			s.smudged = rl.GetTime()
		}
		s.dry, s.wet = f.Dry, wet
		prefix := ""
		if f.Dry > 0 {
			prefix = "r" + strconv.Itoa(f.Dry) + "_"
		}
		d := display{below: func(*hud) { cherryFoe(prefix) }, draw: func(h *hud, _ *scene) { h.ruleLines(f) }}
		if f.Dry > 0 {
			d.down = prefix + "down"
		}
		if !r.Enemy.LoadsBig() { // that one stays to be seen
			switch line := strconv.Itoa(f.Dry + 1); {
			case wet:
				d.pose = "w" + line
			case ago(s.smudged) < writes && f.Dry < core.RuleLines:
				d.pose = "s" + line
			}
		}
		return d
	})
	show(func(c *core.TheCrowd, r *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) {
			switch {
			case h.greeting:
			case c.Hoarse > 0:
				h.timeLeft(aboveX, aboveY, float32(c.Hoarse)/float32(core.HoarseFor), gold)
			case c.Cheers() == core.CheersHeroes: // whoever is cheered is faster
				h.status(core.Haste, heroX-66, 300, 32, rl.White)
			case c.Cheers() == core.CheersFoe:
				h.status(core.Haste, foeX+66, 300, 32, rl.White)
			}
		}}
		switch {
		case c.Hoarse > 0:
			d.pose, d.firm = "hoarse", true
		case r.Enemy.LoadsBig():
		case c.Cheers() == core.CheersHeroes:
			d.pose = "here"
		case c.Cheers() == core.CheersFoe:
			d.pose = "there"
		}
		return d
	})
	show(func(a *core.AuntieAgain, r *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) {
			if !h.greeting { // until she has forgotten everything and all stars are back
				trifle("fresh", "idle", aboveX-54, aboveY+4, 1, rl.White)
				h.timeLeft(aboveX, aboveY, float32(a.Forgets.Clock)/float32(a.Forgets.Every), gold)
			}
		}}
		switch {
		case a.Stopped: // she only stands in the way
			d.pose, d.firm = "still", true
		case a.Forgets.Clock < writes && r.Time > 2*writes && !r.Enemy.LoadsBig():
			d.pose = "forgets"
		}
		return d
	})
}

func init() {
	cherryRules()
	village := scenery{
		layers: "villagebefore", stands: villagebeforeStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 248, B: 232, A: 255}, {R: 255, G: 250, B: 236, A: 255}},
		},
		night:  rl.Color{R: 88, G: 104, B: 152, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "dandelion", petals: [2]rl.Color{{R: 255, G: 240, B: 244, A: 255}, {R: 240, G: 160, B: 184, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 200, A: 255}, soul: rl.Color{R: 255, G: 250, B: 232, A: 255},
		air: []weather{{count: 14, vx: -5, vy: 3, size: 4, color: rl.Color{R: 255, G: 232, B: 240, A: 255}, flicker: 1}}, // blossom in the morning
	}
	row := village
	row.layers, row.stands = "firstrow", firstrowStands
	ring := village
	ring.layers, ring.stands = "notmet", notmetStands

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Village Before": village, "The First Row": row, "The Chalk Ring": ring},
		looks: map[string]look{
			"Bunting": white("bunting"), "Longest Bunting": white("bunting_big"),
			"Rolling Pin": white("rollingpin"), "Straightest Line": white("chalk_big"),
			"Bench": white("bench_foe"), "Front Bench": white("bench_big"),
			"Cheer": white("cheer"), "Hoarsest Cheer": white("cheer_big"),
			"The First Rule": white("firstrule"), "The Crowd": white("thecrowd"),
		},
		rings: map[string]float32{"firstrule": 118, "thecrowd": 130},
		icons: map[string]string{
			"first_rule_point_one": "basic_jab", "first_rule_final_word": "villagebefore_pin",
			"the_crowd_boo": "basic_jab", "the_crowd_forty_hands": "firstrow_hats",
			"auntie_once_again_splish_again": "basic_jab", "auntie_once_again_have_we_met": "backmeadow_tea",
		},
		steps:   []mapStep{{"littledoor", "never_a_case_one", "map_littledoor_3"}},
		planets: []mapStep{{"littledoor", "never_a_case_one", "littledoor_3"}},
	}.join()
}
