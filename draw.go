package main

import (
	"strconv"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// draw renders the current screen of the game.
func draw(g *core.Game, view *scene, h *hud) {
	h.keys = g.Keys
	view.dress(&g.Profile, young(g), hooded(g))
	view.part(apart(g))
	switch s := g.Screen.(type) {
	case *core.Guide, *core.Roam, *core.Rush, *core.Arena:
	case *core.Menu:
		if s.Kind != core.Briefing { // a helper may stand there
			h.keepPortraits(nil)
		}
	default:
		h.keepPortraits(nil)
	}
	switch g.Screen.(type) {
	case *core.Roam, *core.Run:
	default:
		h.leaveRoam()
	}
	defer h.note(g)
	switch s := g.Screen.(type) {
	case *core.Run:
		drawRun(g, s, view, h)
	case *core.Equipment:
		h.equipment(g, s, view)
	case *core.SkillList:
		h.skillList(g, s, view)
	case *core.Info:
		h.info(s, view)
	case *core.Guide:
		h.guide(g, s, view)
	case *core.Rack:
		h.rack(g, s, view)
	case *core.Rivet:
		h.better(g, s, view)
	case *core.Caster:
		h.caster(s, view)
	case *core.Pockets:
		h.pockets(g, s, view)
	case *core.Dishes:
		h.dishes(g, s, view)
	case *core.Moulds:
		h.moulds(g, s, view)
	case *core.Names:
		h.names(s, view)
	case *core.GemList:
		h.gemList(g, s, view)
	case *core.Pack:
		h.pack(g, s, view)
	case *core.Village:
		h.village(g, s, view)
	case *core.Shop:
		h.shop(g, s, view)
	case *core.Purse:
		h.holdings(s, view)
	case *core.QuestBoard:
		h.quests(g, s, view)
	case *core.Neighbors:
		h.neighbors(g, s, view)
	case *core.Ship:
		h.ship(g, s, view)
	case *core.Map:
		h.worldMap(g, s, view)
	case *core.Chart:
		h.chart(g, s, view)
	case *core.Opening:
		view.pair.both = g.Profile.Together()
		h.opening(s, view)
	case *core.Story:
		h.story(s, &g.Profile, view)
	case *core.Form:
		h.form(s, view)
	case *core.BoxSearch:
		h.boxSearch(s, view)
	case *core.Discovery:
		h.found(g, s, view)
	case *core.Lesson:
		h.lesson(g, s, view)
	case *core.Roam:
		h.roaming(g, s, view)
	case *core.Siege:
		h.siege(g, s, view)
	case *core.Rush:
		h.rush(g, s, view)
	case *core.Arena:
		h.arena(s, view)
	case *core.AcresGate:
		h.acresGate(g, s, view)
	case *core.Menu:
		switch s.Kind {
		case core.Town:
			h.town(g, s, view)
		case core.OptionList:
			h.options(g, s, view)
		case core.DifficultyQuestion:
			h.difficulty(s, view)
		case core.ResetQuestion:
			h.resetQuestion(s, view)
		case core.PrototypeList:
			h.prototypes(s, view)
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
	switch s := g.Screen.(type) {
	case *core.Run:
		if !s.Forking() {
			return
		}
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

func (h *hud) town(g *core.Game, m *core.Menu, view *scene) {
	has := func(part string) bool {
		if part == "name" {
			return g.Profile.Named()
		}
		return g.Profile.Has(core.PartByKey(part))
	}
	view.pair.both = g.Profile.Together()
	view.drawMenu(1, func() {
		if g.Profile.Shipless() {
			h.postBoat(menuBoat, 300, 286, false)
			return
		}
		drawShip(h.vessel, 300, 286, has, rl.White)
	})
	h.shade()
	p := &g.Profile
	h.aim(p)
	h.wealth(g.Profile)

	h.rank(p, heroX, 308, 3, 1, ivory)

	for i, b := range m.Buttons {
		x, y, w, height := float32(b.Area.X), float32(b.Area.Y), float32(b.Area.W), float32(b.Area.H)
		switch {
		case i == 0: // where the game goes on
			h.shine(x+w/2, y+height/2, w*1.5, height*2.6, with(amber, 0.4+0.2*pulse(0.5)))
			box(x-3, y-3, w+6, height+6, ink)
			box(x, y, w, height, ivory)
			sign := marks[m.Signs[i]]
			h.stamp(rl.Rectangle{X: 1, Y: sign.row, Width: sign.w, Height: sign.h}, x+28, y+8, 4, 0, ink)
			h.write(b.Label, x+112, y+26, 4, 0, 0, ink)
		case i < len(m.Signs):
			h.plate(core.Rect{X: b.Area.X + 3, Y: b.Area.Y, W: b.Area.W - 6, H: b.Area.H})
			h.mark(m.Signs[i], x+w/2, y+68, 3, solid, ivory)
			if m.Signs[i] == "house" && p.QuestsDone() > 0 {
				h.ready(x+w/2+36, y+26)
			} else if m.Signs[i] == "house" && p.NewVillage() || m.Signs[i] == "tunic" && p.NewSkills() {
				h.text(core.TextNew, x+w-12, y+12, 2, 1, gold)
			}
			h.text(b.Label, x+w/2, y+82, 2, 0.5, rl.White)
		case b.Area == core.UpdateArea:
			h.plate(b.Area)
			h.text(b.Label, x+w/2, y+height/2-10, 3, 0.5, amber)
		default:
			h.text(b.Label, 14, 30, 2, 0, with(ivory, 0.8))
		}
	}
}

func rankText(p *core.Profile) string { return "Rank " + strconv.Itoa(p.Rank) }

// rank shows the rank with its middle at x, and how far the next one is.
func (h *hud) rank(p *core.Profile, x, y, z, alpha float32, c rl.Color) {
	h.text(rankText(p), x, y, z, 0.5, with(c, alpha))
	y += 7*z + 9
	const steps = 10
	edge := 4 * (z - 1)
	gap := edge + 5
	for i := range steps {
		left, fill := x-(steps*gap-5)/2+float32(i)*gap, groove
		if i < p.XP*steps/p.NextRankXP() {
			fill = c
		}
		box(left-2, y, edge+4, edge+4, with(ink, alpha))
		box(left, y+2, edge, edge, with(fill, alpha))
	}
}

// plate is the face of a button that is not the usual next step.
func (h *hud) plate(a core.Rect) {
	x, y, w, height := float32(a.X), float32(a.Y)+4, float32(a.W), float32(a.H)-8
	box(x, y, w, height, groove)
	box(x+2, y+2, w-4, height-4, rl.Color{R: 34, G: 26, B: 46, A: 255})
}

// wealth shows gold and supplies in the top right corner.
func (h *hud) wealth(p core.Profile) { h.coins(p, 620, 23) }

// coins shows them up to right and returns where they begin.
func (h *hud) coins(p core.Profile, right, y float32) float32 {
	supplies, coins := strconv.Itoa(p.Supplies), strconv.Itoa(p.Gold)
	h.text(supplies, right, y, 3, 1, ivory)
	x := right - textWidth(supplies, 3) - 18
	h.mark("pack", x, y+23, 2, solid, amber)
	x -= 38
	h.text(coins, x, y, 3, 1, ivory)
	x -= textWidth(coins, 3) + 18
	h.mark("coin", x, y+23, 2, solid, gold)
	return x
}

// purse shows the favours as well, where they are earned and spent.
func (h *hud) purse(p core.Profile) { h.allCoins(p, 620) }

// explained is the purse beside the button that says what everything in it is for.
// It returns where it begins.
func (h *hud) explained(p core.Profile) float32 {
	h.infoSign(606, 34, 13)
	return h.allCoins(p, 578)
}

func (h *hud) allCoins(p core.Profile, right float32) float32 {
	x := h.coins(p, right, 23) - 28
	if !p.Favoured() {
		return x
	}
	favours := strconv.Itoa(p.Favours)
	h.text(favours, x, 23, 3, 1, ivory)
	h.mark("ribbon", x-textWidth(favours, 3)-20, 46, 2, solid, favour)
	return x - textWidth(favours, 3) - 36
}

// favour is the color of the ribbons with a knot.
var favour = rl.Color{R: 255, G: 150, B: 132, A: 255}

// title is the headline of a screen that has a page for every world. The arrow says that
// it leads to the next one.
func (h *hud) title(l core.ButtonList, name string, y float32) {
	z := float32(4)
	if textWidth(name, z) > 250 { // the coins and the rank stand beside it
		z, y = 3, y+4
	}
	h.text(name, 84, y, z, 0, ivory)
	for _, b := range l.Buttons {
		if b.Key != core.KeyR {
			continue
		}
		if x := 84 + textWidth(name, z) + 20; h.keys { // instead of a sign that lies over the name
			h.key(keyNames[b.Key], x+6, y+16)
		} else {
			h.mark("onward", x, y+26, 2, solid, amber)
		}
	}
}

func (h *hud) heading(m *core.Menu) {
	h.leave(0.9)
	z := float32(4)
	if textWidth(m.Heading, z) > 320 { // the coins stand beside it
		z = 3
	}
	h.text(m.Heading, 84, 38-z*3.5, z, 0, ivory)
}

func (h *hud) options(g *core.Game, m *core.Menu, view *scene) {
	view.drawMenu(0.45, nil)
	h.heading(m)
	for i, o := range [...]struct {
		name   string
		values [2]string
		second bool
	}{
		{"Sound", [2]string{"Off", "On"}, g.Profile.Sound},
		{core.TextDifficulty, [2]string{"Easy", "Normal"}, g.Profile.Difficulty == core.Normal},
	} {
		a := m.Buttons[i].Area
		y := float32(a.Y)
		box(float32(a.X), y, float32(a.W), float32(a.H), with(ink, 0.75))
		h.text(o.name, 84, y+25, 4, 0, ivory)
		for j, value := range o.values {
			x := 384 + float32(j)*130
			if (j == 1) == o.second {
				box(x-60, y+9, 120, 56, ivory)
				h.write(value, x, y+27, 3, 0.5, 0, ink)
			} else {
				h.text(value, x, y+27, 3, 0.5, locked)
			}
		}
	}
	h.choice(m.Buttons[2], false)
	h.choice(m.Buttons[3], false)
	h.text("v"+core.Version, 620, 30, 2, 1, locked)
}

// resetQuestion asks before the saved game is deleted.
func (h *hud) resetQuestion(m *core.Menu, view *scene) {
	view.drawMenu(0.45, nil)
	h.heading(m)
	h.text(core.TextResetWarning, 320, 140, 3, 0.5, rl.White)
	h.choice(m.Buttons[0], true)
	h.choice(m.Buttons[1], false)
}

// choice is a wide button with nothing but its label. The usual one is bright.
func (h *hud) choice(b core.Button, bright bool) {
	x, y := float32(b.Area.X)+float32(b.Area.W)/2, float32(b.Area.Y)+float32(b.Area.H)/2-14
	if bright {
		box(float32(b.Area.X), float32(b.Area.Y), float32(b.Area.W), float32(b.Area.H), ivory)
		h.write(b.Label, x, y, 4, 0.5, 0, ink)
		return
	}
	h.plate(b.Area)
	h.text(b.Label, x, y, 4, 0.5, ivory)
}

// prototypes lists what is there to be tried.
func (h *hud) prototypes(m *core.Menu, view *scene) {
	view.drawMenu(0.45, nil)
	h.heading(m)
	for _, b := range m.Buttons[:len(m.Buttons)-1] {
		c := ivory
		if b.Disabled {
			c = locked
		}
		h.plate(b.Area)
		h.text(b.Label, 320, float32(b.Area.Y+b.Area.H/2)-10, 3, 0.5, c)
	}
}
