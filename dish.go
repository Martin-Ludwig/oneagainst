package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// The Dish of the Day of core/dish.go: the plate on the last stop before an area, and the
// screen on which one chooses. As long as a picture is missing, plain shapes stand there.

// dishSize is the width and the height of the picture of a dish.
const dishSize = 64

func init() { // the fight itself does not show what they have eaten
	show(func(*core.Meal, *core.Run) display { return display{} })
}

// tasteLooks are the sign of every taste, and the color that stands in for it.
var tasteLooks = map[core.Taste]struct {
	mark string
	c    rl.Color
}{
	core.Sweet:  {"cherry", rl.Color{R: 224, G: 72, B: 96, A: 255}},
	core.Salty:  {"salt", rl.Color{R: 216, G: 224, B: 236, A: 255}},
	core.Bitter: {"leaf", rl.Color{R: 112, G: 168, B: 80, A: 255}},
	core.Hot:    {"flame", rl.Color{R: 240, G: 128, B: 48, A: 255}},
	core.Sour:   {"lemon", rl.Color{R: 240, G: 216, B: 72, A: 255}},
}

// tasteMark is the sign of a taste for a line of text.
func tasteMark(t core.Taste) string {
	if name := tasteLooks[t].mark; marks[name].w > 0 {
		return name
	}
	return "star"
}

// taste draws the sign of a taste around x, y.
func (h *hud) taste(t core.Taste, x, y, z float32) {
	look := tasteLooks[t]
	if m := marks[look.mark]; m.w > 0 {
		h.mark(look.mark, x, y+m.h*z/2, z, solid, rl.White)
		return
	}
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, 6*z, ink)
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, 5*z, look.c)
}

// dish draws a dish with its middle at x, y, or the empty plate for nil.
func (s *scene) dish(d *core.Dish, x, y, alpha float32) {
	key := "plate"
	if d != nil {
		key = d.Key
	}
	if fig := s.dishes(); fig != nil && len(fig.anims[key]) > 0 {
		f := fig.anims[key][0]
		rl.DrawTexturePro(fig.base, f.source(), rl.Rectangle{X: round(x - f.W/2), Y: round(y - f.H/2), Width: f.W, Height: f.H}, rl.Vector2{}, 0, white(alpha))
		return
	}
	at := rl.Vector2{X: x, Y: y}
	rl.DrawCircleV(at, dishSize/2-4, with(locked, alpha))
	rl.DrawCircleV(at, dishSize/2-7, with(ivory, alpha))
	rl.DrawCircleV(at, dishSize/2-13, with(rl.Color{R: 214, G: 204, B: 190, A: 255}, alpha))
	if d != nil {
		rl.DrawCircleV(at, dishSize/2-18, with(tasteLooks[d.Taste].c, alpha))
	}
}

// dishes are the pictures of all dishes, nil as long as they are not there.
func (s *scene) dishes() *figure {
	if fig := s.figures["dishes"]; fig != nil {
		return fig
	}
	if atlas["dishes"] == nil { // nobody has painted them yet
		return nil
	}
	if !have("dishes") {
		fetch([]string{"dishes"})
		return nil
	}
	fig := &figure{base: loadTexture("dishes", rl.FilterPoint), anims: atlas["dishes"]}
	s.figures["dishes"] = fig
	return fig
}

// dishButton is the plate beside the way into an area. What is only suggested is pale.
func (h *hud) dishButton(p *core.Profile, b core.Button, view *scene) {
	h.plate(b.Area)
	x, y := float32(b.Area.X)+float32(b.Area.W)/2, float32(b.Area.Y)+float32(b.Area.H)/2
	if d := p.Meal(); d != nil {
		view.dish(d, x, y, 1)
		h.taste(d.Taste, x-22, y+20, 1)
		return
	}
	view.dish(nil, x, y, 1)
	if d := p.Suggested(); d != nil {
		view.dish(d, x, y, 0.35)
	}
}

// dishes is the screen where one chooses.
func (h *hud) dishes(g *core.Game, m *core.Dishes, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	h.text(core.TextDishes, 100, 18, 4, 0, ivory)
	p := &g.Profile
	for i, d := range m.Dishes {
		a := m.Buttons[i].Area
		x, y := h.slab(a, d == m.Focus)
		x, y = x+float32(a.W)/2, y+float32(a.H)/2
		if !p.Cooks(d) {
			view.dish(nil, x, y, 0.6)
			continue
		}
		view.dish(d, x, y, 1)
		h.taste(d.Taste, x-28, y+36, 1)
		if d == p.Meal() {
			h.mark("check", x+26, y+44, 2, solid, gold)
		}
	}
	h.panel()
	b := m.Buttons[len(m.Dishes)]
	if p.Cooks(m.Focus) {
		h.taste(m.Focus.Taste, 32, 322, 2)
		h.text(m.Focus.Name, 54, 304, 4, 0, ivory)
		h.paragraph(p.Describe(m.Focus), 16, 356, 2, 0, dishWidth, rl.White)
	} else {
		h.text(b.Why, 16, 304, 3, 0, locked)
	}
	if b.Disabled {
		h.shutAction(b)
	} else {
		h.action(b.Label, b.Area, true)
	}
	h.selection(m.ButtonList)
	h.chat(&m.Talk)
}

// dishWidth is the room for what a dish does.
const dishWidth = 420
