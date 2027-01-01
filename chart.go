package main

import (
	"fmt"
	"math"
	"slices"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// chart shows the stars with the planets, the ways between them and the ship.
func (h *hud) chart(g *core.Game, c *core.Chart, view *scene) {
	view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	p, now := &g.Profile, float32(view.now.Seconds())
	t, painted := h.still("chart")
	if painted {
		rl.DrawTexturePro(t, rl.Rectangle{Width: screenWidth / 2, Height: chartSky}, rl.Rectangle{Width: screenWidth, Height: mapHeight}, rl.Vector2{}, 0, rl.White)
	} else {
		box(0, 0, screenWidth, mapHeight, ink)
	}
	for i := range 5 { // a few stars that twinkle
		k := float32(i)
		h.shine(40+mod(k*237, 560), 90+mod(k*151, 270), 26, 26, with(ivory, 0.5*pulse(0.17+0.06*float64(i))))
	}
	h.lanes(p, c)

	if c.Alone(c.Site()) {
		at := c.At(c.Site())
		h.shine(float32(at.X), float32(at.Y), 330, 330, with(amber, 0.30))
	}
	for i := range c.Region.Planets {
		h.planet(t, painted, p, c, i, now)
	}
	for i, s := range c.Sites {
		h.site(p, c, i, s)
	}
	x, y, flies, left := c.Ship()
	if painted {
		if !p.Shipless() {
			h.vesselAt(t, x, y, flies, left, now)
		} else {
			h.postBoat(chartBoat, x, y, left)
		}
	} else {
		h.stampMark("ship", x, y, 2, ivory)
	}

	rl.DrawRectangleGradientV(0, 0, screenWidth, 72, with(ink, 0.8), with(ink, 0))
	h.leave(0.9)
	h.title(c.ButtonList, c.Region.Name, 24)
	h.coins(g.Profile, 620, 7)
	h.rankLine(p, 620, 33)
	h.chartBar(p, c)

	l := c.ButtonList
	if l.Selected < len(c.Sites) { // A does what the large button says
		if h.keys {
			h.key("A", 620, 412)
		}
		l.Selected = len(l.Buttons)
	}
	h.selection(l)
}

// lanes are the ways that the ship has flown, and the one that is open ahead.
func (h *hud) lanes(p *core.Profile, c *core.Chart) {
	last := -1
	for i, s := range c.Sites {
		state := p.Site(s)
		if state < core.SiteReady {
			continue
		}
		if last >= 0 {
			a, b := c.At(c.Sites[last]), c.At(s)
			color := with(rl.Color{R: 132, G: 128, B: 196, A: 255}, 0.55)
			if state == core.SiteReady {
				color = with(amber, 0.5+0.3*pulse(0.6))
			}
			lane(a, b, color)
		}
		last = i
	}
}

// lane is a round line from a to b.
func lane(a, b core.Point, c rl.Color) {
	from, to := rl.Vector2{X: float32(a.X), Y: float32(a.Y)}, rl.Vector2{X: float32(b.X), Y: float32(b.Y)}
	mid := rl.Vector2{X: (from.X + to.X) / 2, Y: (from.Y+to.Y)/2 - 0.16*float32(math.Hypot(float64(to.X-from.X), float64(to.Y-from.Y)))}
	const parts = 24
	at := func(k int) rl.Vector2 {
		t := float32(k) / parts
		u := 1 - t
		return rl.Vector2{X: u*u*from.X + 2*u*t*mid.X + t*t*to.X, Y: u*u*from.Y + 2*u*t*mid.Y + t*t*to.Y}
	}
	for k := range parts {
		rl.DrawLineEx(at(k), at(k+1), 3, c)
	}
}

// planet is a dark ball until the ship can fly there.
func (h *hud) planet(t rl.Texture2D, painted bool, p *core.Profile, c *core.Chart, i int, now float32) {
	planet := &c.Region.Planets[i]
	x, y := float32(planet.At.X), float32(planet.At.Y)
	known := false
	for _, s := range c.Sites {
		known = known || s.Planet == i && p.Site(s) >= core.SiteReady
	}
	if !painted {
		r, color := float32(40), rl.Color{R: 40, G: 38, B: 80, A: 255}
		if known {
			color = rl.Color{R: 92, G: 156, B: 96, A: 255}
		}
		rl.DrawCircleV(rl.Vector2{X: x, Y: y}, r, color)
		return
	}
	f, ok := chartPlanets[planet.Key]
	for i := range core.Worlds {
		if w := &core.Worlds[i]; w.ID != waitingRoom && slices.Contains(overWorlds, w.ID) && planet.Key == w.ID && p.Over(w) || w.ID == queue && planet.Key == queue && p.Freed(w) > 0 { // it has rained, or they talk again
			f = chartPlanets[w.ID+"_1"]
		}
	}
	for _, s := range planetSteps {
		if planet.Key == s.world && p.Passed(s.after) {
			f = chartPlanets[s.picture]
		}
	}
	if !known || !ok {
		sky(t, chartVeils[planet.Veil], x, y, false, rl.White)
		return
	}
	if planet.Key == "green" { // there were two moons until a bird sold one
		sky(t, chartMoon, x-92, y-128+4*sin(now*0.5), false, rl.White)
	}
	sky(t, f, x, y, false, rl.White)
}

// sky draws something of the star chart, measured from its middle.
func sky(t rl.Texture2D, f frame, x, y float32, left bool, tint rl.Color) {
	src, at := f.source(), f.Left
	if left {
		src.Width, at = -src.Width, -f.Left-f.W
	}
	rl.DrawTexturePro(t, src, rl.Rectangle{X: round(x/2+at) * pixel, Y: round(y/2+f.Top) * pixel, Width: f.W * pixel, Height: f.H * pixel}, rl.Vector2{}, 0, tint)
}

// vesselAt is the ship, with fire behind it as long as it flies.
func (h *hud) vesselAt(t rl.Texture2D, x, y float32, flies, left bool, now float32) {
	back := float32(-46)
	if left {
		back = 46
	}
	if flies {
		h.shine(x+back, y, 70, 44, with(rl.Color{R: 255, G: 150, B: 60, A: 255}, 0.7))
		long := 8 + 2*round(4*pulse(9))
		for k, c := range [...]rl.Color{{R: 255, G: 124, B: 44, A: 255}, {R: 255, G: 224, B: 140, A: 255}} {
			w := long / float32(k+1)
			at := x + back
			if !left {
				at -= w
			}
			box(at, y-5+float32(3*k), w, 10-float32(6*k), c)
		}
	} else {
		y += 2 * round(1.5*sin(now*1.7))
	}
	sky(t, chartShip, x, y, left, rl.White)
}

// site is what is written at a place: its name and a dot for every boss, or a lock.
func (h *hud) site(p *core.Profile, c *core.Chart, i int, s *core.Site) {
	at, state := c.At(s), p.Site(s)
	x, y := float32(at.X), float32(at.Y)
	alone := c.Alone(s)
	if state < core.SiteReady {
		if i == c.Focus { // the ship stays where it is
			h.corners(core.Rect{X: at.X - 40, Y: at.Y - 40, W: 80, H: 80})
		}
		h.mark("lock", x, y+16, 2, solid, rl.Color{R: 206, G: 202, B: 226, A: 255})
		return
	}
	w := s.Where()
	if !alone {
		h.stampSite(x, y, i == c.Focus)
		if chosen := c.Site(); i != c.Focus && (chosen.Planet == s.Planet || !first(c, s)) {
			return // only one name has room below a planet
		}
	}
	planet := c.Planet(s)
	name, below := float32(planet.At.X), float32(planet.At.Y)+104
	switch planet.Key { // the small ones
	case "dusk":
		below -= 14
	case "depot":
		below -= 34
	}
	color := rl.ColorLerp(ivory, locked, 0.35)
	if i == c.Focus {
		color = ivory
	}
	half := textWidth(w.Name, 2)/2 + 8
	name = min(max(name, half), screenWidth-half) // a planet at the edge
	h.text(w.Name, name, below, 2, 0.5, color)
	have, all := p.Bosses(w)
	for k := range all {
		dot, cx := groove, name+(float32(k)-float32(all-1)/2)*14
		if k < have {
			dot = gold
		}
		box(cx-6, below+22, 12, 12, ink)
		box(cx-4, below+24, 8, 8, dot)
	}
	if (state == core.SiteReady || w == p.Onward()) && (alone || i != c.Focus) { // else the ship is there
		h.arrow(x, y-14+round(4*pulse(0.8)))
	}
}

// first reports whether no other site on the same planet comes before s.
func first(c *core.Chart, s *core.Site) bool {
	for _, o := range c.Sites {
		if o.Planet == s.Planet {
			return o == s
		}
	}
	return false
}

// stampSite is where the ship lands on a planet with several places.
func (h *hud) stampSite(x, y float32, chosen bool) {
	r := float32(8)
	if chosen {
		r = 11
		h.shine(x, y, 110, 110, with(amber, 0.6))
	}
	diamond(x, y, r+4, ink)
	diamond(x, y, r, ivory)
}

// chartBar tells about the chosen site. The large button next to it acts.
func (h *hud) chartBar(p *core.Profile, c *core.Chart) {
	box(0, mapHeight, screenWidth, screenHeight-mapHeight, rl.Color{R: 24, G: 18, B: 34, A: 255})
	s, state := c.Site(), p.Site(c.Site())
	w := s.Where()
	b := c.Buttons[c.Focus]
	h.text(b.Label, 18, 402, 3, 0, ivory)
	switch state {
	case core.SiteDark, core.SiteShut:
		h.text(p.Unreached(s), 18, 432, 2, 0, amber)
		h.text(p.Before(s), 18, 454, 2, 0, locked)
	case core.SiteReady:
		h.text(w.Aims.Fly, 18, 432, 2, 0, amber)
	default:
		line, color := w.Aims.Find, amber
		switch done := p.Completion(w); {
		case w == p.Here():
			line = p.Aim()
		case done > 0:
			line, color = fmt.Sprintf(core.TextComplete, done), ivory
			if done == 100 {
				color = gold
			}
		}
		if p.Locked() && w != p.Here() {
			line, color = p.Unreached(s), amber
		}
		h.text(line, 18, 432, 2, 0, color)
		x := float32(27)
		count := func(sign string, have, all int, c rl.Color) {
			h.mark(sign, x, 471, 1, solid, c)
			h.text(fmt.Sprintf("%d/%d", have, all), x+17, 456, 2, 0, ivory)
			x += 100
		}
		bosses, all := p.Bosses(w)
		count("swords", bosses, all, amber)
		count("trophy", p.AchievementsEarned(w), len(w.Achievements), gold)
		skills, of := p.SkillsFound(w)
		count("slots", skills, of, amber)
	}

	wear := c.Buttons[c.Action()+1].Area
	h.plate(wear)
	h.stampMark("tunic", float32(wear.X)+36, float32(wear.Y)+44, 3, ivory)

	b = c.Buttons[c.Action()]
	x, y, width, height := float32(b.Area.X), float32(b.Area.Y)+4, float32(b.Area.W)-4, float32(b.Area.H)-8
	face, color := ivory, ink
	if b.Disabled {
		face, color = shut, locked
	}
	box(x, y, width, height, face)
	h.write(b.Label, x+width/2, y+24, 4, 0.5, 0, color)
}
