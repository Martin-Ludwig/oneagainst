package main

import (
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the act "sugar" looks. Its rules lie in core/sugar.go.

func init() {
	avenue := scenery{
		layers: "avenue", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 224, A: 255}, {R: 255, G: 242, B: 228, A: 255}},
		},
		night:  rl.Color{R: 72, G: 68, B: 132, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rose", petals: [2]rl.Color{{R: 255, G: 224, B: 240, A: 255}, {R: 180, G: 148, B: 232, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 208, A: 255}, soul: rl.Color{R: 255, G: 248, B: 232, A: 255},
		stands: avenueStands, stairs: "Shouting Side",
		air: []weather{{count: 16, vx: -6, vy: 5, size: 4, color: rl.Color{R: 255, G: 214, B: 232, A: 255}, flicker: 1}}, // confetti for everybody
	}
	shouting := avenue
	shouting.layers, shouting.stands, shouting.stairs = "shouting", shoutingStands, ""
	shelves := avenue
	shelves.layers, shelves.stands, shelves.stairs = "shelves", shelvesStands, "Past the Ovens"
	shelves.flower, shelves.petals = "candle", [2]rl.Color{{R: 255, G: 224, B: 160, A: 255}, {R: 236, G: 192, B: 156, A: 255}}
	shelves.night = rl.Color{R: 56, G: 56, B: 112, A: 255}
	shelves.air = []weather{{count: 12, vx: -3, vy: -5, size: 3, color: rl.Color{R: 224, G: 252, B: 252, A: 255}, flicker: 1.2}} // soap bubbles
	ovens := shelves
	ovens.layers, ovens.stands, ovens.stairs = "ovens", ovensStands, ""
	ovens.night = rl.Color{R: 80, G: 44, B: 88, A: 255}
	baking := avenue
	baking.layers, baking.stands, baking.stairs = "baking", bakingStands, ""

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		icons: map[string]string{
			"portrait_brush": "painter_dab", "portrait_varnish": "painter_coat",
			"layer_crumb": "oven_crust", "layer_slice": "bakery_layers",
			"baker_knead": "bakery_pin", "baker_recipe": "oven_loaf",
		},
		places: map[string]scenery{
			"Compliment Avenue": avenue, "Shouting Side": shouting,
			"The Back Kitchen": shelves, "Past the Ovens": ovens,
			"The Market Square": baking,
		},
		looks: map[string]look{
			"The Portrait": white("portrait"), "Bouquet": white("bouquet"), "Biggest Bouquet": white("bouquet_big"),
			"Applause": white("applause"), "Longest Applause": white("applause_big"),
			"The Seventh Layer": white("seventhlayer"), "Bitter Almond": white("bitteralmond"),
			"Most Honest Almond": white("bitteralmond_big"), "Day-Old Dumpling": white("dumpling_old"),
			"The Baker": white("baker"),
		},
		rings: map[string]float32{"portrait": 113, "portrait_pale": 113, "seventhlayer": 113, "seventhlayer_6": 113,
			"seventhlayer_5": 113, "seventhlayer_4": 113},
		steps: []mapStep{{queue, "baking", "map_smooth_2"}},
		figures: map[string][]string{
			"The Portrait": {"portrait_pale"},
			"The Seventh Layer": {"seventhlayer_6", "seventhlayer_5", "seventhlayer_4", "seventhlayer_3",
				"seventhlayer_2", "seventhlayer_1"},
		},
	}.join()
}

// What the screen has seen of the rules, for what only shows for a moment. The times are
// those of rl.GetTime.
var sugarSeen struct {
	compliments *core.Compliments
	fight       [2]int // stage and turn
	kind        core.Compliment
	turned      float64         // when a compliment was turned down
	fallen      core.Compliment // the one that was
	gloss       core.Pause      // the longest shine that was seen
	contest     *core.BakingContest
	counts      [2]int
	grew        [2]float64
}

const (
	cardFalls = 0.8 // seconds that a turned down card falls
	shyFor    = 1.6 // and that the foe is embarrassed
	bakeAll   = core.BakeNeed
	bakeFifth = core.BakeTaste
)

// praising watches for a compliment that is turned down, and returns how long ago that was.
func praising(c *core.Compliments, r *core.Run) float64 {
	m, now := &sugarSeen, rl.GetTime()
	fight := [2]int{r.Stage, r.Turn}
	layer := 0
	for _, t := range r.Enemy.Tricks {
		if l, ok := t.(*core.SeventhLayer); ok {
			layer = l.Layer
		}
	}
	if m.compliments != c || m.fight != fight {
		m.compliments, m.fight, m.kind, m.turned = c, fight, c.Kind, 0
	}
	if c.Kind == core.NoCompliment && m.kind != core.NoCompliment && (layer == 0 || layer == 6) && r.Enemy.Alive() {
		m.turned, m.fallen = now, m.kind // a layer that ends takes its compliment along
	}
	m.kind = c.Kind
	if m.turned == 0 || c.Kind != core.NoCompliment {
		return cardFalls + shyFor
	}
	return now - m.turned
}

// pixels draws a sign from rows of text, each w a square of two pixels.
func pixels(rows []string, x, y float32, c rl.Color) {
	for j, row := range rows {
		for i, q := range row {
			if q == 'w' {
				box(x+2*float32(i), y+2*float32(j), 2, 2, c)
			}
		}
	}
}

var (
	fistSign  = []string{"  wwwwww ", " ww w w w", "www w w w", "wwwwwwwww", "wwwwwwwww", " wwwwwww ", "  wwwwww ", "  wwwwww "}
	clockSign = []string{"  wwwww  ", " w     w ", "w   w   w", "w   w   w", "w   www w", "w       w", "w       w", " w     w ", "  wwwww  "}
	upSign    = []string{"   w   ", "  www  ", " wwwww ", "wwwwwww", "  www  ", "  www  ", "  www  "}
	downSign  = []string{"  www  ", "  www  ", "  www  ", "wwwwwww", " wwwww ", "  www  ", "   w   "}
	knotSign  = []string{" ww     ww ", "wwww   wwww", "wwwww wwwww", "wwww w wwww", " ww www ww ", "   ww ww   ", "  ww   ww  "}
	waveSign  = []string{"   www     www   ", "  wwwww   wwwww  ", " ww   ww ww   ww ", "ww     www     ww", "                 ", "   www     www   ", "  wwwww   wwwww  ", " ww   ww ww   ww "}
	stampSign = []string{"     www     ", "    wwwww    ", "    wwwww    ", "     www     ", "     www     ", "     www     ", "  wwwwwwwww  ", " wwwwwwwwwww ", " wwwwwwwwwww ", "             ", "wwwwwwwwwwwww"}
	bowSign   = []string{" wwww     wwww ", "wwwwww   wwwwww", "wwwwwww wwwwwww", "wwwwwwwwwwwwwww", "wwwwwwwwwwwwwww", "wwwwww   wwwwww", " wwww     wwww ", "    www www    ", "   www   www   ", "  www     www  "}

	praiseLight = rl.Color{R: 255, G: 248, B: 224, A: 255}
	praiseDark  = rl.Color{R: 76, G: 68, B: 116, A: 255}
	praiseKnot  = rl.Color{R: 184, G: 148, B: 236, A: 255}
)

// card is a compliment. The fist is left and the clock right: what gets better stands on the
// light half with an arrow up, what gets worse on the dark half with an arrow down. After the
// first of two skills a corner is folded over.
func card(x, y, w, alpha float32, kind core.Compliment, bent bool) {
	a := func(c rl.Color) rl.Color { return with(c, alpha) }
	left := x - w/2
	box(left-2, y-2, w+4, 42, a(ink))
	for i, sign := range [...][]string{fistSign, clockSign} {
		good := (i == 0) == (kind == core.PraiseStrong)
		half, mark, arrow, c, ay := praiseLight, rl.Color{R: 44, G: 36, B: 80, A: 255}, upSign, rl.Color{R: 28, G: 128, B: 104, A: 255}, float32(10)
		if !good {
			half, mark, arrow, c, ay = praiseDark, rl.Color{R: 192, G: 180, B: 224, A: 255}, downSign, rl.Color{R: 240, G: 160, B: 144, A: 255}, 14
		}
		hx := left + float32(i)*w/2
		box(hx, y, w/2, 38, a(half))
		if w >= 92 { // a folded card is too narrow for signs
			pixels(sign, hx+4, y+10, a(mark))
			pixels(arrow, hx+26, y+ay, a(c))
		}
	}
	for _, d := range [...][2]float32{{-2, 0}, {2, 0}, {0, -2}, {0, 2}} {
		pixels(knotSign, x-10+d[0], y-12+d[1], a(ink))
	}
	pixels(knotSign, x-10, y-12, a(praiseKnot))
	if bent {
		right, bottom := left+w, y+38
		for i := float32(0); i < 22; i += 2 { // the corner is gone, its back lies on the card
			box(right-i, bottom-22+i, i+2, 2, a(ink))
			box(right-22, bottom-22+i, 22-i, 2, a(rl.Color{R: 216, G: 204, B: 184, A: 255}))
		}
		box(right-24, bottom-24, 2, 26, a(ink))
		box(right-24, bottom-24, 26, 2, a(ink))
	}
}

// painted is the frame that The Portrait puts around the heroes. The light on its upper edge
// runs out with the shine. It leaves the middle free, so it covers nobody.
func (h *hud) painted(share float32) {
	const l, t, w, b = 36, 96, 252, 258 // above the HP and what stands beside them
	wood, lit := rl.Color{R: 184, G: 124, B: 28, A: 255}, rl.Color{R: 240, G: 192, B: 64, A: 255}
	for _, e := range [...][4]float32{{l, t, w, 12}, {l, b - 12, w, 12}, {l, t, 12, b - t}, {l + w - 12, t, 12, b - t}} {
		box(e[0]-2, e[1]-2, e[2]+4, e[3]+4, ink)
	}
	box(l, t, w, 12, lit)
	box(l, b-12, w, 12, wood)
	box(l, t, 8, b-t, lit)
	box(l+8, t+12, 4, b-t-24, wood)
	box(l+w-12, t, 12, b-t, wood)
	box(l+w-12, t+12, 4, b-t-24, lit)
	box(l+14, t+2, w-28, 8, ink)
	box(l+16, t+4, 2*round((w-32)/2*share), 4, rl.Color{R: 255, G: 251, B: 224, A: 255})
	for _, c := range [...][2]float32{{l, t}, {l + w, t}, {l, b}, {l + w, b}} {
		h.shine(c[0], c[1], 40, 40, with(gold, 0.5+0.3*pulse(2)))
		box(c[0]-6, c[1]-6, 12, 12, rl.Color{R: 255, G: 240, B: 160, A: 255})
		box(c[0]-2, c[1]-2, 4, 4, praiseKnot)
	}
}

// layerRule is the plate that names the rule of a layer. A lifted stamp is struck through.
func (h *hud) layerRule(l *core.SeventhLayer) {
	const x, y = 397, 28
	var rows []string
	var c rl.Color
	switch l.Layer {
	case 2:
		rows, c = waveSign, rl.Color{R: 60, G: 140, B: 200, A: 255}
	case 4:
		rows, c = stampSign, rl.Color{R: 92, G: 72, B: 152, A: 255}
	case 6:
		rows, c = bowSign, rl.Color{R: 168, G: 120, B: 224, A: 255}
	default:
		return
	}
	plate := rl.Color{R: 255, G: 250, B: 240, A: 255}
	if l.Lifted {
		plate, c = locked, groove
	} else {
		h.shine(x, y, 90, 70, with(c, 0.3+0.3*pulse(1)))
	}
	box(x-26, y-20, 52, 40, ink)
	box(x-30, y-16, 60, 32, ink)
	box(x-26, y-18, 52, 36, plate)
	box(x-28, y-14, 56, 28, plate)
	pixels(rows, x-float32(len(rows[0])), y-float32(len(rows)), c)
	if l.Lifted {
		for i := float32(0); i < 36; i += 2 {
			box(x-20+i, y+14-i*3/4, 6, 6, ink)
			box(x-18+i, y+16-i*3/4, 2, 2, bad)
		}
	}
}

// cakeBowl is what one of the two has put into the cake: a stroke at the rim for each
// ingredient, every fifth one is taller.
func (h *hud) cakeBowl(x float32, n int, since float64, c rl.Color) {
	const y, w = 26, 6 * bakeAll
	left := float32(x - w/2)
	if since < 0.4 {
		h.shine(x, y+30, 220, 90, with(gold, float32(1-since/0.4)))
	}
	for i, half := range [...]float32{w/2 + 4, w/2 + 4, w/2 + 2, w/2 - 2, w/2 - 8, w/2 - 16, w/2 - 30} {
		row := y + 18 + 4*float32(i)
		box(x-half-4, row, 2*half+8, 6, ink)
	}
	for i, half := range [...]float32{w/2 + 4, w/2 + 4, w/2 + 2, w/2 - 2, w/2 - 8, w/2 - 16, w/2 - 30} {
		row, fill := y+18+4*float32(i), c
		switch i {
		case 0:
			fill = rl.White
		case 4:
			fill = praiseLight
		}
		box(x-half, row, 2*half, 4, fill)
	}
	for i := range bakeAll {
		a, tall := left+6*float32(i), float32(12)
		full := praiseLight
		if i%bakeFifth == bakeFifth-1 {
			tall, full = 18, gold
		}
		box(a-2, y+20-tall-2, 8, tall+2, ink)
		if i < n {
			box(a, y+20-tall, 4, tall, full)
		} else {
			box(a, y+16, 4, 2, rl.Color{R: 132, G: 120, B: 164, A: 255})
		}
	}
}

func init() {
	show(func(c *core.Compliments, r *core.Run) display {
		since := praising(c, r)
		d := display{draw: func(h *hud, _ *scene) {
			const x, y = 255, 20
			switch {
			case c.Kind != core.NoCompliment:
				card(x, y, 92, 1, c.Kind, c.Skills > 0)
			case since < cardFalls:
				q := float32(since / cardFalls)
				card(x+2*round(4*q), y+2*round(30*q*q), 56, 2*(1-q), sugarSeen.fallen, true)
			}
		}}
		if since < shyFor {
			d.pose = "shy"
		}
		return d
	})
	show(func(p *core.Portrait, r *core.Run) display {
		sugarSeen.gloss = max(sugarSeen.gloss, p.Gloss)
		d := display{below: func(h *hud) {
			if p.Gloss > 0 {
				h.painted(float32(p.Gloss) / float32(sugarSeen.gloss))
			}
		}}
		if p.Empty {
			d.form = "_pale"
		}
		switch m := r.Enemy.Bar.Move; {
		case m != nil && m.Big: // it is seen what it loads
		case p.Gloss > core.Pause(3500*time.Millisecond):
			d.pose = "paint"
		case p.Gloss > 0:
			d.pose = "offer"
		case !p.Empty && p.Next > 0 && p.Next < 900*time.Millisecond:
			d.pose = "look"
		}
		return d
	})
	show(func(l *core.SeventhLayer, r *core.Run) display {
		d := display{draw: func(h *hud, _ *scene) { h.layerRule(l) }}
		if l.Layer > 1 {
			d.form = "_" + strconv.Itoa(8-l.Layer)
		}
		if l.Layer == 7 {
			d.pose = "worn"
		}
		return d
	})
	show(func(c *core.BakingContest, r *core.Run) display {
		m, now := &sugarSeen, rl.GetTime()
		if m.contest != c {
			m.contest, m.counts, m.grew = c, [2]int{c.Ours, c.Theirs}, [2]float64{}
		}
		for i, n := range [...]int{c.Ours, c.Theirs} {
			if n > m.counts[i] {
				m.grew[i] = now
			}
			m.counts[i] = n
		}
		d := display{peace: true, draw: func(h *hud, _ *scene) {
			if h.greeting { // the names stand there
				return
			}
			h.cakeBowl(160, c.Ours, now-m.grew[0], rl.Color{R: 76, G: 136, B: 192, A: 255})
			h.cakeBowl(480, c.Theirs, now-m.grew[1], rl.Color{R: 168, G: 120, B: 216, A: 255})
		}}
		switch {
		case c.Tasting > core.Pause(time.Second):
			d.pose = "taste"
		case c.Tasting > 0:
			d.pose = "sour"
		case c.Theirs-c.Ours >= 2: // he waits for us
			d.pose = "peek"
		}
		return d
	})
}
