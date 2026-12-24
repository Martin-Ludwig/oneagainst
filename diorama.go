package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// times of the day over an area: it starts in the morning and the boss comes
// at dusk. One color for the sky, one for the ground.
var day = [...][2]rl.Color{
	{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
	{{R: 255, G: 226, B: 176, A: 255}, {R: 255, G: 232, B: 196, A: 255}},
	{{R: 236, G: 146, B: 128, A: 255}, {R: 206, G: 158, B: 168, A: 255}},
}

func dayAt(t float32) (sky, ground rl.Color) {
	i := 0
	if t = min(max(t, 0), 1) * 2; t > 1 {
		i, t = 1, t-1
	}
	return rl.ColorLerp(day[i][0], day[i+1][0], t), rl.ColorLerp(day[i][1], day[i+1][1], t)
}

// moods give the areas a light of their own until they have their own scenery.
var moods = map[string][2]rl.Color{
	"Cinder Works": {{R: 236, G: 108, B: 70, A: 255}, {R: 146, G: 84, B: 80, A: 255}},

	"Jungle":    {{R: 150, G: 236, B: 190, A: 255}, {R: 150, G: 214, B: 168, A: 255}},
	"Graveyard": {{R: 146, G: 136, B: 206, A: 255}, {R: 136, G: 134, B: 184, A: 255}},
}

func moodOf(area string) [2]rl.Color {
	if m, ok := moods[area]; ok {
		return m
	}
	return [2]rl.Color{rl.White, rl.White}
}

func times(a, b rl.Color) rl.Color {
	mul := func(x, y uint8) uint8 { return uint8(int(x) * int(y) / 255) }
	return rl.Color{R: mul(a.R, b.R), G: mul(a.G, b.G), B: mul(a.B, b.B), A: 255}
}

func white(alpha float32) rl.Color { return rl.Fade(rl.White, min(max(alpha, 0), 1)) }

// draw paints the whole diorama. progress is how far the area is explored.
func (s *scene) draw(hero, foe *core.Fighter, progress float32, area string) {
	sky, land := dayAt(progress)
	mood := moodOf(area)
	sky, land = times(sky, mood[0]), times(land, mood[1])
	s.embers = area == core.Areas[1].Place
	night := rl.ColorLerp(rl.White, rl.Color{R: 34, G: 44, B: 92, A: 255}, s.hush)
	sky, land = times(sky, night), times(land, night)

	t := float32(s.now.Seconds())
	zoom := 1.015 + 0.05*s.punch + 0.02*s.hush
	rl.BeginMode2D(rl.Camera2D{
		Offset: rl.Vector2{X: 320 + s.shake*sin(t*71), Y: groundY + s.shake*0.6*sin(t*53)},
		Target: rl.Vector2{X: 320, Y: groundY}, Zoom: zoom,
	})
	s.drawBackdrop(sky, land)
	s.drawTufts(land, true)
	if s.embers { // the ground is hot
		s.light(func() {
			drawAround(s.glow, 320, 262, 1100, 90, 0, rl.Fade(rl.Color{R: 255, G: 96, B: 24, A: 255}, 0.4+0.1*sin(float32(s.now.Seconds())*1.3)))
		})
	}

	hf, ff := s.picture(&s.hero, hero, foe), s.picture(&s.foe, foe, hero)
	s.shade(&s.hero, hf, hero)
	s.shade(&s.foe, ff, foe)

	s.light(func() { // what charges a big move glows from behind
		for _, a := range []*actor{&s.hero, &s.foe} {
			f := hero
			if a == &s.foe {
				f = foe
			}
			if f.LoadsBig() {
				p := f.Bar.Progress()
				drawAround(s.glow, a.home+a.x, 215, 250+90*p, 220+80*p, 0, rl.Fade(lightOf(f.Bar.Move), 0.25+0.5*p))
			}
		}
	})
	s.drawCompany(&s.foe, ff, foe)
	s.drawCompany(&s.hero, hf, hero)
	first, second := func() { s.drawActor(&s.foe, ff, foe, hero) }, func() { s.drawActor(&s.hero, hf, hero, foe) }
	if s.foe.last.Move != nil && s.foe.last.Age < s.hero.last.Age {
		first, second = second, first // the one who strikes is in front
	}
	first()
	second()
	s.drawFlowers(&s.foe, foe)
	s.drawFlowers(&s.hero, hero)
	s.drawTufts(land, false)
	s.light(func() {
		s.drawCharge(&s.hero, hf, hero)
		s.drawCharge(&s.foe, ff, foe)
		s.drawImpact()
		s.drawPollen()
	})
	s.drawParticles()
	s.layer(s.near, s.sway*2.6, 292, 200, times(land, rl.Color{R: 255, G: 255, B: 255, A: 255}))
	rl.EndMode2D()

	rl.BeginBlendMode(rl.BlendMultiplied)
	rl.DrawTexturePro(s.vignette, whole(s.vignette), rl.Rectangle{Width: screenWidth, Height: screenHeight}, rl.Vector2{}, 0, rl.White)
	rl.EndBlendMode()
	if s.blink > 0.02 {
		rl.DrawRectangle(0, 0, screenWidth, screenHeight, rl.Fade(rl.ColorLerp(s.flashOf, rl.White, 0.6), s.blink))
	}
}

// light draws everything in lights with additive blending.
func (s *scene) light(lights func()) {
	rl.BeginBlendMode(rl.BlendAdditive)
	lights()
	rl.EndBlendMode()
}

// layer draws a texture as wide as the screen and its margins.
func (s *scene) layer(t rl.Texture2D, shift, y, h float32, tint rl.Color) {
	rl.DrawTexturePro(t, whole(t), rl.Rectangle{X: shift - margin, Y: y, Width: screenWidth + 2*margin, Height: h}, rl.Vector2{}, 0, tint)
}

// shiftAt is how far the ground moves at height y when the camera sways. The
// line of the fight never moves.
func (s *scene) shiftAt(y float32) float32 {
	return s.sway * (y - groundY) / (groundY - horizonY)
}

func (s *scene) drawBackdrop(sky, land rl.Color) {
	s.layer(s.far, -s.sway, -10, 310, sky)
	s.light(func() {
		tint := rl.ColorLerp(rl.White, s.hushColor, s.hush)
		breath := 0.85 + 0.15*sin(float32(s.now.Seconds())*0.7)
		s.layer(s.rays, -s.sway*0.8, -10, 340, rl.Fade(tint, breath*(1-0.65*s.hush)))
	})
	s.layer(s.mid, -s.sway*0.6, -6, 300, land)
	const top, bottom = 226, 486
	a, b := s.shiftAt(top), s.shiftAt(bottom)
	drawQuad(s.ground, whole(s.ground), [4]rl.Vector2{
		{X: a - margin, Y: top}, {X: b - margin, Y: bottom}, {X: b + screenWidth + margin, Y: bottom}, {X: a + screenWidth + margin, Y: top},
	}, land)
}

// tufts of grass that stand upright on the ground: place, kind and depth.
var tufts = [...]struct {
	x, y float32
	kind int
}{
	{22, 262, 0}, {74, 268, 3}, {118, 258, 2}, {238, 262, 0}, {292, 256, 2}, {334, 266, 1}, {388, 258, 0}, {520, 264, 1}, {566, 256, 2}, {612, 268, 3},
	{-8, 276, 1}, {52, 279, 0}, {300, 276, 2}, {352, 278, 0}, {588, 279, 1}, {646, 276, 3},
	{14, 312, 3}, {52, 322, 0}, {316, 318, 2}, {340, 327, 0}, {602, 320, 1}, {640, 312, 3},
}

// drawTufts lets the wind and the pressure of a hit bend the grass.
func (s *scene) drawTufts(land rl.Color, behind bool) {
	t := float32(s.now.Seconds())
	for _, g := range tufts {
		if behind != (g.y < groundY) {
			continue
		}
		f := props[8+g.kind]
		bend := (sin(t*1.7+g.x*0.021)*3 - 2) * (1 - s.hush)
		push := s.flash * 16 * max(0, 1-abs(g.x-s.flashAt.X)/260)
		if g.x < s.flashAt.X {
			push = -push
		}
		x, w, h := g.x+s.shiftAt(g.y), f.W*pixel, f.H*pixel
		bend += push
		drawQuad(s.props, f.source(), [4]rl.Vector2{
			{X: x - w/2 + bend, Y: g.y - h}, {X: x - w/2, Y: g.y}, {X: x + w/2, Y: g.y}, {X: x + w/2 + bend, Y: g.y - h},
		}, land)
	}
}

func abs(v float32) float32 { return max(v, -v) }

// shade draws the soft shadow at the feet and the one the sun throws.
func (s *scene) shade(a *actor, f frame, state *core.Fighter) {
	x, fade := a.home+a.x-a.knock*a.dir, a.presence(state)
	drawAround(s.shadow, x-4*a.dir, groundY+1, 120, 26, 0, white(0.75*fade))
	drawShadow(a.fig.base, f, x, groundY, 0.46*fade*(1-0.5*s.hush))
}

// presence is how solid an actor is: a fallen foe fades away.
func (a *actor) presence(f *core.Fighter) float32 {
	if f.Alive() || a.dir > 0 {
		return 1
	}
	return 1 - smooth(float32(a.dead-450*time.Millisecond)/float32(400*time.Millisecond))
}

func (s *scene) drawActor(a *actor, f frame, state, foe *core.Fighter) {
	x, fade := a.home+a.x-a.knock*a.dir, a.presence(state)
	if foe.Last.Reached() && state.Alive() {
		hit := impactOf(foe.Last)
		if age := foe.Last.Age - hit.freeze; age >= 0 && age < hit.shake {
			x += hit.size * (1 - float32(age)/float32(hit.shake)) * sin(float32(age.Seconds())*90)
		}
	}
	tint := rl.ColorLerp(rl.White, rl.Color{R: 150, G: 150, B: 196, A: 255}, s.hush*0.8)
	if state.Has(core.Veil) > 0 {
		tint = rl.Color{R: 60, G: 50, B: 96, A: 255}
	}
	drawFrame(a.fig.base, f, x, groundY, with(tinted(a.tint, tint), fade))

	// The light twin answers to every light in the scene.
	s.light(func() {
		if n := state.Has(core.Rage); n > 0 && state.Alive() {
			drawFrame(a.fig.light, f, x, groundY, rl.Fade(rl.Red, min(0.25+0.12*float32(n), 0.9)))
		}
		if state.Bar.Move != nil { // its own weapon
			glow := 0.10 + 0.45*state.Bar.Progress()*state.Bar.Progress()
			drawFrame(a.fig.light, f, x, groundY, rl.Fade(lightOf(state.Bar.Move), glow*(0.6+0.4*s.hush)))
		}
		if m := foe.Bar.Move; m != nil && s.hush > 0.05 { // that of the other one
			drawFrame(a.fig.light, f, x, groundY, rl.Fade(lightOf(m), s.hush*foe.Bar.Progress()*0.7))
		}
		if s.flash > 0.02 {
			drawFrame(a.fig.light, f, x, groundY, rl.Fade(s.flashOf, s.flash*0.85))
		}
		if foe.Last.Reached() && foe.Last.Age < impactOf(foe.Last).freeze+30*time.Millisecond { // hit: all white for a moment
			drawFrame(a.fig.base, f, x, groundY, rl.Fade(rl.ColorLerp(s.flashOf, rl.White, 0.4), 0.75))
		}
	})
}

// drawCompany shows the statuses that stand beside a fighter: its doubles, its
// helpers and its shield.
func (s *scene) drawCompany(a *actor, f frame, state *core.Fighter) {
	if !state.Alive() {
		return
	}
	x, t := a.home+a.x-a.knock*a.dir, float32(s.now.Seconds())
	for i := state.Has(core.Decoy); i > 0; i-- {
		away := float32(i) * (24 + 4*sin(t*1.3+float32(i)))
		drawFrame(a.fig.base, f, x-away*a.dir, groundY, rl.Fade(rl.Color{R: 160, G: 200, B: 255, A: 255}, 0.42))
	}
	helpers, shield := state.Has(core.Ally), state.Has(core.Shield)
	if helpers+shield == 0 {
		return
	}
	s.light(func() {
		for i := range helpers {
			angle := t*1.6 + float32(i)*2.1
			hx, hy := x+cos(angle)*66, 176+sin(angle)*14+4*sin(t*3+float32(i))
			drawAround(s.glow, hx, hy, 46, 46, 0, rl.Fade(statusColors[core.Ally], 0.8))
			drawAround(s.star, hx, hy, 26, 26, t*40, rl.White)
		}
		if shield > 0 {
			c := rl.Color{R: 120, G: 180, B: 255, A: 255}
			drawAround(s.ring, x, 230, 150, 160, 0, rl.Fade(c, 0.55+0.15*sin(t*5)))
			drawAround(s.glow, x+34*a.dir, 230, 90, 170, 0, rl.Fade(c, 0.35))
		}
	})
}

// onGrass takes green out of a warm light, which the grass would add again.
func onGrass(c rl.Color) rl.Color {
	if c.R > c.G {
		c.G = uint8(int(c.G) * 6 / 10)
	}
	return c
}

// drawCharge lets light run along the blade as the bar fills, or gathers it in
// the free hand. A star at the tip says: now.
func (s *scene) drawCharge(a *actor, f frame, state *core.Fighter) {
	m := state.Bar.Move
	if m == nil || !state.Alive() {
		return
	}
	c, p := lightOf(m), state.Bar.Progress()
	x, y := a.home+a.x, float32(groundY)
	tx, ty := x+f.TipX*pixel, y+f.TipY*pixel
	if m.Cast {
		tx, ty = x+f.OffX*pixel, y+f.OffY*pixel
		size := 20 + 74*p + 6*sin(float32(s.now.Seconds())*24)
		drawAround(s.glow, tx, ty, size, size, 0, rl.Fade(c, 0.5+0.5*p))
		drawAround(s.glow, tx, ty, size*0.4, size*0.4, 0, white(0.4+0.6*p))
	} else {
		hx, hy := x+f.HiltX*pixel, y+f.HiltY*pixel
		const steps = 7
		for i := range steps {
			q := float32(i) / (steps - 1)
			if q > p*1.1 {
				break
			}
			px, py := hx+(tx-hx)*q, hy+(ty-hy)*q
			drawAround(s.glow, px, py, 26+16*p, 26+16*p, 0, rl.Fade(c, 0.55+0.35*p))
		}
	}
	if m.Big {
		drawAround(s.glow, tx, ty, 60+150*p, 60+150*p, 0, rl.Fade(c, 0.25+0.35*p))
	}
	if a.dir > 0 && state.Bar.InZone() { // only the player has to know
		drawAround(s.star, tx, ty, 110, 110, 0, rl.White)
		drawAround(s.star, tx, ty, 70, 70, 45, c)
	}
}

// drawImpact is the light of the last hit, with a crescent for blades.
func (s *scene) drawImpact() {
	if s.flash < 0.03 {
		return
	}
	p, c := s.flashAt, s.flashOf
	size := 150 + 190*s.flash
	drawAround(s.glow, p.X, p.Y, size, size, 0, rl.Fade(c, s.flash*0.5))
	drawAround(s.glow, p.X, groundY, size*1.5, size*0.4, 0, rl.Fade(c, s.flash*0.8))
	for _, a := range []*actor{&s.hero, &s.foe} {
		l := a.last
		if l.Move == nil || !l.Move.Aims() || l.Age > 420*time.Millisecond {
			continue
		}
		c := lightOf(l.Move)
		age := float32(l.Age.Seconds())
		if l.Move.Cast { // it flies over from the hand
			q := 1 - age/0.26
			from := a.home + 30*a.dir
			for i := range 12 {
				t := float32(i) / 11
				if t > age/0.07 || q <= 0 {
					break
				}
				size := (34 + 46*t) * q
				drawAround(s.glow, from+(p.X-from)*t, 232-26*sin(t*3.14), size, size, 0, rl.Fade(rl.ColorLerp(c, rl.White, 0.35), q))
			}
		} else {
			q := smooth(1 - age/0.22)
			angle := -50 + age*420
			src := whole(s.slash)
			if a.dir < 0 {
				src.Width, angle = -src.Width, -angle
			}
			w := float32(190 + 70*(1-q))
			if l.Move.Big {
				w = 290 + 90*(1-q)
			}
			rl.DrawTexturePro(s.slash, src, rl.Rectangle{X: p.X - 24*a.dir, Y: p.Y, Width: w, Height: w * 0.8}, rl.Vector2{X: w / 2, Y: w * 0.4}, angle, rl.Fade(rl.ColorLerp(c, rl.White, q*0.55), q*0.9))
		}
		if l.Move.Big {
			q := smooth(1 - age/0.36)
			w := 180 + 460*min(age/0.3, 1)
			drawAround(s.burst, p.X, p.Y, w, w*0.8, age*30, rl.Fade(c, q))
			r := 90 + 900*age
			drawAround(s.ring, p.X, groundY+2, r, r*0.25, 0, rl.Fade(c, q))
		}
	}
}

// drawFlowers shows the life of a fighter: ten flowers, each a tenth of it.
// They wilt one after the other, and poison colors those it will take next.
func (s *scene) drawFlowers(a *actor, f *core.Fighter) {
	grown := 1 - smooth(a.x*-a.dir/150) // they grow when a new foe arrives
	if grown <= 0 {
		return
	}
	kind := 0
	if a.dir < 0 {
		kind = 4
	}
	t := float32(s.now.Seconds())
	bend := func(x float32) float32 { return (sin(t*1.7+x*0.021)*2 - 1) * (1 - s.hush) }
	open := min(int(a.hp*10+0.34), 10)
	s.light(func() {
		for i := range open {
			x, y := a.flower(i)
			drawAround(s.glow, x+s.shiftAt(y)+bend(x), y-18, 34, 34, 0, white(0.18+0.27*s.hush))
		}
	})
	sick := f.Has(core.Poison) * 100 / f.MaxHP
	for i := range 10 {
		state := 3
		switch left := a.hp*10 - float32(i); {
		case left > 0.66:
			state = 0
		case left > 0.33:
			state = 1
		case left > 0.03:
			state = 2
		}
		tint := rl.White
		if state < 3 && i >= a.flowers-sick {
			tint = rl.ColorLerp(tint, rl.Color{R: 110, G: 235, B: 70, A: 255}, 0.55+0.25*sin(t*6))
		}
		x, y := a.flower(i)
		x += s.shiftAt(y)
		p := props[kind+state]
		w, h := p.W*pixel, p.H*pixel*grown
		drawQuad(s.props, p.source(), [4]rl.Vector2{
			{X: x - w/2 + bend(x), Y: y - h}, {X: x - w/2, Y: y}, {X: x + w/2, Y: y}, {X: x + w/2 + bend(x), Y: y - h},
		}, tint)
	}
}

func (s *scene) drawPollen() {
	c := rl.Color{R: 255, G: 232, B: 160, A: 255}
	if s.embers {
		c = rl.Color{R: 255, G: 110, B: 40, A: 255}
	}
	t := float32(s.now.Seconds())
	for _, p := range s.pollen {
		size := 5 + 7*p.depth
		if p.depth > 1.2 {
			size *= 2.2 // close to the lens, out of focus
		}
		drawAround(s.glow, p.x+s.sway*(p.depth-0.7)*2, p.y, size, size, 0, rl.Fade(c, (0.28+0.22*sin(t*2+p.phase))*(1.3-s.hush*0.7)/max(p.depth, 0.8)))
	}
}

func (s *scene) drawParticles() {
	for _, p := range s.parts {
		if !p.glows {
			q := 1 - p.age/p.life
			rl.DrawRectangle(int32(p.x/pixel)*pixel, int32(p.y/pixel)*pixel, int32(p.size), int32(p.size), rl.Fade(p.color, min(q*2, 1)))
		}
	}
	s.light(func() {
		for _, p := range s.parts {
			if p.glows {
				q := 1 - p.age/p.life
				drawAround(s.glow, p.x, p.y, p.size*(1.4-0.4*q), p.size*(1.4-0.4*q), 0, rl.Fade(p.color, q*0.8))
			}
		}
	})
}

// drawMenu is the meadow in the evening light, as bright as dim says. In town
// the hero waits in it.
func (s *scene) drawMenu(dim float32, waiting bool) {
	s.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	s.embers = false
	s.fights = nil // the next fight starts afresh
	s.sway = sin(float32(s.now.Seconds())*0.35) * 6
	sky, land := dayAt(0.7)
	grey := rl.ColorLerp(rl.Black, rl.White, dim)
	s.hush = 0
	s.drawBackdrop(times(sky, grey), times(land, grey))
	s.drawTufts(times(land, grey), true)
	if waiting {
		f := loop(s.hero.fig.anim("idle"), s.now, 130*time.Millisecond)
		drawAround(s.shadow, heroX-4, groundY+1, 120, 26, 0, white(0.75))
		drawShadow(s.hero.fig.base, f, heroX, groundY, 0.46)
		drawFrame(s.hero.fig.base, f, heroX, groundY, rl.White)
	}
	s.light(s.drawPollen)
	s.drawTufts(times(land, grey), false)
	s.layer(s.near, s.sway*2.6, 292, 200, grey)
}

// postcard shows a piece of an area in a frame.
func (s *scene) postcard(r rl.Rectangle, area string, dim float32) {
	sky, land := dayAt(0.7)
	mood := moodOf(area)
	grey := rl.ColorLerp(rl.Black, rl.White, dim)
	sky, land = times(times(sky, mood[0]), grey), times(times(land, mood[1]), grey)
	rl.BeginScissorMode(int32(r.X), int32(r.Y), int32(r.Width), int32(r.Height))
	left := r.X - 210
	rl.DrawTexturePro(s.far, whole(s.far), rl.Rectangle{X: left, Y: r.Y - 20, Width: 720, Height: 250}, rl.Vector2{}, 0, sky)
	rl.DrawTexturePro(s.mid, whole(s.mid), rl.Rectangle{X: left, Y: r.Y - 20, Width: 720, Height: 245}, rl.Vector2{}, 0, land)
	rl.DrawTexturePro(s.ground, whole(s.ground), rl.Rectangle{X: left, Y: r.Y + 168, Width: 720, Height: 200}, rl.Vector2{}, 0, land)
	rl.EndScissorMode()
}
