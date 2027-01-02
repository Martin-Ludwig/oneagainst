package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

func times(a, b rl.Color) rl.Color {
	mul := func(x, y uint8) uint8 { return uint8(int(x) * int(y) / 255) }
	return rl.Color{R: mul(a.R, b.R), G: mul(a.G, b.G), B: mul(a.B, b.B), A: 255}
}

func white(alpha float32) rl.Color { return rl.Fade(rl.White, min(max(alpha, 0), 1)) }

// draw paints the whole diorama. progress is how far the area is explored.
func (s *scene) draw(hero, foe *core.Fighter, progress float32) {
	sky, land := s.here.lit(progress)
	night := rl.ColorLerp(rl.White, s.here.night, s.hush)
	sky, land = times(sky, night), times(land, night)

	if dim := s.here.drift.dims; s.drifted && dim.A > 0 {
		sky, land = times(sky, dim), times(land, dim)
	}

	t := float32(s.now.Seconds())
	zoom := 1.015 + 0.05*s.punch + 0.02*s.hush
	s.push = zoom - 1
	view := rl.Camera2D{
		Offset: rl.Vector2{X: 320 + s.shake*sin(t*71), Y: groundY + s.shake*0.6*sin(t*53)},
		Target: rl.Vector2{X: 320, Y: groundY}, Zoom: zoom,
	}
	room := view
	room.Rotation = -leanAngle * s.tilt
	rl.BeginMode2D(room)
	s.drawBackdrop(sky, land, progress)
	s.drawTufts(land, true)
	s.drawEarly(land)
	if s.tilt != 0 { // the room leans, whoever fights in it does not
		rl.EndMode2D()
		rl.BeginMode2D(view)
	}
	s.drawHangs(sky)
	if s.floor != nil {
		s.floor()
	}
	s.drawCrowd()
	s.drawWall()
	s.drawPuddles(&s.hero, hero, 0)
	s.drawPuddles(&s.foe, foe, 1)

	hf, ff := s.picture(&s.hero, hero, foe), s.picture(&s.foe, foe, hero)
	greets, rests := s.greeting.On(), s.moment.Shown() && s.moment.Gesture == core.Rest
	if !greets && !rests {
		s.shade(&s.hero, hf, hero)
	}
	s.shade(&s.foe, ff, foe)
	if s.drifted && s.here.drift.dims.A > 0 { // whoever stands in the dark needs light behind it
		s.light(func() {
			s.halo(&s.foe, foe)
			s.halo(&s.hero, hero)
		})
	} else {
		s.dim(&s.foe, foe)
		s.dim(&s.hero, hero)
	}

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
	s.drawQueue(land)
	s.drawHaste(&s.foe, foe)
	s.drawHaste(&s.hero, hero)
	switch {
	case greets:
		s.drawGreeting(s.greeting)
	case rests:
		s.drawRest()
	default:
		s.drawHelper(s.beside)
		s.drawSomebody(hero, false)
		s.drawMate(hero)
	}
	s.drawCabinet(foe)
	s.drawTower()
	s.drawNeighbours()
	s.drawCrate()
	s.drawCompany(&s.foe, ff, foe)
	s.drawCompany(&s.hero, hf, hero)
	first, second := func() { s.drawActor(&s.foe, ff, foe, hero) }, func() {
		if !greets && !rests {
			s.drawActor(&s.hero, hf, hero, foe)
		}
	}
	if s.foe.last.Move != nil && s.foe.last.Age < s.hero.last.Age {
		first, second = second, first // the one who strikes is in front
	}
	first()
	second()
	s.drawSomebody(hero, true)
	if s.drifted && s.here.drift.deep {
		s.wade(land)
	} else if s.drifted {
		s.drawDrift(foe, hero)
	}
	s.drawTilt()
	s.drawTea()
	if s.foe.leaps() && !foe.Alive() {
		s.drawTickets()
	}
	if foe.Ends == nil && !s.bare && !s.unsaid { // the string has a bar for each end instead
		s.drawFlowers(&s.foe, foe)
	}
	if !s.bare {
		s.drawFlowers(&s.hero, hero)
	}
	s.drawTufts(land, false)
	s.light(func() {
		s.drawCharge(&s.hero, hf, hero)
		s.drawCharge(&s.foe, ff, foe)
		s.drawImpact()
		s.drawMotes(true)
	})
	s.drawThrown()
	s.drawMotes(false)
	s.drawParticles()
	if s.pace.less == 0 {
		s.layer(s.backdrop().near, s.sway*2.6, 292, 200, land)
	}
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
	return s.sway / 3 * (y - groundY) / (groundY - horizonY)
}

func (s *scene) drawBackdrop(sky, land rl.Color, progress float32) {
	place, t := &s.here, float32(s.now.Seconds())
	if s.layersOf(place) == nil { // not there yet
		place = &meadow
	}
	at := func(span [2]float32) float32 { return span[0] + (span[1]-span[0])*progress }
	l := s.layersOf(place)
	s.drawDepth(l, place, sky, land, white(at(place.lava)*(0.78+0.22*sin(t*1.3))), func() {
		if s.pace.less > 1 {
			return
		}
		s.light(func() {
			tint := rl.ColorLerp(rl.White, s.hushColor, s.hush)
			s.layer(l.rays, -s.sway*0.7, -10, 340, rl.Fade(tint, (0.85+0.15*sin(t*0.7))*at(place.rays)*(1-0.65*s.hush)))
		})
	})
	s.drawEyes(progress)
}

// drawEarly draws the Hopper that is in every place before the hero. It stays
// at the edge and never says why.
func (s *scene) drawEarly(land rl.Color) {
	at := s.here.early
	f := props["early"][[...]int{0, 0, 2, 0, 2, 0, 0, 0, 0, 3, 0, 0, 0, 0}[int(s.now.Seconds()*5)%14]]
	x, y, _ := s.project(at.X, (at.Y-horizonY)/(groundY-horizonY))
	drawAround(s.shadow, x, y, 44, 12, 0, white(0.7))
	src := f.source()
	if at.X > 320 { // it watches the fight
		src.Width = -src.Width
	}
	w, h := f.W*pixel, f.H*pixel
	rl.DrawTexturePro(s.props, src, rl.Rectangle{X: round(x - w/2), Y: round(y - h), Width: w, Height: h}, rl.Vector2{}, 0, land)
}

// tufts of grass or slag stand upright on the ground: place, kind and depth.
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
	if s.here.tufts == "" {
		return
	}
	t := float32(s.now.Seconds())
	for _, g := range tufts {
		if behind != (g.y < groundY) {
			continue
		}
		tint := land
		if s.here.stiff[g.kind] { // litter leaves the fight alone
			if abs(g.x-320) < 230 {
				continue
			}
			tint = times(land, rl.Color{R: 160, G: 156, B: 184, A: 255})
		}
		f := props[s.here.tufts][g.kind]
		bend := (sin(t*1.7+g.x*0.021)*3 - 2) * (1 - s.hush)
		push := s.flash * 16 * max(0, 1-abs(g.x-s.flashAt.X)/260)
		if g.x < s.flashAt.X {
			push = -push
		}
		x, y, _ := s.project(g.x, (g.y-horizonY)/(groundY-horizonY))
		w, h := f.W*pixel, f.H*pixel
		bend = (bend + push) * s.here.bend
		src := f.source()
		if s.here.stiff[g.kind] {
			if bend = 0; int(g.x)%8 == 0 {
				src.X, src.Width = src.X+src.Width, -src.Width
			}
		}
		drawQuad(s.props, src, [4]rl.Vector2{
			{X: x - w/2 + bend, Y: y - h}, {X: x - w/2, Y: y}, {X: x + w/2, Y: y}, {X: x + w/2 + bend, Y: y - h},
		}, tint)
	}
}

func abs(v float32) float32 { return max(v, -v) }

// shade draws the soft shadow at the feet and the one the sun throws.
func (s *scene) shade(a *actor, f frame, state *core.Fighter) {
	x, y, fade := a.home+a.x-a.knock*a.dir, float32(groundY), a.presence(state)
	if a == &s.hero {
		up, _ := s.pair.front()
		y -= up
	}
	drawAround(s.shadow, x-4*a.dir, y+1, 120, 26, 0, white(0.75*fade))
	drawShadow(a.fig.base, f, x, y, 1, 0.46*fade*(1-0.5*s.hush))
}

// dim makes it darker behind a fighter, so that it stands out in every place.
func (s *scene) dim(a *actor, state *core.Fighter) {
	drawAround(s.shadow, a.home+a.x-a.knock*a.dir, 212, a.ring*2.8, 230, 0, white(0.38*a.presence(state)*(1-s.hush)))
}

// halo is the opposite of dim for a place without lamps.
func (s *scene) halo(a *actor, state *core.Fighter) {
	x := a.home + a.x - a.knock*a.dir
	if a.dir > 0 { // it reaches the other one, too
		x -= 30
	}
	drawAround(s.glow, x, 212, a.ring*3.4, 270, 0, rl.Fade(s.here.bloom, 0.42*a.presence(state)*(1-0.6*s.hush)))
}

// keyLight falls on the fighters only.
var keyLight = rl.Color{R: 255, G: 244, B: 226, A: 255}

// stays says that somebody who is beaten remains where they are: they only
// stand straight again.
func (a *actor) stays() bool { return a.fig.anims["straight"] != nil }

// presence is how solid an actor is: a fallen foe fades away.
func (a *actor) presence(f *core.Fighter) float32 {
	if f.Alive() || a.dir > 0 || a.stays() {
		return 1
	}
	if a.leaps() { // until it is behind the balustrade
		return 1 - smooth(float32(a.dead-leapCrouch-leapFlight*4/5)/float32(leapFlight/5))
	}
	return 1 - smooth(float32(a.dead-450*time.Millisecond)/float32(400*time.Millisecond))
}

// queueAt are the places of those who wait behind the foe, the next one first.
var queueAt = [...]rl.Vector2{{X: 548, Y: 268}, {X: 590, Y: 274}, {X: 516, Y: 258}, {X: 626, Y: 264}, {X: 566, Y: 254}}

// drawQueue shows who stands in line behind the foe: half as large, and darker the longer
// they still have to wait.
func (s *scene) drawQueue(land rl.Color) {
	for i := len(s.waiting) - 1; i >= 0; i-- {
		at, l := queueAt[i], lookIn(s.visits.Place, s.waiting[i].Name)
		fig := s.figure(l.figure)
		f := loop(fig.anim("idle"), s.now+time.Duration(i)*170*time.Millisecond, 130*time.Millisecond)
		shade := rl.ColorLerp(times(l.tint, land), rl.Color{R: 40, G: 32, B: 60, A: 255}, 0.25+0.08*float32(i))
		drawAround(s.shadow, at.X, at.Y+1, 60, 13, 0, white(0.6))
		drawSized(fig.base, f, at.X, at.Y, 1, pixel/2, shade)
	}
}

func (s *scene) drawActor(a *actor, f frame, state, foe *core.Fighter) {
	x, y, fade := a.home+a.x-a.knock*a.dir, groundY-a.up, a.presence(state)
	size := float32(pixel)
	if a == &s.hero {
		up, small := s.pair.front()
		y, size = y-up, size*small
	}
	paint := func(t rl.Texture2D, tint rl.Color) {
		if t == a.fig.light {
			drawSized(t, f.dim(), x, y, 1, size, tint)
			return
		}
		drawSized(t, f, x, y, 1, size, tint)
	}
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
	if a.stays() && !state.Alive() { // the reward is written in front of it
		tint = rl.ColorLerp(tint, rl.Color{R: 78, G: 72, B: 112, A: 255}, smooth(float32(a.dead-900*time.Millisecond)/float32(400*time.Millisecond)))
	}
	if state.Drift > 0 {
		drawGhosts(a.fig, f, x, y, a.adrift)
	}
	if a == &s.foe && s.leaves { // it turns its back on the fight
		drawFacing(a.fig.base, f, x, y, -1, with(tinted(a.tint, tint), fade))
		return
	}
	paint(a.fig.base, with(tinted(a.tint, tint), fade))

	// The light twin answers to every light in the scene.
	s.light(func() {
		paint(a.fig.light, rl.Fade(keyLight, 0.22*fade*(1-s.hush)))
		if n := state.Has(core.Rage); n > 0 && state.Alive() {
			paint(a.fig.light, rl.Fade(rl.Red, min(0.25+0.12*float32(n), 0.9)))
		}
		if state.Coat != "" && state.Alive() { // it wears the color of the skill that hurt it
			paint(a.fig.base, rl.Fade(hue(state.Coat), 0.42))
		}
		if state.Bar.Move != nil && !unseen(state, state.Bar.Move) { // its own weapon
			glow := 0.10 + 0.45*state.Bar.Progress()*state.Bar.Progress()
			paint(a.fig.light, rl.Fade(lightOf(state.Bar.Move), glow*(0.6+0.4*s.hush)))
		}
		if m := foe.Bar.Move; m != nil && s.hush > 0.05 { // that of the other one
			paint(a.fig.light, rl.Fade(lightOf(m), s.hush*foe.Bar.Progress()*0.7))
		}
		if s.flash > 0.02 {
			paint(a.fig.light, rl.Fade(s.flashOf, s.flash*0.85))
		}
		if foe.Last.Reached() && foe.Last.Age < impactOf(foe.Last).freeze+30*time.Millisecond { // hit: all white for a moment
			paint(a.fig.base, rl.Fade(rl.ColorLerp(s.flashOf, rl.White, 0.4), 0.75))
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
			hx, hy := x+cos(angle)*a.ring*0.75, 176+sin(angle)*14+4*sin(t*3+float32(i))
			drawAround(s.glow, hx, hy, 46, 46, 0, rl.Fade(statusColors[core.Ally], 0.8))
			drawAround(s.star, hx, hy, 26, 26, t*40, rl.White)
		}
		if shield > 0 {
			c := rl.Color{R: 120, G: 180, B: 255, A: 255}
			w, h := a.ring*1.7, a.ring*1.82
			y := groundY + 20 - h/2
			drawAround(s.ring, x, y, w, h, 0, rl.Fade(c, 0.55+0.15*sin(t*5)))
			drawAround(s.glow, x+w*0.23*a.dir, y, w*0.6, h*1.06, 0, rl.Fade(c, 0.35))
		}
	})
}

// drawCharge lets light run along the blade as the bar fills, or gathers it in
// the free hand. A star at the tip says: now.
func (s *scene) drawCharge(a *actor, f frame, state *core.Fighter) {
	m := state.Bar.Move
	if m == nil || !state.Alive() || unseen(state, m) {
		return
	}
	c, p := lightOf(m), state.Bar.Progress()
	x, y := a.home+a.x, float32(groundY)
	tx, ty := x+f.TipX*pixel, y+f.TipY*pixel
	if m.Cast || a.shoots(m) {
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
		if l.Move == nil || a == &s.hero && s.somebodys(l.Move) || !l.Move.Aims() || l.Age > 420*time.Millisecond {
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
		} else if a.shoots(l.Move) {
			s.drawShot(a, p, age, c)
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
	grown := float32(1)
	if a.dir < 0 { // they grow when a new foe arrives
		grown = 1 - smooth(a.x/150)
	}
	if grown <= 0 {
		return
	}
	kind, bloom := props["white"], rl.White
	if a.dir < 0 {
		kind, bloom = props[s.here.flower], s.here.bloom
	}
	t := float32(s.now.Seconds())
	bend := func(x float32) float32 { return (sin(t*1.7+x*0.021)*2 - 1) * (1 - s.hush) }
	open := min(int(a.hp*10+0.34), 10)
	s.light(func() {
		for i := range open {
			x, y := a.flower(i)
			drawAround(s.glow, x+s.shiftAt(y)+bend(x), y-18, 34, 34, 0, rl.Fade(bloom, 0.18+0.27*s.hush))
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
		p := kind[state]
		w, h := p.W*pixel, p.H*pixel*grown
		drawQuad(s.props, p.source(), [4]rl.Vector2{
			{X: x - w/2 + bend(x), Y: y - h}, {X: x - w/2, Y: y}, {X: x + w/2, Y: y}, {X: x + w/2 + bend(x), Y: y - h},
		}, tint)
	}
}

// drawMotes draws what is in the air: what glows, or the flakes.
func (s *scene) drawMotes(glowing bool) {
	t := float32(s.now.Seconds())
	for _, m := range s.motes {
		if m.glows != glowing || m.size >= 40 && s.pace.less > 1 { // mist costs the most
			continue
		}
		size := m.size * (0.8 + 1.2*m.depth)
		if m.depth > 1.2 {
			size *= 2.2 // close to the lens, out of focus
		}
		x := m.x + s.sway*(m.depth-0.7)*2
		if !glowing { // all of them in one go, so no other texture for those close by
			alpha := 0.35 + 0.4*m.depth
			if m.depth > 1.2 {
				alpha = 0.3
			}
			w := max(int32(size/pixel), 1) * pixel
			h := max(w/2, pixel)
			if m.streak > 0 {
				w, h, alpha = pixel, int32(m.streak*(0.5+m.depth)), alpha*0.55
			}
			rl.DrawRectangle(int32(x/pixel)*pixel, int32(m.y/pixel)*pixel, w, h, rl.Fade(m.color, alpha))
			continue
		}
		light := 0.28 + 0.22*sin(t*m.flicker+m.phase)
		drawAround(s.glow, x, m.y, size*max(m.flat, 1), size, 0, rl.Fade(m.color, light*(1.3-s.hush*0.7)/max(m.depth, 0.8)))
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
// the hero waits in it, in front of what behind draws.
func (s *scene) drawMenu(dim float32, behind func()) {
	s.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	s.visit(home())
	s.fights = nil // the next fight starts afresh
	s.sway, s.rise, s.push = sin(float32(s.now.Seconds())*0.35)*14, sin(float32(s.now.Seconds())*0.23)*4, 0
	sky, land := s.here.lit(0.7)
	grey := rl.ColorLerp(rl.Black, rl.White, dim)
	s.hush = 0
	s.drawBackdrop(times(sky, grey), times(land, grey), 0.7)
	s.drawTufts(times(land, grey), true)
	if behind != nil {
		behind()
		s.drawResting()
	}
	s.light(func() { s.drawMotes(true) })
	s.drawMotes(false)
	s.drawTufts(times(land, grey), false)
	s.layer(s.backdrop().near, s.sway*2.6, 292, 200, grey)
}

// dots say that something is on its way: a light that wanders over three.
func (s *scene) dots(x, y, dim float32) {
	for i := range 3 {
		a := 0.25 + 0.6*max(0, sin(float32(s.now.Seconds())*4-float32(i)))
		rl.DrawRectangleRec(rl.Rectangle{X: x - 26 + float32(i)*20, Y: y, Width: 12, Height: 12}, white(a*dim))
	}
}
