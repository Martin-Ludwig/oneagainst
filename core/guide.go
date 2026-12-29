package core

import (
	"fmt"
	"slices"
	"time"
)

// Guide is the manual in the main menu: chapters with entries. It is made from the
// data of the game, so whatever is new in there explains itself. What the player has
// not come across yet stays hidden: the entry only says how to uncover it. What nobody
// can come across yet is not even listed.
type Guide struct {
	ButtonList
	Chapters []Chapter
	Open     *Chapter // the one shown, nil while the player chooses one
	Page     int
	Cells    []Entry // the entries on the page, their buttons come first
	Focus    *Entry  // the one described
	game     *Game
}

// Chapter is a part of the guide.
type Chapter struct {
	Key     string // of its sign
	Name    string
	Entries []Entry
}

// Known is how many entries are uncovered.
func (c *Chapter) Known() int {
	n := 0
	for _, e := range c.Entries {
		if e.Known {
			n++
		}
	}
	return n
}

// Entry explains one thing. As long as it is hidden, Name and Text give nothing away.
type Entry struct {
	Known bool
	Name  string
	Text  string // or how to uncover it

	// What it is about, one of these.
	Key    string // of a sign
	Status Status
	Skill  *Skill
	Foe    *EnemyKind // hidden ones are only a shape
	Area   *Area

	Skills []*Skill // of a foe, or of the player with an effect
}

// hide leaves nothing of e but its picture and how to uncover it.
func (e Entry) hide(how string) Entry {
	return Entry{Name: textUnknown, Text: how, Key: e.Key, Foe: e.Foe}
}

// places are the areas that the player can go to. The others are a secret, so that the
// guide grows with the way.
func (p *Profile) places() []Area {
	var all []Area
	for _, w := range p.worlds() {
		for _, a := range p.all(w) {
			if p.MayEnter(a) || p.beaten(a.ID) {
				all = append(all, a)
			}
		}
	}
	return all
}

// addFoe remembers a foe for the guide and reports whether it is a new one.
func (p *Profile) addFoe(foe string) bool {
	if slices.Contains(p.Met, foe) {
		return false
	}
	p.Met = append(p.Met, foe)
	return true
}

// hasMet reports whether the player has seen a foe of an area. In games from before
// there was a guide, a beaten boss stands for all who live there.
func (p *Profile) hasMet(k EnemyKind, area string) bool {
	return slices.Contains(p.Met, k.ID) || p.beaten(area)
}

// guide is all there is to read for the player now.
func (g *Game) guide() []Chapter {
	p := &g.Profile
	return []Chapter{
		{Key: "swords", Name: textGuideFights, Entries: written(p.sofar(guideFights))},
		{Key: "venom", Name: textGuideEffects, Entries: p.guideEffects()},
		{Key: "star", Name: textGuideSkills, Entries: p.guideSkills()},
		{Key: "dummy", Name: textGuideFoes, Entries: p.guideFoes()},
		{Key: "path", Name: textGuideAreas, Entries: p.guideAreas()},
		{Key: "pack", Name: textGuideTravel, Entries: append(written(p.sofar(guideTravel)), p.guideLater()...)},
	}
}

// sofar leaves out what the player has no use for yet.
func (p *Profile) sofar(texts []guideText) []guideText {
	if !p.Paced {
		return texts
	}
	tins := p.Boosters > 0 || p.Loot != "" || len(p.Skills) > len(defaultLoadout)+len(starterSkills)
	return slices.DeleteFunc(slices.Clone(texts), func(t guideText) bool {
		switch t.Key {
		case termFollow, termLink, termPassive:
			return !p.hasTerm(t.Key)
		case "trader", "quests", "smith":
			return !p.InVillage()
		case "scrap":
			return !tins && !p.InVillage()
		case "tins", "shards":
			return !tins
		}
		return false
	})
}

// hasTerm reports whether the info about a skill of the player explains a word.
func (p *Profile) hasTerm(key string) bool {
	l := p.lore()
	return slices.ContainsFunc(p.Skills, func(id string) bool {
		return slices.ContainsFunc(p.View(SkillByID(id)).terms(l), func(t Term) bool { return t.Key == key })
	})
}

// written are entries that everybody can read. Those without a text are words that
// the info about skills explains as well.
func written(texts []guideText) []Entry {
	var all []Entry
	for _, t := range texts {
		if t.Text == "" {
			t.Name, t.Text = termTexts[t.Key].name, termTexts[t.Key].text
		}
		all = append(all, Entry{Known: true, Key: t.Key, Name: t.Name, Text: t.Text})
	}
	return all
}

// guideLater explains what the player has only once it was unlocked.
func (p *Profile) guideLater() []Entry {
	var texts []guideText
	if p.Raids.Seen > 0 {
		texts = append(texts, guideRaid)
	}
	if p.Duo() {
		texts = append(texts, guideDuo)
	}
	if p.Flies() {
		texts = append(texts, guideChart)
	}
	if len(p.Nights) > 0 {
		texts = append(texts, guideNights)
	}
	if p.Favoured() {
		texts = append(texts, guideFavours)
	}
	if slices.Contains(p.Told, "laughter") { // the next quest asks for them
		texts = append(texts, guideLoud)
	}
	if p.HasGems() {
		texts = append(texts, guideGems)
	}
	if p.saw(lowArrival) {
		texts = append(texts, guideTides)
	}
	if p.saw(caseArrival) {
		texts = append(texts, guideStamps)
	}
	if p.has(forkKey) {
		texts = append(texts, guideForks)
	}
	if p.saw(depotArrival) {
		texts = append(texts, guideRing)
	}
	if p.Presetting() {
		texts = append(texts, guideHooks)
	}
	if p.has(moodsKey) {
		texts = append(texts, guideMoods)
	}
	if p.has(floorsKey) {
		texts = append(texts, guideFloors)
	}
	if p.has(twiceKey) {
		texts = append(texts, guideTwice)
	}
	if p.has(pullKey) {
		texts = append(texts, guidePull)
	}
	for _, g := range guideActs {
		if p.has(g.Key) {
			texts = append(texts, g.guideText)
		}
	}
	if p.Rarity() {
		texts = append(texts, guideRarity)
	}
	return written(texts)
}

func (p *Profile) guideEffects() []Entry {
	effects := slices.Clone(firstEffects)
	for _, a := range p.places() {
		if a.Teaches != noStatus {
			effects = append(effects, a.Teaches)
		}
	}
	l := p.lore()
	var all []Entry
	for _, s := range effects {
		if !l[s] {
			all = append(all, Entry{}.hide(textHiddenEffect))
			continue
		}
		t := s.explain()
		e := Entry{Known: true, Name: t.Name, Text: t.Text, Status: s}
		for _, id := range p.Skills {
			if skill := SkillByID(id); skill.ready(l) && p.Upgraded(skill).uses(s) {
				e.Skills = append(e.Skills, skill)
			}
		}
		all = append(all, e)
	}
	return all
}

func (p *Profile) guideSkills() []Entry {
	l := p.lore()
	var all []Entry
	for _, w := range p.worlds() {
		comes := w.lore()
		for _, a := range p.areas(w) {
			open := p.MayEnter(a) || p.beaten(a.ID)
			for _, s := range Skills {
				switch {
				case s.Set != a.ID || s.ChestSkill():
				case p.Owns(s.ID):
					all = append(all, Entry{Known: true, Name: s.Name, Skill: s})
				case !open || !s.ready(comes): // for later
				case !s.ready(l):
					all = append(all, Entry{}.hide(textHiddenAsleep))
				case given[s.ID] != "":
					all = append(all, Entry{}.hide(given[s.ID]))
				case s.Rare():
					all = append(all, Entry{}.hide(fmt.Sprintf(textHiddenRare, a.Place)))
				default:
					all = append(all, Entry{}.hide(fmt.Sprintf(TextFrom, a.Place)))
				}
			}
		}
	}
	for _, w := range Weathers {
		for _, id := range w.Skills {
			switch s := SkillByID(id); {
			case p.Owns(id):
				all = append(all, Entry{Known: true, Name: s.Name, Skill: s})
			case p.Acres.Trip != nil || p.Acres.Chests > 0:
				all = append(all, Entry{}.hide(TextFromChest))
			}
		}
	}
	return all
}

func (p *Profile) guideFoes() []Entry {
	var all []Entry
	for _, a := range p.places() {
		if a.Told { // nobody has really met them
			continue
		}
		for _, k := range a.Foes() {
			all = append(all, p.guideFoe(k, a, false))
		}
		if !a.Duel || p.hasMet(a.Boss, a.ID) {
			all = append(all, p.guideFoe(a.Boss, a, true))
		}
	}
	return all
}

func (p *Profile) guideFoe(k EnemyKind, a Area, boss bool) Entry {
	e := Entry{Known: true, Name: k.Name, Foe: &k}
	if !p.hasMet(k, a.ID) {
		return e.hide(fmt.Sprintf(textHiddenFoe, a.Place))
	}
	stage, text := 1, textFoe
	if boss {
		stage, text = a.Stages, textBoss
	}
	if !p.beaten(a.ID) { // what only a boss can do stays a surprise
		k.own, k.folds = nil, false // folding is one of its own moves
	}
	foe := newEnemy(k, stage, boss)
	l := p.lore()
	l[a.Teaches] = true
	foe.know(l)
	for _, c := range foe.Chains {
		e.Skills = append(e.Skills, c.Skill)
	}
	e.Text = fmt.Sprintf(text, a.Place, foe.MaxHP)
	return e
}

func (p *Profile) guideAreas() []Entry {
	var all []Entry
	for _, a := range p.places() {
		e := Entry{Known: p.MayEnter(a), Name: a.Place, Area: &a} // the map shows the names from the start
		switch {
		case !e.Known:
			e.Text = p.Needs(a)
		case p.beaten(a.ID) && a.Teaches != noStatus:
			e.Text = fmt.Sprintf(textTaught, a.Teaches.Name())
		case p.beaten(a.ID):
			e.Text = textAreaBeaten
		default:
			e.Text = textAreaOpen
		}
		all = append(all, e)
	}
	return all
}

// FoesMet is how many of those who live in an area the player has seen, and how many
// there are.
func (p *Profile) FoesMet(a *Area) (met, all int) {
	kinds := append(a.Foes(), a.Boss)
	for _, k := range kinds {
		if p.hasMet(k, a.ID) {
			met++
		}
	}
	return met, len(kinds)
}

// showGuide opens the guide with its list of chapters.
func (g *Game) showGuide() {
	m := &Guide{Chapters: g.guide(), game: g}
	m.layout()
	g.Screen = m
}

func (m *Guide) open(c *Chapter) {
	m.Open = c
	m.show(0)
}

// show turns to a page of the chapter.
func (m *Guide) show(page int) {
	m.Page = page
	first := page * cellsPerPage
	m.Cells = m.Open.Entries[first:min(first+cellsPerPage, len(m.Open.Entries))]
	m.Focus, m.Selected = &m.Cells[0], 0
	m.layout()
}

// Pages is the number of pages of the chapter.
func (m *Guide) Pages() int { return pagesFor(len(m.Open.Entries)) }

func (m *Guide) turn(pages int) { m.show((m.Page + pages + m.Pages()) % m.Pages()) }

// back leaves the chapter, or the guide.
func (m *Guide) back() {
	if m.Open == nil {
		m.game.showTown()
		return
	}
	m.Selected = slices.IndexFunc(m.Chapters, func(c Chapter) bool { return c.Key == m.Open.Key })
	m.Open, m.Cells, m.Focus = nil, nil, nil
	m.layout()
}

func (m *Guide) layout() {
	m.Buttons = nil
	if m.Open == nil {
		for i := range m.Chapters {
			c := &m.Chapters[i]
			area := Rect{16 + 308*int32(i%2), 84 + 130*int32(i/2), 300, 122}
			m.Buttons = append(m.Buttons, Button{Label: c.Name, Area: area, Do: func() { m.open(c) }})
		}
	} else {
		for i := range m.Cells {
			m.Buttons = append(m.Buttons, Button{Label: m.Cells[i].Name, Area: cellArea(i), Do: func() { m.focus(i) }})
		}
		if s := m.Focus.Skill; s != nil {
			m.Buttons = append(m.Buttons, m.game.infoButton(s))
		}
		m.Buttons = append(m.Buttons, pageButtons(m.Pages(), m.turn)...)
	}
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: Corner, Do: m.back})
}

func (m *Guide) focus(i int) {
	m.Focus = &m.Cells[i]
	m.layout()
}

// Update handles one frame of input.
func (m *Guide) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
	if in.moved() && m.Selected < len(m.Cells) {
		m.focus(m.Selected)
	}
}
