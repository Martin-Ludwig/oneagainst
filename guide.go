package main

import (
	"fmt"
	"slices"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// guideMarks are the signs of the entries that are no words of a skill.
var guideMarks = map[string]string{
	"chart": "star",
	"ring":  "steel", "tooearly": "slow", "parry": "steel", "passing": "venom", "health": "blood", "basic": "swords", "counter": "check", "level": "star", "duo": "swords", "overtime": "slow",
	"trip": "path", "day": "moon", "rank": "badge", "gold": "coin", "supplies": "pack", "gear": "anvil", "scouts": "scout", "tins": "pack",
	"scrap": "gear", "shards": "slots", "trader": "coin", "quests": "house", "smith": "anvil", "challenges": "target",
	"achievements": "trophy", "parts": "ship", "nights": "path", "gems": "slots", "favours": "ribbon", "loud": "star",
	"tides": "wave", "helpers": "check", "hooks": "hook", "stamps": "hourglass", "forks": "fork", "rarity": "anvil", "moods": "star", "floors": "house", "twice": "twice", "pull": "wave", "raid": "shield",
}

// guide is the manual: its chapters, or the entries of one of them.
func (h *hud) guide(g *core.Game, m *core.Guide, view *scene) {
	view.drawMenu(0.25, nil)
	h.leave(0.9)
	if m.Open == nil {
		h.chapterList(m)
	} else {
		h.chapter(g, m)
	}
	h.selection(m.ButtonList)
}

// uncovered says how much of a chapter is known, in gold once it is all.
func (h *hud) uncovered(c *core.Chapter, x, y float32) {
	known, all := c.Known(), len(c.Entries)
	color := locked
	if known == all {
		color = gold
	}
	h.text(fmt.Sprintf("%d/%d", known, all), x, y, 2, 0, color)
}

func (h *hud) chapterList(m *core.Guide) {
	h.keepPortraits(nil)
	h.text("Guide", 84, 24, 4, 0, ivory)
	for i := range m.Chapters {
		c := &m.Chapters[i]
		h.plate(m.Buttons[i].Area)
		x, y := float32(m.Buttons[i].Area.X), float32(m.Buttons[i].Area.Y)
		h.sign(c.Key, x+56, y+61, 3, amber)
		h.text(c.Name, x+112, y+38, 3, 0, ivory)
		h.uncovered(c, x+112, y+72)
	}
}

func (h *hud) chapter(g *core.Game, m *core.Guide) {
	h.text(m.Open.Name, 84, 12, 4, 0, ivory)
	h.uncovered(m.Open, 84, 54)
	h.pager(m.Page, m.Pages(), m.ButtonList)

	var figures []string
	for _, e := range m.Cells {
		if e.Foe != nil {
			figures = append(figures, lookOf(e.Foe.Name).figure)
		}
	}
	h.keepPortraits(figures)
	for i := range m.Cells {
		e := &m.Cells[i]
		x, y := h.slab(m.Buttons[i].Area, e == m.Focus)
		h.entrySign(&g.Profile, e, x+36, y+50)
		c := ivory
		if !e.Known {
			c = locked
		}
		rows := len(lines(e.Name, 2, 134))
		h.paragraph(e.Name, x+70, y+53-float32(rows)*10, 2, 0, 134, c)
	}
	h.entry(&g.Profile, m.Focus)
}

// entrySign is the picture of an entry around x, y.
func (h *hud) entrySign(p *core.Profile, e *core.Entry, x, y float32) {
	switch {
	case e.Foe != nil:
		h.portrait(e, x, y+44, 60, 88)
	case e.Area != nil && e.Known:
		h.fightSign(x, y, "_guide", p.Spot(spotOf(e.Area)) == core.SpotFound)
	case !e.Known:
		h.mark("lock", x, y+18, 2, solid, locked)
	case e.Skill != nil:
		h.framed(p.Upgraded(e.Skill), 0, x, y, 48, 2, hue(e.Skill.Color), rl.White)
	case e.Status != 0:
		h.status(e.Status, x, y, 48, rl.White)
	default:
		h.sign(signOf(e.Key), x, y, 3, ivory)
	}
}

// signOf is the mark for the key of an entry.
func signOf(key string) string {
	if sign, ok := guideMarks[key]; ok {
		return sign
	}
	if sign := core.GuideMark(key); sign != "" { // of a rule that came with an act
		return sign
	}
	return termMarks[key]
}

// spotOf is the place of an area on its map.
func spotOf(a *core.Area) *core.Spot {
	spots := core.WorldOf(*a).Spots
	i := slices.IndexFunc(spots, func(s core.Spot) bool { return s.Key == a.ID })
	return &spots[i]
}

// entry is what there is to read about the chosen one.
func (h *hud) entry(p *core.Profile, e *core.Entry) {
	if e.Skill != nil {
		state := core.Ready
		if p.Wakes(e.Skill) != "" {
			state = core.Asleep
		}
		h.describe(p, e.Skill, state, false)
		return
	}
	h.panel()
	color := ivory
	if c, ok := statusColors[e.Status]; ok {
		color = c
	}
	h.text(e.Name, 16, 304, 4, 0, color)
	if !e.Known {
		if e.Foe != nil {
			h.portrait(e, 556, 474, 150, 172)
		}
		h.paragraph(e.Text, 16, 350, 3, 0, 450, gold)
		return
	}
	switch {
	case e.Foe != nil:
		h.portrait(e, 556, 474, 150, 172)
		h.text(e.Text, 16, 348, 2, 0, rl.White)
		h.moves(e.Skills, 404)
	case e.Status != 0:
		h.paragraph(e.Text, 16, 348, 2, 0, 600, rl.White)
		if len(e.Skills) > 0 {
			h.text(core.TextHaveIt, 16, 392, 2, 0, locked)
			h.skillRow(p, e.Skills, 12, 438)
		}
	case e.Area != nil:
		h.paragraph(e.Text, 16, 350, 3, 0, 600, rl.White)
		h.tallies(p, e.Area)
	default:
		h.paragraph(e.Text, 16, 350, 3, 0, 600, rl.White)
	}
}

// moves shows the skills of a foe with their names, their middle at y.
func (h *hud) moves(skills []*core.Skill, y float32) {
	step := min(106, 460/float32(len(skills)))
	for i, s := range skills {
		x := 9 + step*(float32(i)+0.5)
		h.framed(s, 0, x, y, 48, 2, hue(s.Color), rl.White)
		h.paragraph(s.Name, x, y+32, 2, 0.5, step-4, ivory)
	}
}

// skillRow shows up to most skills without their names.
func (h *hud) skillRow(p *core.Profile, skills []*core.Skill, most int, y float32) {
	for i, s := range skills[:min(len(skills), most)] {
		h.framed(p.Upgraded(s), 0, 42+float32(i)*50, y, 40, 2, hue(s.Color), rl.White)
	}
}

// tallies count what the player has done in an area.
func (h *hud) tallies(p *core.Profile, a *core.Area) {
	met, foes := p.FoesMet(a)
	row := []struct {
		sign, word string
		have, all  int
	}{{"swords", "Foes", met, foes}, {"target", "Challenges", p.ChallengesDone(*a), len(a.Challenges)}}
	if found, all := p.Found(a.Set); all > 0 {
		row = append(row, struct {
			sign, word string
			have, all  int
		}{"slots", "Skills", found, all})
	}
	for i, r := range row {
		x := 34 + float32(i)*204
		c := ivory
		if r.have == r.all {
			c = gold
		}
		h.sign(r.sign, x, 432, 2, c)
		h.text(r.word, x+28, 414, 2, 0, locked)
		h.text(fmt.Sprintf("%d/%d", r.have, r.all), x+28, 436, 2, 0, c)
	}
}

// keepPortraits lets go of all figures but these.
func (h *hud) keepPortraits(names []string) {
	for name, t := range h.portraits {
		if !slices.Contains(names, name) {
			rl.UnloadTexture(t)
			delete(h.portraits, name)
		}
	}
}

// portrait shows a foe with the feet at x, foot, as large as there is room. One that the
// player has not met is only a shape.
func (h *hud) portrait(e *core.Entry, x, foot, width, height float32) {
	h.portraitOf(lookOf(e.Foe.Name), e.Known, x, foot, width, height)
}

// portraitOf is a portrait of a foe who does not look the same everywhere.
func (h *hud) portraitOf(look look, known bool, x, foot, width, height float32) {
	tint := look.tint
	if !known {
		box(x-width/2, foot-height, width, height, veiled)
		tint = rl.Black
	}
	t, ok := h.portraits[look.figure]
	if !ok {
		if !have(look.figure) { // the browser is still getting it
			fetch([]string{look.figure})
			return
		}
		t = loadTexture(look.figure, rl.FilterBilinear)
		h.portraits[look.figure] = t
	}
	f := atlas[look.figure]["idle"][0]
	z := min(width/f.W, height/f.H, pixel)
	rl.DrawTexturePro(t, f.source(), rl.Rectangle{X: round(x - f.W*z/2), Y: round(foot - f.H*z), Width: f.W * z, Height: f.H * z}, rl.Vector2{}, 0, tint)
}
