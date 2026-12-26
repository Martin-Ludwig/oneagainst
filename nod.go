package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of the place where everybody agrees, see core/nod.go: the hands
// that clap over a foe and on the button of the skill they clap for, and what the four bosses
// there add to it.

// The colors of the hands: the one half of the place, the other one, and their cuffs.
var handColors = map[byte]rl.Color{
	'w': {R: 255, G: 248, B: 224, A: 255}, 'd': {R: 240, G: 200, B: 120, A: 255},
	'c': {R: 108, G: 192, B: 176, A: 255}, 'e': {R: 168, G: 144, B: 216, A: 255},
	's': {R: 255, G: 252, B: 232, A: 255},
}

var (
	// claps are two hands that meet, and the same a little apart.
	claps = [...][]string{{
		"     s         s     ",
		"      s   s   s      ",
		"                     ",
		"     ww ww dd dd     ",
		"     ww ww dd dd     ",
		"  ww wwwww ddddd dd  ",
		"  ww wwwww ddddd dd  ",
		"  ww wwwww ddddd dd  ",
		"   wwwwwww ddddddd   ",
		"   wwwwww   dddddd   ",
		"   wwwwww   dddddd   ",
		"   wwwww     ddddd   ",
		"  wwwwww     dddddd  ",
		"  cwwww       dddde  ",
		" cccww         ddeee ",
		" ccccc         eeeee ",
		" cccc           eeee "}, {
		"",
		"",
		"",
		"    ww ww   dd dd    ",
		"    ww ww   dd dd    ",
		" ww wwwww   ddddd dd ",
		" ww wwwww   ddddd dd ",
		" ww wwwww   ddddd dd ",
		"  wwwwwww   ddddddd  ",
		"  wwwwww     dddddd  ",
		"  wwwwww     dddddd  ",
		"  wwwww       ddddd  ",
		" wwwwww       dddddd ",
		" cwwww         dddde ",
		"cccww           ddeee",
		"ccccc           eeeee",
		"cccc             eeee"}}
	// raised is one hand with its fingers apart, for every nod one on the button.
	raised = [...][]string{
		{"  w w w ", "  w w ww", "w w w ww", "w wwwwww", "wwwwwwww", " wwwwww ", " wwwwww ", "  cccc  ", "  cccc  "},
		{" d d d  ", "dd d d  ", "dd d d d", "dddddd d", "dddddddd", " dddddd ", " dddddd ", "  eeee  ", "  eeee  "}}
)

// inked draws a picture of letters in the colors of the hands, with a dark edge.
func inked(rows []string, x, y float32) {
	for _, d := range [...]rl.Vector2{{X: -pixel}, {X: pixel}, {Y: -pixel}, {Y: pixel}, {}} {
		for j, row := range rows {
			for i := 0; i < len(row); {
				from, c := i, row[i]
				edge := d != rl.Vector2{}
				for i < len(row) && (row[i] == c || edge && row[i] != ' ' && c != ' ') {
					i++
				}
				if c == ' ' {
					continue
				}
				color := ink
				if !edge {
					color = handColors[c]
				}
				box(x+d.X+float32(from)*pixel, y+d.Y+float32(j)*pixel, float32(i-from)*pixel, pixel, color)
			}
		}
	}
}

// beat is which of two pictures the i-th of several hands shows, each a little later than the
// one before. shakes says that one more would be too many.
func beat(i int, shakes bool) int {
	hz := 3.2
	if shakes {
		hz = 7
	}
	return (int(rl.GetTime()*hz) + i) % 2
}

// applause draws a pair of hands for every nod above the foe.
func (h *hud) applause(d dial, hero, foe *core.Fighter) {
	p := hero.Applause
	if p == nil || p.Nods == 0 || h.greeting {
		return
	}
	const apart = 46
	y := max(d.top-38, 42)
	if foe.Votes != nil { // over her head they would hide her face, so they are in front of her desk
		y = 222
	}
	shakes := p.Nods >= core.NodsCount(foe)
	grown := 6 * (1 - smooth(float32(p.Since)/float32(140*time.Millisecond)))
	for i := range p.Nods {
		on, x := beat(i, shakes), d.x+(float32(i)-float32(p.Nods-1)/2)*apart-21
		if shakes {
			x += float32(2 - 4*on)
		}
		up := float32(0)
		if i == p.Nods-1 { // the new one jumps
			up = grown
		}
		inked(claps[on], round(x/2)*2, round((y-up)/2)*2)
	}
}

// nodded draws a hand for every nod on the button of the skill that got them.
func (h *hud) nodded(f, foe *core.Fighter, i int, x, top float32) {
	p := f.Applause
	if p == nil || p.Nods == 0 || p.Skill != f.Chains[i].Skill {
		return
	}
	shakes, apart := p.Nods >= core.NodsCount(foe), float32(20)
	if p.Nods > 3 {
		apart = 17
	}
	for n := range p.Nods {
		on := beat(n, shakes)
		at := x + (float32(n)-float32(p.Nods-1)/2)*apart - 8
		if shakes {
			at += float32(2 - 4*on)
		}
		inked(raised[n%2], round(at/2)*2, round((top+73)/2)*2-float32(2*on))
	}
}

// nodPose names what the bosses there do that others do not.
func nodPose(e *core.Enemy) string {
	switch {
	case e.Hedge != nil:
		return hedgePose(e.Hedge)
	case e.Sweater != nil:
		return sweaterPose(e)
	case e.Votes.Glad():
		return "joy"
	case e.Nodder != nil && e.Bar.Move == nil:
		if e.Nodder.Healed > 0 {
			return [...]string{"crook1", "crook2", "crook3"}[min(e.Nodder.Healed, 3)-1]
		}
		if e.Nodder.Hurries() {
			return "fast"
		}
	}
	return ""
}

func hedgePose(h *core.Hedge) string {
	switch {
	case h.Stuck > 0:
		return "stuck"
	case h.Shape == core.Turning:
		return "turn"
	case h.Shape == core.TurningBack:
		return "back"
	case h.Shape == core.Teapot:
		return "tea"
	}
	return ""
}

func sweaterPose(e *core.Enemy) string {
	switch s := e.Sweater; {
	case s.HP > 0:
		return "wrapped"
	case s.Torn && e.Bar.Move == nil:
		return "torn"
	}
	return ""
}

// agreeing picks the picture of a figure of that place whose pose does not simply go round.
func (s *scene) agreeing(fig *figure, foe *core.Fighter) (frame, bool) {
	anim := fig.anims[s.pose]
	switch {
	case anim == nil:
	case s.pose == "ovation":
		if h := foe.Hedge; h != nil && len(anim) >= 4 { // the peacock claps, or the teapot
			anim = anim[:2]
			if h.Shape == core.Teapot {
				anim = fig.anims[s.pose][2:4]
			}
		}
		return loop(anim, s.now, 170*time.Millisecond), true
	case foe.Hedge != nil && foe.Hedge.Turned() < 1 && (s.pose == "turn" || s.pose == "back"):
		return at(anim, foe.Hedge.Turned()), true
	case s.pose == "wrapped": // a ladder runs down while the sleeve wears out
		return at(anim, 0.99*(1-float32(foe.Sweater.HP)/float32(max(foe.Sweater.Whole, 1)))), true
	}
	return frame{}, false
}

// agreed draws what the bosses there are about to do.
func (h *hud) agreed(r *core.Run) {
	switch e := &r.Enemy; {
	case e.Votes != nil:
		h.ballots(e.Votes)
	case e.Nodder != nil:
		h.advice(e.Nodder)
	}
}

const (
	ballotX, ballotY = 364, 312 // next to her HP
	barsX, barsY     = 226, 18
	barsW            = 96
)

// ballots are the three papers that a no goes on. A half cross needs one more hit, a whole one
// that does not count yet waits for the next motion.
func (h *hud) ballots(v *core.Votes) {
	cross := rl.Color{R: 60, G: 48, B: 120, A: 255}
	for i := range core.NoesNeeded {
		x, y := float32(ballotX+22*i), float32(ballotY)
		strokes, waits := 0, false
		switch {
		case i < v.Noes || v.Glad():
			strokes = 2
		case i > v.Noes:
		case v.Ready:
			strokes, waits = 2, true
		case v.Half:
			strokes = 1
		}
		if i == v.Noes-1 && v.Since < 300*time.Millisecond {
			y -= 8 * (1 - smooth(float32(v.Since)/float32(300*time.Millisecond)))
		}
		card, edge := rl.Color{R: 184, G: 176, B: 196, A: 255}, rl.Color{R: 156, G: 148, B: 172, A: 255}
		if strokes > 0 {
			card, edge = rl.Color{R: 255, G: 248, B: 228, A: 255}, rl.Color{R: 140, G: 200, B: 184, A: 255}
		}
		if waits {
			card = rl.ColorLerp(card, gold, pulse(2))
			h.shine(x+8, y+9, 60, 60, with(gold, 0.3+0.3*pulse(2)))
		}
		box(x-2, y-2, 20, 22, ink)
		box(x, y, 16, 18, card)
		box(x+2, y+2, 12, 2, edge)
		for n := range 5 {
			k := float32(n)
			if strokes > 0 {
				box(x+3+2*k, y+6+2*k, 3, 2, cross)
			}
			if strokes > 1 {
				box(x+11-2*k, y+6+2*k, 3, 2, cross)
			}
		}
	}
}

// The heads of the twins, as they stand in the first picture of the figure.
var twinHeads = [...]rl.Rectangle{{X: 18, Y: 0, Width: 30, Height: 25}, {X: 68, Y: 1, Width: 29, Height: 24}}

// twoOfThem draws a bar for each of the twins, with its head in front: the upper one pulls, the
// lower one gets a sleeve ready for both. While they are inside, it says how long that holds.
func (h *hud) twoOfThem(view *scene, e *core.Enemy) {
	s, fig := e.Sweater, view.figures["twins"]
	if s == nil || fig == nil || h.greeting {
		return
	}
	wool := rl.Color{R: 124, G: 184, B: 244, A: 255}
	rows := [...]struct {
		share float32
		c     rl.Color
	}{{0, amber}, {s.Load(), wool}}
	if e.Bar.Move != nil {
		rows[0].share = e.Bar.Progress()
	}
	if s.HP > 0 {
		rows[1].share, rows[1].c = float32(s.HP)/float32(max(s.Whole, 1)), rl.White
	}
	first := fig.anim("idle")[0]
	for i, row := range rows {
		y := float32(barsY + 24*i)
		box(barsX-2, y-2, barsW+4, 12, ink)
		box(barsX, y, barsW, 8, hollow)
		box(barsX, y, 2*round(barsW/2*min(row.share, 1)), 8, row.c)
		src := twinHeads[i]
		src.X, src.Y = src.X+first.X, src.Y+first.Y
		rl.DrawTexturePro(fig.base, src, rl.Rectangle{X: barsX - 36, Y: y - 9, Width: src.Width, Height: src.Height}, rl.Vector2{}, 0, rl.White)
	}
	if s.Since < 500*time.Millisecond && s.HP == 0 && s.Clock > 0 && s.Whole > 0 { // the sleeve broke
		q := 1 - float32(s.Since)/float32(500*time.Millisecond)
		h.shine(barsX+barsW/2, barsY+32, 180, 60, with(rl.White, q))
	}
}

// advised is how long one sees that a neighbour helped.
const advised = 1200 * time.Millisecond

// advice shows what the neighbours have called.
func (h *hud) advice(n *core.Nodder) {
	if n.Helps == 0 || n.Since >= advised {
		return
	}
	sign, x := core.Shield, float32(66)
	if n.Helps%2 == 0 {
		sign, x = core.Haste, 574
	}
	left := min(1, 4*(1-float32(n.Since)/float32(advised)))
	h.shine(x, 126, 90, 90, with(gold, 0.6*left))
	h.status(sign, x, 126, 32*pop(n.Since), with(rl.White, left))
}

// drawNeighbours are the two who live there. They stand at the edges of the last fight, and
// whoever helps raises an arm.
func (s *scene) drawNeighbours() {
	n := s.nodder
	if n == nil {
		return
	}
	for i, name := range neighbours {
		fig := s.figures[name]
		if fig == nil {
			continue
		}
		x, dir := float32(14), float32(1)
		if i == 1 {
			x, dir = 622, -1
		}
		f := loop(fig.anim("idle"), s.now+time.Duration(i)*400*time.Millisecond, 200*time.Millisecond)
		if n.Helps > 0 && (n.Helps+1)%2 == i && n.Since < advised {
			f = at(fig.anim("cast"), 0)
		}
		y := float32(groundY - 14)
		drawAround(s.shadow, x, y+1, 90, 20, 0, white(0.6))
		drawFacing(fig.base, f, x, y, dir, rl.ColorLerp(rl.White, s.here.night, 0.6*s.hush))
	}
}

// neighbours are the figures of the two.
var neighbours = []string{"neighbour", "neighbour_tall"}
