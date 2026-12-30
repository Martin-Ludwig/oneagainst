package main

import (
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "plank" looks. Its rules lie in core/plank.go. The second sky "low" of every
// place is the low tide.

const (
	tideX, tideY         = 564, 96  // the sign of the tide, under the pause
	writtenY             = 78       // the next move, in the air over the Tide Table
	rowX, rowStep        = 306, 40  // where the hit is in the first picture of the row, and from one to the next
	rowY                 = 222      // the height at which it is passed on
	firstRowX, firstRowY = 586, 300 // the Hopper in the first row
	shouting             = time.Second
	strikes              = 250 * time.Millisecond // until the second stroke
)

// plankSeen is what the last picture showed, for what is drawn before the next one.
var plankSeen struct{ view *scene }

// plankFigure is a figure of the place that is there, once a picture was drawn.
func plankFigure(name string) *figure {
	if v := plankSeen.view; v != nil {
		return v.figures[name]
	}
	return nil
}

func plankRules() {
	show(func(e *core.Ebb, r *core.Run) display {
		d := display{below: func(*hud) {
			if r.Area.Place != "The Front Seats" {
				return
			}
			if fig := plankFigure("hatseat"); fig != nil {
				drawSized(fig.base, loop(fig.anim("idle"), time.Duration(rl.GetTime()*float64(time.Second)), 220*time.Millisecond), firstRowX, firstRowY, 1, 1, rl.White)
			}
		}, draw: func(h *hud, view *scene) {
			plankSeen.view = view
			if !h.greeting {
				h.tideSign(e, view)
			}
		}}
		if e.Low {
			d.far = "low"
		}
		return d
	})
	show(func(t *core.TideTable, r *core.Run) display {
		d := display{below: func(*hud) {
			// What is crossed out stays struck through at its top and bottom.
			if v := plankSeen.view; v != nil && v.foe.fig != nil {
				prefix := ""
				if n := min(t.Corrections, 3); n > 0 {
					prefix = "off" + strconv.Itoa(n) + "_"
				}
				arrayed(v.foe.fig, prefix)
			}
		}, draw: func(h *hud, view *scene) {
			plankSeen.view = view
			if !h.greeting && r.Enemy.Alive() {
				h.written(t, view)
			}
		}}
		if t.Crossed > 0 {
			d.pose, d.firm = "writes", true
		}
		return d
	})
	var turned struct {
		gull *core.LoudestGull
		at   float64
	}
	show(func(g *core.LoudestGull, r *core.Run) display {
		if g.Turned && turned.gull != g {
			turned.gull, turned.at = g, rl.GetTime()
		}
		d := display{draw: func(_ *hud, view *scene) { plankSeen.view = view }}
		if g.Turned && rl.GetTime()-turned.at < shouting.Seconds() && r.Enemy.Bar.Move == nil {
			d.pose = "shouts"
		}
		return d
	})
	show(func(c *core.BucketChain, r *core.Run) display {
		d := display{down: "domino", below: func(*hud) {
			// The row holds an empty bucket while the next one to fly is empty.
			if v := plankSeen.view; v != nil && v.foe.fig != nil {
				prefix := ""
				if c.Throws && !c.Full && r.Outcome == core.Fighting {
					prefix = "empty_"
				}
				arrayed(v.foe.fig, prefix)
			}
		}, draw: func(h *hud, view *scene) {
			plankSeen.view = view
			if !h.greeting {
				h.chain(c)
			}
		}}
		switch {
		case c.Jammed > 0:
			d.pose, d.firm = "still", true
		case len(c.Way) > 0:
			d.pose = "pass" + strconv.Itoa(min(int(8*c.Way[0].Age/core.PassTakes), 7))
		}
		return d
	})
}

// tideSign says whether the water is high or low. It jumps when the tide turns.
func (h *hud) tideSign(e *core.Ebb, view *scene) {
	fig := view.figures["tide_sign"]
	if fig == nil {
		return
	}
	anim := "high"
	if e.Low {
		anim = "low"
	}
	size := float32(2)
	if e.Turns > 0 && e.Since < 600*time.Millisecond {
		q := float32(e.Since) / float32(600*time.Millisecond)
		h.shine(tideX, tideY, 200, 160, with(rl.White, 1-q))
		size *= pop(e.Since)
	}
	drawSized(fig.base, loop(fig.anim(anim), time.Duration(rl.GetTime()*float64(time.Second)), 200*time.Millisecond), tideX, tideY, 1, size, rl.White)
}

// written is the next move of the Tide Table on a slip above it, with its damage. While it is
// crossed out, a bar says how long the Table takes to write anew.
func (h *hud) written(t *core.TideTable, view *scene) {
	if t.Written == nil || h.dark {
		return
	}
	name := t.Written.Name
	if t.OnlyStrength || h.hush >= core.NoNames || h.hidden {
		name = ""
	}
	number := ""
	if t.Strength > 0 && h.hush < core.NoHealth && !h.hidden {
		number = strconv.Itoa(t.Strength)
	}
	if name == "" && number == "" {
		return
	}
	named, numbered := textWidth(name, 2), textWidth(number, 3)
	wide := named + numbered + 20
	if name != "" && number != "" {
		wide += 10
	}
	wide = max(wide, 72)
	wide = 2 * round(wide/2)
	x := min(foeX+h.push, 530-wide/2)
	var left float32
	paper, edge := rl.Color{R: 252, G: 240, B: 204, A: 255}, rl.Color{R: 36, G: 56, B: 90, A: 255}
	box(x-wide/2-2, writtenY-18, wide+4, 36, edge)
	box(x-wide/2, writtenY-16, wide, 32, paper)
	dark := rl.Color{R: 36, G: 44, B: 76, A: 255}
	if name == "" {
		left = x - numbered/2
	} else {
		left = x - (wide-20)/2
		h.write(name, left, writtenY-9, 2, 0, 0, dark)
		left += named + 10
	}
	if number != "" {
		h.write(number, left, writtenY-13, 3, 0, 0, rl.Color{R: 176, G: 44, B: 36, A: 255})
	}
	if t.Crossed <= 0 {
		return
	}
	if fig := view.figures["crossed_out"]; fig != nil {
		stroke := 0
		if time.Duration(core.TableStops)-time.Duration(t.Crossed) >= strikes {
			stroke = 1
		}
		drawSized(fig.base, fig.anim("idle")[stroke], x, writtenY, 1, 1.5, rl.White)
	}
	h.timeLeft(x, writtenY+24, float32(t.Crossed)/float32(core.TableStops), gold)
}

// chain shows the hits on their way through the row, how long it stands still, and the buckets.
func (h *hud) chain(c *core.BucketChain) {
	view := plankSeen.view
	if dot := view.figures["pass_dot"]; dot != nil {
		for _, p := range c.Way {
			i := min(int(8*p.Age/core.PassTakes), 7)
			drawSized(dot.base, at(dot.anim("idle"), pulse(4)), float32(rowX+rowStep*i), rowY, 1, 1.5, rl.White)
		}
	}
	if c.Jammed > 0 {
		h.timeLeft(foeX, 196, float32(c.Jammed)/float32(core.PassJams), gold)
	}
	fig := view.figures["pail"]
	if fig == nil {
		return
	}
	pail := func(full bool, x, y float32) {
		anim := "empty"
		if full {
			anim = "full"
		}
		drawSized(fig.base, fig.anim(anim)[0], 2*round(x/2), 2*round(y/2), 1, 2, rl.White)
	}
	// from the row to above the heads of the two, and back the same way
	arc := func(q float32) (x, y float32) {
		return foeX - 60 + q*(heroX-foeX+60), 214 - q*66 - 4*60*q*(1-q)
	}
	switch {
	case c.Back > 0:
		x, y := arc(float32(c.Back) / float32(core.TurnBack))
		pail(true, x, y)
	case c.Held > 0:
		x, y := arc(1)
		h.shine(x, y-22, 130, 110, with(gold, 0.4+0.5*pulse(3)))
		pail(true, x, y)
		h.timeLeft(x, y+4, float32(c.Held)/float32(core.BucketStops), gold)
	case c.Flies:
		q := 1 - float32(core.BucketEvery-c.Clock)/float32(core.BucketShows)
		x, y := arc(min(max(q, 0), 1))
		pail(c.Full, x, y)
	}
}

func init() {
	plankRules()
	harbour := scenery{
		layers: "fullharbour", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 244, B: 226, A: 255}, {R: 255, G: 246, B: 230, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "white", petals: [2]rl.Color{{R: 255, G: 250, B: 240, A: 255}, {R: 148, G: 208, B: 224, A: 255}},
		bloom: rl.Color{R: 232, G: 248, B: 255, A: 255}, soul: rl.Color{R: 240, G: 252, B: 255, A: 255},
		stands: fullharbourStands, stairs: "The Wet Way", fars: []string{"low"},
	}
	wet := harbour
	wet.stairs = ""

	seats := harbour
	seats.layers, seats.stands, seats.stairs = "frontseats", frontseatsStands, "Row One"
	rowOne := seats
	rowOne.stairs = ""

	ramp := harbour
	ramp.layers, ramp.stands, ramp.stairs = "bucketchain", bucketchainStands, ""
	ramp.day = [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {{R: 255, G: 232, B: 204, A: 255}, {R: 255, G: 236, B: 210, A: 255}}}
	ramp.rays = [2]float32{0.45, 0.6}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Full Harbour": harbour, "The Wet Way": wet,
			"The Front Seats": seats, "Row One": rowOne,
			"The Beach": ramp,
		},
		looks: map[string]look{
			"Lifebuoy": white("lifebuoy"), "Keenest Buoy": white("lifebuoy_big"),
			"Ticket Gull": white("ticketgull"), "Gull in Charge": white("ticketgull_big"), "Second Loudest": white("ticketgull_big"),
			"Bucket": white("slosh"), "Heaviest Bucket": white("slosh_big"),
			"The Tide Table": white("thetidetable"), "Loudest Gull": white("loudestgull"), "The Bucket Chain": white("bucketchain"),
		},
		rings: map[string]float32{"thetidetable": 130, "loudestgull": 118, "bucketchain": 150},
		figures: map[string][]string{
			"The Tide Table": {"tide_sign", "crossed_out"}, "Loudest Gull": {"tide_sign", "hatseat"},
			"The Bucket Chain": {"tide_sign", "pass_dot", "pail"},
		},
		icons: map[string]string{
			"tide_table_low_number": "basic_jab", "tide_table_high_water": "fullharbour_wave",
			"loudest_gull_peck": "basic_jab", "loudest_gull_good_seats": "frontseats_program",
			"bucket_chain_pass_it_on": "basic_jab", "bucket_chain_eight_buckets": "frontseats_bucket",
		},
	}.join()
}
