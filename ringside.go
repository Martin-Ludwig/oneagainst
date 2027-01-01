package main

import (
	"math"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows who stands at the ring in the last world of the first saga, see
// core/helper.go, and the rules that its bosses have, see core/depot.go.

// helperMarks are the signs of the helpers. Their shapes tell what they do.
var helperMarks = map[string]string{"magpie": "coin", "hush": "moon", "puddle": "wave", "inspector": "check"}

// Where the helper stands: in the place of the one who is not there, a step further back.
const (
	helperX = heroX - 124
	helperY = groundY - 14
	signY   = 78 // the sign that fills, in the corner above the helper
	signX   = 36
)

// comeOut is how long a helper takes to step up to the ring, and back again.
const comeOut = 160 * time.Millisecond

// figureOf is the figure of a helper once its pictures are there. They are only needed
// where somebody helps, so no fight waits for them.
func (s *scene) figureOf(h *core.Helper) *figure {
	name := lookOf(h.Name).figure
	if s.figures[name] == nil {
		if pictures := []string{name, name + "_light"}; !have(pictures...) {
			fetch(pictures)
			return nil
		}
		s.figures[name] = loadFigure(name)
	}
	return s.figures[name]
}

// helps reports whether the last help is still to be seen.
func helps(r *core.Ring) bool { return r.Last != nil && r.Since < core.HelpShown }

// drawHelper shows who stands at the ring. Whoever helps steps forward for it.
func (s *scene) drawHelper(r *core.Ring) {
	if r == nil {
		return
	}
	who, near := r.Next(), float32(0)
	if helps(r) {
		who = r.Last
		near = min(smooth(float32(r.Since)/float32(comeOut)), smooth(float32(core.HelpShown-r.Since)/float32(comeOut)))
	}
	fig := s.figureOf(who)
	if fig == nil {
		return
	}
	f := loop(fig.anim("idle"), s.now, 150*time.Millisecond)
	if near > 0 {
		f = at(fig.anim("cast"), float32(r.Since)/float32(core.HelpShown))
	}
	x, y := float32(helperX)+34*near, float32(helperY)+10*near
	tint := rl.ColorLerp(rl.Color{R: 150, G: 150, B: 186, A: 255}, rl.White, near)
	drawAround(s.shadow, x-4, y+1, 130, 26, 0, white(0.6))
	drawShadow(fig.base, f, x, y, -1, 0.3*(1-0.5*s.hush))
	drawFacing(fig.base, f, x, y, -1, tint) // foes are painted looking to the left
	s.light(func() {
		if near > 0 {
			drawFacing(fig.light, f.dim(), x, y, -1, rl.Fade(gold, 0.6*near))
		}
		if s.flash > 0.02 {
			drawFacing(fig.light, f.dim(), x, y, -1, rl.Fade(s.flashOf, s.flash*0.3))
		}
	})
}

// drawLonely is the greeting of one who holds out a fist and waits. If somebody is
// there who can, the fist gets an answer.
func (s *scene) drawLonely(g core.Shake) {
	name, from, until := "fist", time.Duration(0), 2*fistsMeet
	if g.Age >= fistsPart {
		name, from, until = "cloth", fistsPart, fistsPart+200*time.Millisecond
	}
	if g.Unmet {
		s.stand(s.pair.her, at(s.pair.her.anim("idle"), 0), heroX-besides, groundY-6, 1)
	}
	s.stand(s.pair.him, at(s.pair.him.anim(name), float32(g.Age-from)/float32(until-from)), heroX, groundY, -1)
	if g.Helped && g.Age < fistsPart {
		s.spark(g.Age - fistsMeet)
	}
}

// ringside draws the sign of the helper and what the rule of the boss is about to do.
func (h *hud) ringside(r *core.Run) {
	if g := r.Ring; g != nil {
		h.helperSign(g, r.Hero.Swift, r.Twist.Shown())
	}
	if r.Enemy.Dozes > 0 && r.Enemy.Alive() {
		h.snore(foeX+46, groundY-150)
	}
	if !r.Enemy.Alive() {
		return
	}
	switch e := &r.Enemy; {
	case e.Herd != nil:
		h.herd(e.Herd)
	case e.Paper != nil && e.Boss:
		h.sheets(e.Paper.Layers)
	case e.Barrel != nil:
		h.bung(e.Barrel)
	case e.Drawers():
		h.drawers(e)
	default:
		h.hosted(r)
	}
}

// helperSign fills with every move that lands. While it is full the helper waits. busy
// means that somebody speaks next to it.
func (h *hud) helperSign(g *core.Ring, swift time.Duration, busy bool) {
	const r = 21
	who, c := g.Next(), amber
	if helps(g) {
		who = g.Last
		left := min(1, 4*(1-float32(g.Since)/float32(core.HelpShown)))
		h.shine(signX, signY, 200, 200, with(gold, 0.8*left))
		if !busy { // otherwise it is said there what the helper does
			h.text(who.Deed, signX+34, signY-11, 3*pop(g.Since), 0, with(gold, left))
		}
	}
	share := g.Share()
	if swift > 0 { // the tide of the helper still runs
		c = highWater
	}
	if g.Full() {
		c = rl.ColorLerp(gold, rl.White, pulse(2))
		h.shine(signX, signY, 110, 110, with(gold, 0.35+0.25*pulse(2)))
	}
	at := rl.Vector2{X: signX, Y: signY}
	rl.DrawCircleV(at, r+7, with(ink, 0.85))
	rl.DrawRing(at, r, r+4, -90, 270, 40, with(locked, 0.6))
	if share > 0 {
		rl.DrawRing(at, r, r+4, -90, -90+360*share, 40, c)
	}
	sign := helperMarks[who.Key]
	h.mark(sign, signX, signY+marks[sign].h, 2, solid, c)
	for i, next := range g.Team[1:] { // whose turn it is after that
		x, y := float32(signX-20+24*i), float32(signY+42)
		rl.DrawCircleV(rl.Vector2{X: x, Y: y}, 11, with(ink, 0.8))
		sign := helperMarks[next.Key]
		h.mark(sign, x, y+marks[sign].h/2, 1, solid, locked)
	}
}

// snore lets one Z after the other rise.
func (h *hud) snore(x, y float32) {
	t := float32(rl.GetTime())
	for i := range 3 {
		q := mod(t*0.6+float32(i)/3, 1)
		h.text("z", x+18*q+6*sin(q*9), y-46*q, 2+2*q, 0.5, with(ivory, 3*(1-q)))
	}
}

// The rule of a boss has its place between the two, where another world has its clock.
const (
	tokenX = 320
	tokenY = 236
	tokenR = 25
)

func token(edge rl.Color) {
	at := rl.Vector2{X: tokenX, Y: tokenY}
	rl.DrawCircleV(at, tokenR+6, with(ink, 0.88))
	rl.DrawRing(at, tokenR+1, tokenR+3, 0, 360, 40, edge)
}

// herd counts the moves of both. The next one that lands after the last number is the
// one that everybody runs over.
func (h *hud) herd(e *core.Herd) {
	const shown = 900 * time.Millisecond
	near := e.Count >= core.HerdRuns-2
	last := e.Count == core.HerdRuns-1
	c := ivory
	if last {
		c = rl.ColorLerp(bad, rl.White, pulse(3))
		h.shine(tokenX, tokenY, 140, 140, with(bad, 0.4+0.3*pulse(3)))
	} else if near {
		c = amber
	}
	token(with(c, 0.8))
	h.text(strconv.Itoa(e.Says()), tokenX, tokenY-17, 5, 0.5, c)
	for i := range core.HerdRuns { // so nobody has to read the number
		a := (float64(i)/float64(core.HerdRuns) - 0.25) * 2 * math.Pi
		x, y := tokenX+float32(math.Cos(a))*(tokenR+13), tokenY+float32(math.Sin(a))*(tokenR+13)
		dot := with(locked, 0.8)
		if i < e.Count {
			dot = c
		}
		box(x-4, y-4, 8, 8, ink)
		box(x-2, y-2, 4, 4, dot)
	}
	if e.Runs > 0 && e.Since < shown {
		h.stampede(e, float32(e.Since)/float32(shown))
	}
}

// stampede runs from the one side of the screen over whoever was the seventh.
func (h *hud) stampede(e *core.Herd, q float32) {
	from, to := float32(-60), float32(foeX+190)
	if e.Hero {
		from, to = screenWidth+60, heroX-240
	}
	dir := float32(1)
	if to < from {
		dir = -1
	}
	for i := range core.HerdRuns {
		late := float32(i) * 0.05
		p := (q - late) / (1 - 0.05*float32(core.HerdRuns))
		if p < 0 || p > 1 {
			continue
		}
		x := from + (to-from)*p
		y := groundY - 6 + float32(i%3)*7 - 16*abs(sin(p*16+float32(i)))
		drawSheep(x, y, dir)
	}
}

// drawSheep is a small one with its feet at x, y.
func drawSheep(x, y, dir float32) {
	x, y = 2*round(x/2), 2*round(y/2)
	wool, face := rl.Color{R: 250, G: 246, B: 236, A: 255}, rl.Color{R: 70, G: 58, B: 84, A: 255}
	box(x-18, y-28, 36, 22, ink)
	box(x-14, y-32, 26, 30, ink)
	box(x-16, y-26, 32, 18, wool)
	box(x-12, y-30, 22, 24, wool)
	for _, leg := range [...]float32{-10, 6} {
		box(x+leg, y-6, 4, 8, face)
	}
	box(x+dir*16-8, y-28, 16, 16, ink)
	box(x+dir*16-6, y-26, 12, 12, face)
	box(x+dir*18-1, y-22, 2, 2, rl.White)
}

// sheets are the layers of paper that are left, one behind the other.
func (h *hud) sheets(n int) {
	token(with(ivory, 0.5))
	for i := core.PaperLayers - 1; i >= 0; i-- {
		x, y := float32(tokenX-15+4*i), float32(tokenY-9-4*i)
		c := with(locked, 0.35)
		if i < n {
			c = rl.ColorLerp(rl.Color{R: 214, G: 170, B: 120, A: 255}, rl.White, float32(i)*0.12)
			box(x-2, y-2, 22, 22, ink)
		}
		box(x, y, 18, 18, c)
	}
	h.text(strconv.Itoa(n), tokenX+22, tokenY+10, 3, 0.5, ivory)
}

// bung says how much a hit does while he sits, and how much once he is up.
func (h *hud) bung(b *core.Barrel) {
	if b.Aloft == 0 {
		token(with(locked, 0.8))
		h.text("1/2", tokenX, tokenY-10, 3, 0.5, locked)
		return
	}
	h.shine(tokenX, tokenY, 170, 170, with(gold, 0.6+0.3*pulse(3)))
	token(gold)
	rl.DrawRing(rl.Vector2{X: tokenX, Y: tokenY}, tokenR+5, tokenR+9, -90, -90+360*min(float32(b.Aloft.Seconds())/2, 1), 40, gold)
	h.text("x2", tokenX, tokenY-14, 4, 0.5, rl.ColorLerp(gold, rl.White, pulse(3)))
}

// drawers are shut, or open and empty.
func (h *hud) drawers(e *core.Enemy) {
	const wide, tall = 44, 17
	n := 0
	for i := range e.Chains {
		c := &e.Chains[i]
		if !c.Skill.Drawer {
			continue
		}
		x, y := float32(tokenX-wide/2), float32(tokenY-30+n*(tall+4))
		n++
		face, knob := hue(c.Skill.Color), ink
		if c.Empty {
			face, knob = rl.Color{R: 40, G: 30, B: 50, A: 255}, with(locked, 0.5)
		}
		box(x-3, y-3, wide+6, tall+6, ink)
		box(x, y, wide, tall, face)
		box(x+wide/2-5, y+tall/2-1, 10, 4, knob)
		if m := e.Bar.Move; m != nil && m.Skill == c.Skill { // it is being pulled
			h.shine(tokenX, y+tall/2, 120, 60, with(face, 0.5+0.4*pulse(3)))
		}
	}
}

// taped covers a skill until the tape is torn or gives way. One band falls with every
// perfect move.
func (h *hud) taped(c *core.Chain, x, y float32) {
	if c.Taped == 0 {
		return
	}
	const half = skillSize/2 + 4
	band := func(dy float32) {
		from, to := rl.Vector2{X: x - half, Y: y - dy}, rl.Vector2{X: x + half, Y: y + dy}
		rl.DrawLineEx(from, to, 28, ink)
		rl.DrawLineEx(from, to, 22, rl.Color{R: 214, G: 182, B: 128, A: 255})
		rl.DrawLineEx(from, to, 3, rl.Color{R: 240, G: 216, B: 170, A: 255})
	}
	band(30)
	if c.Tape > 1 {
		band(-30)
	}
	h.text(strconv.Itoa(int((c.Taped+time.Second-1)/time.Second)), x, y-17, 5, 0.5, rl.White)
}

// helperRow is the button on the briefing with who stands at the ring.
func (h *hud) helperRow(p *core.Profile, a core.Area, b core.Button) {
	who, r := p.HelperFor(a), b.Area
	x, y, w, height := float32(r.X), float32(r.Y), float32(r.W), float32(r.H)
	h.plate(r)
	h.keepPortraits([]string{lookOf(who.Name).figure})
	h.bust(who.Name, x+42, y+height-6, 72, height-12)
	h.text(core.TextWhoHelps, x+86, y+12, 2, 0, locked)
	h.write(who.Name, x+86, y+29, 3, 0, 2, gold)
	h.text(who.Views[a.ID], x+86, y+57, 2, 0, ivory)
	sign := helperMarks[who.Key]
	h.mark(sign, x+86+textWidth(who.Name, 3)+22, y+50, 2, solid, amber)
	if !b.Disabled {
		h.mark("onward", x+w-22, y+36, 2, solid, ivory)
	}
}

// bust shows the upper part of a figure, looking to the right, in a frame that ends at foot.
func (h *hud) bust(foe string, x, foot, w, height float32) {
	look := lookOf(foe)
	t, ok := h.portraits[look.figure]
	if !ok {
		if !have(look.figure) {
			fetch([]string{look.figure})
			return
		}
		t = loadTexture(look.figure, rl.FilterBilinear)
		h.portraits[look.figure] = t
	}
	f := atlas[look.figure]["idle"][0]
	left := float32(0)
	if f.W > w {
		left = max(min(-f.Left-w/2, f.W-w), 0)
	}
	wide, tall := min(f.W, w), min(f.H, height)
	src := f.piece(left, 0, wide, tall)
	src.Width = -src.Width
	rl.DrawTexturePro(t, src, rl.Rectangle{X: round(x - wide/2), Y: round(foot - tall), Width: wide, Height: tall}, rl.Vector2{}, 0, look.tint)
}
