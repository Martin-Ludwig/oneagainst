package main

import (
	"strconv"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "beak" looks. Its rules lie in core/beak.go.

func init() {
	show(func(k *core.Beak, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) { h.beak(k, r, view) }}
		switch {
		case k.Sneezed:
			d.far = "back"
		case k.In == core.Tau:
			d.pose = "tau_in"
		case k.In == core.Riva:
			d.pose = "riva_in"
		case k.Next != core.Nobody:
			d.pose = "opens"
		}
		return d
	})

	quay := scenery{
		layers: "pier", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 238, B: 212, A: 255}, {R: 255, G: 240, B: 216, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 252, G: 248, B: 232, A: 255}, {R: 144, G: 216, B: 216, A: 255}},
		bloom: rl.Color{R: 224, G: 248, B: 240, A: 255}, soul: rl.Color{R: 236, G: 252, B: 248, A: 255},
		stands: pierStands,
		fars:   []string{"back"},                                                                                            // the pier stands again as soon as he has sneezed
		freed:  true,                                                                                                        // the pier stands again
		air:    []weather{{count: 14, vx: -8, vy: 2, size: 3, color: rl.Color{R: 232, G: 248, B: 248, A: 255}, flicker: 1}}, // spray
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Missing Pier": quay},
		looks: map[string]look{
			"Captain Bill": white("captainbill"),
			"Buoy":         white("buoy"), "First Penguin": {"penguin", rl.Color{R: 255, G: 232, B: 180, A: 255}},
			"Fish Crate": white("fishcrate"), "Ripest Crate": white("fishcrate_big"),
		},
		rings: map[string]float32{"captainbill": 118},
		icons: map[string]string{"bill_peck": "pier_oar", "bill_big_bill": "pier_plank"},
		steps: []mapStep{{"favours", "mind_your_step", "map_favours_3"}, {"favours", "pier", "map_favours_4"}},
	}.join()
}

// beak points at the one who is swallowed next, shows over the boss how long somebody still
// sits in there and marks the skills that hit from inside.
func (h *hud) beak(k *core.Beak, r *core.Run, view *scene) {
	if r.Greeting().On() || !r.Hero.Alive() || !r.Enemy.Alive() {
		return
	}
	of := map[core.Hero]rl.Color{core.Tau: {R: 216, G: 176, B: 128, A: 255}, core.Riva: {R: 255, G: 148, B: 56, A: 255}}
	if k.Next != core.Nobody {
		at, riva := pairAt(view)
		if k.Next == core.Riva {
			at = riva
		}
		x, y := 2*round(at.X/2), 2*round((at.Y-150)/2)+2*round(3*pulse(2))
		h.shine(x, y+8, 80, 60, with(gold, 0.5))
		for _, layer := range [...]struct {
			edge float32
			c    rl.Color
		}{{2, ink}, {0, of[k.Next]}} {
			e := layer.edge
			box(x-6-e, y-12-e, 12+2*e, 14+2*e, layer.c)
			for i := range 6 {
				w := float32(28 - 4*i)
				box(x-w/2-e, y+float32(2+2*i)-e, w+2*e, 2+2*e, layer.c)
			}
		}
	}
	if k.In == core.Nobody {
		return
	}
	const x, y = 590, 96 // beside the boss, clear of its beak and head
	timeRing(x, y, float32(k.Left)/float32(core.GulpKeeps), of[k.In])
	h.write("+"+strconv.Itoa(core.InsideHits-100), x, y-10, 2, 0.5, 0, ivory)
	hero := &r.Hero
	for i := 1; i < len(hero.Chains) && i <= 4; i++ {
		_, c := hero.Ahead(i)
		p := core.PieceFor(c.Skill)
		if p <= 0 || core.Pieces[p].Hers != (k.In == core.Riva) || !c.Next().Hits() {
			continue
		}
		bx, by := skillX[hero.Place(i)]+skillSize/2-18, float32(skillY-skillSize/2+10)
		h.shine(bx, by, 90, 70, with(gold, 0.3+0.3*pulse(2)))
		box(bx-23, by-14, 46, 28, ink)
		box(bx-21, by-12, 42, 24, of[k.In])
		h.write("+"+strconv.Itoa(core.InsideHits-100), bx, by-12, 2, 0.5, 0, ink)
	}
}
