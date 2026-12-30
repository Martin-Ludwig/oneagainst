package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "minute" looks. Its rules lie in core/minute.go.

const (
	handX, handY = 354, 56 // on the wall between what is said and the foe
	handJumps    = 500 * time.Millisecond
	besideX      = 556 // beside the head of the boss, under the pause
)

// minuteSeen is what the last picture showed: the scene, for what has to change the foe before
// it is drawn, and how far the Millstone has rolled.
var minuteSeen struct {
	view *scene
	roll float32
}

func minuteRules() {
	show(func(j *core.Jump, r *core.Run) display {
		return display{
			below: func(h *hud) {
				if r.Outcome == core.Fighting { // the result is written there
					h.jumpClock(j, minuteSeen.view)
				}
			},
			draw: func(h *hud, view *scene) { minuteSeen.view = view; h.jumpLines(j, r, view) },
		}
	})
	show(func(s *core.Millstone, r *core.Run) display {
		stopped := s.Stopped > 0
		d := display{below: func(*hud) {
			if fig := minuteFoe(); fig != nil && len(fig.anims["rolls"]) > 0 {
				rolls := fig.anims["rolls"]
				if !r.Paused {
					minuteSeen.roll += rl.GetFrameTime() / 0.13 * (0.5*float32(s.Notches) + 0.25)
				}
				i := int(minuteSeen.roll) % len(rolls)
				fig.anims["turning"] = rolls[i : i+1]
			}
		}, draw: func(h *hud, view *scene) {
			minuteSeen.view = view
			if h.greeting {
				return
			}
			switch fig := view.figures["notches"]; {
			case stopped:
				h.timeLeft(besideX, 104, float32(s.Stopped)/float32(core.WallStops), gold)
			case fig != nil:
				drawSized(fig.base, at(fig.anim("idle"), float32(s.Notches)/6), besideX, 104, 1, 2, rl.White)
			}
		}}
		switch {
		case stopped:
			d.pose, d.firm = "wall", true
		case s.Notches > 0 && r.Enemy.Bar.Move == nil: // what he loads stays to be seen
			d.pose = "turning"
		}
		return d
	})
	show(func(p *core.Prompter, r *core.Run) display {
		d := display{below: func(*hud) {
			if fig := minuteFoe(); fig != nil {
				prefix := ""
				switch p.Card {
				case core.Tau:
					prefix = "tau_"
				case core.Riva:
					prefix = "riva_"
				}
				arrayed(fig, prefix)
			}
		}, draw: func(h *hud, view *scene) {
			minuteSeen.view = view
			if h.greeting {
				return
			}
			// What the last card has brought: the heroes are weak, or he is cracked and in a rage.
			switch {
			case p.Knew > 0:
				h.status(core.Weak, screenWidth/2, 248, 32, rl.White) // on the floor between them
				h.timeLeft(screenWidth/2, 270, float32(p.Knew)/float32(core.PageStays), rl.Color{R: 176, G: 168, B: 200, A: 255})
			case p.Lost > 0:
				h.status(core.Cracked, besideX, 96, 32, rl.White)
				h.timeLeft(besideX, 120, float32(p.Lost)/float32(core.PageStays), gold)
			}
			if p.Sharp {
				h.status(core.Rage, foeX+66, 300, 32*(1+0.12*pulse(2)), rl.White)
			}
		}}
		if r.Enemy.Bar.Move == nil {
			switch {
			case p.Lost > 0:
				d.pose = "lost"
			case p.Knew > 0:
				d.pose = "whispers"
			}
		}
		return d
	})
	show(func(a *core.Auntie, r *core.Run) display {
		d := display{below: func(*hud) {
			if fig := minuteFoe(); fig != nil {
				prefix := ""
				if a.HalfEmpty {
					prefix = "half_"
				}
				arrayed(fig, prefix)
			}
		}, draw: func(h *hud, view *scene) {
			minuteSeen.view = view
			if a.Greets > 0 && !h.greeting {
				h.timeLeft(besideX, 104, float32(a.Greets)/float32(core.GreetsFor), gold)
			}
		}}
		if a.HalfEmpty {
			d.down = "half_down"
		}
		if a.Greets > 0 {
			d.pose, d.firm = "forgets", true
		}
		return d
	})
}

// minuteFoe is the figure of the foe that is there, once a picture was drawn.
func minuteFoe() *figure {
	if v := minuteSeen.view; v != nil {
		return v.foe.fig
	}
	return nil
}

// timeLeft is a bar that runs out.
func (h *hud) timeLeft(x, y, share float32, c rl.Color) {
	box(x-42, y-2, 84, 12, ink)
	box(x-40, y, 80, 8, hollow)
	box(x-40, y, 2*round(40*min(max(share, 0), 1)), 8, c)
}

// jumpClock is the clock with one hand. It hangs behind the fighters, so that no word and no
// ring of theirs is hidden.
func (h *hud) jumpClock(j *core.Jump, view *scene) {
	if h.greeting || view == nil {
		return
	}
	if fig := view.figures["jump_clock"]; fig != nil {
		h.clocked = true
		face := at(fig.anim("idle"), float32(j.Hand))
		if j.Ago < handJumps {
			q := float32(j.Ago) / float32(handJumps)
			h.shine(handX, handY, 240, 200, with(gold, 1-q))
			face = at(fig.anim("jumps"), q)
		}
		drawSized(fig.base, face, handX, handY, 1, 2, rl.White)
	}
}

// jumpLines draws on the flowers of both the thin line where they will be after the next jump.
func (h *hud) jumpLines(j *core.Jump, r *core.Run, view *scene) {
	if h.greeting {
		return
	}
	if r.Enemy.Alive() && h.hush < core.NoHealth {
		view.thinLine(&view.foe, &r.Enemy.Fighter, j.BackFoe)
	}
	if r.Hero.Alive() && !j.Alone {
		view.thinLine(&view.hero, &r.Hero, j.BackHero)
	}
}

// thinLine crosses the flowers of a at the place that stands for hp.
func (s *scene) thinLine(a *actor, f *core.Fighter, hp int) {
	tenths := min(max(10*float32(hp)/float32(f.MaxHP), 0), 10)
	i := min(int(tenths), 9)
	x, y := a.flower(i)
	x += (tenths-float32(i)-0.5)*15*a.dir + s.shiftAt(y)
	x, y = 2*round(x/2), 2*round(y/2)
	box(x, y-34, 4, 40, with(ink, 0.8))
	box(x-2, y-36, 4, 40, ivory)
}

func init() {
	minuteRules()
	mill := scenery{
		layers: "millworks", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 236, G: 232, B: 255, A: 255}, {R: 240, G: 236, B: 255, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "cog", petals: [2]rl.Color{{R: 255, G: 248, B: 232, A: 255}, {R: 216, G: 184, B: 120, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		stands: millworksStands, stairs: "The Loud Cogs",
		air: []weather{{count: 18, vx: -3, vy: 4, size: 3, color: rl.Color{R: 255, G: 252, B: 244, A: 255}, flicker: 1}}, // flour
	}
	loud := mill
	loud.stairs = ""

	meadow := mill
	meadow.layers, meadow.stands, meadow.stairs, meadow.flower = "backmeadow", backmeadowStands, "Past the Sun", "white"
	meadow.day = [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 220, A: 255}}}
	meadow.air = nil
	sun := meadow
	sun.stairs = ""

	evening := mill
	evening.layers, evening.stands, evening.stairs, evening.flower = "goodevening", goodeveningStands, "", "candle"
	evening.air = nil

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Millworks": mill, "The Loud Cogs": loud,
			"Behind the Meadow": meadow, "Past the Sun": sun,
			"Sixty Hooks": evening,
		},
		looks: map[string]look{
			"Egg Timer": white("eggtimer"), "Softest Egg": white("eggtimer_big"),
			"Loose Spring": white("loosespring"), "Tightest Spring": white("loosespring_big"),
			"Stagehand": white("stagehand"), "Head Stagehand": white("stagehand_big"),
			"Second Thought": white("secondthought"), "Third Thought": white("secondthought_big"),
			"The Millstone": white("themillstone"), "The Prompter": white("theprompter"), "Auntie Once": white("auntieonce"),
		},
		rings: map[string]float32{"themillstone": 130, "theprompter": 118, "auntieonce": 113},
		figures: map[string][]string{
			"The Millstone": {"jump_clock", "notches"}, "The Prompter": {"jump_clock"}, "Auntie Once": {"jump_clock"},
		},
		icons: map[string]string{
			"millstone_grind": "basic_jab", "millstone_whole_round": "millworks_turn",
			"the_prompter_hiss": "basic_jab", "the_prompter_wrong_page": "backmeadow_cue",
			"auntie_once_splish": "basic_jab", "auntie_once_pleased_to_meet": "backmeadow_tea",
		},
	}.join()
}
