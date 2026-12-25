package main

import (
	"fmt"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

const mapHeight = 392 // the bar below tells about the chosen spot

// worldMap shows a world with its road, its spots and the hero on the way.
func (h *hud) worldMap(g *core.Game, m *core.Map, view *scene) {
	view.now += time.Duration(rl.GetFrameTime() * float32(time.Second))
	if t, ok := h.still(mapOf(m.World)); ok {
		rl.DrawTexturePro(t, rl.Rectangle{Width: screenWidth / 2, Height: mapLand}, rl.Rectangle{Width: screenWidth, Height: mapHeight}, rl.Vector2{}, 0, rl.White)
	} else {
		plainMap(m.Road)
	}
	p := &g.Profile
	for i := range m.World.Spots {
		h.spot(p, m, i)
	}

	x, y, walks, left := m.Hero()
	if walks {
		y -= 4 * pulse(5)
	}
	fig := view.hero.fig
	f := loop(fig.anim("idle"), view.now, 130*time.Millisecond)
	drawHero(fig.base, f, x, y+6, left)
	if m.Next != nil { // above the hero, so that both can be seen in one spot
		at := m.Next.At
		h.mark("onward", float32(at.X), float32(at.Y)-34+6*pulse(0.8), 3, solid, amber)
	}

	rl.DrawRectangleGradientV(0, 0, screenWidth, 72, with(ink, 0.8), with(ink, 0))
	h.leave(0.9)
	h.text(m.World.Name, 84, 24, 4, 0, ivory)
	h.wealth(g.Profile)
	h.mapBar(p, m)

	l := m.ButtonList
	if l.Selected < len(m.World.Spots) { // A does what the large button says
		if h.keys {
			h.corners(l.Buttons[l.Selected].Area)
			h.key("A", 620, 412)
		}
		l.Selected = len(l.Buttons)
	}
	h.selection(l)
}

// spot is the sign of a place: a diamond for an area, a square for a town and
// the ship.
func (h *hud) spot(p *core.Profile, m *core.Map, i int) {
	s := &m.World.Spots[i]
	x, y := float32(s.At.X), float32(s.At.Y)
	chosen := i == m.Focus
	if chosen {
		h.shine(x, y, 130, 130, with(amber, 0.6))
	}
	face := ivory
	switch p.Spot(s) {
	case core.SpotShut:
		face = rl.Color{R: 70, G: 62, B: 84, A: 255}
	case core.SpotFound:
		face = gold
	}
	if s.Area() == nil {
		box(x-13, y-13, 26, 26, ink)
		box(x-9, y-9, 18, 18, face)
		box(x-4, y-4, 8, 8, ink)
	} else {
		diamond(x, y, 19, ink)
		diamond(x, y, 14, face)
	}
	switch p.Spot(s) {
	case core.SpotShut:
		h.mark("lock", x, y+9, 1, solid, ivory)
	case core.SpotFound:
		h.mark("check", x, y+8, 1, solid, ink)
	}
	c := ivory
	if !chosen {
		c = with(ivory, 0.75)
	}
	h.text(s.Title(), min(max(x, textWidth(s.Title(), 2)/2+6), 634-textWidth(s.Title(), 2)/2), y+20, 2, 0.5, c)
}

// mapBar tells about the chosen spot. The large button next to it acts.
func (h *hud) mapBar(p *core.Profile, m *core.Map) {
	box(0, mapHeight, screenWidth, screenHeight-mapHeight, rl.Color{R: 24, G: 18, B: 34, A: 255})
	s, a := m.Spot(), m.Spot().Area()
	h.text(s.Title(), 18, 402, 3, 0, ivory)
	switch {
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
