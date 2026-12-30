package main

import (
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "ball" looks. Its rules lie in core/ball.go.

const (
	hatX, hatY = 320, 286 // on the floor between the two sides, above the clock
	tipping    = 700 * time.Millisecond
	offendedX  = 602
	offendedY  = 92
)

// ballroom is the running diorama, for what lies behind the fighters.
var ballroom *scene

// hat draws the hat on its back with the coins in it, and below it a place for every coin until
// it tips. It glows as soon as somebody can win it.
func (h *hud) hat(view *scene, t *core.Hat) {
	fig := view.figures["hat"]
	if fig == nil {
		return
	}
	coins := min(t.Coins, core.HatTips)
	f, dir := fig.anim("coins" + strconv.Itoa(coins))[0], float32(1)
	switch {
	case t.Since < tipping && (t.Emptied == core.HatTippedFoe || t.Emptied == core.HatTippedHeroes):
		f = at(fig.anim("tips"), float32(t.Since)/float32(tipping))
		if t.Emptied == core.HatTippedFoe { // it is painted falling to the left
			dir = -1
		}
	case t.Wobbles():
		f = loop(fig.anim("wobbles"), view.now, 110*time.Millisecond)
	}
	if coins >= core.HatNeeds {
		h.shine(hatX, hatY-30, 170, 110, with(gold, 0.35+0.2*pulse(1.5)))
	}
	drawFacing(fig.base, f, hatX, hatY, dir, rl.White)
}

// hatPlaces is a place for every coin until it tips, filled as they fall in. It lies over the
// ground in front of the hat.
func (h *hud) hatPlaces(t *core.Hat) {
	coins := min(t.Coins, core.HatTips)
	for i := range core.HatTips {
		x, c := float32(hatX-36+18*i), hollow
		switch {
		case i >= coins:
		case t.Wobbles():
			c = rl.ColorLerp(amber, rl.White, pulse(3))
		case coins >= core.HatNeeds:
			c = gold
		default:
			c = ivory
		}
		box(x-8, hatY+4, 16, 14, ink)
		box(x-6, hatY+6, 12, 10, c)
	}
}

// hatEmptied lets the coins fly to whoever got them: those who won it, or those it fell on.
func (h *hud) hatEmptied(t *core.Hat) {
	if t.Emptied == core.HatFull || t.Since >= tipping {
		return
	}
	x := float32(heroX)
	if t.Emptied == core.HatTippedFoe || t.Emptied == core.HatTaken {
		x = foeX
	}
	q := float32(t.Since) / float32(tipping)
	for i := range core.HatTips {
		p := min(max(q*1.6-0.15*float32(i), 0), 1)
		if p == 0 || p == 1 {
			continue
		}
		cx, cy := hatX+(x-hatX)*p, hatY-60-(60+8*float32(i))*sin(p*rl.Pi)+40*p
		diamond(cx, cy, 10, ink)
		diamond(cx, cy, 7, gold)
	}
}

func init() {
	show(func(t *core.Hat, _ *core.Run) display {
		return display{
			below: func(h *hud) {
				if ballroom != nil {
					h.hat(ballroom, t)
				}
			},
			draw: func(h *hud, view *scene) {
				ballroom = view
				h.hatPlaces(t)
				h.hatEmptied(t)
			},
		}
	})
	show(func(w *core.Wallflower, _ *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) {
			switch {
			case h.greeting:
			case w.Offended:
				h.status(core.Haste, offendedX, offendedY, 32, rl.White)
			default: // how long until she turns away
				h.timer(offendedX, offendedY-4, 1-float32(w.Quiet)/float32(core.OffendedAfter), amber)
			}
		}}
		if w.Offended {
			d.pose = "turned"
		}
		return d
	})

	show(func(*core.HighestBidder, *core.Run) display {
		return display{draw: func(h *hud, _ *scene) { // he throws so many at a time
			if h.greeting {
				return
			}
			for i := range core.BidderThrows {
				h.mark("coin", float32(offendedX-13+26*i), offendedY+10, 2, solid, gold)
			}
		}}
	})

	floor := scenery{
		layers: "cheapfloor", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 218, A: 255}},
		},
		night:  rl.Color{R: 60, G: 44, B: 104, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 176, G: 220, B: 204, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 216, A: 255}, soul: rl.Color{R: 255, G: 248, B: 236, A: 255},
		stands: cheapfloorStands, stairs: "The Dance Floor",
		air: []weather{{count: 14, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 240, B: 208, A: 255}, glows: true, flicker: 1.2}}, // dust in the candlelight
	}
	lower := floor
	lower.stairs = ""
	gallery := floor
	gallery.layers, gallery.stands, gallery.stairs = "gallery", galleryStands, "Big Stairs"
	gallery.fars = []string{"empty"} // the hall after the ball
	upper := gallery
	upper.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Cheap Floor": lower, "The Dance Floor": floor, "The Gallery": upper, "Big Stairs": gallery},
		looks: map[string]look{
			"The Wallflower": white("wallflower"), "The Highest Bidder": white("bidder"),
			"Canapé": white("canape"), "Finest Canapé": white("canape_big"),
			"Dance Card": white("dancecard"), "Fullest Card": white("dancecard_big"),
			"Chandelier Arm": white("chandelierarm"), "Brightest Arm": white("chandelierarm_big"),
			"Proudest Rabbit": white("rabbit_big"),
		},
		figures: map[string][]string{"The Wallflower": {"hat"}, "The Highest Bidder": {"hat"}},
		icons: map[string]string{
			"wallflower_no,_thanks": "cheapfloor_shoes", "wallflower_i_lead": "cheapfloor_waltz",
			"bidder_fifty_more": "gallery_bid", "bidder_going,_going": "gallery_fan",
		},
	}.join()
}
