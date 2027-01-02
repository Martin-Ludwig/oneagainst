package main

import (
	"maps"
	"math"
	"math/rand/v2"
	"slices"
	"strings"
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

// scene is the diorama: it follows the state of a fight and turns it into
// light, weather and movement. It never changes the state.
type scene struct {
	glow, shadow, ring, star, slash, burst, props, vignette, puddles rl.Texture2D
	crowd                                                            rl.Texture2D // of a finale, once it was needed
	crowdOf                                                          string       // its name
	cheer                                                            float32      // how glad the people around are
	filled                                                           int          // how many buckets are full
	hop                                                              float32      // from 1 to 0 after the last one was filled

	visits  *core.Set          // the area it is in, whose pictures are loaded
	here    scenery            // what that looks like
	figures map[string]*figure // the hero and all that live there
	absent  []string           // those of them whose pictures are not there yet
	begun   *core.Run          // the last fight that had its pictures or gave up on them
	waited  time.Duration      // for them
	layers  map[string]*layers // of this place, and of the postcards while they are shown

	onGround [2][len(puddleOrder)]float32 // how much of every puddle is there, below the heroes and the foe

	now       time.Duration
	still     bool        // the fight is paused
	freed     bool        // what was kept here has gone home
	slosh     *core.Slosh // the bay is too small for the foe, maybe not
	tide      float32     // where the second sky begins
	lean      float32     // to which side the water runs, from -1 to 1
	form      string      // how the foe looks now, see formOf
	keeps     [2]string   // what Tau and Riva do for as long as a trick wants it, see display
	clothes   [2]string   // what Tau and Riva wear for as long as a trick wants it, empty for their own
	bare      bool        // the flowers of both are gone, see display
	away      bool        // Riva is in the picture of the foe, see display
	down      string      // how the foe goes down, empty for the usual way, see display
	firm      bool        // the foe keeps its pose whatever happens, see display
	unsaid    bool        // those of the foe are, because nobody says how much HP it has
	pose      string      // what it does as long as it neither strikes nor is hurt
	nap       bool        // the foe sleeps in the middle of it
	pace      pace
	hero, foe actor
	both      together // what each of them does while both act at once
	pair      pair
	greeting  core.Shake
	siege     *core.Siege      // the village behind the wall is attacked, nil most of the time
	waiting   []core.EnemyKind // stand in line behind the foe
	leaves    bool             // the foe walks away and comes back later
	beside    *core.Ring       // who stands beside the fight, maybe nobody
	crate     *core.Lid        // stands between them, maybe not
	boss      bool             // stands there now
	sour      bool             // the foe was annoyed in the last frame
	fallen    float32          // how far a foe is that falls over in the middle of it, or that goes into his house
	nodder    *core.Nodder     // the neighbours help against him, maybe nobody does
	fight     int              // the number of the fight on the way
	far       string           // the sky that a trick asks for, see scenery.fars
	voting    bool             // all hands behind the foe are up
	sand      *core.Sand       // what is built there, nil if nobody builds
	again     bool             // they have been here before
	drifted   bool             // the foe comes from the harder road of a fork
	tea       *core.House      // the one that may spill it, nil if nothing falls here
	tilt      float32          // how far the room leans, 1 is towards the heroes and -1 away from them
	decor     rl.Texture2D     // what hangs in it
	moment    core.Moment
	stage     int
	pull      *core.Pull    // of the sea floor, maybe nil
	worn      core.Costume  // of the boss there, in the last frame
	late      bool          // the scene in the middle of the way was told
	fights    *core.Fighter // with the stage it tells a new foe
	floor     func()        // draws what lies on the ground between the fighters, maybe nil
	hush      float32       // 0 is a sunny day, 1 the moment before a finisher
	morning   float32       // how much of its colors the sky has, in a duel
	hushColor rl.Color
	sway      float32 // the camera moves around the line of the fight
	rise      float32 // and up and down, where things stand at a distance
	push      float32 // how far it has moved towards the fight there
	flash     float32 // light of the last hit, fades fast
	flashAt   rl.Vector2
	flashOf   rl.Color
	punch     float32 // zoom after a finisher
	shake     float32
	blink     float32 // the whole picture lights up with a finisher
	parts     []particle
	motes     []mote
}

// layers are the pictures of a scenery.
type layers struct {
	votes                                    rl.Texture2D            // the sky while everybody raises a hand
	fars                                     map[string]rl.Texture2D // see scenery.fars
	closer                                   [2]rl.Texture2D         // the sky with what one walks to, see scenery.nears
	far, home, mid, ground, near, rays, lava rl.Texture2D            // home is the sky of a place that was freed
	twice                                    rl.Texture2D            // the ground with the trail of the heroes on it as well
	rough, blades                            rl.Texture2D            // the ground of the harder road, and what grows in front of the fighters
	blue                                     rl.Texture2D            // a second sky
	cloud                                    rl.Texture2D            // what giggles in the sky until the boss comes
	lowMid, lowGround                        rl.Texture2D            // while the grass lies down
	hazy, lowHazy                            rl.Texture2D            // of what stands in mid and lowMid the far things, out of focus
	soft, lowSoft                            []stand                 // the same things in those sheets
	wall, folk                               rl.Texture2D            // from which people help, and those people
	seen                                     time.Duration           // when they were drawn last
}

// actor is what the scene remembers about a fighter between two frames.
type actor struct {
	fig     *figure
	tint    rl.Color
	ring    float32 // radius of the ring around it
	home    float32
	dir     float32
	x       float32 // offset from home
	knock   float32 // how far the last hit threw it back
	hp      float32 // share as shown, follows the real one
	flowers int     // open ones, to notice when one falls
	last    core.Landing
	dead    time.Duration
	adrift  float32 // how far a pull has taken it
	up      float32 // above the ground, for one who leaps
	poison  float32 // until the next bubble
	burn    float32 // until the next flame
	dazed   time.Duration
	pricked time.Duration // age of the latest small hit
}

// mote is a grain that drifts through the light.
type mote struct {
	weather
	x, y, depth, phase float32
}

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
		vignette: loadTexture("vignette", soft),
		glow:     loadTexture("glow", soft), shadow: loadTexture("shadow", soft), ring: loadTexture("ring", soft),
		star: loadTexture("star", soft), burst: loadTexture("burst", soft),
		slash: loadTexture("slash", crisp), props: loadTexture("props", crisp), puddles: loadTexture("puddles", crisp),
		figures: map[string]*figure{}, layers: map[string]*layers{},
	}
	s.pair.his, s.pair.hers = "hero", "partner"
	s.visit(home())
	s.hero = actor{fig: s.figure("hero"), tint: rl.White, ring: ringOf("hero"), home: heroX, dir: 1, hp: 1}
	s.pair.him, s.pair.her = s.figure("hero"), s.figure("partner")
	s.foe = actor{fig: s.figure("hopper"), tint: rl.White, ring: ringOf("hopper"), home: foeX, dir: -1, hp: 1}
	return s
}

// home is the area behind the menus.
func home() *core.Set { return core.Areas[0].Set }

// visit goes to an area: it loads the pictures of the place and of everybody
// who lives there and lets go of all others.
func (s *scene) visit(area *core.Set) {
	if s.visits == area {
		s.forget(time.Second) // postcards
		s.invite(s.absent)
		return
	}
	s.visits, s.here, s.fights = area, sceneryOf(area.Place), nil

	stay := append(figuresOf(area), s.pair.his, s.pair.hers)
	for name, f := range s.figures {
		if !slices.Contains(stay, name) {
			f.unload()
			delete(s.figures, name)
		}
	}
	s.invite(stay)
	s.forget(0)

	s.motes = s.motes[:0]
	for _, w := range s.here.air {
		for range w.count {
			s.motes = append(s.motes, mote{w, rand.Float32() * 640, w.height(), 0.4 + rand.Float32(), rand.Float32() * 6})
		}
	}
}

// invite loads the figures whose pictures are there and remembers the others.
func (s *scene) invite(names []string) {
	var absent []string
	for _, name := range names {
		switch {
		case s.figures[name] != nil:
		case have(name, name+"_light"):
			s.figures[name] = loadFigure(name)
		default:
			absent = append(absent, name)
		}
	}
	s.absent = absent
}

// figure returns a figure of this area. The Hopper plays those whose pictures
// did not come.
func (s *scene) figure(name string) *figure {
	if f := s.figures[name]; f != nil {
		return f
	}
	pictures := []string{name, name + "_light"} // of a guest from another area
	if have(pictures...) {
		s.figures[name] = loadFigure(name)
		return s.figures[name]
	}
	fetch(pictures)
	if s.figures["hopper"] == nil {
		s.figures["hopper"] = loadFigure("hopper")
	}
	return s.figures["hopper"]
}

// patience is how long a fight waits for its pictures.
const patience = 8 * time.Second

// awaits tells whether a fight has to wait, because pictures of its area are
// still on their way. If they do not come, it goes on with stand-ins.
func (s *scene) awaits(g *core.Game) bool {
	r, ok := g.Screen.(*core.Run)
	if !ok || r == s.begun {
		return false
	}
	names := picturesOf(r.Area.Set)
	if !have(names...) && s.waited < patience {
		fetch(names)
		s.waited += time.Duration(rl.GetFrameTime() * float32(time.Second))
		if coming(names) {
			return true
		}
	}
	s.begun, s.waited = r, 0
	return false
}

// layersOf returns the layers of a scenery and loads them if needed. Without
// its pictures it is nil.
func (s *scene) layersOf(place *scenery) *layers {
	l := s.layers[place.layers]
	if l == nil {
		if names := place.pictures(); !have(names...) {
			fetch(names)
			return nil
		}
		load := func(layer string) rl.Texture2D {
			return loadTexture(place.layers+"_"+layer, rl.FilterBilinear)
		}
		stood := func(name string, stands []stand) (sheet, hazy rl.Texture2D, soft []stand) { // in the pixels of the fighters
			all := canvasOf(picture(name))
			far, soft := softened(all, stands)
			return all.texture(rl.FilterPoint), far.texture(rl.FilterBilinear), soft
		}
		l = &layers{far: loadSoft(place.layers + "_far"), ground: load("ground"), near: load("near"), rays: load("rays")}
		l.mid, l.hazy, l.soft = stood(place.layers+"_mid", place.stands)
		l.fars = map[string]rl.Texture2D{}
		for _, name := range place.fars {
			l.fars[name] = loadSoft(place.layers + "_" + name + "_far")
		}
		if place.lava[1] > 0 {
			l.lava = load("lava")
		}
		if place.drift.ground != "" {
			l.rough = loadTexture(place.drift.ground, rl.FilterBilinear)
		}
		if place.drift.blades != "" {
			l.blades = loadTexture(place.drift.blades, rl.FilterPoint)
		}
		if place.blue != "" {
			l.blue = loadSoft(place.blue)
		}
		if place.cloud != "" {
			l.cloud = loadTexture(place.cloud, rl.FilterPoint)
		}
		if place.twice {
			l.twice = loadTexture(place.layers+"_two_ground", rl.FilterBilinear)
		}
		if place.low != nil {
			l.lowMid, l.lowHazy, l.lowSoft = stood(place.layers+"_low_mid", place.low)
			l.lowGround = loadTexture(place.layers+"_pull_ground", rl.FilterBilinear)
		}
		if place.wall != "" {
			l.wall, l.folk = loadTexture(place.wall, rl.FilterPoint), loadTexture(place.layers+"_folk", rl.FilterPoint)
		}
		if place.votes {
			l.votes = loadSoft(place.layers + "_votes_far")
		}
		if place.nears {
			for i, name := range place.closer() {
				l.closer[i] = loadSoft(name)
			}
		}
		if place.freed {
			l.home = loadSoft(place.layers + "_home_far")
		}
		s.layers[place.layers] = l
	}
	l.seen = s.now
	return l
}

// backdrop returns the layers of this place, or those of the meadow until its
// own are there.
func (s *scene) backdrop() *layers {
	if l := s.layersOf(&s.here); l != nil {
		return l
	}
	return s.layersOf(&meadow)
}

// forget lets go of the pictures of other places that nobody saw for a while.
func (s *scene) forget(after time.Duration) {
	rooms := sceneryOf(s.visits.Place).layerNames()
	for name, l := range s.layers {
		if slices.Contains(rooms, name) || s.now-l.seen < after {
			continue
		}
		all := []rl.Texture2D{l.far, l.votes, l.home, l.mid, l.hazy, l.ground, l.near, l.rays, l.lava, l.rough, l.cloud, l.blades, l.blue, l.twice, l.lowMid, l.lowHazy, l.lowGround, l.wall, l.folk}
		all = slices.AppendSeq(append(all, l.closer[:]...), maps.Values(l.fars))
		for _, t := range all {
			if t.ID > 0 {
				rl.UnloadTexture(t)
			}
		}
		delete(s.layers, name)
	}
}

func approach(v, target, rate, dt float32) float32 {
	return v + (target-v)*(1-float32(math.Exp(float64(-rate*dt))))
}

func smooth(t float32) float32 {
	t = min(max(t, 0), 1)
	return t * t * (3 - 2*t)
}

func sin(v float32) float32 { return float32(math.Sin(float64(v))) }
func cos(v float32) float32 { return float32(math.Cos(float64(v))) }

// dial is where the ring around the foe goes. A boss needs a larger one.
func (s *scene) dial() dial {
	r := s.foe.ring
	return dial{x: foeX, y: groundY + 4 - r, r: r, top: groundY + 4 - 2*r}
}

// follow lets the scene catch up with the fight.
func (s *scene) follow(hero, foe *core.Fighter, stage int) {
	s.pace.tick(rl.GetFrameTime())
	step := time.Duration(min(rl.GetFrameTime(), 0.1) * float32(time.Second))
	if s.still {
		step = 0
	}
	s.now += step
	s.here = sceneryOf(s.visits.Place).room(s.drifted, s.boss, s.late)
	dt := float32(step.Seconds())

	if s.stage != stage || s.fights != foe {
		l := lookIn(s.visits.Place, foe.Name)
		s.stage, s.fights = stage, foe
		s.foe = actor{fig: s.figure(l.figure), tint: l.tint, ring: ringOf(l.figure), home: foeX, dir: -1, hp: 1, x: 190, flowers: 10}
		s.morning, s.tide, s.lean = 1, borders[0], 0
	}
	if s.leaves {
		s.foe.home += 230 * dt
	}
	s.changePlaces(hero, dt)
	if w := s.slosh; w != nil {
		side := float32(1)
		if w.Hero {
			side = -1
		}
		s.foe.home = approach(s.foe.home, berths[min(w.Small, len(berths)-1)], 3, dt)
		s.tide, s.lean = approach(s.tide, borders[min(w.Small, len(borders)-1)], 1.5, dt), approach(s.lean, side, 6, dt)
	}
	s.act(&s.hero, &s.foe, hero, foe, dt)
	s.act(&s.foe, &s.hero, foe, hero, dt)
	s.takeForm(foe)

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
	t := float32(s.now.Seconds())
	s.sway = approach(s.sway, sin(t*0.35)*9+(s.hero.x+s.foe.x)*0.1, 4, dt)
	s.rise = approach(s.rise, sin(t*0.23)*3-10*s.hush, 4, dt)

	s.drift((1 - s.hush) * dt)
	s.moveParticles(dt)
}

// height is where something new appears in the air.
func (w weather) height() float32 { return w.low + rand.Float32()*(330-w.low) }

// drift moves all that is in the air.
func (s *scene) drift(dt float32) {
	for i := range s.motes {
		m := &s.motes[i]
		m.x += m.vx * (0.78 + m.depth) * dt
		m.y += (m.vy*(0.78+m.depth) + sin(float32(s.now.Seconds())*0.9+m.phase)*6) * dt
		switch {
		case m.x < -10-m.size*m.flat*3:
			m.x, m.y = 650+m.size*m.flat*3, m.height()
		case m.y < -10:
			m.y = 330
		case m.vy > 0 && m.y > 330:
			m.x, m.y = rand.Float32()*650, -10
		}
	}
}

// act moves one actor and reacts to what happened to its fighter.
func (s *scene) act(a, other *actor, f, foe *core.Fighter, dt float32) {
	if f.Last.Move != nil && (f.Last.Age < a.last.Age || a.last.Move == nil) && foe != nil {
		s.landed(a, other, f, foe)
	}
	a.last = f.Last
	last, bar := f.Last, f.Bar
	if a == &s.hero && s.both.on {
		last, bar = s.both.of(f, s.pair.ahead)
	}
	if f.Interrupted > a.dazed { // the gathered light breaks like glass
		s.flash, s.shake, s.punch = 1, 7, 0.6
		for range 26 {
			angle, speed := rand.Float32()*2*math.Pi, 80+220*rand.Float32()
			s.add(particle{x: a.home + a.x, y: 215, vx: cos(angle) * speed, vy: sin(angle)*speed - 80, gravity: 480,
				life: 0.5 + 0.4*rand.Float32(), size: 4 + float32(rand.IntN(2))*2, color: rl.ColorLerp(s.hushColor, rl.White, 0.6)})
		}
	}
	a.dazed = f.Interrupted

	// What works on the side is seen where it hits.
	pricked := core.HitShown
	for _, h := range f.Hits {
		if h.Tick && h.HP < 0 && h.Age >= 0 && statusColors[h.By] == (rl.Color{}) {
			pricked = min(pricked, h.Age)
		}
	}
	if pricked < a.pricked {
		s.sparks(rl.Vector2{X: a.home + a.x, Y: 226}, -a.dir, rl.Color{R: 255, G: 226, B: 150, A: 255}, 7)
	}
	a.pricked = pricked

	// It creeps closer while the bar fills, strikes and jumps back.
	target := float32(0)
	if m := bar.Move; m != nil && f.Alive() && bar.Progress() > 0.72 && !(a == &s.hero && s.pair.holds) && a.jumps(m) && !unseen(f, m) {
		target = 40 * smooth((bar.Progress()-0.72)/0.28)
	}
	hold := 110 * time.Millisecond
	if last.Move != nil && last.Move.Big {
		hold = 260 * time.Millisecond
	}
	if f.Alive() && last.Move != nil && last.Age < hold && a.jumps(last.Move) && !unseen(f, last.Move) {
		target = max(lungeFar-(other.x-other.adrift)*other.dir, 20) * a.reach(last.Move)
		a.x = approach(a.x, target*a.dir, 45, dt)
	} else {
		if a.adrift = 0; f.Drift > 0 {
			a.adrift = adrift * smooth(f.Drifts()*2.5) * smooth((1-f.Drifts())*8)
		}
		a.x = approach(a.x, target*a.dir+a.adrift, 13, dt)
	}

	a.knock = approach(a.knock, 0, 7, dt)
	a.hp = approach(a.hp, float32(f.HP)/float32(f.MaxHP), 8, dt)
	if n := (f.HP*10 + f.MaxHP - 1) / f.MaxHP; n != a.flowers {
		for i := n; i < a.flowers && !(s.unsaid && a.dir < 0); i++ { // petals of every flower that falls
			x, y := a.flower(i)
			s.petals(x, y-18, a, 6)
		}
		a.flowers = n
	}
	if f.Alive() {
		a.dead, a.up = 0, 0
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
		if a.dead == 0 && a.dir < 0 && !a.leaps() && !a.stays() {
			for range 34 { // a foe goes back to where it came from
				s.add(particle{x: a.home + rand.Float32()*110 - 55, y: 288 - rand.Float32()*70, vx: -12 - 30*rand.Float32(), vy: -20 - 60*rand.Float32(),
					life: 0.7 + 0.9*rand.Float32(), size: 10 + 10*rand.Float32(), color: s.here.soul, glows: true})
			}
		}
		a.dead += time.Duration(dt * float32(time.Second))
		if a.leaps() {
			a.x, a.up, _ = a.leap()
		}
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
	case hold:
		s.shake, other.knock = 4, 6
	default:
		w := weightOf(l)
		s.flash, s.shake, s.punch, s.blink = 0.7+0.3*w, 3+11*w, 1.7*w*w, 0.6*w*w
		other.knock, n = 10+34*w, 14+int(30*w)
		if l.Heavy { // the ground feels it at low tide
			s.shake += 7
		}
	}
	if from := l.Followed; from != nil { // the light of the move before bursts with it
		s.sparks(at, a.dir, lightOf(from), 14)
	}
	if l.TurnedOn { // it takes hold of the one who has it now
		for i := range 30 {
			angle := float32(i) / 30 * 2 * math.Pi
			s.add(particle{x: a.home + a.x + cos(angle)*58, y: groundY - 4 + sin(angle)*10, vy: -90 - 120*rand.Float32(),
				life: 0.6 + 0.4*rand.Float32(), size: 8 + 10*rand.Float32(), color: rl.ColorLerp(c, spark, float32(i%2)), glows: true})
		}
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

// sparks fly from where something was hit.
func (s *scene) sparks(at rl.Vector2, dir float32, c rl.Color, n int) {
	for range n {
		angle, speed := rand.Float32()*2*math.Pi, 90+200*rand.Float32()
		s.add(particle{x: at.X, y: at.Y, vx: cos(angle)*speed + 60*dir, vy: sin(angle)*speed - 60, gravity: 420,
			life: 0.3 + 0.3*rand.Float32(), size: 10, color: c, glows: true})
	}
}

func (s *scene) petals(x, y float32, a *actor, n int) {
	light, dark := rl.Color{R: 255, G: 251, B: 232, A: 255}, rl.Color{R: 244, G: 200, B: 144, A: 255}
	if a.dir < 0 {
		light, dark = s.here.petals[0], s.here.petals[1]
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
	if keeps := s.kept(s.pair.ahead); a == &s.hero && keeps != "" {
		return loop(fig.anim(keeps), s.now, 300*time.Millisecond)
	}
	if !f.Alive() && a.leaps() {
		_, _, f := a.leap()
		return f
	}
	if !f.Alive() && a.stays() && a.dead > 600*time.Millisecond {
		return loop(fig.anim("straight"), s.now, 130*time.Millisecond)
	}
	if !f.Alive() {
		if anim := fig.anims[s.down]; a == &s.foe && anim != nil {
			return at(anim, float32(a.dead)/float32(420*time.Millisecond))
		}
		return at(fig.anim("down"), float32(a.dead)/float32(420*time.Millisecond))
	}
	if f.Drift > 0 {
		return s.drifting(fig)
	}
	if a == &s.hero && s.both.on && f.Interrupted == 0 {
		last, bar := s.both.of(f, s.pair.ahead)
		if !foe.Last.Reached() || foe.Last.Age >= last.Age || foe.Last.Age >= shaken(foe.Last) {
			return a.doing(last, &bar, s.now)
		}
	}
	if anim := fig.anims[s.pose]; a == &s.foe && (s.away || s.firm) && anim != nil {
		return loop(anim, s.now, 130*time.Millisecond)
	}
	if f.Last.Move != nil && !unseen(f, f.Last.Move) && (foe.Last.Move == nil || f.Last.Age <= foe.Last.Age) {
		name, step := a.strike(f.Last.Move), 65*time.Millisecond
		if f.Last.Move.Big {
			step = 100 * time.Millisecond
		}
		if a == &s.foe && fig.anims[s.pose+"_slash"] != nil { // it strikes in a pose that it keeps
			name = s.pose + "_slash"
		}
		anim := fig.anim(name)
		if whole := step * time.Duration(len(anim)); f.Last.Age < whole {
			return at(anim, float32(f.Last.Age)/float32(whole))
		}
	}
	if a == &s.foe && (s.pose == "air" || s.pose == "edge" || s.pose == "buried" || s.pose == "off" || s.pose == "shock" || strings.HasPrefix(s.pose, "under_")) && fig.anims[s.pose] != nil { // whatever hit it
		return loop(fig.anims[s.pose], s.now, 130*time.Millisecond)
	}
	if foe.Last.Reached() {
		hit := impactOf(foe.Last)
		if whole := hit.freeze + hit.shake; foe.Last.Age < whole {
			hurt := "hurt"
			if a == &s.foe && s.pose == "tea" {
				hurt = "teahurt"
			}
			if a == &s.foe && fig.anims[s.pose+"_hurt"] != nil { // hit in a pose that it keeps
				hurt = s.pose + "_hurt"
			}
			return at(fig.anim(hurt), float32(foe.Last.Age)/float32(whole)*0.99)
		}
	}
	if a == &s.foe {
		if frame, ok := s.agreeing(fig, f); ok {
			return frame
		}
	}
	if f.Interrupted > 0 {
		return at(fig.anim("hurt"), 0.9)
	}
	if s.nap && a == &s.foe {
		return loop(fig.anim("nap"), s.now, 320*time.Millisecond)
	}
	if (s.pose == "fallen" || s.pose == "hide") && a == &s.foe {
		return at(fig.anim(s.pose), s.fallen)
	}
	if anim := fig.anims[s.pose]; a == &s.foe && anim != nil {
		if s.pose == "raise" {
			return at(anim, f.Bar.Progress()/liftedAt)
		}
		if wind := fig.anims[s.pose+"_wind"]; f.Bar.Move != nil && wind != nil {
			return at(wind, f.Bar.Progress()*1.05)
		}
		if f.Bar.Move != nil && !carries(s.pose) && !lingers(s.pose) {
			return at(anim, f.Bar.Progress()*1.05)
		}
		return loop(anim, s.now, 130*time.Millisecond)
	}
	if m := f.Bar.Move; m != nil && !unseen(f, m) && !(a == &s.hero && s.pair.holds) {
		return at(fig.anim(a.windUp(m)), f.Bar.Progress()*1.05)
	}
	return loop(fig.anim("idle"), s.now, 130*time.Millisecond)
}

// strike names the animation of the move that just landed.
func (a *actor) strike(m *core.Move) string {
	switch {
	case m.Skill.ID == "even_ovation":
		return "ovation"
	case m.Skill.ID == "oven_loaf": // it jumps out of the pipe
		return "loaf"
	case a.shoots(m):
		return "shoot"
	case a.guards(m):
		return "guard"
	case m.Cast && m.Big:
		return "erupt"
	case m.Cast && m.Gives(core.Ally):
		return "come"
	case m.Cast:
		return "cast"
	case m.Interrupts() && (!a.hers() || m.Skill.ID == "basic_kick"):
		return "kick"
	case m.Big:
		return "final"
	case m.Stage%2 == 1 || a.hers():
		return "stab"
	}
	return "slash"
}

// windUp names the animation while m is charging, so that the pose alone tells
// what is coming.
func (a *actor) windUp(m *core.Move) string {
	switch {
	case a.shoots(m):
		return "aim"
	case a.guards(m):
		return "shield"
	case m.Cast && m.Big:
		return "summon"
	case m.Cast && m.Gives(core.Ally):
		return "call"
	case m.Cast:
		return "gather"
	case m.Big:
		return "raise"
	case m.Stage%2 == 1 || a.hers():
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
	w := weightOf(l)
	ms := func(light, heavy float32) time.Duration {
		return time.Duration(light+(heavy-light)*w) * time.Millisecond
	}
	return impact{ms(40, 150), ms(140, 380), 3 + 8*w}
}

// weightOf is how heavy a move feels, from 0 to 1: by its damage, together with
// what a follow-up added to it.
func weightOf(l core.Landing) float32 {
	w := min(float32(l.Damage)/40, 1)
	if l.Move.Big || l.Move.Interrupts() {
		w = max(w, 0.5)
	}
	return w
}
