package main

import (
	"math"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of the bosses at the coast, see core/bay.go, and what the
// harder roads look like there.

var (
	plum  = rl.Color{R: 128, G: 106, B: 130, A: 255}
	sheen = rl.Color{R: 214, G: 222, B: 208, A: 255} // of fresh paint
	deep  = rl.Color{R: 28, G: 80, B: 192, A: 255}
	azure = rl.Color{R: 80, G: 168, B: 252, A: 255}
	foam  = rl.Color{R: 244, G: 252, B: 255, A: 255}
	pen   = rl.Color{R: 92, G: 84, B: 100, A: 255}
)

// Steps of what one can see on these two: how wet the painter is, and how far the flag is up.
const (
	wetForms  = 4
	flagForms = 4
)

// bayForm counts the picture of a boss at the coast. ok is false for everybody else.
func bayForm(e *core.Enemy) (n int, ok bool) {
	switch {
	case e.Paint != nil:
		n = int(math.Ceil(float64(e.Paint.Share() * wetForms)))
		return n, n > 0
	case e.Flag != nil:
		n = int(e.Flag.Height() * flagForms)
		return n, n < flagForms
	case e.Slosh != nil:
		return e.Slosh.Small, e.Slosh.Small > 0
	}
	return 0, false
}

// bayPose names what these bosses do that others do not.
func bayPose(e *core.Enemy) string {
	m := e.Bar.Move
	switch {
	case e.Paint != nil && m != nil && m.Skill.Coats:
		return "coat"
	case e.Flag != nil && m != nil && m.Skill.ID == "bearer_salute":
		return "salute"
	}
	return ""
}

// wetPaint shows for how long the paint is wet. As long as it is, every hit is worth more.
func (h *hud) wetPaint(p *core.Paint) {
	if p.Wet == 0 {
		return
	}
	h.shine(tokenX, tokenY, 160, 160, with(sheen, 0.25+0.2*pulse(3)))
	h.around(p.Share(), sheen, false)
	z := 1 + 0.4*max(0, 1-float32(p.Rubbed)/float32(220*time.Millisecond))
	drop := func(grow float32, c rl.Color) {
		for i, half := range [...]float32{1, 2, 4, 6, 8, 9, 9, 8, 6} {
			box(tokenX-half*z-grow, tokenY+(float32(i)*4-20)*z-grow, 2*half*z+2*grow, 4*z+2*grow, c)
		}
	}
	drop(2, ink)
	drop(0, rl.ColorLerp(plum, sheen, 0.45))
	box(tokenX-5*z, tokenY-1*z, 3*z, 9*z, rl.White)
}

// pole shows whether the flag is up. While the hero is about to bring it down it shines.
func (h *hud) pole(e *core.Enemy, hero *core.Fighter) {
	f := e.Flag
	up := f.Down == 0
	h.around(f.Height(), sheen, up && hero.LoadsBig() && hero.Bar.Move.Energy < 0)
	box(tokenX-13, tokenY-20, 5, 40, ink)
	box(tokenX-12, tokenY-19, 3, 38, amber)
	y := tokenY - 17 + 20*(1-f.Height())
	c := sheen
	if !up {
		c = plum
	}
	for i := range 6 { // it blows
		dy := float32(0)
		if up {
			dy = 2 * round(1.2*sin(float32(rl.GetTime())*6-float32(i)))
		}
		x := tokenX - 8 + float32(i)*4
		box(x, y+dy-1, 4, 18, ink)
		box(x, y+dy+1, 4, 14, c)
	}
}

// wave says who gets the next one: whoever hit last. The ring fills until it comes.
func (h *hud) wave(w *core.Slosh) {
	c, dir := azure, float32(1)
	if w.Hero {
		c, dir = greens, -1
	}
	h.around(w.Near(), c, false)
	if w.Near() > 0.75 { // now it matters
		h.shine(tokenX, tokenY, 150, 150, with(c, 0.35+0.3*pulse(3)))
	}
	const z = 2
	m := marks["wave"]
	h.mark("wave", tokenX, tokenY-9, z, solid, foam)
	y := tokenY + m.h*z/2 - 2
	for i := range 6 { // an arrow
		half := float32(6-i) * 1.5
		box(tokenX+dir*(4+float32(2*i))-1, y-half, 2, 2*half, c)
	}
	box(tokenX-dir*5-7, y-2, 14, 4, c)
}

// washed lets paint run over the head and the shoulders of a figure. Like the mud it takes
// the pixels of the figure, so nothing hangs in the air beside it.
func (d drift) washed(t rl.Texture2D, f frame, x, y, alpha float32) {
	x, y = float32(int(x)), float32(int(y))
	const wide = 3
	for i := range int(f.W) / wide {
		k := float32(i)
		tall := round(f.H * (0.16 + 0.07*sin(k*1.7) + 0.05*sin(k*4.1)))
		left := k * wide
		for _, part := range [...]struct {
			from, to float32
			c        rl.Color
		}{{0, tall, d.light}, {tall - 2, tall, d.dark}} {
			rl.DrawTexturePro(t, rl.Rectangle{X: f.X + left, Y: f.Y + part.from, Width: wide, Height: part.to - part.from},
				rl.Rectangle{X: x + (f.Left+left)*pixel, Y: y + (f.Top+part.from)*pixel, Width: wide * pixel, Height: (part.to - part.from) * pixel}, rl.Vector2{}, 0, with(part.c, alpha*0.8))
		}
	}
}

// waterline is where the sea reaches on the deep road: up to the knees.
const waterline = 270

// wade lets the sea, which is only ink on paper here, close over the legs of everybody.
func (s *scene) wade(land rl.Color) {
	l := s.backdrop()
	if l.rough.ID == 0 {
		return
	}
	fine := float32(l.rough.Height) / 270
	left, y, size := s.project(-margin, (waterline-horizonY)/float32(groundY-horizonY))
	row := float32(waterline-216) * fine
	rl.DrawTexturePro(l.rough, rl.Rectangle{Y: row, Width: float32(l.rough.Width), Height: float32(l.rough.Height) - row},
		rl.Rectangle{X: left, Y: y, Width: (screenWidth + 2*margin) * size, Height: (270 - (waterline - 216)) * size}, rl.Vector2{}, 0, land)
	t := float32(s.now.Seconds())
	rings := func(x, wide float32) {
		for i, a := range [...]float32{0.95, 0.65, 0.4} {
			q := float32(i) + mod(t*0.5, 1)
			w := wide * (0.5 + 0.22*q)
			rl.DrawEllipseLines(int32(x), waterline, w, w*0.16, with(pen, a))
			rl.DrawEllipseLines(int32(x), waterline+1, w, w*0.16, with(pen, a*0.7))
		}
	}
	rings(s.foe.home+s.foe.x-s.foe.knock*s.foe.dir, s.foe.ring)
	rings(s.hero.home+s.hero.x-s.hero.knock*s.hero.dir, 74)
	if s.pair.both {
		rings(heroX-s.pair.apart+s.pair.x, 66)
	}
}

// borders are where the two skies meet while the blue one is wide, smaller and small.
var borders = [...]float32{560, 330, 60}

// berths are where he lies then: the wider he is, the further away, or he would cover the hero.
var berths = [...]float32{512, 484, foeX}

// border is the edge between them at a height, uneven like wet paint.
func (s *scene) border(y float32) float32 {
	t := float32(s.now.Seconds())
	return 2 * round((s.tide+26*sin(y/23+t*0.4)+12*sin(y/9)+7*sin(y/3.7+t))/2)
}

// drawBlue lets the other sky come in from the right, behind everybody.
func (s *scene) drawBlue(l *layers, at rl.Rectangle, tint rl.Color) {
	const step = 6
	fine := float32(l.blue.Width) / at.Width
	for y := float32(0); y < at.Height; y += step {
		x := max(s.border(at.Y+y), at.X)
		w := at.X + at.Width - x
		if w <= 0 {
			continue
		}
		rl.DrawTexturePro(l.blue, rl.Rectangle{X: (x - at.X) * fine, Y: y * fine, Width: w * fine, Height: step * fine},
			rl.Rectangle{X: x, Y: at.Y + y, Width: w, Height: step}, rl.Vector2{}, 0, tint)
		box(x-2, at.Y+y, 6, step, with(times(deep, tint), 0.8))
	}
}

// drawSurf is the same edge on the ground: a wave with foam, and a shine of blue behind it.
func (s *scene) drawSurf(land rl.Color) {
	t := float32(s.now.Seconds())
	for y := float32(216); y < 340; y += 4 {
		x, k := s.border(y), (y-200)/90
		box(x, y, screenWidth+margin-x, 4, with(times(azure, land), 0.30))
		wide := 2 * round(k*(7+3*sin(y/5+t*2)))
		box(x-wide, y, wide+4, 4, times(deep, land))
		box(x-wide/2, y, wide/2+2, 4, times(azure, land))
		if sin(y*2.1+t*3) > -0.3 {
			box(x-wide-2, y, 4+wide/3, 4, times(foam, land))
		}
	}
}

// drawTilt is the sign for his wave: the edge of the water in front of everybody rises on
// the side that it will heal, and runs over it when it comes.
func (s *scene) drawTilt() {
	w := s.slosh
	if w == nil {
		return
	}
	t := float32(s.now.Seconds())
	high := 20 + 50*w.Near()*w.Near()
	lean := s.lean
	if after := float32(w.Since) / float32(700*time.Millisecond); w.Waves > 0 && after < 1 {
		high = 20 + 74*(1-smooth(after))
		lean = 1
		if w.Mine {
			lean = -1
		}
	}
	const step, floor = 4, 340
	for x := float32(0); x < screenWidth; x += step {
		u := x / screenWidth
		if lean < 0 {
			u = 1 - u
		}
		u *= abs(lean)
		top := 2 * round((334-high*float32(math.Pow(float64(u), 1.25))+2.4*sin(x/19+t*2.2))/2)
		if top >= floor {
			continue
		}
		box(x, top, step, floor-top, with(deep, 0.62))
		box(x, top, step, min((floor-top)*0.5, 16), with(azure, 0.75))
		box(x, top-2, step, 4+2*round(2*u*(0.6+0.4*sin(x*0.9))), foam)
	}
}
