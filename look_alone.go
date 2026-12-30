package main

import (
	"slices"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "alone" looks. Its rules lie in core/alone.go.

const (
	potsX, potsY = 320, 250 // the casseroles stand on the floor between the two, above the button
	patShown     = 900 * time.Millisecond
	potFalls     = 300 * time.Millisecond
	looksFor     = 2500 * time.Millisecond // over her shoulder, when she asks for no applause
)

// A hand that is raised to wave. The one that hangs is the same upside down.
var (
	raisedHand = []string{
		"    ww ww    ",
		"    ww ww    ",
		" ww ww ww    ",
		" ww ww ww    ",
		" ww ww ww ww",
		" ww ww ww ww",
		" wwwwwwww ww",
		" wwwwwwwwwww",
		" wwwwwwwwwww",
		"  wwwwwwwww ",
		"   wwwwwww  ",
		"   wwwwww   ",
	}
	hungHand = func() []string {
		rows := slices.Clone(raisedHand)
		slices.Reverse(rows)
		return rows
	}()
)

func init() {
	show(func(g *core.Goose, r *core.Run) display {
		d := display{draw: func(h *hud, view *scene) { h.casseroles(g, view) }}
		switch {
		case g.Sits > 0:
			d.pose, d.him, d.her = "glad", "sit", "sit"
		case g.Patted < patShown && g.Potted < patShown:
			d.pose = "offers"
		case g.Patted < patShown:
			d.pose = "pats"
		}
		return d
	})
	show(func(p *core.Recital, r *core.Run) display {
		d := display{far: "philippa", pose: "plays"} // the piano is hers, so the room has none
		switch {
		case r.Enemy.Parted:
			d.pose = "nods"
		case p.Heard >= core.ListensAfter && p.Heard < core.ListensAfter+looksFor:
			d.pose = "looks"
		}
		return d
	})
	show(func(*core.Noise, *core.Run) display { return display{} })
	boats := scenery{
		layers: "ringboats", stands: ringboatsStands, stairs: "Soup Boats", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 220, A: 255}, {R: 255, G: 236, B: 226, A: 255}},
		},
		night:  rl.Color{R: 70, G: 72, B: 130, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rime", petals: [2]rl.Color{{R: 255, G: 248, B: 240, A: 255}, {R: 120, G: 168, B: 208, A: 255}},
		bloom: rl.Color{R: 255, G: 236, B: 216, A: 255}, soul: rl.Color{R: 255, G: 246, B: 236, A: 255},
		air: []weather{{count: 12, vx: -3, vy: -5, size: 4, color: rl.Color{R: 255, G: 248, B: 240, A: 255}, flicker: 1}}, // steam from the pots
	}
	soup := boats
	soup.stairs = ""
	room := boats
	room.layers, room.stands, room.stairs = "oneroom", oneroomStands, "The Bushes"
	room.fars = []string{"philippa"} // the same room without the piano
	room.petals = [2]rl.Color{{R: 248, G: 255, B: 236, A: 255}, {R: 112, G: 164, B: 132, A: 255}}
	room.bloom, room.soul = rl.Color{R: 255, G: 232, B: 180, A: 255}, rl.Color{R: 255, G: 244, B: 214, A: 255}
	room.air = []weather{{count: 10, vx: -2, vy: -3, size: 3, color: rl.Color{R: 255, G: 232, B: 176, A: 255}, glows: true, flicker: 1}} // dust in the lamplight
	bushes := room
	bushes.stairs = ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Ring of Boats": boats, "Soup Boats": soup,
			"One Room": room, "The Bushes": bushes,
		},
		looks: map[string]look{
			"Casserole": white("casserole"), "Hottest Casserole": white("casserole_big"),
			"Get-Well Card": white("card"), "Loudest Card": white("card_big"),
			"Metronome": white("metronome"), "Strictest Metronome": white("metronome_big"),
			"House Plant": white("houseplant"), "Last Windup": white("windup"),
			"The Concerned Goose": white("goose"), "Philippa": white("philippa"),
		},
		rings: map[string]float32{"goose": 113, "philippa": 113},
		icons: map[string]string{
			"goose_pat_pat": "ringboats_oar", "goose_sit_down": "ringboats_casserole",
			"philippa_scales": "oneroom_lid", "philippa_second_movement": "oneroom_piano",
		},
		figures: map[string][]string{"The Concerned Goose": {"potring"}},
		steps:   []mapStep{{"quietside", "number_31", "map_quietside_2"}},
	}.join()
}

// peaceSign is what leaving in peace shows, wherever that is possible.
func peaceSign(r *core.Run) (d display, ok bool) {
	if len(r.Area.Peaceful) == 0 && !r.Enemy.Peaceful {
		return d, false
	}
	d.draw = func(h *hud, _ *scene) { h.peaceful(r) }
	if r.Enemy.Parted && !r.Enemy.Boss {
		d.pose = "wave"
	}
	return d, true
}

// casseroles are those in the ring. The last one comes from above, and while the two sit a
// bar says for how long.
func (h *hud) casseroles(g *core.Goose, view *scene) {
	fig := view.figure("potring")
	switch {
	case g.Sits > 0:
		if g.Potted < potFalls { // the third one, then all are gone
			drawFrame(fig.base, fig.anim("fall")[2], potsX, potsY, rl.White)
		}
		share := float32(g.Sits) / float32(core.PotsHold)
		box(potsX-42, 206, 84, 14, ink)
		box(potsX-40, 208, 80, 10, hollow)
		box(potsX-40, 208, 2*round(40*share), 10, gold)
	case g.Pots > 0:
		f := fig.anim([...]string{"one", "two", "three"}[min(g.Pots, 3)-1])[0]
		if g.Potted < potFalls {
			f = fig.anim("fall")[min(g.Pots, 3)-1]
		}
		drawFrame(fig.base, f, potsX, potsY, rl.White)
	}
}

// peaceful shows an empty bar above a foe who never attacks, and the button to leave.
func (h *hud) peaceful(r *core.Run) {
	if r.Enemy.Peaceful && r.Enemy.Alive() && !r.Enemy.Parted && !h.greeting {
		box(foeX-78, 40, 156, 14, ink)
		box(foeX-76, 42, 152, 10, rl.Color{R: 92, G: 86, B: 116, A: 255})
	}
	for _, b := range r.Buttons {
		if b.Label == core.TextLeavePeace {
			h.farewell(b)
		}
	}
}

// farewell is the button to leave in peace: a hand waves on it, and hangs while the button
// is grey.
func (h *hud) farewell(b core.Button) {
	a := b.Area
	x, y, w := float32(a.X), float32(a.Y)+4, float32(a.W)
	face, edge, c := rl.Color{R: 60, G: 116, B: 104, A: 255}, rl.Color{R: 112, G: 176, B: 156, A: 255}, ivory
	hand, skin, dx := raisedHand, rl.Color{R: 255, G: 220, B: 176, A: 255}, 2*round(2*(pulse(1.5)-0.5))
	if b.Disabled {
		face, edge, c = rl.Color{R: 76, G: 70, B: 88, A: 255}, rl.Color{R: 96, G: 90, B: 108, A: 255}, rl.Color{R: 164, G: 156, B: 176, A: 255}
		hand, skin, dx = hungHand, c, 0
	}
	box(x-2, y-2, w+4, 52, ink)
	box(x, y, w, 48, face)
	box(x, y, w, 2, edge)
	sketch(hand, x+18+dx, y+12, skin)
	if !b.Disabled { // it moves
		for _, at := range [...]float32{x + 10, x + 48} {
			box(at, y+10, 2, 8, ivory)
		}
	}
	h.write(b.Label, x+w/2+22, y+14, 3, 0.5, 0, c)
	if h.keys {
		h.key(keyNames[core.KeySelect], x+w, y+4)
	}
}
