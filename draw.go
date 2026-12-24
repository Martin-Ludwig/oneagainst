package main

import (
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// draw renders the current screen of the game.
func draw(g *core.Game, view *scene, h *hud) {
	switch s := g.Screen.(type) {
	case *core.Run:
		drawRun(g, s, view, h)
	case *core.Training:
		drawTraining(g, s, view, h)
	case *core.Menu:
		switch s.Kind {
		case core.Town:
			h.town(g, s, view)
		case core.AreaList:
			h.areas(g, s, view)
		case core.Shop:
			h.shop(g, s, view)
		case core.OptionList:
			h.options(g, s, view)
		}
		h.selection(g, s.ButtonList)
	}
}

// townMarks are the signs of the four buttons in town.
var townMarks = [...]string{"path", "pack", "dummy", "gear"}

func (h *hud) town(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(1, true)
	h.shade()
	p := g.Profile
	h.text("One", 306, 112, 4, 0, ivory)
	h.text("Against", 306, 150, 7, 0, ivory)
	h.wealth(p)

	h.text("Rank "+strconv.Itoa(p.Rank), heroX, 311, 3, 0.5, ivory)
	const steps = 10
	for i := range steps {
		x, c := 262+float32(i)*13, rl.Color{R: 109, G: 99, B: 120, A: 255}
		if i < p.XP*steps/p.NextRankXP() {
			c = ivory
		}
		box(x-2, 315, 12, 12, ink)
		box(x, 317, 8, 8, c)
	}

	for i, b := range m.Buttons {
		if i >= len(townMarks) {
			h.text(b.Label, 16, 20, 2, 0, with(ivory, 0.8))
			continue
		}
		selected := g.Keys && i == m.Selected
		c, z, up := ivory, float32(4), float32(0)
		if i == 0 {
			c, z = familyColors[core.Steel], 5
		}
		if selected {
			c, up = familyColors[core.Steel], 6
		}
		h.foot(skillX[i], c, true, i == 0)
		h.mark(townMarks[i], skillX[i], 434-up, z, solid, c)
		h.text(b.Label, skillX[i], 448, 2, 0.5, rl.White)
	}
}

// wealth shows gold and supplies in the top right corner.
func (h *hud) wealth(p core.Profile) {
	supplies, coins := strconv.Itoa(p.Supplies), strconv.Itoa(p.Gold)
	h.text(supplies, 620, 23, 3, 1, ivory)
	x := 620 - textWidth(supplies, 3) - 18
	h.mark("packSmall", x, 44, 2, solid, familyColors[core.Steel])
	x -= 38
	h.text(coins, x, 23, 3, 1, ivory)
	h.mark("coin", x-textWidth(coins, 3)-18, 43, 2, solid, gold)
}

func (h *hud) heading(m *core.Menu) {
	h.leave(0.9)
	h.text(m.Heading, 84, 24, 4, 0, ivory)
}

// areas shows every area as a window into it.
func (h *hud) areas(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.35, false)
	h.heading(m)
	h.wealth(g.Profile)
	for i, a := range core.Areas {
		r := m.Buttons[i].Area
		x, y, w, height := float32(r.X), float32(r.Y), float32(r.W), float32(r.H)
		mid := x + w/2
		shut := g.Profile.Rank < a.Rank
		dim, color := float32(1), rl.White
		if shut {
			dim, color = 0.3, locked
		}
		box(x-3, y-3, w+6, height+6, ink)
		view.postcard(rl.Rectangle{X: x, Y: y, Width: w, Height: 270}, a.Name, dim)
		box(x, y+270, w, height-270, rl.Color{R: 24, G: 18, B: 34, A: 255})
		h.text(a.Name, mid, y+284, 2, 0.5, color)
		h.trail(a.Stages, 0, mid, y+318, min(20, 170/float32(a.Stages)), 1)
		if shut {
			h.mark("lock", mid, y+150, 4, solid, locked)
			h.text("Rank "+strconv.Itoa(a.Rank), mid, y+172, 3, 0.5, ivory)
			continue
		}
		for j := range a.Supplies {
			at := mid + (float32(j)-float32(a.Supplies-1)/2)*32
			if j < g.Profile.Supplies {
				h.mark("packSmall", at, y+366, 2, solid, familyColors[core.Steel])
			} else {
				h.mark("packSmall", at, y+366, 2, dotted, locked)
			}
		}
	}
}

func (h *hud) shop(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.55, false)
	h.shade()
	h.heading(m)
	h.wealth(g.Profile)
	h.mark("packHuge", 248, 268, 5, solid, familyColors[core.Steel])
	h.text(strconv.Itoa(g.Profile.Supplies), 370, 176, 12, 0.5, rl.White)

	c, coin, how := rl.White, gold, solid
	if m.Buttons[0].Disabled {
		c, coin, how = with(locked, 0.6), with(locked, 0.6), dotted
	} else {
		box(268, 474, 104, 4, gold)
	}
	h.text("+1", 240, 398, 6, 0, c)
	h.mark("coin", 334, 434, 3, how, coin)
	h.text(strconv.Itoa(core.SupplyPrice), 360, 404, 4, 0, c)
}

func (h *hud) options(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.45, false)
	h.heading(m)
	for i, o := range [...]struct {
		name   string
		values [2]string
		second bool
	}{
		{"Attack", [2]string{"Tap", "Auto"}, g.Profile.AutoAttack},
		{"Sound", [2]string{"Off", "On"}, g.Profile.Sound},
	} {
		a := m.Buttons[i].Area
		y := float32(a.Y)
		box(float32(a.X), y, float32(a.W), float32(a.H), with(ink, 0.75))
		h.text(o.name, 84, y+36, 4, 0, ivory)
		for j, value := range o.values {
			x := 390 + float32(j)*122
			if (j == 1) == o.second {
				box(x-54, y+20, 108, 56, ivory)
				h.write(value, x, y+38, 3, 0.5, 0, ink)
			} else {
				h.text(value, x, y+38, 3, 0.5, locked)
			}
		}
	}
	h.text("v"+core.Version, 320, 446, 2, 0.5, locked)
}
