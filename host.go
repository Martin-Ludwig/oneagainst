package main

import (
	"math"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of the bosses in the first world of the second saga, see
// core/august.go, core/whistle.go and core/lid.go, and what lies on the harder road of a
// fork, see core/fork.go.

var (
	aqua   = rl.Color{R: 96, G: 206, B: 214, A: 255}
	cream  = rl.Color{R: 255, G: 246, B: 222, A: 255}
	sunny  = rl.Color{R: 255, G: 206, B: 96, A: 255}
	carrot = rl.Color{R: 250, G: 146, B: 52, A: 255}
	greens = rl.Color{R: 112, G: 176, B: 84, A: 255}
	lilac  = rl.Color{R: 216, G: 178, B: 240, A: 255}
)

// hostPose names what these bosses do that others do not.
func hostPose(r *core.Run) string {
	e, m := &r.Enemy, r.Enemy.Bar.Move
	if e.Lifts {
		return liftPose(e)
	}
	if _, fell := e.Pile(); fell {
		return "buried"
	}
	switch {
	case m != nil && m.Skill.Loose && e.Nibbles:
		return "eat"
	case m != nil && m.Skill.Loose && e.Shaky(&r.Hero):
		return "shaky"
	case m != nil && m.Skill.Loose:
		return "scoop"
	case m != nil && m.Skill.Knits:
		return "knit"
	case e.Whistle != nil && e.Whistle.Raised() && !e.LoadsBig():
		return "flip"
	case e.Whistle != nil && m == nil && e.Whistle.Turns > 0 && e.Whistle.Age < 400*time.Millisecond:
		return "whistle"
	case m == nil && e.Scarf:
		return "wrapped"
	}
	return ""
}

// hosted draws the sign of the rule between the two.
func (h *hud) hosted(r *core.Run) {
	switch e := &r.Enemy; {
	case r.Lid != nil && r.Lid.Open:
		h.august(r.Lid)
	case e.Post != nil:
		h.yesterdays(r)
	case e.Oven != nil:
		h.thermometer(e.Oven)
	case e.Ears != nil:
		h.ears(e.Ears)
	case e.Lifts:
		if load, fell := e.Carries(); load != core.NoLoad {
			h.lifted(e, load, fell, e.Shaky(&r.Hero))
		}
	case e.Heaps:
		if share, fell := e.Pile(); share > 0 {
			h.heaped(share, fell, e.Shaky(&r.Hero))
		}
	case e.Nibbles:
		h.carrots(e, e.Shaky(&r.Hero))
	case e.Whistle != nil:
		h.whistle(e.Whistle)
	case e.Paint != nil:
		h.wetPaint(e.Paint)
	case e.Flag != nil:
		h.pole(e, &r.Hero)
	case e.Slosh != nil:
		h.wave(e.Slosh)
	case e.Asking != nil:
		h.question(e)
	case e.Rails != nil:
		h.track(e.Rails)
	case e.House != nil && e.House.Tips:
		h.cup(e.House)
	case e.Temper != nil && e.Boss:
		h.tempered(e.Temper)
	case e.Votes != nil || e.Nodder != nil:
		h.agreed(r)
	case r.Lid != nil:
		h.knitted(e)
	}
}

// around fills a ring around the sign. It shines as soon as the hero is about to knock
// over what the foe is loading.
func (h *hud) around(share float32, c rl.Color, shaky bool) {
	if shaky {
		c = rl.ColorLerp(gold, rl.White, pulse(3))
		h.shine(tokenX, tokenY, 150, 150, with(gold, 0.4+0.3*pulse(3)))
	}
	token(with(locked, 0.6))
	if share > 0 {
		rl.DrawRing(rl.Vector2{X: tokenX, Y: tokenY}, tokenR+1, tokenR+6, -90, -90+360*min(share, 1), 40, c)
	}
}

// heaped is how high the snow is. The crack says that it does not stand firmly.
func (h *hud) heaped(share float32, fell, shaky bool) {
	h.around(share, ivory, shaky || fell)
	d := snowed
	high := 8 + 26*share
	if fell {
		high = 8
	}
	d.heap(tokenX, tokenY+16, 40, high, 1)
	if !fell {
		x, y := float32(tokenX), tokenY+16-high
		for i := range 4 {
			if dy := float32(4 * i); dy < high-6 {
				box(x+float32(2*(i%2*2-1)), y+4+dy, 3, 5, d.dark)
			}
		}
	}
}

// carrots counts what is left in the coat.
func (h *hud) carrots(e *core.Enemy, shaky bool) {
	share := float32(0)
	if m := e.Bar.Move; m != nil && m.Skill.Loose {
		share = e.Bar.Progress()
	}
	h.around(share, carrot, shaky)
	for i, y := range [...]float32{8, 7, 5, 3, 2} { // it points down
		box(tokenX-12-y/2-1, tokenY-9+float32(i)*4, y+2, 6, ink)
	}
	for i, y := range [...]float32{8, 7, 5, 3, 2} {
		box(tokenX-12-y/2, tokenY-8+float32(i)*4, y, 4, carrot)
	}
	for _, x := range [...]float32{-4, 0, 4} {
		box(tokenX-13+x, tokenY-15-abs(x)/2*-1, 3, 7, greens)
	}
	c := ivory
	if e.Carrots == 0 {
		c = locked
	}
	h.text(strconv.Itoa(e.Carrots), tokenX+10, tokenY-13, 4, 0.5, c)
}

// whistle points to whoever has the turn, and the ring runs out with it.
func (h *hud) whistle(w *core.Whistle) {
	c, dir := sunny, float32(1)
	if w.Hero {
		c, dir = aqua, -1
	}
	if w.Cue() { // the best moment there is
		h.shine(tokenX, tokenY, 190, 190, with(gold, 0.55+0.3*pulse(3)))
	}
	token(with(locked, 0.6))
	edge := c
	if w.Raised() {
		edge = rl.ColorLerp(c, rl.White, pulse(4))
	}
	rl.DrawRing(rl.Vector2{X: tokenX, Y: tokenY}, tokenR+1, tokenR+6, -90, -90+360*w.Left(), 40, edge)
	z := 1 + 0.35*max(0, 1-float32(w.Age)/float32(250*time.Millisecond))
	arrow := func(grow float32, c rl.Color) {
		for i := range 8 { // steps instead of a slope, like every sign
			half := (float32(8-i)*2 + grow) * z
			box(tokenX+dir*(float32(2*i)+1)*z-z-grow/2, tokenY-half, 2*z+grow, 2*half, c)
		}
		x := float32(tokenX) - 14*z
		if dir < 0 {
			x = tokenX
		}
		box(x-grow, tokenY-(5*z+grow), 14*z+2*grow, 2*(5*z+grow), c)
	}
	arrow(2, ink)
	arrow(0, c)
}

// towel lies on the side of whoever has the turn.
func towel(w *core.Whistle) {
	if w == nil {
		return
	}
	const wide, tall, slant, stripes = 116, 20, 8, 10
	x, from := float32(foeX), float32(heroX-40)
	if w.Hero {
		x, from = from, x
	}
	if q := float32(w.Age) / float32(220*time.Millisecond); q < 1 && w.Turns > 0 { // it is pulled over
		x = from + (x-from)*smooth(q)
	}
	quad := func(x0, x1, y0, y1 float32, c rl.Color) {
		lean := func(y float32) float32 { return slant * (y1 - y) / (y1 - y0) }
		a, b := rl.Vector2{X: x0 + lean(y0), Y: y0}, rl.Vector2{X: x0 + lean(y1), Y: y1}
		d, e := rl.Vector2{X: x1 + lean(y1), Y: y1}, rl.Vector2{X: x1 + lean(y0), Y: y0}
		rl.DrawTriangle(a, b, d, c)
		rl.DrawTriangle(a, d, e, c)
	}
	top := float32(groundY - 6)
	quad(x-wide/2-3, x+wide/2+3, top-2, top+tall+3, ink)
	for i := range stripes {
		c := [...]rl.Color{aqua, cream, sunny, cream}[i%4]
		quad(x-wide/2+float32(i)*wide/stripes, x-wide/2+float32(i+1)*wide/stripes, top, top+tall, c)
	}
}

// knitted counts the stitches on the needles, or shows the scarf that is done.
func (h *hud) knitted(e *core.Enemy) {
	n := e.Stitches()
	if n == 0 && !e.Scarf {
		return
	}
	token(with(lilac, 0.7))
	if e.Scarf && n == 0 {
		h.shine(tokenX, tokenY, 110, 110, with(lilac, 0.4))
		for i := range 5 { // the stripes of a scarf, and its fringe
			box(tokenX-16+float32(i)*7, tokenY-10, 7, 14, [...]rl.Color{lilac, rl.White}[i%2])
		}
		for i := range 3 {
			box(tokenX+6+float32(i)*4, tokenY+4, 2, 10, lilac)
		}
		return
	}
	for i := range 3 {
		x, c := float32(tokenX-15+i*15), with(locked, 0.4)
		if i < n {
			c = rl.White
			if i == n-1 {
				c = rl.ColorLerp(rl.White, lilac, pulse(2))
			}
		}
		box(x-5, tokenY-8, 4, 10, c) // one stitch is a small V
		box(x+1, tokenY-8, 4, 10, c)
		box(x-3, tokenY+2, 6, 6, c)
	}
	box(tokenX-24, tokenY+9, 48, 3, ivory)
}

// august is how far the lid is down. It takes the place of the HP.
func (h *hud) august(l *core.Lid) {
	const x, y, wide, tall = 180, 46, 280, 18
	h.text(core.TextAugust, 320, y-26, 3, 0.5, sunny)
	box(x-4, y-4, wide+8, tall+8, ink)
	box(x, y, wide, tall, rl.Color{R: 72, G: 52, B: 64, A: 255})
	c := gold
	if l.Gusts > 0 && l.Gust < 300*time.Millisecond { // the summer pushes back
		c = rl.ColorLerp(bad, gold, float32(l.Gust)/float32(300*time.Millisecond))
	}
	box(x, y, wide*l.Share(), tall, c)
	box(x, y, wide*l.Share(), 4, rl.ColorLerp(c, rl.White, 0.4))
	for i := 1; i < 4; i++ {
		box(x+float32(i*wide/4)-1, y, 2, tall, with(ink, 0.5))
	}
}

// drawCrate shows what this is all about. The lid moves before it blows, and light comes
// out as far as it is open.
func (s *scene) drawCrate() {
	l, fig := s.crate, s.figures["summerbox"]
	if l == nil || fig == nil {
		return
	}
	const x, y = 320, groundY - 16
	const gusty = 6 * time.Second
	open := float32(0)
	switch {
	case l.Open:
		open = 1 - l.Share()
	case l.Gusts > 0 && l.Gust < 500*time.Millisecond:
		open = 1 - float32(l.Gust)/float32(500*time.Millisecond)
	case l.Since > 0:
		open = 0.35 * smooth((float32(l.Gust)/float32(gusty)-0.7)/0.3)
	}
	f := at(fig.anim("open"), min(open, 0.99))
	drawAround(s.shadow, x, y+1, 150, 28, 0, white(0.7))
	drawFrame(fig.base, f, x, y, rl.Color{R: 206, G: 196, B: 208, A: 255}) // it stands behind them
	if open == 0 {
		return
	}
	s.light(func() {
		t := float32(s.now.Seconds())
		drawAround(s.glow, x, y-80, 190+170*open, 150+190*open, 0, rl.Fade(sunny, open*(0.55+0.1*sin(t*5))))
		if l.Gust < 500*time.Millisecond { // it goes over everybody
			q := float32(l.Gust) / float32(500*time.Millisecond)
			drawAround(s.ring, x, y-60, 120+760*q, 90+420*q, 0, rl.Fade(sunny, 0.8*(1-q)))
		}
		for i := range 10 {
			q := mod(t*0.5+float32(i)*0.31, 1)
			drawAround(s.glow, x+sin(float32(i)*2.4+t)*(20+90*q), y-70-150*q, 14, 14, 0, rl.Fade(cream, open*(1-q)))
		}
	})
}

// drawDrift lies in front of a foe from the harder road.
func (s *scene) drawDrift(foe, hero *core.Fighter) {
	d, a := s.here.drift, &s.foe
	if d.light.A == 0 {
		return
	}
	if d.blades != "" {
		if t := s.backdrop().blades; t.ID > 0 {
			s.layer(t, 0, d.top, float32(t.Height)*pixel, rl.White)
		}
		return
	}
	x, fade := a.home+a.x-a.knock*a.dir, a.presence(foe)
	if d.runs {
		d.washed(a.fig.base, s.picture(a, foe, hero), x, groundY, fade)
		return
	}
	if d.ground != "" {
		d.splashed(a.fig.base, s.picture(a, foe, hero), x, groundY, fade)
	}
	d.heap(x, groundY+7, a.ring*1.7, 20, fade)
	d.fall(x, groundY, a.ring*2, a.ring*2, fade)
}

// heap is a small hill with its foot in the middle at x, y.
func (d drift) heap(x, y, wide, high, alpha float32) {
	const step = 4
	n := int(wide / step)
	for i := range n {
		q := (float32(i) + 0.5) / float32(n)
		rise := float32(math.Sqrt(float64(1-(2*q-1)*(2*q-1)))) * (0.72 + 0.28*sin(q*11+1))
		tall := 2 * round(high*rise/2)
		if tall < 2 {
			continue
		}
		left := 2*round((x-wide/2)/2) + float32(i*step)
		box(left, y-tall-2, step, tall+2, with(ink, 0.55*alpha))
		box(left, y-tall, step, tall, with(d.dark, alpha))
		box(left, y-tall, step, max(tall*0.55, 2), with(d.light, alpha))
	}
}

// fall is what is in the air around it.
func (d drift) fall(x, y, wide, high, alpha float32) {
	if d.speed == 0 {
		return
	}
	t := float32(rl.GetTime())
	for i := range 16 {
		k := float32(i)
		q := mod(t*abs(d.speed)/high*(0.7+0.05*float32(i%7))+k*0.618, 1)
		if d.speed < 0 {
			q = 1 - q
		}
		px := x + (mod(k*0.377, 1)-0.5)*wide + 8*sin(t*1.6+k)
		size := float32(4 + 2*(i%2))
		box(2*round(px/2), 2*round((y-high+high*q)/2), size, size, with(d.light, alpha*min(1, 6*q*(1-q))))
	}
}
