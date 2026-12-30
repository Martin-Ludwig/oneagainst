package main

import (
	"fmt"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "bill" looks. Its rules lie in core/bill.go.

func init() {
	showBill()
	drop := scenery{
		layers: "drop", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 218, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 248, B: 180, A: 255}, {R: 216, G: 192, B: 68, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 192, A: 255}, soul: rl.Color{R: 255, G: 250, B: 224, A: 255},
		stands: dropStands, stairs: "Under the Pianos",
		air: []weather{{count: 14, vx: -6, vy: 10, size: 4, color: rl.Color{R: 252, G: 224, B: 140, A: 255}, flicker: 1}}, // golden leaves
	}
	pianos := drop
	pianos.stairs = ""
	ledger := drop
	ledger.layers, ledger.stands, ledger.stairs = "ledger", ledgerStands, "Unpaid Side"
	ledger.petals = [2]rl.Color{{R: 255, G: 250, B: 240, A: 255}, {R: 200, G: 168, B: 140, A: 255}}
	ledger.air = []weather{{count: 10, vx: -5, vy: 4, size: 4, color: rl.Color{R: 255, G: 252, B: 244, A: 255}, flicker: 0.8}} // slips of paper
	unpaid := ledger
	unpaid.stairs = ""
	scale := drop
	scale.layers, scale.stands, scale.stairs = "appraisal", appraisalStands, ""
	scale.fars = []string{"1", "2", "empty"}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		icons: map[string]string{
			"repossessor_many_thanks": "ledger_gloves", "repossessor_everything_must_go": "ledger_tab",
			"carat_ring_finger": "ledger_handprint", "carat_ninety_coins": "ledger_interest",
			"arm_poke": "drop_crowbar", "arm_lift_it_please": "drop_helmet",
		},
		places: map[string]scenery{
			"The Drop": drop, "Under the Pianos": pianos,
			"Ledger Lane": ledger, "Unpaid Side": unpaid,
			"The Scale": scale,
		},
		looks: map[string]look{
			"The Repossessor": white("repossessor"), "Uncle Carat": white("unclecarat"), "The Long Arm": white("grabarm"),
			"Price Gun": white("pricegun"), "Hard Hat": white("tinhelmet"), "Oldest Hard Hat": white("tinhelmet_big"),
			"Fine Print": white("fineprint"), "Smallest Print": white("fineprint_big"),
			"Richest Scrapcat": {"scrapcat", rl.Color{R: 255, G: 226, B: 150, A: 255}},
		},
		rings:   map[string]float32{"grabarm": 118},
		figures: map[string][]string{"The Repossessor": {"repossessor_hat"}},
	}.join()
}

// showBill says what the rules of the act look like in a fight.
func showBill() {
	// fighting reports whether what the rules hold is still to be seen.
	fighting := func(h *hud, r *core.Run) bool {
		return r.Outcome == core.Fighting && !r.Paused && !h.greeting && r.Enemy.Alive()
	}
	show(func(p *core.Pinch, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) {
			if fighting(h, r) {
				h.pinchable(p, view.dial(), &r.Enemy.Fighter, &r.Hero)
				h.carried(p, &r.Hero)
			}
		}}
	})
	show(func(p *core.PriceTags, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			if fighting(h, r) {
				h.priceTag(p, &r.Hero)
			}
		}}
		if r.Area.Set != nil && r.Area.ID == "longreceipt" && r.Trips() >= 3 { // by then the road is full of torn ones
			d.far = "torn"
		}
		return d
	})
	show(func(t *core.Repossessor, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			if fighting(h, r) {
				h.bowsTo(t)
			}
		}}
		since, took := t.Since()
		switch {
		case t.Bow > 0:
			d.pose = "bows"
		case took && since < 900*time.Millisecond && t.Wants == core.TakesSpoon:
			d.pose = "spoons"
		case took && since < 900*time.Millisecond:
			d.pose = "takes"
		}
		if t.Hat {
			d.form = "_hat"
			if r.WearsHat() { // later he has other clothes, and they stay on
				d.his = "hero_nest"
			}
			if d.pose == "" && t.HatFor < 1500*time.Millisecond {
				d.pose = "suits"
			}
		}
		return d
	})
	show(func(u *core.UncleCarat, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			if fighting(h, r) {
				h.shineOfCarat(u, view.dial())
			}
		}}
		switch {
		case u.Dull > 0:
			d.pose = "dull"
		case u.Polish > 0:
			d.pose = "polish"
		}
		return d
	})
	show(func(a *core.LongArm, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) {
			if fighting(h, r) {
				h.anchorChain(a)
			}
		}}
		// The ship rises behind the arm, and a jolt pulls it down again for a moment.
		switch {
		case a.Part == 2 && a.Still > 0:
			d.pose = "jolt"
		case a.Part == 2:
			d.pose, d.far = "holds", "1"
		case a.Part == 3:
			d.far = "2"
		}
		return d
	})
}

// between is where a boss of this act shows what it is about: low between the two, as the tall
// ones leave no air above their heads.
const betweenX, betweenY = 322, 270

// pinchable paints the last part of the way of a big move golden, and rings the move while a
// hit takes it.
func (h *hud) pinchable(p *core.Pinch, d dial, foe, hero *core.Fighter) {
	if h.dark || !foe.LoadsBig() || !p.Open() { // in the dark the eyes of the foe say it
		return
	}
	way, at := flight(d, hero), foe.Bar.Progress()
	for i := range 7 {
		q := float32(core.GoldFrom)/100 + float32(i)*(1-float32(core.GoldFrom)/100)/6
		if q > at+0.06 {
			x, y := way(q)
			x, y = round(x), round(y)
			box(x-6, y-6, 12, 12, ink)
			box(x-4, y-4, 8, 8, gold)
		}
	}
	if p.Gold {
		x, y := way(at)
		h.shine(x, y, 150, 150, with(gold, 0.5+0.3*pulse(3)))
		r := 40 + 4*pulse(3)
		rl.DrawRing(rl.Vector2{X: x, Y: y}, r-2, r+8, 0, 360, 48, ink)
		rl.DrawRing(rl.Vector2{X: x, Y: y}, r, r+6, 0, 360, 48, gold)
	}
}

// card is the move that was taken, as a small gold card, half its width to each side of x.
func (h *hud) card(x, y, half float32) {
	box(x-half, y-15, 2*half, 30, ink)
	box(x-half+2, y-13, 2*half-4, 26, gold)
	box(x-half+4, y-11, 2*half-8, 22, rl.Color{R: 255, G: 248, B: 228, A: 255})
}

// carried lies in the corner of every button whose next move would use the card up.
func (h *hud) carried(p *core.Pinch, hero *core.Fighter) {
	if p.Card == nil {
		return
	}
	more := fmt.Sprintf("+%d", core.CardHits)
	half := round(textWidth(more, 2)/2) + 7
	for i := 1; i < len(hero.Chains) && i <= 4; i++ {
		_, c := hero.Ahead(i)
		if !c.Next().Hits() {
			continue
		}
		x, y := skillX[hero.Place(i)]+skillSize/2+4-half, float32(skillY-skillSize/2+10)
		if p.Age < 600*time.Millisecond {
			h.shine(x, y, 110, 110, with(gold, 1-float32(p.Age)/float32(600*time.Millisecond)))
		}
		h.card(x, y, half)
		h.write(more, x, y-12, 2, 0.5, 0, ink)
	}
}

// priceTag sticks to the button that costs more, with the time it still stays.
func (h *hud) priceTag(p *core.PriceTags, hero *core.Fighter) {
	if p.Tag == 0 || p.Tag >= len(hero.Chains) {
		return
	}
	x, y := skillX[hero.Place(p.Tag)], float32(skillY+skillSize/2-16)
	box(x-21, y-15, 42, 30, ink)
	box(x-19, y-13, 38, 26, rl.Color{R: 252, G: 236, B: 192, A: 255})
	h.write(fmt.Sprintf("+%d", core.TagCosts), x, y-12, 2, 0.5, 0, ink)
	box(x-16, y+7, 2*round(16*float32(p.Left)/float32(core.TagStays)), 4, bad)
}

// timeRing empties around a sign over the head of a boss.
func timeRing(x, y, share float32, c rl.Color) {
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, 24, with(ink, 0.9))
	rl.DrawRing(at, 18, 22, -90, -90+360*share, 40, c)
}

// bowsTo shows what the Repossessor is going to take, and how long he still bows.
func (h *hud) bowsTo(t *core.Repossessor) {
	if t.Bow == 0 {
		return
	}
	x, y := float32(betweenX), float32(betweenY)
	h.shine(x, y, 90, 90, with(bad, 0.4+0.3*pulse(3)))
	timeRing(x, y, float32(t.Bow)/float32(core.BowsFor), bad)
	switch t.Wants {
	case core.TakesCard:
		h.card(x, y, 17)
	case core.TakesEnergy:
		diamond(x, y, 16, ink)
		diamond(x, y, 13, force)
	case core.TakesShield:
		h.status(core.Shield, x, y, 28, rl.White)
	case core.TakesSpoon:
		rl.DrawEllipse(int32(x), int32(y-6), 7, 9, ivory)
		box(x-2, y, 4, 16, ivory)
	}
}

// gauge is a short bar over the head of a boss.
func gauge(x, y, share float32, c rl.Color) {
	box(x-42, y-6, 84, 12, ink)
	box(x-40, y-4, 80, 8, hollow)
	box(x-40, y-4, 2*round(40*min(share, 1)), 8, c)
}

// glint is a small star of light.
func glint(x, y, r float32) {
	if r < 2 {
		return
	}
	box(x-r, y-1, 2*r, 2, rl.White)
	box(x-1, y-r, 2, 2*r, rl.White)
}

// shineOfCarat shows how far Uncle Carat is from being dull, and how long he stays so.
func (h *hud) shineOfCarat(u *core.UncleCarat, d dial) {
	x, y := float32(betweenX), float32(betweenY)
	if u.Shines() {
		for i, at := range [...]rl.Vector2{{X: -44, Y: 14}, {X: 40, Y: -8}, {X: 30, Y: 40}} {
			glint(round(d.x+at.X), round(d.y+at.Y), 2*round(5*max(sin(float32(rl.GetTime())*4+2*float32(i)), 0)))
		}
	}
	switch {
	case u.Dull > 0:
		gauge(x, y, float32(u.Dull)/float32(core.DullFor), locked)
	case u.Polish > 0:
		gauge(x, y, float32(u.Polish)/float32(core.PolishFor), rl.White)
		h.shine(x, y, 120, 40, with(rl.White, pulse(3)))
	default: // one gem for every point he still has to lose
		for i := range core.DullNeeds {
			at := x + float32(20*i) - float32(10*(core.DullNeeds-1))
			diamond(at, y, 11, ink)
			if i < u.Points {
				diamond(at, y, 8, hollow)
			} else {
				diamond(at, y, 8, rl.Color{R: 176, G: 240, B: 255, A: 255})
			}
		}
	}
}

// anchorChain shows in the second part how long the bar stands, and else how many costly hits
// are still needed for the next jolt.
func (h *hud) anchorChain(a *core.LongArm) {
	if a.Part != 2 {
		return
	}
	x, y := float32(betweenX), float32(betweenY)
	if a.Still > 0 {
		gauge(x, y, float32(a.Still)/float32(core.JoltStops), gold)
		return
	}
	for i := range core.JoltNeeds { // links of the chain
		at := rl.Vector2{X: x + float32(22*i) - float32(11*(core.JoltNeeds-1)), Y: y}
		c := locked
		if i < a.Hits() {
			c = gold
		}
		rl.DrawRing(at, 4, 12, 0, 360, 24, ink)
		rl.DrawRing(at, 6, 10, 0, 360, 24, c)
	}
}
