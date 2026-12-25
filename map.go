package main

import (
	"fmt"
	"slices"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

const mapHeight = 392 // the bar below tells about the chosen spot

// worldMap shows a world with its road, its spots and the hero on the way.
func (h *hud) worldMap(g *core.Game, m *core.Map, view *scene) {
	view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	p, now := &g.Profile, float32(view.now.Seconds())
	x, y, walks, left := m.Hero()
	t, painted := h.still(mapOf(m.World))
	if painted {
		calm := rl.Color{R: 198, G: 194, B: 212, A: 255} // signs and hero come first
		rl.DrawTexturePro(t, rl.Rectangle{Width: screenWidth / 2, Height: mapLand}, rl.Rectangle{Width: screenWidth, Height: mapHeight}, rl.Vector2{}, 0, calm)
		h.mapLife(t, now)
		h.walked(p, m)
		for i, s := range m.Spots {
			if p.Spot(s) == core.SpotShut {
				fog(t, s.At, now+float32(i)*7)
			}
		}
	} else {
		plainMap(m.Road)
		f := view.hero.fig
		drawHero(f.base, loop(f.anim("idle"), view.now, 130*time.Millisecond), x, y+6, left)
	}
	focus := m.Spot().At
	h.shine(float32(focus.X), float32(focus.Y), 150, 120, with(amber, 0.45))
	for i := range m.Spots {
		h.spot(p, m, i)
	}
	if painted {
		drawAround(view.shadow, x, y+12, 56, 18, 0, rl.White)
		step := mapHero[0]
		if walks && int(now*10)%2 == 0 || !walks && int(now*2)%2 == 0 {
			step = mapHero[1]
		}
		if walks {
			y -= 4 * pulse(5)
		}
		stampMap(t, step, x, y+13-step.Height, left, rl.White)
	}

	rl.DrawRectangleGradientV(0, 0, screenWidth, 72, with(ink, 0.8), with(ink, 0))
	h.leave(0.9)
	h.text(m.World.Name, 84, 24, 4, 0, ivory)
	h.wealth(g.Profile)
	h.mapBar(p, m)

	l := m.ButtonList
	if l.Selected < len(m.Spots) { // the hero shows which one, A does what the large button says
		if h.keys {
			h.key("A", 620, 412)
		}
		l.Selected = len(l.Buttons)
	}
	h.selection(l)
}

// stampMap draws one of the small pictures of the map around x, y.
func stampMap(t rl.Texture2D, src rl.Rectangle, x, y float32, left bool, tint rl.Color) {
	w, height := src.Width*pixel, src.Height*pixel
	if left {
		src.Width = -src.Width
	}
	rl.DrawTexturePro(t, src, rl.Rectangle{X: round(x - w/2), Y: round(y - height/2), Width: w, Height: height}, rl.Vector2{}, 0, tint)
}

// mapLife is what moves on the map: the sails, although there is no wind, the
// smoke of the foundry and the signs of Neon Alley.
func (h *hud) mapLife(t rl.Texture2D, now float32) {
	stampMap(t, mapSails[int(now*6)%len(mapSails)], mapMill.X*pixel, mapMill.Y*pixel, false, rl.White)
	for _, top := range [...]rl.Vector2{{X: 430, Y: 248}, {X: 454, Y: 236}} {
		for k := range 4 {
			age := mod(now*0.28+float32(k)/4+top.X, 1)
			size := 8 + 2*round(6*age)
			box(round((top.X+22*age-size/2)/2)*2, round((top.Y-46*age-size/2)/2)*2, size, size, with(rl.Color{R: 176, G: 164, B: 180, A: 255}, 0.55*(1-age)))
		}
	}
	h.shine(440, 176, 110, 110, with(rl.Color{R: 255, G: 70, B: 170, A: 255}, 0.16+0.12*pulse(0.7)))
	h.shine(482, 146, 90, 90, with(rl.Color{R: 60, G: 230, B: 220, A: 255}, 0.12+0.12*pulse(0.45)))
}

// walked marks the part of the road that is open.
func (h *hud) walked(p *core.Profile, m *core.Map) {
	last := 0
	for i, s := range m.Spots {
		if s.Area() != nil && p.Spot(s) != core.SpotShut {
			last = i
		}
	}
	end, gone := m.Spots[last].At, float32(0)
	for k := range m.Road[1:] {
		a, b := m.Road[k], m.Road[k+1]
		if a == end {
			return
		}
		long := rl.Vector2Distance(rl.Vector2{X: float32(a.X), Y: float32(a.Y)}, rl.Vector2{X: float32(b.X), Y: float32(b.Y)})
		for ; gone < long; gone += 14 {
			x, y := float32(a.X)+float32(b.X-a.X)*gone/long, float32(a.Y)+float32(b.Y-a.Y)*gone/long
			if slices.ContainsFunc(m.Spots, func(s *core.Spot) bool { // what stands there stays free
				return s.Area() != nil && abs(x-float32(s.At.X)) < 30 && abs(y-float32(s.At.Y)) < 26
			}) {
				continue
			}
			x, y = round(x/2)*2, round(y/2)*2
			box(x-4, y-4, 8, 8, ink)
			box(x-2, y-2, 4, 4, rl.White)
		}
		gone -= long
	}
}

// fog lies over a place that is still shut. What stands there shows through.
func fog(t rl.Texture2D, at core.Point, now float32) {
	x, y := float32(at.X), float32(at.Y)-14
	for i, c := range [...]struct{ x, y, alpha float32 }{{-14, -20, 0.62}, {16, 0, 0.72}, {-8, 18, 0.82}} {
		stampMap(t, mapFog[i%2], x+c.x+2*round(5*sin(now*0.5+float32(i)*2)), y+c.y, i == 1, white(c.alpha))
	}
}

// spot is the sign of a place: a lock while it is shut, the part of the ship
// that its boss still has, and a check once the boss is beaten. Towns and the
// ship need none, one sees what they are.
func (h *hud) spot(p *core.Profile, m *core.Map, i int) {
	s := m.Spots[i]
	x, y := float32(s.At.X), float32(s.At.Y)
	top := y - 34
	if s.Stop != nil {
		if i != m.Focus && p.Spot(s) != core.SpotFound { // the hero halts here, a step larger than the others
			r := 5 + round(pulse(0.6))
			box(x-r-3, y-r-3, 2*r+6, 2*r+6, ink)
			box(x-r, y-r, 2*r, 2*r, amber)
			box(x-2, y-2, 4, 4, rl.White)
		}
		h.find(m.World, s, p.Spot(s) == core.SpotFound)
	}
	if a := s.Area(); a != nil {
		switch p.Spot(s) {
		case core.SpotShut:
			at := x
			if i == m.Focus { // next to the hero
				at += 38
			}
			h.mark("lock", at, y+8, 2, solid, rl.Color{R: 206, G: 202, B: 226, A: 255})
		case core.SpotOpen:
			r := s.Sign()
			top = h.prize(core.PartOf(a.ID), float32(r.X+r.W/2), float32(r.Y+r.H/2))
		case core.SpotFound:
			h.mark("check", x+30, y-18, 2, solid, gold)
		}
	}
	if s == m.Next {
		pointer(x+46, top-6+round(4*pulse(0.8)))
	}
	if i == m.Focus { // one name, so that none lies over another
		half, below := textWidth(s.Title(), 2)/2, y+20
		if s.Stop != nil { // above the hero, what lies there stays free
			below = y - 60
		}
		h.text(s.Title(), min(max(x, half+6), 634-half), below, 2, 0.5, ivory)
	}
}

// find shows what lies at a stop. Once it was looked at, it only stands there.
func (h *hud) find(w *core.World, s *core.Spot, seen bool) {
	x, y, tint := float32(s.Stop.At.X), float32(s.Stop.At.Y), rl.White
	if seen {
		tint = rl.Color{R: 128, G: 124, B: 150, A: 255} // as dark as the land
	} else {
		h.shine(x, y, 70, 70, with(amber, 0.4+0.3*pulse(0.6)))
	}
	if t, ok := h.still(mapOf(w)); ok {
		if seen {
			stampMap(t, mapFinds[s.Key], x, y, false, tint)
			return
		}
		stampMap(t, mapFresh[s.Key], x, y, false, tint)
		twinkle(x+12, y-12)
		return
	}
	diamond(x, y, 9, ink)
	diamond(x, y, 6, tint)
}

// prize shows what the boss of an open place still has, with its middle at x, y.
// It returns where the sign ends above.
func (h *hud) prize(part *core.Part, x, y float32) float32 {
	const r = 22
	box(x-r-2, y-r-2, 2*r+4, 2*r+4, ink)
	box(x-r, y-r, 2*r, 2*r, amber)
	box(x-r+3, y-r+3, 2*r-6, 2*r-6, rl.Color{R: 40, G: 32, B: 58, A: 255})
	if part != nil {
		drawPart(h.parts, part.Key, x, y+17, 0.4, rl.White)
	} else {
		h.mark("star", x+1, y+11, 2, solid, amber)
	}
	return y - r - 2
}

// twinkle is a small star at x, y that comes and goes.
func twinkle(x, y float32) {
	long := 2 * round(5*pulse(0.9))
	if long < 4 {
		return
	}
	box(x-1, y-long, 2, 2*long, rl.White)
	box(x-long, y-1, 2*long, 2, rl.White)
	box(x-3, y-3, 6, 6, rl.White)
}

// pointer is an arrow that shows down to x, y.
func pointer(x, y float32) {
	for _, pass := range [...]struct {
		grow float32
		c    rl.Color
	}{{3, ink}, {0, amber}} {
		g := pass.grow
		box(x-5-g, y-30-g, 10+2*g, 14+2*g, pass.c)
		for k := range 7 {
			half := float32(14 - 2*k)
			box(x-half-g, y-16+float32(k)*2-g, 2*half+2*g, 2+2*g, pass.c)
		}
	}
}

// mapBar tells about the chosen spot. The large button next to it acts.
func (h *hud) mapBar(p *core.Profile, m *core.Map) {
	box(0, mapHeight, screenWidth, screenHeight-mapHeight, rl.Color{R: 24, G: 18, B: 34, A: 255})
	s, a := m.Spot(), m.Spot().Area()
	h.text(s.Title(), 18, 402, 3, 0, ivory)
	switch {
	case s.Stop != nil && p.Spot(s) == core.SpotFound:
		h.paragraph(s.Stop.Text, 18, 432, 2, 0, 350, ivory)
	case s.Stop != nil:
		h.paragraph(s.Stop.Hint, 18, 432, 2, 0, 350, amber)
	case a == nil && s.Town():
		h.text("Town", 18, 440, 2, 0, locked)
	case a == nil:
		h.text(p.Aim(), 18, 432, 2, 0, locked)
		h.text(p.PartCount(), 18, 454, 2, 0, gold)
	case !p.MayEnter(*a):
		h.paragraph(a.Needs(), 18, 432, 2, 0, 350, amber)
	default:
		if part := core.PartOf(a.ID); part != nil {
			word, c := "The boss has: ", amber
			if p.Has(part) {
				word, c = "Found: ", gold
			}
			h.text(word+part.Name, 18, 432, 2, 0, c)
		} else {
			h.text(p.Aim(), 18, 432, 2, 0, amber)
		}
		h.mark("trophy", 27, 471, 1, solid, gold)
		h.text(fmt.Sprintf("%d/%d", p.ChallengesDone(*a), len(a.Challenges)), 42, 456, 2, 0, ivory)
		if found, all := p.Found(a.Set); all > 0 {
			h.mark("slots", 117, 471, 1, solid, hue(a.Color))
			h.text(fmt.Sprintf("%d/%d", found, all), 132, 456, 2, 0, ivory)
		}
		cost := "Free"
		if a.Supplies > 0 {
			cost = "Costs " + strconv.Itoa(a.Supplies)
		}
		h.mark("packSmall", 217, 471, 1, solid, amber)
		h.text(cost, 232, 456, 2, 0, ivory)
	}

	b := m.Buttons[m.Action()+1]
	h.plate(b.Area)
	h.mark("trophy", float32(b.Area.X)+36, float32(b.Area.Y)+66, 3, solid, gold)

	b = m.Buttons[m.Action()]
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y)+4, float32(b.Area.W)-4, float32(b.Area.H)-8
	face, c := ivory, ink
	if b.Disabled {
		face, c = rl.Color{R: 52, G: 44, B: 64, A: 255}, locked
	}
	box(x, y, w, height, face)
	h.write(b.Label, x+w/2, y+24, 4, 0.5, 0, c)
}

// drawHero draws a figure in the size of the map.
func drawHero(t rl.Texture2D, f frame, x, y float32, left bool) {
	const z = 1.25
	src, at := f.source(), x+f.Left*z
	if left {
		src.Width, at = -src.Width, x-(f.Left+f.W)*z
	}
	rl.DrawTexturePro(t, src, rl.Rectangle{X: at, Y: y + f.Top*z, Width: f.W * z, Height: f.H * z}, rl.Vector2{}, 0, rl.White)
}

// plainMap stands in as long as the painted one is not there: a meadow with the
// road.
func plainMap(road []core.Point) {
	box(0, 0, screenWidth, mapHeight, rl.Color{R: 46, G: 92, B: 62, A: 255})
	for _, c := range [...]struct {
		width float32
		color rl.Color
	}{{16, rl.Color{R: 92, G: 66, B: 48, A: 255}}, {10, rl.Color{R: 214, G: 178, B: 118, A: 255}}} {
		for k := range road[1:] {
			a, b := road[k], road[k+1]
			from, to := rl.Vector2{X: float32(a.X), Y: float32(a.Y)}, rl.Vector2{X: float32(b.X), Y: float32(b.Y)}
			rl.DrawLineEx(from, to, c.width, c.color)
			rl.DrawCircleV(to, c.width/2, c.color)
		}
	}
}
