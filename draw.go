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
	case *core.Equipment:
		h.equipment(g, s, view)
	case *core.Imprint:
		h.imprint(g, s, view)
	case *core.Workshop:
		h.workshop(g, s, view)
	case *core.Pack:
		h.pack(g, s, view)
	case *core.Menu:
		switch s.Kind {
		case core.Town:
			h.town(g, s, view)
		case core.AreaList:
			h.areas(g, s, view)
		case core.OptionList:
			h.options(g, s, view)
		case core.Briefing:
			h.briefing(g, s, view)
		case core.Trophies:
			h.trophies(g, s, view)
		}
		h.selection(g, s.ButtonList)
	}
}

// townMarks are the signs of the buttons in town, the last one of the
// workshop above the others.
var townMarks = [...]string{"path", "slots", "dummy", "gear", "anvil"}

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
		if i == len(skillX) {
			c := ivory
			if selected {
				c = amber
			}
			h.mark("anvil", 566, 288, 3, solid, c)
			h.text(b.Label, 566, 300, 2, 0.5, rl.White)
			continue
		}
		c, z, up := ivory, float32(4), float32(0)
		if i == 0 {
			c, z = amber, 5
		}
		if selected {
			c, up = amber, 6
		}
		if i == 0 {
			h.shine(skillX[i], 484, 170, 330, with(c, 0.6+0.3*pulse(2)))
		}
		box(skillX[i]-52, 474, 104, 4, c)
		h.mark(townMarks[i], skillX[i], 434-up, z, solid, c)
		h.text(b.Label, skillX[i], 448, 2, 0.5, rl.White)
	}
}

// wealth shows gold and supplies in the top right corner.
func (h *hud) wealth(p core.Profile) {
	supplies, coins := strconv.Itoa(p.Supplies), strconv.Itoa(p.Gold)
	h.text(supplies, 620, 23, 3, 1, ivory)
	x := 620 - textWidth(supplies, 3) - 18
	h.mark("packSmall", x, 44, 2, solid, amber)
	x -= 38
	h.text(coins, x, 23, 3, 1, ivory)
	h.mark("coin", x-textWidth(coins, 3)-18, 43, 2, solid, gold)
}

func (h *hud) heading(m *core.Menu) {
	h.leave(0.9)
	h.text(m.Heading, 84, 24, 4, 0, ivory)
}

// areas shows every area as a window into it, three on a page.
func (h *hud) areas(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.35, false)
	h.leave(0.9)
	// The name of the world leads to its achievements.
	box(80, 6, 322, 60, with(ink, 0.75))
	h.text(m.World.Name, 92, 25, 3, 0, ivory)
	h.mark("trophy", 326, 52, 2, solid, gold)
	h.text(strconv.Itoa(g.Profile.AchievementsEarned(m.World))+"/"+strconv.Itoa(len(m.World.Achievements)), 346, 29, 2, 0, ivory)
	h.wealth(g.Profile)
	for i, a := range m.Areas() {
		r := m.Buttons[i].Area
		x, y, w, height := float32(r.X), float32(r.Y), float32(r.W), float32(r.H)
		mid := x + w/2
		shut := g.Profile.Rank < a.Rank
		dim, color := float32(1), rl.White
		if shut {
			dim, color = 0.3, locked
		}
		box(x-3, y-3, w+6, height+6, ink)
		view.postcard(rl.Rectangle{X: x, Y: y, Width: w, Height: 206}, a.Place, dim)
		box(x, y+206, w, height-206, rl.Color{R: 24, G: 18, B: 34, A: 255})
		h.text(a.Place, mid, y+218, 2, 0.5, color)
		h.trail(a.Stages, 0, mid, y+252, min(20, 170/float32(a.Stages)), 1)
		if shut {
			h.mark("lock", mid, y+110, 4, solid, locked)
			h.text("Rank "+strconv.Itoa(a.Rank), mid, y+132, 3, 0.5, ivory)
			continue
		}
		found, all := g.Profile.Found(a.Set)
		h.mark("scout", mid-34, y+170, 1, solid, amber)
		h.steps(g.Profile.Scouted(a), mid+14, y+158, 10, 1, false)
		h.mark("slots", mid-74, y+197, 1, solid, hue(a.Color))
		h.text(strconv.Itoa(found)+"/"+strconv.Itoa(all), mid-60, y+178, 2, 0, ivory)
		h.mark("trophy", mid+32, y+196, 1, solid, gold)
		h.text(strconv.Itoa(g.Profile.ChallengesDone(a))+"/"+strconv.Itoa(len(a.Challenges)), mid+44, y+178, 2, 0, ivory)
		for j := range a.Supplies {
			at := mid + (float32(j)-float32(a.Supplies-1)/2)*32
			if j < g.Profile.Supplies {
				h.mark("packSmall", at, y+302, 2, solid, amber)
			} else {
				h.mark("packSmall", at, y+302, 2, dotted, locked)
			}
		}
	}

	buttons := m.Buttons[len(m.Areas()):]
	for i, sign := range [...]string{"door", "", "onward"} {
		if sign != "" && !buttons[i].Disabled {
			a := buttons[i].Area
			h.mark(sign, float32(a.X+a.W/2), float32(a.Y)+60, 4, solid, ivory)
		}
	}
	buy := buttons[1]
	c, coin, how := rl.White, gold, solid
	if buy.Disabled {
		c, coin, how = with(locked, 0.7), with(locked, 0.7), dotted
	}
	a := buy.Area
	box(float32(a.X), float32(a.Y), float32(a.W), float32(a.H), with(ink, 0.8))
	h.text("+1", 226, 426, 4, 0, c)
	h.mark("packSmall", 298, 454, 3, how, with(amber, float32(c.A)/255))
	h.mark("coin", 354, 452, 3, how, coin)
	h.text(strconv.Itoa(core.SupplyPrice), 378, 426, 4, 0, c)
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
