package main

import (
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "course" looks. Its rules lie in core/course.go.

func init() {
	courseRules()
	market := scenery{
		layers: "tasteless", stands: tastelessStands, frees: "somebodytoeatit", // view.freed: the taste is back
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
		fars: []string{"fresh"},                                                                                              // once the taste is back
		air:  []weather{{count: 10, vx: -5, vy: -3, size: 3, color: rl.Color{R: 255, G: 252, B: 236, A: 255}, flicker: 0.8}}, // steam of the stalls
	}
	shelf := market
	shelf.layers, shelf.stands = "larder", larderStands
	shelf.night = rl.Color{R: 60, G: 48, B: 108, A: 255}
	shelf.day[2] = [2]rl.Color{{R: 255, G: 226, B: 196, A: 255}, {R: 255, G: 230, B: 204, A: 255}}
	shelf.flower = "violet"
	shelf.petals = [2]rl.Color{{R: 232, G: 220, B: 248, A: 255}, {R: 140, G: 116, B: 176, A: 255}}
	shelf.air = []weather{{count: 14, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 240, B: 208, A: 255}, glows: true, flicker: 1.2}} // dust on the glass
	door := market
	door.layers, door.stands, door.fars = "somebodytoeatit", somebodytoeatitStands, nil
	door.night = rl.Color{R: 56, G: 52, B: 112, A: 255}
	door.day = [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {rl.White, rl.White}}
	door.air = shelf.air

	figure := func(name string) look { return look{name, rl.White} }
	actLook{
		places: map[string]scenery{"The Tasteless Market": market, "The Larder": shelf, "The Back Door": door},
		looks: map[string]look{
			"Runner-Up Radish": figure("radish"), "Proudest Radish": figure("radish_big"),
			"Price Sticker": figure("pricesticker"),
			"Stall Awning":  figure("stallawning"), "Fullest Awning": figure("stallawning_big"),
			"Glass Bell": figure("glassbell"), "Loudest Bell": figure("glassbell_big"),
			"Prize Pea": figure("prizepea"), "Roundest Pea": figure("prizepea_big"),
			"Old Onion": figure("oldonion"), "The Crust": figure("thecrust"), "Miss Thyme": figure("missthyme"),
		},
		icons: map[string]string{
			"old_onion_peel": "tasteless_apple", "old_onion_everybody_cries": "tasteless_coats",
			"the_crust_crunch": "larder_cover", "the_crust_golden_minute": "larder_minute",
			"miss_thyme_handbag": "tasteless_price", "miss_thyme_last_on_the_list": "larder_list",
		},
		onMap:   map[string]func(*hud, *core.Profile){"sevencourses": courseRoadside},
		steps:   []mapStep{{"sevencourses", "no_name_on_it", "map_sevencourses_1"}},
		planets: []mapStep{{"sevencourses", "no_name_on_it", "sevencourses_1"}},
	}.join()
}

// courseRoadside is what lies by the road on the map: the sign and the cushion, both change later.
func courseRoadside(_ *hud, p *core.Profile) {
	after := func(area string) string {
		if p.Passed(area) {
			return "after"
		}
		return "idle"
	}
	trifle("thebest", after("tasteless"), 240, 344, 0.5, rl.White)
	trifle("emptycushion", after("somebodytoeatit"), 386, 330, 0.5, rl.White)
}

// bellSeat is the little Hopper on a cushion under a glass bell, at the back of the larder.
func bellSeat(now float64) {
	trifle("bellseat", "idle", bellX, bellY, 0, rl.White) // only fetches the picture
	if t, ok := trifles["bellseat"]; ok {
		at := time.Duration(now * float64(time.Second))
		drawSized(t, loop(atlas["bellseat"]["idle"], at, 260*time.Millisecond), bellX, bellY, 1, 0.5, rl.White)
	}
}

const (
	bellX, bellY   = 316, 238 // on the floor between the two sides, behind the stove
	stoveX, stoveY = 320, 312 // the foot of the stove, on the floor above the clock
	slipX, slipY   = 600, 80  // the top of the list, below the pause
	turnX, turnY   = 592, 172 // until she turns the stove, below the list
	shedsFor       = 700 * time.Millisecond
	crossesFor     = 600 * time.Millisecond
	turnsAhead     = 900 * time.Millisecond // she reaches for the stove before she turns it
	swingsFor      = 500 * time.Millisecond // of the handbag, ahead of the blow and after it
)

// courseSeen is what the last pictures showed.
var courseSeen struct {
	view *scene // for what is drawn behind the fighters and for the sky

	onion  *core.OldOnion
	coats  int
	shed   float64 // when the last coat fell
	thyme  *core.MissThyme
	done   int
	struck float64 // when she crossed something out
}

func courseRules() {
	show(func(f *core.Flame, r *core.Run) display {
		d := display{below: func(*hud) {
			if r.Area.ID == "larder" {
				bellSeat(rl.GetTime())
			}
		}, draw: func(h *hud, view *scene) {
			courseSeen.view = view
			h.stove(f)
		}}
		if v := courseSeen.view; v != nil && v.freed {
			d.far = "fresh"
		}
		return d
	})
	show(func(o *core.OldOnion, _ *core.Run) display {
		s := &courseSeen
		if s.onion != o {
			s.onion, s.coats, s.shed = o, o.Fallen, -10
		} else if s.coats != o.Fallen {
			s.coats, s.shed = o.Fallen, rl.GetTime()
		}
		prefix, left := "", core.OnionCoats-o.Fallen
		if o.Fallen > 0 {
			prefix = "c" + strconv.Itoa(left) + "_"
		}
		d := courseShape(prefix)
		if o.Fallen > 0 && ago(s.shed) < shedsFor {
			d.pose, d.firm = once("oldonion", "sheds_"+strconv.Itoa(left), ago(s.shed).Seconds(), shedsFor), true
		}
		return d
	})
	show(func(c *core.Crust, _ *core.Run) display {
		prefix := ""
		switch {
		case c.Cold:
			prefix = "cold_"
		case c.Golden:
			prefix = "gold_"
		}
		d := courseShape(prefix)
		d.draw = func(h *hud, view *scene) {
			courseSeen.view = view
			switch {
			case h.greeting:
			case c.Cold: // it takes less
				h.status(core.Shield, foeX+66, 300, 32, rl.White)
			case c.Golden:
				h.shine(foeX, 250, 220, 220, with(gold, 0.15+0.15*pulse(2)))
			}
		}
		return d
	})
	show(thymeSigns)
}

// courseShape lets a boss stand in the shape whose animations begin with prefix.
func courseShape(prefix string) display {
	d := display{below: func(*hud) {
		if v := courseSeen.view; v != nil && v.foe.fig != nil {
			arrayed(v.foe.fig, prefix)
		}
	}, draw: func(_ *hud, view *scene) { courseSeen.view = view }}
	if prefix != "" {
		d.down = prefix + "down"
	}
	return d
}

func thymeSigns(t *core.MissThyme, r *core.Run) display {
	s := &courseSeen
	if s.thyme != t {
		s.thyme, s.done, s.struck = t, t.Done, -10
	} else if s.done != t.Done {
		if t.Done > 0 {
			s.struck = rl.GetTime()
		}
		s.done = t.Done
	}
	prefix := ""
	if !t.Listed {
		prefix = "n_"
	}
	d := courseShape(prefix)
	d.draw = func(h *hud, view *scene) {
		courseSeen.view = view
		if h.greeting {
			return
		}
		if t.Listed {
			h.slip(t)
		} else if t.Still == 0 { // until the next swing
			h.timeLeft(slipX, slipY, float32(t.Bag.Left())/float32(core.ThymeBag), bad)
		}
		if t.Turns { // until she turns the stove
			trifle("stove", "n3", turnX-58, turnY+14, 0.5, rl.White)
			h.timeLeft(turnX, turnY, float32(t.Stove.Left())/float32(core.ThymeStove), amber)
		}
	}
	// the handbag does not go through her bar, so the swing is shown here
	until, since := t.Bag.Left(), t.Bag.Clock
	switch {
	case t.Still > 0:
		d.pose, d.firm = "stops", true
	case !t.Listed && until < swingsFor:
		d.pose, d.firm = once("missthyme", "n_wind", (swingsFor-until).Seconds(), swingsFor), true
	case !t.Listed && since < swingsFor && since > 0 && t.Turns:
		d.pose, d.firm = once("missthyme", "n_slash", since.Seconds(), swingsFor), true
	case t.Turns && (t.Stove.Left() < turnsAhead || t.Stove.Clock < turnsAhead/3 && t.Stove.Clock > 0):
		d.pose = "turns"
	case t.Listed && ago(s.struck) < crossesFor:
		d.pose = "crosses"
	case t.Listed && r.Enemy.Bar.Move == nil:
		d.pose = "reads"
	}
	return d
}

// slip is the list of her next moves, what is done is crossed out.
func (h *hud) slip(t *core.MissThyme) {
	trifle("threelines", "idle", slipX, slipY+76, 1, rl.White) // it hangs from its foot
	for i, m := range t.Slip {
		if m == nil {
			continue
		}
		row := "idle"
		if m.Big {
			row = "big"
		}
		if i < t.Done {
			row += "_x"
		}
		trifle("listrow", row, slipX, slipY+21+19*float32(i), 1, rl.White)
	}
}

// stove is the flame beside the clock: a stroke for every step, the time until it cools down,
// and who has been burned when it boiled over.
func (h *hud) stove(f *core.Flame) {
	if h.greeting {
		return
	}
	anim := "idle"
	switch {
	case f.Boiled > 0:
		anim = "over"
		x := float32(heroX)
		if f.Theirs {
			x = foeX
		}
		share := float32(f.Boiled) / float32(time.Second)
		h.shine(x, 240, 200, 240, with(bad, 0.8*share))
		h.shine(stoveX, stoveY-40, 130, 100, with(rl.White, 0.6*share))
	case f.Step > 1:
		anim = "n" + strconv.Itoa(min(f.Step, core.FlameMost-1))
	}
	if f.Step == core.FlameMost-1 && f.Boiled == 0 { // one more and it boils over
		h.shine(stoveX, stoveY-36, 120, 100, with(bad, 0.3+0.4*pulse(2)))
	}
	trifle("stove", anim, stoveX, stoveY, 1, rl.White)
	if f.Step > core.FlameAfter && f.Boiled == 0 {
		left := 1 - float32(f.Cool)/float32(core.FlameCools)
		box(stoveX-28, stoveY+2, 56, 8, ink)
		box(stoveX-26, stoveY+4, 52, 4, hollow)
		box(stoveX-26, stoveY+4, 2*round(26*min(max(left, 0), 1)), 4, rl.Color{R: 124, G: 184, B: 244, A: 255})
	}
}
