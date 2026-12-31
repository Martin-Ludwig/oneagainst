package main

import (
	"slices"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "ladle" looks. Its rules lie in core/stars.go.

func init() {
	starRules()
	deck := scenery{
		layers: "queueup", stands: queueupStands,
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 222, A: 255}},
		},
		night:  rl.Color{R: 80, G: 84, B: 128, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "white", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 168, G: 164, B: 148, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 216, A: 255}, soul: rl.Color{R: 255, G: 250, B: 232, A: 255},
		air: []weather{{count: 10, vx: -5, vy: -3, size: 3, color: rl.Color{R: 255, G: 252, B: 236, A: 255}, flicker: 0.8}}, // steam of the soup
	}

	figure := func(name string) look { return look{name, rl.White} }
	before := onMaps["sevencourses"] // the roadside of the first course stays
	actLook{
		places: map[string]scenery{"The Soup Queue": deck},
		looks: map[string]look{
			"Second Spoon": figure("secondspoon"), "Luckiest Spoon": figure("secondspoon_big"),
			"Bread Heel": figure("breadheel"), "Hardest Heel": figure("breadheel_big"),
			"The Critic": figure("thecritic"),
		},
		icons: map[string]string{"the_critic_sniff": "queueup_pot", "the_critic_bad_review": "queueup_review"},
		onMap: map[string]func(*hud, *core.Profile){"sevencourses": func(h *hud, p *core.Profile) {
			if before != nil {
				before(h, p)
			}
			queueRoadside(p)
		}},
		steps:   []mapStep{{"sevencourses", "nobody_asked_for_mine", "map_sevencourses_2"}},
		planets: []mapStep{{"sevencourses", "nobody_asked_for_mine", "sevencourses_2"}},
	}.join()
}

// queueRoadside is the chair in the middle of the queue, once the queue has formed.
func queueRoadside(p *core.Profile) {
	for i := range core.Worlds {
		w := &core.Worlds[i]
		if w.ID == "sevencourses" && slices.ContainsFunc(p.Areas(w), func(a core.Area) bool { return a.ID == "queueup" }) {
			trifle("thirdchair", "idle", 622, 316, 0.5, rl.White)
		}
	}
}

const (
	bowlX, bowlY = 320, 238 // on the deck between the two sides, at the back
	starsX       = 300      // in the middle: over the foe there is the hat of the Critic
	starsY       = 20
	starsFall    = 700 * time.Millisecond
	dropsFor     = 500 * time.Millisecond  // the notebook on its way down
	writesAhead  = 1500 * time.Millisecond // he writes before the review takes a star
)

// ladleSeen is what the last pictures showed.
var ladleSeen struct {
	view   *scene // for the figure of the boss
	stars  *core.Stars
	n      int
	fell   int     // stars that were full before some fell
	fallen float64 // when they fell
}

func starRules() {
	show(func(s *core.Stars, r *core.Run) display {
		seen := &ladleSeen
		if seen.stars != s {
			seen.stars, seen.n, seen.fallen = s, s.N, -10
		} else if seen.n != s.N {
			if s.N < seen.n {
				seen.fell, seen.fallen = seen.n, rl.GetTime()
			}
			seen.n = s.N
		}
		return display{below: func(*hud) {
			if r.Area.ID == "queueup" {
				bigBowl(rl.GetTime())
			}
		}, draw: func(h *hud, _ *scene) { h.fiveStars(s) }}
	})
	show(func(c *core.Critic, r *core.Run) display {
		d := display{
			below: func(*hud) {
				if v := ladleSeen.view; v != nil && v.foe.fig != nil {
					stills(v.foe.fig, "drops", "writes")
				}
			},
			draw: func(h *hud, view *scene) {
				ladleSeen.view = view
				h.review(c, r)
			},
		}
		switch left := core.CriticEvery - c.Review; {
		case ladleSeen.view == nil:
		case c.Notes > 0: // the notebook is down and he takes more
			since := core.NoteLies - time.Duration(c.Notes)
			d.pose, d.firm = once("thecritic", "drops", since.Seconds(), dropsFor), true
		case left < writesAhead:
			d.pose = once("thecritic", "writes", (writesAhead - left).Seconds(), writesAhead)
		}
		return d
	})
}

// bigBowl is the little Hopper, third in line with a bowl that is larger than he is.
func bigBowl(now float64) {
	trifle("bigbowl", "idle", bowlX, bowlY, 0, rl.White) // only fetches the picture
	if t, ok := trifles["bigbowl"]; ok {
		at := time.Duration(now * float64(time.Second))
		drawSized(t, loop(atlas["bigbowl"]["idle"], at, 260*time.Millisecond), bowlX, bowlY, 1, 1, rl.White)
	}
}

// fiveStars are the marks at the top, between the two sides. At five they flash, what is lost drops off.
func (h *hud) fiveStars(s *core.Stars) {
	if h.greeting {
		return
	}
	box(starsX-64, starsY-14, 128, 28, with(ink, 0.6)) // the sail behind them is as light as they are
	five := s.N >= core.StarsMost
	if five {
		h.shine(starsX, starsY, 200, 60, with(gold, 0.5+0.4*pulse(1.5)))
	}
	q := float32(ago(ladleSeen.fallen)) / float32(starsFall)
	for i := range core.StarsMost {
		x := float32(starsX + 24*(i-core.StarsMost/2))
		anim := "idle"
		switch {
		case five:
			anim = "five"
		case i < s.N:
			anim = "full"
		}
		trifle("fivestars", anim, x, starsY, 1, rl.White)
		if q < 1 && i >= s.N && i < ladleSeen.fell {
			trifle("fivestars", "falls", x, starsY+2*round(20*q*q), 1, with(rl.White, 1-q*q))
		}
	}
}

// review is the time under the stars: until his next review takes one, or in gold as long as
// the notebook is down.
func (h *hud) review(c *core.Critic, r *core.Run) {
	rated := slices.ContainsFunc(r.Enemy.Tricks, func(t core.Trick) bool { _, ok := t.(*core.Stars); return ok })
	if h.greeting || !rated { // away from the queue there is nothing to take
		return
	}
	share, color := 1-float32(c.Review)/float32(core.CriticEvery), bad
	if c.Notes > 0 {
		share, color = float32(c.Notes)/float32(core.NoteLies), gold
	}
	h.timeLeft(starsX, starsY+16, share, color)
}
