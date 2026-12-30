package main

import (
	"cmp"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The two heroes share one fighter of the rules. Whoever makes the move stands in
// front and is the actor, the other one waits a few steps behind.

// usually is how far behind the one in front the other one stands.
const usually = 100

type pair struct {
	him, her *figure
	his      string  // what he wears
	hers     string  // what she wears
	both     bool    // before the first finale he is alone
	ahead    bool    // she is in front
	x        float32 // of the one behind, from its place
	apart    float32 // how far that place is behind the one in front
}

// dress gives both the clothes they have by now, what they wore as children, or
// what they wear behind the stove.
func (s *scene) dress(p *core.Profile, young, hooded bool) {
	his, hers := p.Outfits()
	if young {
		his, hers = kids[0], kids[1]
	}
	if hooded {
		his, hers = behind[0], behind[1]
	}
	s.wear(&s.pair.him, &s.pair.his, cmp.Or(s.clothes[0], his))
	s.wear(&s.pair.her, &s.pair.hers, cmp.Or(s.clothes[1], hers))
}

// part says how far the two stand from each other. They walk there.
func (s *scene) part(apart float32) {
	if p := &s.pair; apart != p.apart {
		p.x += apart - p.apart
		p.apart = apart
	}
}

// wear gives one of them other clothes as soon as their pictures are there.
func (s *scene) wear(who **figure, wears *string, outfit string) {
	if outfit == *wears {
		return
	}
	if !have(outfit, outfit+"_light") {
		fetch([]string{outfit, outfit + "_light"})
		return
	}
	old := *who
	delete(s.figures, *wears)
	*wears, *who = outfit, loadFigure(outfit)
	s.figures[outfit] = *who
	if s.hero.fig == old {
		s.hero.fig = *who
	}
	old.unload()
}

// changePlaces lets the one step forward whose move is on.
func (s *scene) changePlaces(hero *core.Fighter, dt float32) {
	p := &s.pair
	p.both = hero.Duo || hero.Watched
	hers := p.ahead && p.both && !s.greeting.On()
	if s.both.follow(hero, dt); s.both.on { // nobody waits for the other one
		hers = false
	} else if m, by := acting(hero); m != nil {
		hers = by
	}
	if hero.Inside != core.Nobody { // the other one is not there
		hers = hero.Inside == core.Tau
	}
	if s.away {
		hers = false
	}
	if hers != p.ahead {
		p.ahead = hers
		p.x, s.hero.x = s.hero.x+p.apart, p.x-p.apart
	}
	s.closeIn(hero, dt)
	if hero.PartnerSleeps { // she comes from the edge once she is awake
		p.x = -200
	}
	s.hero.fig = p.him
	if hers {
		s.hero.fig = p.her
	}
}

// acting is the move to be seen and whether she makes it: the last one until its blow is
// done, then the next.
func acting(f *core.Fighter) (m *core.Move, hers bool) {
	shown := 220 * time.Millisecond
	if m := f.Last.Move; m != nil {
		if m.Big {
			shown = 400 * time.Millisecond
		}
		if f.Last.Age < shown {
			return m, f.Last.Hers
		}
	}
	return f.Bar.Move, f.Hers(f.Bar.Move)
}

// kept is what a trick lets one of them do, see display.
func (s *scene) kept(hers bool) string {
	if hers {
		return s.keeps[1]
	}
	return s.keeps[0]
}

// drawMate draws the one behind.
func (s *scene) drawMate(hero *core.Fighter) {
	p := &s.pair
	if !p.both || hero.PartnerSleeps || hero.Inside != core.Nobody || s.away {
		return
	}
	fig := p.her
	if p.ahead {
		fig = p.him
	}
	f := loop(fig.anim("idle"), s.now+300*time.Millisecond, 130*time.Millisecond)
	if s.both.on && hero.Drift == 0 {
		last, bar := s.both.of(hero, !p.ahead)
		f = (&actor{fig: fig}).doing(last, &bar, s.now)
	}
	if name, ok := s.gestureOf(!p.ahead); ok {
		f = at(fig.anim(name), float32(s.moment.Age)/float32(240*time.Millisecond))
	}
	if keeps := s.kept(!p.ahead); keeps != "" {
		f = loop(fig.anim(keeps), s.now+400*time.Millisecond, 300*time.Millisecond)
	}
	if !hero.Alive() {
		f = at(fig.anim("down"), float32(s.hero.dead-120*time.Millisecond)/float32(420*time.Millisecond))
	}
	x, y := heroX-p.apart+p.x+s.hero.adrift, float32(groundY-6)
	if hero.Drift > 0 {
		f = s.drifting(fig)
		drawGhosts(fig, f, x, y, s.hero.adrift)
	}
	drawAround(s.shadow, x-4, y+1, 110, 22, 0, white(0.6))
	drawShadow(fig.base, f, x, y, 1, 0.3*(1-0.5*s.hush))
	tint := rl.ColorLerp(rl.Color{R: 214, G: 214, B: 234, A: 255}, rl.Color{R: 128, G: 128, B: 176, A: 255}, s.hush*0.8)
	drawFrame(fig.base, f, x, y, tint)
	s.light(func() {
		if s.flash > 0.02 {
			drawFrame(fig.light, f, x, y, rl.Fade(s.flashOf, s.flash*0.35))
		}
	})
}

// drawResting shows who is at home.
func (s *scene) drawResting() {
	stand := func(fig *figure, x, y float32, ahead time.Duration) {
		f := loop(fig.anim("rest"), s.now+ahead, 150*time.Millisecond)
		drawAround(s.shadow, x-4, y+1, 120, 26, 0, white(0.75))
		drawShadow(fig.base, f, x, y, 1, 0.46)
		drawFrame(fig.base, f, x, y, rl.White)
	}
	if s.pair.both {
		stand(s.pair.her, heroX-92, groundY-4, 400*time.Millisecond)
	}
	stand(s.pair.him, heroX, groundY, 0)
}

// shots are the moves that somebody with a pistol uses it for: a skill and the
// stage of its combo.
var shots = map[string]int{"basic_blade": 1, "neon_pistol": 0}

// shoots reports whether the actor has a pistol and uses it for m.
func (a *actor) shoots(m *core.Move) bool {
	stage, ok := shots[m.Skill.ID]
	return ok && stage == m.Stage && a.fig.anims["shoot"] != nil
}

// hers reports whether the actor is the one with the shield, whose arm comes
// apart into a chain.
func (a *actor) hers() bool { return a.fig.anims["guard"] != nil }

// guards reports whether the actor raises a shield for m, which does not reach
// the foe.
func (a *actor) guards(m *core.Move) bool { return a.hers() && !m.Aims() }

// jumps reports whether m takes the actor to the foe.
func (a *actor) jumps(m *core.Move) bool { return !m.Cast && !a.shoots(m) && !a.guards(m) }

// reach is the share of the way to the foe that m takes. Her arm is long.
func (a *actor) reach(m *core.Move) float32 {
	if a.hers() && a.strike(m) == "stab" {
		return 0.8
	}
	return 1
}

// drawShot is a line of light from the pistol to where it hit.
func (s *scene) drawShot(a *actor, to rl.Vector2, age float32, c rl.Color) {
	q := 1 - age/0.16
	if q <= 0 {
		return
	}
	f := a.fig.anim("shoot")[0]
	x, y := a.home+a.x+f.OffX*pixel*a.dir, groundY+f.OffY*pixel
	middle, long := (x+to.X)/2, abs(to.X-x)
	drawAround(s.glow, middle, y, long*1.3, 34*q, 0, c)
	drawAround(s.glow, middle, y, long*1.3, 12*q, 0, rl.White)
	drawAround(s.glow, x, y, 110*q, 80*q, 0, c)
	drawAround(s.star, x, y, 64*q, 64*q, age*200, rl.White)
}

// headOf is the part of a figure that shows who it is, in pixels from its feet.
var headOf = map[bool]rl.Rectangle{
	false: {X: -19, Y: -76, Width: 36, Height: 33},
	true:  {X: -21, Y: -66, Width: 39, Height: 29},
}

// drawHead shows whose something is, with the middle of its lower edge at x, y.
func (s *scene) drawHead(hers bool, x, y float32, tint rl.Color) {
	fig := s.pair.him
	if hers {
		fig = s.pair.her
	}
	f, r := fig.anim("rest")[0], headOf[hers]
	src := rl.Rectangle{X: f.X + r.X - f.Left, Y: f.Y + r.Y - f.Top, Width: r.Width, Height: r.Height}
	if src.X < f.X { // never into the picture beside it
		src.Width -= f.X - src.X
		src.X = f.X
	}
	src.Y = max(src.Y, f.Y)
	rl.DrawTexturePro(fig.base, src, rl.Rectangle{X: round(x - src.Width/2), Y: round(y - src.Height), Width: src.Width, Height: src.Height}, rl.Vector2{}, 0, tint)
}
