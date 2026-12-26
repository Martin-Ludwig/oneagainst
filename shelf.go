package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of the sea floor, see core/pull.go: who drifts and who holds
// on, the hand of somebody whom nobody can see, and what the boss puts on over nothing.

// adrift is how far a pull takes a figure, in pixels.
const adrift = 26

var (
	chainOpen  = rl.Color{R: 140, G: 152, B: 184, A: 255}
	chainShut  = rl.Color{R: 244, G: 252, B: 255, A: 255}
	chainRim   = rl.Color{R: 140, G: 228, B: 255, A: 255}
	chainTrack = rl.Color{R: 60, G: 80, B: 120, A: 255}
	seaPale    = rl.Color{R: 140, G: 156, B: 180, A: 255}
	seaDull    = rl.Color{R: 86, G: 100, B: 128, A: 255}
	seaGhost   = rl.Color{R: 150, G: 200, B: 232, A: 255}
	chainLight = rl.Color{R: 88, G: 176, B: 255, A: 255}
)

var (
	linksShut = [...]string{
		" wwwwwww     ",
		"ww     ww    ",
		"ww   wwwwwww ",
		"ww  ww ww  ww",
		"ww  ww ww  ww",
		" wwwwwww   ww",
		"    ww     ww",
		"     wwwwwww "}
	linksOpen = [...]string{
		" wwwww         ",
		"ww   ww   w    ",
		"ww       w     ",
		"ww         www ",
		"ww   ww      ww",
		" wwwww       ww",
		"        ww   ww",
		"         wwwww "}
)

// costume is how one of the boss's looks: its figure and its cloth.
var costumes = map[core.Costume]struct {
	form  string
	cloth rl.Color
}{
	core.Helmet: {"_helm", rl.Color{R: 216, G: 156, B: 48, A: 255}},
	core.Beard:  {"_beard", rl.Color{R: 240, G: 236, B: 244, A: 255}},
	core.Plumes: {"_plumes", rl.Color{R: 168, G: 132, B: 216, A: 255}},
}

// hemForm names what she looks like in what she wears, or with nothing left.
func hemForm(e *core.Enemy) string {
	if e.Empty() {
		return "_empty"
	}
	return costumes[e.Hem.Wears].form
}

// flows keeps what the pull does to the picture.
func (s *scene) flows(r *core.Run) {
	s.pull = r.Pull
	s.late = r.Area.Midway.After > 0 && r.Stage > r.Area.Midway.After
	s.shed(r.Enemy.Hem)
	if r.Area.Midway.After == r.Stage { // the pictures of the scene are there when it begins
		for _, slide := range r.Area.Midway.Scene.Slides {
			fetch([]string{pictureOf(slide)})
		}
	}
}

// shed lets the cloth of a costume fly away when it falls.
func (s *scene) shed(h *core.Hem) {
	if h == nil {
		s.worn = core.NoCostume
		return
	}
	if s.worn != core.NoCostume && h.Wears != s.worn {
		c := costumes[s.worn].cloth
		s.flash, s.flashOf, s.flashAt = max(s.flash, 0.6), c, rl.Vector2{X: s.foe.home + s.foe.x, Y: 200}
		for i := range 40 {
			angle := float32(i) / 40 * 6.283
			s.add(particle{x: s.foe.home + s.foe.x + 46*cos(angle), y: 196 + 60*sin(angle), vx: 60 + 90*cos(angle), vy: -70 + 60*sin(angle), gravity: 130,
				life: 0.8 + 0.02*float32(i%20), size: 4 + 2*float32(i%3), color: rl.ColorLerp(c, rl.White, 0.3*float32(i%2))})
		}
	}
	s.worn = h.Wears
}

// drifting is the picture of somebody whom the pull has got.
func (s *scene) drifting(fig *figure) frame {
	if anim := fig.anims["drift"]; anim != nil {
		return loop(anim, s.now, 130*time.Millisecond)
	}
	return at(fig.anim("hurt"), 0.3)
}

// drawGhosts shows for a moment where somebody stood who drifts.
func drawGhosts(fig *figure, f frame, x, y, off float32) {
	if off < 2 {
		return
	}
	drawFrame(fig.base, f, x-off, y, rl.Fade(seaGhost, 0.25))
	drawFrame(fig.base, f, x-off/2, y, rl.Fade(seaGhost, 0.45))
}

// unseen reports whether the move is one of hers while nobody knows whose it is. Tau only
// watches then.
func unseen(f *core.Fighter, m *core.Move) bool {
	return f.Strange && m != nil && core.Pieces[core.PieceFor(m.Skill)].Hers
}

// drawSomebody lets a chain or a shield come in from the edge for those moves, and in the
// end the whole chain lies between her hand and the light.
func (s *scene) drawSomebody(hero *core.Fighter, front bool) {
	fig := s.figures["somebody"]
	if fig == nil || !hero.Alive() {
		return
	}
	if s.pull != nil && s.pull.Last && !front {
		s.light(func() {
			drawAround(s.glow, 330, 150, 800, 220, 0, rl.Fade(chainLight, 0.24))
			drawAround(s.glow, 330, 0, 760, 520, 0, rl.Fade(rl.Color{R: 255, G: 248, B: 216, A: 255}, 0.3))
		})
		drawFrame(fig.base, loop(fig.anim("held"), s.now, 260*time.Millisecond), -20, 236, rl.White)
		return
	}
	m := acting(hero)
	if !unseen(hero, m) || m.Aims() == front {
		return
	}
	name, y := "hand", float32(222)
	if front {
		name, y = "plate", 226
	}
	share := hero.Bar.Progress() * 0.55
	if m == hero.Last.Move && hero.Bar.Move != m || hero.Last.Move == m && hero.Last.Age < 220*time.Millisecond {
		share = 0.99
	}
	f := at(fig.anim(name), share)
	s.light(func() {
		drawAround(s.glow, 60+150*share, y, 160+300*share, 130, 0, rl.Fade(chainLight, 0.45))
	})
	drawFrame(fig.base, f, 0, y, rl.White)
}

// chained is the sign beside the HP of the heroes: two links that hold on to each other
// while a rim runs out, or that lie apart.
func (h *hud) chained(p *core.Pull, hero *core.Fighter) {
	if p == nil || !hero.Alive() {
		return
	}
	const x, y = 134, 311
	hold := p.Holds()
	if hold <= 0 {
		sketch(linksOpen[:], x-15, y-8, chainOpen)
		return
	}
	d := dial{x: x, y: y, r: 20}
	rl.DrawCircle(x, y, 24, ink)
	d.arc(d.r, 0, 1, 4, chainTrack)
	d.arc(d.r, 0, hold, 4, chainRim)
	sketch(linksShut[:], x-13, y-8, chainShut)
	if hold > 0.93 { // it has just snapped shut
		h.shine(x, y, 90, 90, with(chainRim, (hold-0.93)*14))
	}
}

// slack is the ring of heroes who drift: pale, in waves, and it does not go on.
func (h *hud) slack(d dial, f *core.Fighter) {
	p, t := float32(0), float32(rl.GetTime())
	if f.Bar.Move != nil {
		p = f.Bar.Progress()
	}
	const steps = 72
	for _, wide := range [...]float32{11, 5} {
		for i := range steps {
			a, b := float32(i)/steps, float32(i+1)/steps
			c, w := seaPale, wide
			if a >= p {
				c, w = seaDull, wide-2
			}
			if wide > 6 {
				c = ink
			}
			x0, y0 := d.at(a, d.r+5*sin(a*6.283*9+t*3))
			x1, y1 := d.at(b, d.r+5*sin(b*6.283*9+t*3))
			rl.DrawLineEx(rl.Vector2{X: x0, Y: y0}, rl.Vector2{X: x1, Y: y1}, w, c)
		}
	}
}

// clothed is the bar of a costume above the HP of the boss: cloth with a seam and a torn end.
func (h *hud) clothed(e *core.Hem) {
	if !e.Wearing() || e.Whole == 0 {
		return
	}
	const w = 84
	const x, y = foeX - w/2, 278
	box(x-2, y-2, w+4, 16, ink)
	box(x, y, w, 12, rl.Color{R: 52, G: 64, B: 92, A: 255})
	c := costumes[e.Wears].cloth
	end := int(w*float32(e.Cloth)/float32(e.Whole)) / 2 * 2
	for i := 0; i < end; i += 2 {
		high, tint := float32(12), c
		if i >= end-6 {
			high -= float32(2 * (i / 2 % 3))
		}
		if i/6%2 == 1 {
			tint = rl.ColorLerp(c, ink, 0.16)
		}
		box(x+float32(i), y, 2, high, tint)
		if i%8 < 4 && i < end-6 {
			box(x+float32(i), y+2, 2, 2, rl.Color{R: 255, G: 252, B: 240, A: 255})
		}
	}
}

// looks draws the things of a still that can be looked at, and what is said about the one
// that was.
func (h *hud) looks(s *core.Story, in float32) {
	last := len(s.Buttons) - 1
	for i, b := range s.Buttons {
		if i == last && !h.keys {
			h.deed(b)
			continue
		}
		h.action(b.Label, b.Area, h.keys && i == s.Selected)
	}
	if h.keys {
		b := s.Buttons[max(s.Selected, 0)].Area
		h.key("A", float32(b.X+b.W), float32(b.Y+8))
	}
	y := float32(52)
	for _, line := range s.Slide().Lines {
		box(0, y-18, screenWidth, 52, with(ink, 0.72))
		y = h.paragraph(line, 320, y, 2, 0.5, 600, with(ivory, in)) + 8
	}
}

// somebodys reports whether the blow came from the edge and not from Tau.
func (s *scene) somebodys(m *core.Move) bool {
	return s.pull != nil && !s.pair.both && core.Pieces[core.PieceFor(m.Skill)].Hers
}
