package main

import (
	"fmt"
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// draw renders the current screen of the game.
func draw(g *core.Game, view *scene, h *hud) {
	h.keys = g.Keys
	defer h.note(g)
	switch s := g.Screen.(type) {
	case *core.Run:
		drawRun(g, s, view, h)
	case *core.Training:
		drawTraining(g, s, view, h)
	case *core.Equipment:
		h.equipment(g, s, view)
	case *core.SkillList:
		h.skillList(g, s, view)
	case *core.GemList:
		h.gemList(g, s, view)
	case *core.Pack:
		h.pack(g, s, view)
	case *core.Ship:
		h.ship(g, s, view)
	case *core.Story:
		h.story(s, view)
	case *core.Discovery:
		h.found(g, s, view)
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
		h.selection(s.ButtonList)
	}
}

// note tells what the last press did, or why it did nothing. A fight speaks for
// itself.
func (h *hud) note(g *core.Game) {
	text, left := g.Note()
	switch g.Screen.(type) {
	case *core.Run, *core.Training:
		return
	}
	if text == "" {
		return
	}
	x, w := float32(76), float32(384)       // over the headline, so that it hides nothing that matters
	if _, ok := g.Screen.(*core.Pack); ok { // there is no way back in the corner
		x, w = 8, 448
	}
	in := smooth(float32(left) / float32(200*time.Millisecond))
	rows := lines(text, 2, w-24)
	y := -64 * (1 - in)
	box(x-3, y, w+6, 67, gold)
	box(x, y, w, 64, ink)
	at := y + 25 - float32(len(rows)-1)*10
	for _, row := range rows {
		h.text(row, x+w/2, at, 2, 0.5, rl.White)
		at += 20
	}
}

// townMarks are the signs of the buttons in town.
var townMarks = [...]string{"path", "steel", "ship", "dummy", "gear"}

func (h *hud) town(g *core.Game, m *core.Menu, view *scene) {
	has := func(part string) bool { return g.Profile.Has(core.PartByKey(part)) }
	view.drawMenu(1, func() { drawShip(h.vessel, 300, 286, has, rl.White) })
	h.shade()
	p := &g.Profile
	h.aim(p)
	h.wealth(g.Profile)

	h.text("Rank "+strconv.Itoa(p.Rank), heroX, 308, 3, 0.5, ivory)
	const steps = 10
	for i := range steps {
		x, c := heroX-63+float32(i)*13, rl.Color{R: 109, G: 99, B: 120, A: 255}
		if i < p.XP*steps/p.NextRankXP() {
			c = ivory
		}
		box(x-2, 338, 12, 12, ink)
		box(x, 340, 8, 8, c)
	}

	for i, b := range m.Buttons {
		x, y, w, height := float32(b.Area.X), float32(b.Area.Y), float32(b.Area.W), float32(b.Area.H)
		switch {
		case i == 0: // where the game goes on
			h.shine(x+w/2, y+height/2, w*1.5, height*2.6, with(amber, 0.4+0.2*pulse(0.5)))
			box(x-3, y-3, w+6, height+6, ink)
			box(x, y, w, height, ivory)
			sign := marks[townMarks[i]]
			h.stamp(rl.Rectangle{X: 1, Y: sign.row, Width: sign.w, Height: sign.h}, x+28, y+8, 4, 0, ink)
			h.write(b.Label, x+112, y+26, 4, 0, 0, ink)
		case i < len(townMarks):
			h.plate(core.Rect{X: b.Area.X + 3, Y: b.Area.Y, W: b.Area.W - 6, H: b.Area.H})
			z := float32(3)
			if townMarks[i] == "steel" { // smaller than the others
				z = 4
			}
			h.mark(townMarks[i], x+w/2, y+68, z, solid, ivory)
			h.text(b.Label, x+w/2, y+82, 2, 0.5, rl.White)
		default:
			h.text(b.Label, 14, 30, 2, 0, with(ivory, 0.8))
		}
	}
}

// plate is the face of a button that is not the usual next step.
func (h *hud) plate(a core.Rect) {
	x, y, w, height := float32(a.X), float32(a.Y)+4, float32(a.W), float32(a.H)-8
	box(x, y, w, height, rl.Color{R: 109, G: 99, B: 120, A: 255})
	box(x+2, y+2, w-4, height-4, rl.Color{R: 34, G: 26, B: 46, A: 255})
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
	view.drawMenu(0.35, nil)
	h.heading(m)
	h.wealth(g.Profile)
	p := &g.Profile
	for i, a := range m.Areas() {
		r := m.Buttons[i].Area
		x, y, w, height := float32(r.X), float32(r.Y), float32(r.W), float32(r.H)
		mid := x + w/2
		shut := !p.MayEnter(a)
		dim, color := float32(1), rl.White
		if shut {
			dim, color = 0.3, locked
		}
		box(x-3, y-3, w+6, height+6, ink)
		view.postcard(rl.Rectangle{X: x, Y: y, Width: w, Height: 206}, a.Place, dim)
		box(x, y+206, w, height-206, rl.Color{R: 24, G: 18, B: 34, A: 255})
		if part := core.PartOf(a.ID); part != nil { // what the ship needs from here
			c := locked
			if p.Has(part) {
				c = gold
			}
			h.partSign(p, part, x+146, y+200, 1)
			h.text(part.Name, x+10, y+186, 2, 0, c)
		}
		h.text(a.Place, mid, y+216, 2, 0.5, color)
		if shut {
			h.mark("lock", mid, y+130, 4, solid, locked)
			need, what, z := "Opens at", "Rank "+strconv.Itoa(a.Rank), float32(3)
			if a.Parts > 0 {
				need, what, z = "Needs", fmt.Sprintf("%d ship parts", a.Parts), 2
			}
			h.text(need, mid, y+242, 2, 0.5, locked)
			h.text(what, mid, y+264, z, 0.5, ivory)
			continue
		}
		found, all := p.Found(a.Set)
		goals, costs := y+237, y+277
		if all == 0 { // two lines share the room of three
			goals, costs = goals+8, costs-6
		}
		h.count("trophy", "Goals", fmt.Sprintf("%d/%d", p.ChallengesDone(a), len(a.Challenges)), x+12, goals, w-26, gold)
		if all > 0 {
			h.count("slots", "Skills", fmt.Sprintf("%d/%d", found, all), x+12, y+257, w-26, hue(a.Color))
		}
		cost := "Free"
		if a.Supplies > 0 {
			cost = strconv.Itoa(a.Supplies)
		}
		h.count("packSmall", "Costs", cost, x+12, costs, w-26, amber)
	}

	for _, b := range m.Buttons[len(m.Areas()):] {
		x, y := float32(b.Area.X), float32(b.Area.Y)
		mid := x + float32(b.Area.W)/2
		switch b.Key {
		case core.KeyL:
			h.mark("door", mid, y+62, 4, solid, ivory)
		case core.KeyR:
			h.mark("onward", mid, y+62, 4, solid, ivory)
		case core.KeyY:
			h.plate(b.Area)
			h.mark("trophy", x+42, y+60, 2, solid, gold)
			h.text(b.Label, x+76, y+20, 3, 0, ivory)
			h.text(fmt.Sprintf("%d of %d earned", p.AchievementsEarned(m.World), len(m.World.Achievements)), x+76, y+52, 2, 0, locked)
		}
	}
}

// count is a line with a sign, a word and how much there is of something.
func (h *hud) count(sign, word, n string, x, y, w float32, c rl.Color) {
	h.mark(sign, x+9, y+15, 1, solid, c)
	h.text(word, x+24, y, 2, 0, locked)
	h.text(n, x+w, y, 2, 1, ivory)
}

func (h *hud) options(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.45, nil)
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
