package main

import (
	"slices"
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "twelve" looks. Its rules lie in core/twelve.go.

func init() {
	twelveRules()

	stairs := scenery{
		layers: "lastminute", stands: lastminuteStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 236, G: 232, B: 255, A: 255}, {R: 240, G: 236, B: 255, A: 255}},
		},
		night:  rl.Color{R: 60, G: 52, B: 108, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "cog", petals: [2]rl.Color{{R: 255, G: 248, B: 232, A: 255}, {R: 216, G: 184, B: 120, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		air: []weather{{count: 14, vx: -3, vy: 4, size: 3, color: rl.Color{R: 232, G: 240, B: 255, A: 255}, flicker: 1}},
	}
	pile := stairs
	pile.layers, pile.stands = "timepile", timepileStands
	clock := stairs
	clock.layers, clock.stands = "rushhour", rushhourStands
	clock.fars = []string{"near", "twelve"} // half a minute to go, and midnight

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"Eleven Fifty-Nine": stairs, "The Pile": pile, "The Clock Room": clock},
		looks: map[string]look{
			"Snooze": white("snooze"), "Deepest Snooze": white("snooze_big"),
			"Leftover Minute": white("leftoverminute"), "Oldest Minute": white("leftoverminute_big"),
			"Hardest Egg": white("eggtimer_big"), "Lidless Jar": white("jamjar_big"),
			"Eleven Fifty-Nine": white("elevenfiftynine"), "The Pile": white("thepile"),
		},
		rings: map[string]float32{"elevenfiftynine": 118, "thepile": 118},
		figures: map[string][]string{
			"Eleven Fifty-Nine": {"handseat", "jump_clock", "nearly"},
			"The Pile":          {"turn", "borrowed", "nearly"},
			"Rush Hour":         {"moment"},
		},
		icons: map[string]string{
			"eleven_fifty_nine_tick": "basic_jab", "eleven_fifty_nine_nearly_over": "lastminute_twelve",
			"the_pile_me_first": "basic_jab", "the_pile_everybody_first": "timepile_luggage",
			"rush_hour_now": "basic_jab", "rush_hour_everything_now": "timepile_queue",
		},
		steps:   []mapStep{{"littledoor", "time_we_dont", "map_littledoor_4"}},
		planets: []mapStep{{"littledoor", "time_we_dont", "littledoor_4"}},
		// Only one of the three minutes ever hangs, see art/galley.py.
		hangs: map[string]rl.Vector2{"twice_landing": {X: 588, Y: 250}, "twice_breakfast": {X: 588, Y: 250}, "twice_feast": {X: 588, Y: 250}},
	}.join()
}

const (
	countX, countY    = 274, 450 // the number beside the clock
	lineY             = 88       // the pictures above the Pile
	lineApart         = 40
	momentsY          = 66 // the three moments above Rush Hour
	stumbleShown      = 700 * time.Millisecond
	rushLittleFrom    = 3 // moments fetched
	nearlySize        = 0.5
	nearlyUp, nearlyX = 56, -30 // his feet, from those of Tau
)

// twelveSeen is what the pictures before showed: the scene, for what has to change the foe
// before it is drawn, since when a boss has lost half of its HP, and what the line of the
// Pile began with before two stumbled.
var twelveSeen struct {
	view   *scene
	halved core.Trick
	since  time.Duration
	first  core.PilePicture
}

// atHalf reports whether the boss of trick t has only just lost half of its HP.
func atHalf(t core.Trick, r *core.Run) bool {
	if r.Enemy.HP*2 > r.Enemy.MaxHP {
		if twelveSeen.halved == t {
			twelveSeen.halved = nil
		}
		return false
	}
	if twelveSeen.halved != t {
		twelveSeen.halved, twelveSeen.since = t, 0
	}
	return twelveSeen.since < core.TwistShown
}

func frameTime(r *core.Run) time.Duration {
	if r.Paused {
		return 0
	}
	return time.Duration(rl.GetFrameTime() * float32(time.Second))
}

func twelveRules() {
	show(func(c *core.Countdown, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) {
			if h.greeting || r.Outcome != core.Fighting || c.Left == 0 {
				return
			}
			h.nearlyCounts(view, c.Left)
		}}
	})
	show(func(e *core.ElevenFiftyNine, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			twelveSeen.since += frameTime(r)
			if h.greeting || r.Outcome != core.Fighting || e.Held || e.Hits == 0 {
				return
			}
			for i := range core.HoldEvery { // costly hits until she is held
				x := float32(besideX - 14 + 18*i)
				box(x-2, 102, 16, 16, ink)
				c := hollow
				if i < e.Hits {
					c = gold
				}
				box(x, 104, 12, 12, c)
			}
		}}
		switch behind := atHalf(e, r); {
		case e.Held:
			d.pose, d.firm = "held", r.Enemy.Bar.Move == nil // what she loads stays to be seen
		case behind && r.Enemy.Bar.Move == nil:
			d.pose = "behind"
		}
		return d
	})
	show(func(p *core.ThePile, r *core.Run) display {
		still := p.Still > 0
		if !still && len(p.Line) > 0 {
			twelveSeen.first = p.Line[0]
		}
		d := display{down: "after", draw: func(h *hud, view *scene) {
			twelveSeen.view = view
			twelveSeen.since += frameTime(r)
			if !h.greeting && r.Outcome == core.Fighting {
				h.pileLine(p, view)
			}
		}}
		half, m := atHalf(p, r), r.Enemy.Bar.Move
		switch {
		case still:
			d.pose, d.firm = "trips", true
		case m != nil && m.Big:
			d.pose = "opens" // one door after the other while it loads
		case half && m == nil:
			d.pose = "asks"
		}
		return d
	})
	show(func(o *core.OneMinute, r *core.Run) display {
		fetched := 0
		for _, f := range o.Fetched {
			if f {
				fetched++
			}
		}
		d := display{below: func(*hud) {
			v := twelveSeen.view
			if v == nil || v.foe.fig == nil {
				return
			}
			fig, prefix := v.foe.fig, ""
			if fetched > 0 {
				prefix = "m" + strconv.Itoa(fetched) + "_"
			}
			for _, m := range [...][2]string{
				{"idle", "idle"}, {"wind", "wind"}, {"draw", "wind"}, {"gather", "wind"}, {"slash", "slash"}, {"stab", "slash"},
				{"raise", "raise"}, {"final", "final"}, {"cast", "final"}, {"hurt", "hurt"}, {"down", "down"},
			} {
				worn(fig, fetched > 0, fig.anims[prefix+m[1]], m[0])
			}
		}, draw: func(h *hud, view *scene) {
			twelveSeen.view = view
			if h.greeting || r.Outcome != core.Fighting {
				return
			}
			if o.Flashback {
				h.throngBars(&o.Throng)
				return
			}
			h.moments(o, view)
		}}
		switch {
		case o.Hand >= 1:
			d.far = "twelve"
		case o.Hand >= 0.5:
			d.far = "near"
		}
		if fetched == rushLittleFrom {
			d.down = "bows" // what is left of it, with its umbrella
		}
		if o.Flashback && o.Bars[0].Progress() > 0.8 {
			d.pose = "up"
		}
		return d
	})
}

// nearlyCounts puts Nearly on the shoulder of Tau and his number beside the clock.
func (h *hud) nearlyCounts(view *scene, left int) {
	p := &view.pair
	if fig := view.figures["nearly"]; fig != nil && p.him != nil {
		x := float32(heroX) + view.hero.x
		if p.ahead {
			x = heroX - p.apart + p.x + view.hero.adrift
		}
		a := loop(fig.anim("idle"), view.now, 130*time.Millisecond)
		drawSized(fig.base, a, x+nearlyX, groundY-6-nearlyUp, -1, nearlySize, rl.White)
	}
	box(countX-14, countY-4, 28, 26, ink)
	box(countX-12, countY-2, 24, 22, hollow)
	h.text(strconv.Itoa(left), countX, countY+2, 2, 0.5, gold)
}

// pileLine are the next moves of the Pile, the first one at the left. The heads say whose
// skill takes the first one away and whose brings the last one forward.
func (h *hud) pileLine(p *core.ThePile, view *scene) {
	fig := view.figures["turn"]
	if fig == nil || len(p.Line) == 0 {
		return
	}
	names := [...]string{core.PileStrike: "idle", core.PileBig: "big", core.PilePause: "rest"}
	x0 := float32(foeX - lineApart)
	draw := func(anim string, x, y float32) {
		drawSized(fig.base, fig.anim(anim)[0], x, y, 1, 1, rl.White)
	}
	if p.Still > 0 {
		h.timeLeft(foeX, lineY+24, float32(p.Still)/float32(core.PushStops), gold)
		if gone := core.PushStops - time.Duration(p.Still); gone < stumbleShown { // the two fall out
			q := float32(gone) / float32(stumbleShown)
			for k := range 2 {
				side := float32(2*k - 1)
				draw(names[twelveSeen.first]+"_x", round(foeX+side*(16+20*q)), round(lineY+60*q*q))
			}
		}
		return
	}
	// Two alike at both ends stumble with the next turn.
	pair := len(p.Line) > 2 && p.Line[0] == p.Line[len(p.Line)-1]
	for i, s := range p.Line {
		x := x0 + float32(lineApart*i)
		anim := names[s]
		if pair && (i == 0 || i == len(p.Line)-1) {
			anim += "_x"
		}
		if i == 0 {
			h.shine(x, lineY, 54, 54, with(gold, 0.5))
		}
		draw(anim, x, lineY)
	}
	box(x0-16, lineY+16, 32, 8, ink)
	box(x0-14, lineY+18, 28, 4, hollow)
	box(x0-14, lineY+18, 2*round(14*min(float32(p.Clock)/float32(core.PushEvery), 1)), 4, gold)
	trifle("barhead", "idle", x0, lineY-10, 1, rl.White)
	if len(p.Line) > 1 {
		trifle("barhead", "hers", x0+float32(lineApart*(len(p.Line)-1)), lineY-10, 1, rl.White)
	}
}

// moments are breakfast, rain and the landing: the one of now is framed and runs out, the one
// that comes next lights up shortly before, and a grey one was fetched.
func (h *hud) moments(o *core.OneMinute, view *scene) {
	fig := view.figures["moment"]
	if fig == nil {
		return
	}
	spells := [...]core.Spell{core.SpellBreakfast, core.SpellRain, core.SpellLanding}
	if !slices.ContainsFunc(spells[:], func(s core.Spell) bool { return !o.Fetched[s] }) {
		return // only one minute is left
	}
	for i, s := range spells {
		x, y := float32(foeX+lineApart*(i-1)), float32(momentsY)
		anim := [...]string{"idle", "rain", "landing"}[i]
		tint := rl.Color{R: 214, G: 210, B: 230, A: 255}
		switch {
		case o.Fetched[s]:
			anim, tint = anim+"_gone", rl.White
		case s == o.Now:
			tint = rl.White
			box(x-18, y-18, 36, 36, gold)
			box(x-16, y-16, 32, 32, ink)
			box(x-18, y+22, 36, 8, ink)
			box(x-16, y+24, 2*round(16*min(float32(o.In)/float32(core.MomentLasts), 1)), 4, gold)
		case s == o.Next && o.Soon:
			tint = rl.White
			h.shine(x, y, 70, 70, with(gold, 0.5+0.5*pulse(3)))
		}
		drawSized(fig.base, fig.anim(anim)[0], x, y, 1, 1, tint)
	}
}
