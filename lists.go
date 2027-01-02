package main

import (
	"fmt"
	"slices"
	"strconv"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The two lists for a piece of equipment look the same: its skills and its gems.

// states are the words for how far the player has come with a skill.
var states = [...]string{
	core.Unfound: core.TextUnfound, core.Found: core.TextNew, core.Ready: core.TextReady, core.InUse: core.TextInUse,
	core.Asleep: core.TextNotReady,
}

// stateColors go with them.
var stateColors = [...]rl.Color{core.Unfound: locked, core.Found: good, core.Ready: ivory, core.InUse: gold, core.Asleep: locked}

// skillList is the screen for the skills of one piece of equipment.
func (h *hud) skillList(g *core.Game, m *core.SkillList, view *scene) {
	view.drawMenu(0.25, nil)
	h.listHead(m.Slot, m.Page, m.Pages(), m.ButtonList)
	var gem *core.Gem
	if m.Focus.Kind() == core.Elite {
		gem = core.GemOf(m.Focus.Set)
	}
	h.stock(&g.Profile, gem)
	for i, s := range m.Cells {
		x, y := h.slab(m.Buttons[i].Area, s == m.Focus)
		state := m.State(s)
		c, tint, words := hue(s.Color), rl.White, ivory
		if state == core.Unfound || state == core.Asleep {
			c, tint, words = veiled, rl.Color{R: 70, G: 66, B: 84, A: 255}, locked
		}
		s = g.Profile.Upgraded(s)
		h.framed(s, 0, x+36, y+50, 48, 2, c, tint)
		if state == core.Unfound || state == core.Asleep {
			h.mark("lock", x+36, y+62, 2, solid, ivory)
		}
		h.labels(s.Name, states[state], x, y-13, words, stateColors[state])
		h.costs(costs(s), x+67, y+80, 0, words)
	}
	h.describe(&g.Profile, m.Focus, m.State(m.Focus), m.Action() >= 0 || m.Upgrade() >= 0)
	h.equipSkill(m.ButtonList, m.Loadout(), m.Focus, m.State(m.Focus))
	if i := m.Upgrade(); i >= 0 {
		h.price(m.Buttons[i], 0, 0, nil)
	}
	h.selection(m.ButtonList)
}

// equipSkill is the button that puts a skill into its piece.
func (h *hud) equipSkill(l core.ButtonList, now *core.Loadout, s *core.Skill, state core.Known) {
	i := l.Action()
	if i < 0 {
		return
	}
	h.text(fmt.Sprintf(core.TextReplaces, core.SkillByID(now[core.PieceFor(s)]).Name), 16, 436, 2, 0, locked)
	if state != core.Found {
		h.price(l.Buttons[i], 0, 0, nil)
		return
	}
	scrap, raw := core.ImprintPrice(s)
	h.price(l.Buttons[i], scrap, raw, core.GemOf(s.Set))
	h.text(core.TextPayOnce, 16, 456, 2, 0, gold)
}

// gemList is the screen for the gem of one piece of equipment.
func (h *hud) gemList(g *core.Game, m *core.GemList, view *scene) {
	view.drawMenu(0.25, nil)
	h.listHead(m.Slot, m.Page, m.Pages(), m.ButtonList)
	p := &g.Profile
	h.stock(p, m.Focus)
	for i, gem := range m.Cells {
		x, y := h.slab(m.Buttons[i].Area, gem == m.Focus)
		state := m.State(gem)
		word, note, tint, words := states[state], stateColors[state], rl.White, ivory
		switch state {
		case core.Found:
			word = core.TextCanMake
		case core.Unfound:
			word = fmt.Sprintf("%d/%d shards", p.Raw[gem.ID], core.CutPrice)
			tint, words = rl.Color{R: 104, G: 98, B: 118, A: 255}, locked
		}
		h.stone(gem, x+36, y+50, pixel, tint)
		h.labels(gem.Stone, word, x, y, words, note)
	}

	gem, state := m.Focus, m.State(m.Focus)
	h.panel()
	h.text(gem.Stone, 16, 304, 4, 0, rl.ColorLerp(hue(gem.Color), rl.White, 0.3))
	h.text(fmt.Sprintf(core.TextInSkill, core.SkillByID(p.Loadout[m.Slot]).Name), 16, 346, 2, 0, locked)
	h.paragraph(gem.Describe(m.Slot), 16, 368, 2, 0, 420, rl.White)
	b := m.Buttons[m.Action()]
	if state == core.InUse {
		h.price(b, 0, 0, nil)
	} else {
		scrap, raw := p.GemPrice(gem, m.Slot)
		h.price(b, scrap, raw, gem)
		if p.Raw[gem.ID] < raw {
			h.paragraph(fmt.Sprintf(core.TextShardsFrom, gem.Place), 16, 434, 2, 0, 420, gold)
		}
	}
	h.selection(m.ButtonList)
}

// listHead names the piece that a list belongs to.
func (h *hud) listHead(slot, page, pages int, l core.ButtonList) {
	h.leave(0.9)
	h.piece(slot, 114, 40, 1)
	h.text(core.Pieces[slot].Name, 162, 16, 3, 0, ivory)
	h.pager(page, pages, l)
}

// pager shows the arrows of a list and the page, if there is more than one.
func (h *hud) pager(page, pages int, l core.ButtonList) {
	if pages < 2 {
		return
	}
	for _, b := range l.Buttons {
		mid := float32(b.Area.X + b.Area.W/2)
		switch b.Key {
		case core.KeyL:
			h.mark("door", mid, 50, 3, solid, ivory)
		case core.KeyR:
			h.mark("onward", mid, 50, 3, solid, ivory)
		}
	}
	h.text(strconv.Itoa(page+1)+"/"+strconv.Itoa(pages), 450, 32, 2, 0.5, ivory)
}

// stock tells in words how much material the player has: scrap, and shards of a
// gem if there is one.
func (h *hud) stock(p *core.Profile, gem *core.Gem) {
	h.scrap(172, 58, 1, rl.White)
	text := fmt.Sprintf("%d scrap", p.Scrap)
	h.text(text, 190, 50, 2, 0, ivory)
	if gem != nil {
		x := 190 + textWidth(text, 2) + 26
		h.rough(gem, x, 58, 1, rl.White)
		h.text(plural(p.Raw[gem.ID], "shard"), x+18, 50, 2, 0, ivory)
	}
}

func plural(n int, word string) string {
	if n != 1 {
		word += "s"
	}
	return strconv.Itoa(n) + " " + word
}

// slab is the face of something in a list. It returns its top left corner.
func (h *hud) slab(a core.Rect, chosen bool) (x, y float32) {
	x, y = float32(a.X), float32(a.Y)
	w, height := float32(a.W), float32(a.H)
	if chosen {
		box(x, y, w, height, rl.White)
		box(x+3, y+3, w-6, height-6, rl.Color{R: 78, G: 64, B: 92, A: 255})
	} else {
		box(x, y, w, height, with(ink, 0.6))
	}
	return x, y
}

// labels are a name and a word below, to the right of a picture in a slab.
func (h *hud) labels(name, word string, x, y float32, c, note rl.Color) {
	const width = 134
	at := y + 28
	if len(lines(name, 2, width)) > 1 {
		at -= 9
	}
	at = h.paragraph(name, x+70, at, 2, 0, width, c)
	h.text(word, x+70, at+6, 2, 0, note)
}

// panel is the ground for what describes the choice, in the lower part of the
// screen.
func (h *hud) panel() {
	box(0, 292, screenWidth, screenHeight-292, with(ink, 0.88))
}

// describe says what a skill does for the player now. A button next to it needs some room.
func (h *hud) describe(p *core.Profile, s *core.Skill, state core.Known, button bool) {
	h.panel()
	s = p.View(s)
	light := rl.ColorLerp(hue(s.Color), rl.White, 0.3)
	h.infoSign(28, 322, 16)
	left := float32(56)
	if h.keys { // the key stands next to the sign
		left = 80
	}
	h.text(s.Name, left, 304, 4, 0, light)

	// Its price on the right: energy for every stage, how long it loads and how long it rests.
	x := float32(620)
	after := func(sign, label string) {
		h.text(label, x, 312, 3, 1, ivory)
		x -= textWidth(label, 3) + 16
		h.mark(sign, x, 335, 2, solid, ivory)
		x -= 26
	}
	if s.Cooldown > 0 {
		after("recharge", seconds(s.Rests().Seconds())+"s")
	}
	after("cast", loadTime(s)+"s")
	for i := len(s.Stages) - 1; i >= 0; i-- {
		n := s.Stages[i].Energy
		if n == 0 {
			continue
		}
		text, c := strconv.Itoa(max(n, -n)), force
		if n > 0 {
			text, c = "+"+text, gain
		}
		diamond(x-16, 322, 21, ink)
		diamond(x-16, 322, 18, c)
		h.text(text, x-16, 315, 2, 0.5, rl.White)
		x -= 38
	}

	width := float32(600)
	if button {
		width = 420
	}
	h.effects(s, 349, width)
	if state == core.Unfound || state == core.Asleep {
		h.mark("lock", 27, 474, 1, solid, ivory)
		where := fmt.Sprintf(core.TextFrom, setOf(s).Place)
		if s.Rare() {
			where = fmt.Sprintf(core.TextFromBoss, setOf(s).Boss.Name)
		}
		if s.ChestSkill() {
			where = core.TextFromChest
		} else if scene := s.GivenAt(); scene != "" {
			where = scene
		}
		if state == core.Asleep {
			where = p.Wakes(s)
		}
		h.text(where, 46, 460, 2, 0, gold)
		return
	}
	if !button && len(s.Stages) > 1 { // the way of the combo
		at := float32(608)
		for i := len(s.Stages) - 1; i >= 0; i-- {
			h.framed(s, i, at, 452, 32, 2, hue(s.Color), rl.White)
			at -= 44
		}
	}
}

// leaves says what s leaves behind, for the next skill or for a while.
func leaves(s *core.Skill) string {
	if s.Lasting != nil {
		return fmt.Sprintf(core.TextLasting, core.LastingSeconds, s.Lasting.Text)
	}
	if l := s.Stages[0].Follow; l != nil {
		return l.Says()
	}
	if into := s.Stages[0].Lent; into != nil {
		return fmt.Sprintf(core.TextLent, into.Name)
	}
	return ""
}

// linkOf is the link of s, nil if it has none.
func linkOf(s *core.Skill) *core.Link {
	for i := range s.Stages {
		if k := s.Stages[i].Link; k != nil {
			return k
		}
	}
	return nil
}

// effects writes what a skill does, then its link, its passive and what it leaves behind, each with
// a sign. All of it has the same size on every screen. It returns the next y.
func (h *hud) effects(s *core.Skill, y, width float32) float32 {
	light := rl.ColorLerp(hue(s.Color), rl.White, 0.3)
	y = h.paragraph(s.Text, 16, y, 2, 0, width, rl.White)
	if k := linkOf(s); k != nil {
		h.status(k.If.Status, 27, y+13, 22, rl.White)
		y = h.paragraph(fmt.Sprintf(core.TextLink, k.Text), 46, y+4, 2, 0, width-30, light)
	}
	if s.Passive != nil {
		h.mark("star", 25, y+22, 2, solid, light)
		y = h.paragraph(s.Passive.Text, 46, y+4, 2, 0, width-30, light)
	}
	if text := leaves(s); text != "" {
		h.mark("onward", 25, y+22, 2, solid, light)
		y = h.paragraph(text, 46, y+4, 2, 0, width-30, light)
	}
	return y
}

// setOf is the set that s belongs to. There is always one.
func setOf(s *core.Skill) *core.Set {
	i := slices.IndexFunc(core.Sets, func(set *core.Set) bool { return set.ID == s.Set })
	return core.Sets[i]
}
