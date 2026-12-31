package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How somebody in the pocket of core/pocket.go looks: on the equipment, on the screen where
// one chooses, and for a moment in a fight whenever it helps.

const (
	riderShown = 1100 * time.Millisecond // after it has helped
	riderHops  = 180 * time.Millisecond
)

func init() {
	show(func(k *core.Pocket, r *core.Run) display {
		if k.Age >= riderShown {
			return display{}
		}
		return display{draw: func(h *hud, view *scene) {
			hop := min(float32(k.Age)/float32(riderHops), 1)
			view.rider(k.Who, heroX-view.pair.apart-14, groundY-92-uphill*view.pair.deep-16*hop, 1, k.Age)
		}}
	})
}

// rider draws one of the Smalls with the feet at x, y.
func (s *scene) rider(who *core.Small, x, y, size float32, now time.Duration) {
	fig := s.figures["riders"]
	if fig == nil {
		if pictures := []string{"riders", "riders_light"}; !have(pictures...) {
			fetch(pictures)
			return
		}
		fig = loadFigure("riders")
		s.figures["riders"] = fig
	}
	f := loop(fig.anim(who.Key), now, 260*time.Millisecond)
	src := f.source()
	rl.DrawTexturePro(fig.base, src, rl.Rectangle{X: round(x + f.Left*size), Y: round(y + f.Top*size), Width: f.W * size, Height: f.H * size}, rl.Vector2{}, 0, rl.White)
}

// pocketButton shows on the equipment who travels along.
func (h *hud) pocketButton(b core.Button, who *core.Small, view *scene) {
	x, y, w, height := float32(b.Area.X), float32(b.Area.Y), float32(b.Area.W), float32(b.Area.H)
	box(x-2, y+4, w+4, height-8, locked)
	box(x, y+6, w, height-12, ink)
	view.rider(who, x+38, y+height-12, 1.5, view.now)
	h.text(b.Label, x+76, y+18, 2, 0, locked)
	h.text(who.Name, x+76, y+44, 2, 0, ivory)
}

// pockets is the screen where one chooses.
func (h *hud) pockets(g *core.Game, m *core.Pockets, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	h.text(core.TextPocket, 100, 18, 4, 0, ivory)
	riding := g.Profile.Riding()
	for i, s := range m.Smalls {
		a := m.Buttons[i].Area
		x, y := h.slab(a, s == m.Focus)
		mid := x + float32(a.W)/2
		view.rider(s, mid, y+128, 2, view.now)
		c := ivory
		if s == riding {
			c = gold
		}
		h.text(s.Name, mid, y+142, 2, 0.5, c)
	}
	h.panel()
	h.text(m.Focus.Name, 16, 304, 4, 0, ivory)
	h.paragraph(m.Focus.Text, 16, 356, 2, 0, 420, rl.White)
	if b := m.Buttons[len(m.Smalls)]; b.Disabled {
		h.shutAction(b)
	} else {
		h.action(b.Label, b.Area, true)
	}
	h.selection(m.ButtonList)
}
