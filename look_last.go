package main

import (
	"slices"
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "last" looks. Its rules lie in core/last.go.

const (
	correctedShown = 1200 * time.Millisecond // the old and the new number of a hit
	fingerUp       = 900 * time.Millisecond  // that she shows that she corrected
	pageTurns      = 520 * time.Millisecond  // the four pictures of a turning page
)

// The middle of the empty page of the Dictionary from its feet, see spot in art/dictionary.py.
const pageX, pageY = 34, 112

var (
	offerFrame = rl.Color{R: 255, G: 208, B: 72, A: 255}
	pointFrame = rl.Color{R: 255, G: 128, B: 168, A: 255}
	redPen     = rl.Color{R: 232, G: 56, B: 72, A: 255}
)

// frameShare goes around the button of skill i, clockwise from the top. It is as long as the
// share of the time that is left.
func (h *hud) frameShare(f *core.Fighter, i int, share float32, c rl.Color) {
	const side, t = float32(skillSize + 12), float32(6)
	x, y := skillX[f.Place(i)], float32(skillY)
	left, top := x-side/2, y-side/2
	h.shine(x, y, 180, 180, with(c, 0.35+0.25*pulse(2)))
	for _, e := range [...]rl.Rectangle{{Width: side, Height: t}, {Y: side - t, Width: side, Height: t}, {Width: t, Height: side}, {X: side - t, Width: t, Height: side}} {
		box(left+e.X-2, top+e.Y-2, e.Width+4, e.Height+4, ink)
	}
	rest := 4 * side * min(max(share, 0), 1)
	run := func() float32 {
		n := 2 * round(min(rest, side)/2)
		rest = max(rest-side, 0)
		return n
	}
	box(left, top, run(), t, c)
	box(left+side-t, top, t, run(), c)
	n := run()
	box(left+side-n, top+side-t, n, t, c)
	n = run()
	box(left, top+side-n, t, n, c)
}

// limitSign hangs at the edge and says above which number a hit is corrected.
func (h *hud) limitSign(c *core.Correction) {
	const x, y = 80, 32
	z := float32(3)
	if c.Old > 0 && c.Since < correctedShown {
		z *= pop(c.Since)
	}
	rl.DrawCircle(x, y, 24, ink)
	rl.DrawCircle(x, y, 22, ivory)
	rl.DrawCircle(x, y, 19, redPen)
	h.text(strconv.Itoa(c.Above), x, y-z*3.5, z, 0.5, rl.White)
}

// correctedHit shows the old number struck through in red and the new one beside it, in the
// air before the foe, so that it covers no face.
func (h *hud) correctedHit(c *core.Correction) {
	if c.Old == 0 || c.Since >= correctedShown {
		return
	}
	alpha := min(1, 4*(1-float32(c.Since)/float32(correctedShown)))
	const x, y = 340, 112
	before := strconv.Itoa(c.Old)
	w := textWidth(before, 3)
	h.text(before, x-6, y+6, 3, 1, with(rl.Color{R: 168, G: 164, B: 176, A: 255}, alpha))
	rl.DrawLineEx(rl.Vector2{X: x - w - 10, Y: y + 22}, rl.Vector2{X: x - 2, Y: y + 10}, 6, with(ink, alpha))
	rl.DrawLineEx(rl.Vector2{X: x - w - 10, Y: y + 22}, rl.Vector2{X: x - 2, Y: y + 10}, 4, with(redPen, alpha))
	h.text(strconv.Itoa(c.New), x+4, y, 5*pop(c.Since), 0, with(rl.White, alpha))
}

// pageLetter writes the letter on the empty page, as long as the picture has that page.
func (h *hud) pageLetter(d *core.Dictionary, r *core.Run, view *scene) {
	a := &view.foe
	if a.fig == nil || !slices.Contains(a.fig.anim("open"), view.picture(a, &r.Enemy.Fighter, &r.Hero)) {
		return
	}
	h.text(d.Letter, a.home+a.x+pageX, groundY-pageY-21, 6, 0.5, ink)
}

// glasses are what the Pointer can lose. While he points, the two pips count the other
// skills. While they are down, the bar says how long he stands.
func (h *hud) glasses(p *core.Pointer) {
	const x, y = 600, 128 // at the edge, he and Tau move through the middle
	down := p.Off > 0
	if p.At == 0 && !down {
		return
	}
	box(x-32, y-18, 64, 46, ink)
	box(x-30, y-16, 60, 42, hollow)
	tip := float32(0)
	if down {
		tip = 6
	}
	for i, at := range [...]float32{x - 13, x + 13} {
		cy := float32(y-2) + tip*float32(i)
		rl.DrawCircle(int32(at), int32(cy), 11, gold)
		rl.DrawCircle(int32(at), int32(cy), 7, ivory)
		box(at-2, cy-2, 4, 4, ink)
	}
	box(x-4, y-4, 8, 2, gold)
	if down {
		box(x-24, y+16, 48, 6, ink)
		box(x-24, y+16, 2*round(24*float32(p.Off)/float32(core.GlassesOff)), 6, amber)
		return
	}
	for i := range core.OtherSkills {
		c := rl.Color{R: 112, G: 100, B: 128, A: 255}
		if i < p.Others {
			c = pointFrame
		}
		box(float32(x-12+16*i), y+14, 8, 8, c)
	}
}

// answerTime runs out above the two buttons.
func answerTime(f *core.Figurehead) {
	a := core.BellArea
	x, y, w := float32(a.X), float32(a.Y)-26, float32(a.W)
	n := 2 * round(w/2*float32(f.Left)/float32(core.LastWordWaits))
	box(x-2, y-2, w+4, 12, ink)
	box(x, y, w, 8, hollow)
	box(x+(w-n)/2, y, n, 8, amber)
}

func init() {
	show(func(c *core.Correction, r *core.Run) display {
		return display{draw: func(h *hud, _ *scene) {
			if h.greeting {
				return
			}
			h.limitSign(c)
			h.correctedHit(c)
		}}
	})
	show(func(d *core.Dictionary, r *core.Run) display {
		s := display{draw: func(h *hud, view *scene) {
			if d.Skill > 0 {
				h.frameShare(&r.Hero, d.Skill, float32(d.Left)/float32(core.WordFree), offerFrame)
				h.pageLetter(d, r, view)
			}
		}}
		switch {
		case d.Turned < pageTurns:
			s.pose = "turn"
		case d.Skill > 0:
			s.pose = "open"
		}
		return s
	})
	show(func(p *core.Pointer, r *core.Run) display {
		s := display{draw: func(h *hud, _ *scene) {
			if p.At > 0 {
				h.frameShare(&r.Hero, p.At, float32(p.Left)/float32(core.PointsStays), pointFrame)
			}
			h.glasses(p)
		}}
		switch {
		case p.Off > 0:
			s.pose = "blind"
		case p.At > 0:
			s.pose = "point"
		}
		return s
	})
	show(func(f *core.Figurehead, r *core.Run) display {
		s := display{peace: f.Arguing, below: func(h *hud) {
			if f.Arguing {
				h.closed = true // no skills and no clock behind the two answers
			}
		}, draw: func(h *hud, _ *scene) {
			if f.Arguing && !f.Closing {
				answerTime(f)
			}
		}}
		switch {
		case f.Closing || f.Answers > 0:
			s.pose = "tired"
		case f.Arguing:
			s.pose = "alone"
		default:
			for _, t := range r.Enemy.Tricks {
				if c, ok := t.(*core.Correction); ok && c.Old > 0 && c.Since < fingerUp {
					s.pose = "correct"
				}
			}
		}
		return s
	})

	base := scenery{
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 236, B: 206, A: 255}},
		},
		night: rl.Color{R: 60, G: 66, B: 110, A: 255},
		rays:  [2]float32{0.3, 0.45},
	}
	emptyDeck := base
	emptyDeck.layers, emptyDeck.stands = "emptydeck", emptydeckStands
	emptyDeck.flower, emptyDeck.tufts = "buoy", "grass"
	lectureHall := base
	lectureHall.layers, lectureHall.stands = "lecture", lectureStands
	lectureHall.flower, lectureHall.tufts = "candle", "floss"
	theBow := base
	theBow.layers, theBow.stands = "bow", bowStands
	theBow.flower, theBow.tufts = "lamp", "buoy"

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{
			"The Empty Deck": emptyDeck, "The Lecture Hall": lectureHall, "The Bow": theBow,
		},
		icons: map[string]string{
			"dictionary_turn_the_page": "deck_word", "dictionary_long_entry": "deck_strike",
			"pointer_tap_tap": "lecture_glasses", "pointer_hard_question": "lecture_chalk",
			"actually_red_note": "deck_footnote", "actually_raised_finger": "lecture_answer",
		},
		looks: map[string]look{
			"Footnote": white("footnote"), "Longest Footnote": white("footnote_big"),
			"Life Ring":          white("lifering"),
			"Most Patient Chair": white("deckchair"), "Quietest Yes-Bird": white("yesbird_big"),
			"Chalk": white("chalk"), "Squeakiest Chalk": white("chalk_big"),
			"The Dictionary": white("dictionary"), "The Pointer": white("pointer"), "Actually": white("actually"),
		},
		rings: map[string]float32{"dictionary": 113, "pointer": 113, "actually": 113, "lifering": 113}, // wide ones need a bigger ring
		hangs: map[string]rl.Vector2{"half_pencil": {X: 580, Y: 172}},                                  // on the wall of the galley, see art/galley.py
		steps: []mapStep{{"ships", "lastword", "map_ships_1"}},
	}.join()
}
