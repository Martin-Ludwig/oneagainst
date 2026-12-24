package main

import (
	"math"
	"math/rand/v2"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// Where the figures stand. The user interface relies on these.
const (
	groundY  = 290
	horizonY = 212
	heroX    = 185
	foeX     = 455
	lungeFar = 112 // how far a fighter jumps to strike
	margin   = 40  // how far the layers reach beyond the screen
)

// look is the figure that plays an enemy. Until all have one of their own they
// share a few, each in another color.
type look struct {
	figure string
	tint   rl.Color
}

var looks = map[string]look{
	"Hopper":      {"hopper", rl.White},
	"Blue Hopper": {"blue", rl.White},
	"Locust":      {"locust", rl.White},

	"Wick":           {"hopper", rl.Color{R: 255, G: 176, B: 96, A: 255}},
	"Bellows":        {"blue", rl.Color{R: 255, G: 170, B: 130, A: 255}},
	"Slagback":       {"hopper", rl.Color{R: 176, G: 120, B: 120, A: 255}},
	"Foundry Mother": {"locust", rl.Color{R: 255, G: 150, B: 96, A: 255}},

	"Ape":    {"hopper", rl.Color{R: 226, G: 196, B: 170, A: 255}},
	"Spider": {"blue", rl.Color{R: 226, G: 150, B: 220, A: 255}},
	"Troll":  {"hopper", rl.Color{R: 150, G: 190, B: 120, A: 255}},
	"Mantis": {"locust", rl.Color{R: 190, G: 255, B: 150, A: 255}},

	"Zombie":  {"hopper", rl.Color{R: 160, G: 210, B: 170, A: 255}},
	"Ghoul":   {"hopper", rl.Color{R: 220, G: 190, B: 226, A: 255}},
	"Phantom": {"blue", rl.Color{R: 170, G: 226, B: 255, A: 200}},
	"Lich":    {"locust", rl.Color{R: 200, G: 160, B: 255, A: 255}},
}

// scene is the diorama: it follows the state of a fight and turns it into
// light, weather and movement. It never changes the state.
type scene struct {
	far, mid, ground, near, rays, vignette        rl.Texture2D
	glow, shadow, ring, star, slash, burst, props rl.Texture2D
	figures                                       map[string]*figure

	now       time.Duration
	hero, foe actor
	stage     int
	fights    *core.Fighter // with the stage it tells a new foe
	hush      float32       // 0 is a sunny day, 1 the moment before a finisher
	hushColor rl.Color
	sway      float32 // the camera moves around the line of the fight
	flash     float32 // light of the last hit, fades fast
	flashAt   rl.Vector2
	flashOf   rl.Color
	punch     float32 // zoom after a finisher
	shake     float32
	blink     float32 // the whole picture lights up with a finisher
	parts     []particle
	pollen    [26]mote
	embers    bool // they glow and rise instead
}

// actor is what the scene remembers about a fighter between two frames.
type actor struct {
	fig     *figure
	tint    rl.Color
	home    float32
	dir     float32
	x       float32 // offset from home
	knock   float32 // how far the last hit threw it back
	hp      float32 // share as shown, follows the real one
	flowers int     // open ones, to notice when one falls
	last    core.Landing
	dead    time.Duration
	entered time.Duration
	poison  float32 // until the next bubble
	burn    float32 // until the next flame
	dazed   time.Duration
}

// mote is a grain of pollen that drifts through the light.
type mote struct{ x, y, depth, phase float32 }

type particle struct {
	x, y, vx, vy, gravity float32
	age, life, size       float32
	color                 rl.Color
	glows                 bool
	home                  *actor // flies to this one if set
}

func newScene() *scene {
	soft, crisp := rl.FilterBilinear, rl.FilterPoint
	s := &scene{
		far: loadTexture("far", soft), mid: loadTexture("mid", soft), ground: loadTexture("ground", soft),
		near: loadTexture("near", soft), rays: loadTexture("rays", soft), vignette: loadTexture("vignette", soft),
		glow: loadTexture("glow", soft), shadow: loadTexture("shadow", soft), ring: loadTexture("ring", soft),
		star: loadTexture("star", soft), burst: loadTexture("burst", soft),
		slash: loadTexture("slash", crisp), props: loadTexture("props", crisp),
		figures: map[string]*figure{},
	}
	for name := range atlas {
		f := loadFigure(name)
		s.figures[name] = &f
	}
	s.hero = actor{fig: s.figures["hero"], tint: rl.White, home: heroX, dir: 1, hp: 1}
	s.foe = actor{fig: s.figures["hopper"], tint: rl.White, home: foeX, dir: -1, hp: 1}
	for i := range s.pollen {
		s.pollen[i] = mote{rand.Float32() * 640, rand.Float32() * 330, 0.4 + rand.Float32(), rand.Float32() * 6}
	}
	return s
}

func approach(v, target, rate, dt float32) float32 {
	return v + (target-v)*(1-float32(math.Exp(float64(-rate*dt))))
}

func smooth(t float32) float32 {
	t = min(max(t, 0), 1)
	return t * t * (3 - 2*t)
}

func sin(v float32) float32  { return float32(math.Sin(float64(v))) }
func cos(v float32) float32  { return float32(math.Cos(float64(v))) }
func sqrt(v float32) float32 { return float32(math.Sqrt(float64(v))) }

// dial is where the ring around the foe goes. A boss needs a larger one.
func (s *scene) dial() dial {
	r := float32(88)
	if s.foe.fig == s.figures["locust"] {
		r = 108
	}
	return dial{x: foeX, y: groundY + 4 - r, r: r, top: groundY + 4 - 2*r}
}

// follow lets the scene catch up with the fight.
func (s *scene) follow(hero, foe *core.Fighter, stage int) {
	step := time.Duration(min(rl.GetFrameTime(), 0.1) * float32(time.Second))
	s.now += step
	dt := float32(step.Seconds())

	if s.stage != stage || s.fights != foe {
		l, ok := looks[foe.Name]
		if !ok {
			l = look{"hopper", rl.White}
		}
		s.stage, s.fights = stage, foe
		s.foe = actor{fig: s.figures[l.figure], tint: l.tint, home: foeX, dir: -1, hp: 1, x: 190, flowers: 10}
	}
	s.act(&s.hero, &s.foe, hero, foe, dt)
	s.act(&s.foe, &s.hero, foe, hero, dt)

	// The day holds its breath while a big move is charging.
	target := float32(0)
	for _, f := range []*core.Fighter{hero, foe} {
		if f.Alive() && f.LoadsBig() {
			t := 0.45 + 0.55*f.Bar.Progress()
			if f == hero {
				t *= 0.6
			}
			if t > target {
				target, s.hushColor = t, lightOf(f.Bar.Move)
			}
		}
	}
	if !hero.Alive() { // the day is over
		target, s.hushColor = 0.62, rl.Color{R: 120, G: 140, B: 220, A: 255}
	}
	rate := float32(12)
	if target < s.hush {
		rate = 14 // light comes back at once
	}
	s.hush = approach(s.hush, target, rate, dt)

	s.flash = approach(s.flash, 0, 7, dt)
	s.punch = approach(s.punch, 0, 5, dt)
	s.blink = approach(s.blink, 0, 16, dt)
	s.shake = approach(s.shake, 0, 9, dt)
	s.sway = approach(s.sway, sin(float32(s.now.Seconds())*0.35)*5+(s.hero.x+s.foe.x)*0.05, 4, dt)

	still := 1 - s.hush
	for i := range s.pollen {
		p := &s.pollen[i]
		if s.embers {
			if p.y -= (16 + 20*p.depth) * dt * still; p.y < -10 {
				p.y = 330
			}
		}
		p.x -= (7 + 9*p.depth) * dt * still
		p.y += sin(float32(s.now.Seconds())*0.9+p.phase) * 6 * dt * still
		if p.x < -10 {
			p.x, p.y = 650, rand.Float32()*330
		}
	}
	s.moveParticles(dt)
}

// act moves one actor and reacts to what happened to its fighter.
func (s *scene) act(a, other *actor, f, foe *core.Fighter, dt float32) {
	if f.Last.Move != nil && (f.Last.Age < a.last.Age || a.last.Move == nil) && foe != nil {
		s.landed(a, other, f, foe)
	}
	a.last = f.Last
	if f.Interrupted > a.dazed { // the gathered light breaks like glass
		s.flash, s.shake, s.punch = 1, 7, 0.6
		for range 26 {
			angle, speed := rand.Float32()*2*math.Pi, 80+220*rand.Float32()
			s.add(particle{x: a.home + a.x, y: 215, vx: cos(angle) * speed, vy: sin(angle)*speed - 80, gravity: 480,
				life: 0.5 + 0.4*rand.Float32(), size: 4 + float32(rand.IntN(2))*2, color: rl.ColorLerp(s.hushColor, rl.White, 0.6)})
		}
	}
	a.dazed = f.Interrupted

	// It creeps closer while the bar fills, strikes and jumps back.
	target := float32(0)
	if m := f.Bar.Move; m != nil && f.Alive() && f.Bar.Progress() > 0.72 && !m.Cast {
		target = 40 * smooth((f.Bar.Progress()-0.72)/0.28)
	}
	hold := 110 * time.Millisecond
	if f.Last.Move != nil && f.Last.Move.Big {
		hold = 260 * time.Millisecond
	}
	if f.Alive() && f.Last.Move != nil && f.Last.Age < hold && !f.Last.Move.Cast {
		target = max(lungeFar-other.x*other.dir, 20)
		a.x = approach(a.x, target*a.dir, 45, dt)
	} else {
		a.x = approach(a.x, target*a.dir, 13, dt)
	}

	a.knock = approach(a.knock, 0, 7, dt)
	a.hp = approach(a.hp, float32(f.HP)/float32(f.MaxHP), 8, dt)
	if n := (f.HP*10 + f.MaxHP - 1) / f.MaxHP; n != a.flowers {
		for i := n; i < a.flowers; i++ { // petals of every flower that falls
			x, y := a.flower(i)
			s.petals(x, y-18, a, 6)
		}
		a.flowers = n
	}
	if f.Alive() {
		a.dead = 0
		a.poison -= dt * float32(min(f.Has(core.Poison), 5))
		if f.Has(core.Poison) > 0 && a.poison <= 0 {
			a.poison = 0.35
			s.add(particle{x: a.home + a.x + rand.Float32()*60 - 30, y: 270 - rand.Float32()*70, vy: -26, vx: rand.Float32()*10 - 5, life: 0.9, size: 12, color: statusColors[core.Poison], glows: true})
		}
		a.burn -= dt * float32(f.Has(core.Burn))
		if f.Has(core.Burn) > 0 && a.burn <= 0 { // one flame for every stack
			a.burn = 0.2
			s.add(particle{x: a.home + a.x + rand.Float32()*50 - 25, y: 284 - rand.Float32()*60, vy: -70, vx: rand.Float32()*20 - 10, life: 0.5, size: 18, color: rl.Color{R: 255, G: 120, B: 30, A: 255}, glows: true})
		}
		if f.Has(core.Bleed) > 0 && rand.Float32() < dt*9 {
			s.add(particle{x: a.home + a.x + rand.Float32()*36 - 18, y: 250 - rand.Float32()*30, gravity: 420, life: 0.4, size: 4, color: rl.Color{R: 214, G: 28, B: 60, A: 255}})
		}
	} else {
		if a.dead == 0 && a.dir < 0 {
			for range 34 { // a foe goes back to the meadow
				s.add(particle{x: a.home + rand.Float32()*110 - 55, y: 288 - rand.Float32()*70, vx: -12 - 30*rand.Float32(), vy: -20 - 60*rand.Float32(),
					life: 0.7 + 0.9*rand.Float32(), size: 10 + 10*rand.Float32(), color: rl.Color{R: 255, G: 226, B: 140, A: 255}, glows: true})
			}
		}
		a.dead += time.Duration(dt * float32(time.Second))
	}
}

// landed makes a move visible: light, sparks and the wind it causes, on the
// foe if it reached it, otherwise on the one who made it.
func (s *scene) landed(a, other *actor, f, foe *core.Fighter) {
	l, m := f.Last, f.Last.Move
	c, spark := lightOf(m), sparkOf(m)
	at := rl.Vector2{X: other.home + other.x*0.5 + 14*other.dir, Y: 232}
	if !m.Aims() {
		at = rl.Vector2{X: a.home + a.x, Y: 232}
	}
	s.flashAt, s.flashOf = at, c
	if l.Missed { // a puff of dust, nothing else moves
		s.flash = 0.25
		for range 12 {
			s.add(particle{x: at.X + rand.Float32()*60 - 30, y: 262 - rand.Float32()*60, vx: 50*a.dir + rand.Float32()*40, vy: -20 * rand.Float32(),
				life: 0.4 + 0.3*rand.Float32(), size: 18, color: rl.Color{R: 120, G: 116, B: 140, A: 255}, glows: true})
		}
		return
	}
	hold := l.Damage > 0 && l.Blocked >= l.Damage // the shield took all of it
	n := 16
	s.flash = 0.8
	switch {
	case !l.Reached():
		n = 22
	case m.Big && !hold:
		s.flash, s.shake, s.punch, s.blink, other.knock, n = 1, 12, 1.5, 0.5, 38, 40
	case m.Interrupts():
		s.shake, s.punch, other.knock, n = 8, 0.7, 30, 24
	case hold:
		s.shake, other.knock = 4, 6
	default:
		s.shake, other.knock = 5, 16
	}
	if l.Blocked > 0 {
		c = rl.Color{R: 150, G: 200, B: 255, A: 255} // splinters of the shield
	}
	bleeds := m.Gives(core.Bleed)
	for i := range n {
		angle, speed := rand.Float32()*2*math.Pi, 60+190*rand.Float32()
		p := particle{x: at.X, y: at.Y, vx: cos(angle)*speed*0.8 + 90*a.dir, vy: sin(angle)*speed - 60, life: 0.25 + 0.4*rand.Float32(), size: 4}
		switch {
		case !l.Reached(): // it rises around the figure
			p.x, p.y, p.vx, p.vy = p.x+cos(angle)*44, 286-20*rand.Float32(), 0, -60-110*rand.Float32()
			p.color, p.life = rl.ColorLerp(c, spark, float32(i%2)), 0.5+0.5*rand.Float32()
			p.glows, p.size = i%2 == 0, 4+10*float32((i+1)%2)
		case bleeds:
			p.gravity, p.color = 700, rl.Color{R: 190 + uint8(rand.IntN(60)), G: 20, B: 50, A: 255}
		case m.Cast && i%3 != 0: // heavy, slow clouds
			p.x, p.y = p.x+cos(angle)*44, p.y+sin(angle)*46
			p.vx, p.vy, p.life, p.size, p.glows = p.vx*0.3, p.vy*0.3-20, 0.6+0.8*rand.Float32(), 16+34*rand.Float32(), true
			p.color = rl.ColorLerp(c, rl.Black, 0.25)
		default:
			p.gravity, p.color = 520, rl.ColorLerp(c, spark, rand.Float32())
		}
		s.add(p)
	}
	if m.Heals() {
		c := rl.Color{R: 150, G: 255, B: 150, A: 255}
		for range 16 { // life flies over to the one who drained it
			s.add(particle{x: at.X + rand.Float32()*50 - 25, y: at.Y + rand.Float32()*60 - 30, vx: rand.Float32()*160 - 80, vy: -120 * rand.Float32(),
				life: 0.55 + 0.35*rand.Float32(), size: 16, color: c, glows: true, home: a})
		}
	}
}

func (s *scene) petals(x, y float32, a *actor, n int) {
	light, dark := rl.Color{R: 255, G: 251, B: 232, A: 255}, rl.Color{R: 244, G: 200, B: 144, A: 255}
	if a.dir < 0 {
		light, dark = rl.Color{R: 232, G: 176, B: 255, A: 255}, rl.Color{R: 168, G: 104, B: 216, A: 255}
	}
	for i := range n {
		c := light
		if i%3 == 0 {
			c = dark
		}
		s.add(particle{x: x + rand.Float32()*10 - 5, y: y, vx: -30 - 60*rand.Float32(), vy: -30 - 70*rand.Float32(), gravity: 70, life: 0.9 + 0.7*rand.Float32(), size: 4, color: c})
	}
}

func (s *scene) add(p particle) {
	if len(s.parts) < 160 {
		s.parts = append(s.parts, p)
	}
}

func (s *scene) moveParticles(dt float32) {
	kept := s.parts[:0]
	for _, p := range s.parts {
		p.age += dt
		if p.age >= p.life {
			continue
		}
		if p.home != nil {
			t := p.age / p.life
			p.vx = approach(p.vx, (p.home.home+p.home.x-p.x)*6*(1+t), 9, dt)
			p.vy = approach(p.vy, (232-p.y)*6*(1+t), 9, dt)
		}
		p.vy += p.gravity * dt
		p.x += p.vx * dt
		p.y += p.vy * dt
		if p.gravity > 0 && p.y > groundY+12 {
			p.y, p.vx, p.vy = groundY+12, p.vx*0.5, -p.vy*0.3
		}
		kept = append(kept, p)
	}
	s.parts = kept
}

// flower is where the i-th flower of life grows: an arc in front of the
// fighter, with room for the number in the middle. The ones next to the opponent fall first.
func (a *actor) flower(i int) (x, y float32) {
	k := float32(i) - 4.5
	dx := (k*15 + float32(math.Copysign(28, float64(k)))) * a.dir
	return a.home + dx, 309 + 15*(1-dx*dx/(96*96))
}

// picture picks the frame that shows what f is doing.
func (s *scene) picture(a *actor, f, foe *core.Fighter) frame {
	fig := a.fig
	if !f.Alive() {
		return at(fig.anim("down"), float32(a.dead)/float32(420*time.Millisecond))
	}
	if f.Last.Move != nil && (foe.Last.Move == nil || f.Last.Age <= foe.Last.Age) {
		name, step := strike(f), 65*time.Millisecond
		if f.Last.Move.Big {
			step = 100 * time.Millisecond
		}
		anim := fig.anim(name)
		if whole := step * time.Duration(len(anim)); f.Last.Age < whole {
			return at(anim, float32(f.Last.Age)/float32(whole))
		}
	}
	if foe.Last.Reached() {
		hit := impactOf(foe.Last)
		if whole := hit.freeze + hit.shake; foe.Last.Age < whole {
			return at(fig.anim("hurt"), float32(foe.Last.Age)/float32(whole)*0.99)
		}
	}
	if f.Interrupted > 0 {
		return at(fig.anim("hurt"), 0.9)
	}
	if m := f.Bar.Move; m != nil {
		return at(fig.anim(windUp(m)), f.Bar.Progress()*1.05)
	}
	return loop(fig.anim("idle"), s.now, 130*time.Millisecond)
}

// strike names the animation of the move that just landed.
func strike(f *core.Fighter) string {
	m := f.Last.Move
	switch {
	case m.Cast:
		return "cast"
	case m.Interrupts():
		return "kick"
	case m.Big:
		return "final"
	case m.Stage%2 == 1:
		return "stab"
	}
	return "slash"
}

// windUp names the animation while m is charging, so that the pose alone tells
// what is coming.
func windUp(m *core.Move) string {
	switch {
	case m.Cast:
		return "gather"
	case m.Big:
		return "raise"
	case m.Stage%2 == 1:
		return "draw"
	}
	return "wind"
}

// impact is how hard a move looks when it takes effect.
type impact struct {
	freeze time.Duration // both figures hold still
	shake  time.Duration // then the one who was hit shakes
	size   float32
}

func impactOf(l core.Landing) impact {
	if l.Move.Big {
		return impact{120 * time.Millisecond, 350 * time.Millisecond, 9}
	}
	return impact{50 * time.Millisecond, 150 * time.Millisecond, 4}
}
