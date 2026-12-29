package core

import (
	"fmt"
	"slices"
	"time"
)

// Known is how far the player has come with a skill or a gem.
type Known int

const (
	Unfound Known = iota
	Found         // costs something the first time
	Ready         // can be used for free
	InUse
	Asleep // needs an effect that the player does not know yet
)

// SkillList is the screen with all skills that fit into one piece of equipment.
// Choosing one only describes it, a button of its own equips it.
type SkillList struct {
	ButtonList
	Slot  int  // of the piece
	Smith bool // is here and can make a skill better
	Page  int
	Cells []*Skill // the skills on the page, their buttons come first
	Focus *Skill   // the one described

	skills []*Skill // all that fit the piece
	back   func()
	game   *Game
}

// cellsPerPage is how many skills or gems are shown at once, in rows of
// cellsPerRow.
const (
	cellsPerPage = 6
	cellsPerRow  = 3
)

// cellArea is the place of the i-th skill or gem on a page.
func cellArea(i int) Rect {
	return Rect{4 + 212*int32(i%cellsPerRow), 80 + 104*int32(i/cellsPerRow), 208, 100}
}

// actionArea is where the button lies that does something with what is described.
var actionArea = Rect{454, 384, 180, 92}

// pagesFor is how many pages n skills or gems fill.
func pagesFor(n int) int {
	return (n + cellsPerPage - 1) / cellsPerPage
}

// pageButtons are the arrows of a list, if it has more than one page.
func pageButtons(pages int, turn func(pages int)) []Button {
	if pages < 2 {
		return nil
	}
	return []Button{
		{Label: textPrevious, Area: Rect{484, 0, 76, 76}, Key: KeyL, Do: func() { turn(-1) }},
		{Label: textNext, Area: Rect{564, 0, 76, 76}, Key: KeyR, Do: func() { turn(1) }},
	}
}

// showSkills opens the piece that takes s and describes s.
func (g *Game) showSkills(s *Skill, back func()) {
	m := &SkillList{Slot: PieceFor(s), back: back, game: g}
	// What the player has found comes first. Skills with effects from later acts are
	// not there yet, unless the player found them before those were locked.
	comes := someday()
	var unfound []*Skill
	for _, s := range Skills {
		switch {
		case !Pieces[m.Slot].fits(s):
		case s.ChestSkill() && !g.Profile.Owns(s.ID) && !g.Profile.Duo(): // nothing about its chest is known
		case m.State(s) == Asleep && !g.Profile.Owns(s.ID) && !s.ready(comes):
		case m.State(s) != Unfound && m.State(s) != Asleep:
			m.skills = append(m.skills, s)
		case s.ChestSkill() || slices.ContainsFunc(Areas, func(a Area) bool { return a.ID == s.Set }):
			unfound = append(unfound, s)
		}
	}
	m.skills = append(m.skills, unfound...)
	i := max(slices.Index(m.skills, s), 0)
	m.Page, m.Focus = i/cellsPerPage, m.skills[i]
	m.layout()
	m.Selected = i % cellsPerPage
	g.Screen = m
}

// Loadout is the one the player works on.
func (m *SkillList) Loadout() *Loadout {
	return &m.game.Profile.Loadout
}

// State is how far the player has come with s.
func (m *SkillList) State(s *Skill) Known {
	return m.game.known(s)
}

// Pages is the number of pages to look through.
func (m *SkillList) Pages() int { return pagesFor(len(m.skills)) }

func (m *SkillList) turn(pages int) {
	m.Page = (m.Page + pages + m.Pages()) % m.Pages()
	m.Focus = m.skills[m.Page*cellsPerPage]
	m.layout()
	m.Selected = 0
}

// layout rebuilds the buttons for the page and the skill described.
func (m *SkillList) layout() {
	if p := &m.game.Profile; m.State(m.Focus) == Found && !slices.Contains(p.Looked, m.Focus.ID) {
		p.Looked = append(p.Looked, m.Focus.ID)
		m.game.save()
	}
	first := m.Page * cellsPerPage
	m.Cells = m.skills[first:min(first+cellsPerPage, len(m.skills))]
	m.Buttons = m.Buttons[:0]
	for i, s := range m.Cells {
		m.Buttons = append(m.Buttons, Button{Label: s.Name, Area: cellArea(i), Do: func() {
			if m.Focus == s && m.State(s) == Ready { // a second press equips it, as long as that is free
				m.do(m.Buttons[m.Action()])
				return
			}
			m.Focus = s
			m.layout()
			m.next(m.game.Keys)
			if i := m.Upgrade(); m.game.Keys && i >= 0 && m.Action() < 0 {
				m.Selected = i
			}
		}})
	}
	equip, equips := m.game.equipButton(m.Focus, actionArea, func() {
		m.layout()
		m.Selected = slices.Index(m.Cells, m.Focus)
	})
	upgrade := Button{Label: TextUpgrade, Area: actionArea, Key: KeyX, Do: func() {
		m.game.showUpgrade(m.Focus, func() {
			m.game.Screen = m
			m.layout()
			m.Selected = slices.Index(m.Cells, m.Focus)
		})
	}}
	upgrades := m.Smith && m.game.Profile.Loose(m.Focus)
	if equips && upgrades { // one above the other
		upgrade.Area, equip.Area = Rect{454, 334, 180, 72}, Rect{454, 407, 180, 72}
	}
	if equips {
		m.Buttons = append(m.Buttons, equip)
	}
	if upgrades {
		m.Buttons = append(m.Buttons, upgrade)
	}
	m.Buttons = append(m.Buttons, m.game.infoButton(m.Focus))
	m.Buttons = append(m.Buttons, pageButtons(m.Pages(), m.turn)...)
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: Corner, Do: m.back})
}

// Update handles one frame of input.
func (m *SkillList) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
	// Whoever walks through the skills with keys wants to read before choosing.
	if in.moved() && m.Selected < len(m.Cells) && m.Focus != m.Cells[m.Selected] {
		m.Focus = m.Cells[m.Selected]
		m.layout()
	}
}

// Action is the button that does something with what is described, or -1 if
// there is nothing to do.
func (l *ButtonList) Action() int {
	return slices.IndexFunc(l.Buttons, func(b Button) bool { return b.Label == textEquip || b.Label == textTakeOut || b.Label == textBuyThis })
}

// Upgrade is the button that leads to the better skill, or -1 if there is none.
func (l *ButtonList) Upgrade() int {
	return slices.IndexFunc(l.Buttons, func(b Button) bool { return b.Label == TextUpgrade })
}

// next selects that button after a choice with keys, so that the next press does
// it.
func (l *ButtonList) next(keys bool) {
	if i := l.Action(); keys && i >= 0 && !l.Buttons[i].Disabled {
		l.Selected = i
	}
}

// known is how far the player has come with a skill.
func (g *Game) known(s *Skill) Known {
	p := &g.Profile
	switch {
	case p.Loadout[PieceFor(s)] == s.ID:
		return InUse
	case !s.ready(p.lore()):
		return Asleep
	case p.Imprinted(s):
		return Ready
	case p.Owns(s.ID):
		return Found
	}
	return Unfound
}

// equipButton puts a skill into its piece. The first time that costs material.
// There is no button if the skill is in use or not found yet.
func (g *Game) equipButton(s *Skill, area Rect, then func()) (b Button, ok bool) {
	state := g.known(s)
	if state != Found && state != Ready {
		return Button{}, false
	}
	b = Button{Label: textEquip, Area: area}
	if state == Found && !g.Profile.canImprint(s) {
		b.Disabled, b.Why = true, fmt.Sprintf(textNeedScrap, imprintScrap)
		if g.Profile.Scrap >= imprintScrap { // then it is a shard, and those are not for sale
			b.Why = fmt.Sprintf(TextShardsFrom, setByID(s.Set).Place)
		}
	}
	b.Do = func() {
		if state == Found {
			g.Profile.imprint(s)
		} else {
			g.Profile.Loadout[PieceFor(s)] = s.ID
		}
		g.save()
		g.tell(fmt.Sprintf(textEquipped, s.Name))
		then()
	}
	return b, true
}
