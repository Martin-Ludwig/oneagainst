package core

import (
	"slices"
	"time"
)

// Known is how far the player has come with a skill.
type Known int

const (
	Unfound   Known = iota
	Found           // can be imprinted
	Imprinted       // can be used at once
	InUse
)

// Imprint is the screen where the player chooses the skill in a piece of
// equipment, or imprints a new one.
type Imprint struct {
	ButtonList
	Slot     int // of the piece
	Page     int
	Cells    []*Skill // the skills on the page, their buttons come first
	Focus    *Skill   // the one described
	Practice bool     // for the training, where the player may use everything

	skills []*Skill // all that fit the piece
	back   func()
	game   *Game
}

// cellsPerPage is how many skills are shown at once, in rows of cellsPerRow.
const (
	cellsPerPage = 6
	cellsPerRow  = 3
)

// showImprint opens the piece that takes s and describes s.
func (g *Game) showImprint(practice bool, s *Skill, back func()) {
	m := &Imprint{Practice: practice, back: back, game: g}
	m.open(s)
	g.Screen = m
}

// open turns to the piece that takes s, with s selected. What the player has
// found comes first.
func (m *Imprint) open(s *Skill) {
	m.Slot = PieceFor(s)
	m.skills = m.skills[:0]
	var unfound []*Skill
	for _, s := range Skills {
		switch {
		case !Pieces[m.Slot].fits(s):
		case m.State(s) != Unfound:
			m.skills = append(m.skills, s)
		case slices.ContainsFunc(Areas, func(a Area) bool { return a.ID == s.Set }):
			unfound = append(unfound, s)
		}
	}
	m.skills = append(m.skills, unfound...)
	i := max(slices.Index(m.skills, s), 0)
	m.Page, m.Focus = i/cellsPerPage, m.skills[i]
	m.layout()
	m.Selected = i % cellsPerPage
}

// Loadout is the one the player works on.
func (m *Imprint) Loadout() *Loadout {
	return m.game.Profile.loadout(m.Practice)
}

// State is how far the player has come with s.
func (m *Imprint) State(s *Skill) Known {
	p := &m.game.Profile
	switch {
	case m.Loadout()[m.Slot] == s.ID:
		return InUse
	case m.Practice || p.Imprinted(s):
		return Imprinted
	case p.Owns(s.ID):
		return Found
	}
	return Unfound
}

// Pages is the number of pages to look through.
func (m *Imprint) Pages() int {
	return (len(m.skills) + cellsPerPage - 1) / cellsPerPage
}

func (m *Imprint) turn(pages int) {
	m.Page = (m.Page + pages + m.Pages()) % m.Pages()
	m.Focus = m.skills[m.Page*cellsPerPage]
	m.layout()
	m.Selected = len(m.Cells) // stay on the arrow
	if pages > 0 {
		m.Selected++
	}
}

// take describes s and uses it, if it is imprinted. Otherwise the button to
// imprint it is next.
func (m *Imprint) take(s *Skill) {
	m.Focus = s
	if m.State(s) == Imprinted {
		m.Loadout()[m.Slot] = s.ID
		m.game.save()
	}
	m.layout()
	if i := m.PriceButton(); i >= 0 && !m.Buttons[i].Disabled {
		m.Selected = i
	}
}

// PriceButton is the button that imprints the skill described, or -1 if there is
// nothing to imprint.
func (m *Imprint) PriceButton() int {
	return slices.IndexFunc(m.Buttons, func(b Button) bool { return b.Label == textImprint })
}

func (m *Imprint) imprint() {
	m.game.Profile.imprint(m.Focus)
	m.game.save()
	m.layout()
	m.Selected = slices.Index(m.Cells, m.Focus)
}

// layout rebuilds the buttons for the page and the skill described.
func (m *Imprint) layout() {
	first := m.Page * cellsPerPage
	m.Cells = m.skills[first:min(first+cellsPerPage, len(m.skills))]
	m.Buttons = m.Buttons[:0]
	for i, s := range m.Cells {
		area := Rect{4 + 212*int32(i%cellsPerRow), 80 + 104*int32(i/cellsPerRow), 208, 100}
		m.Buttons = append(m.Buttons, Button{Label: s.Name, Area: area, Do: func() { m.take(s) }})
	}
	if m.Pages() > 1 {
		m.Buttons = append(m.Buttons,
			Button{Label: textPrevious, Area: Rect{484, 0, 76, 76}, Key: KeyL, Do: func() { m.turn(-1) }},
			Button{Label: textNext, Area: Rect{564, 0, 76, 76}, Key: KeyR, Do: func() { m.turn(1) }},
		)
	}
	if m.State(m.Focus) == Found {
		m.Buttons = append(m.Buttons, Button{Label: textImprint, Area: Rect{454, 384, 180, 92}, Disabled: !m.game.Profile.canImprint(m.Focus), Do: m.imprint})
	}
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: Corner, Do: m.back})
}

// Update handles one frame of input.
func (m *Imprint) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
	if in.Key == KeyL || in.Key == KeyR { // not on the arrow, but ready to choose
		m.Selected = 0
	}
	// Whoever walks through the skills with keys wants to read before choosing.
	if in.moved() && m.Selected < len(m.Cells) && m.Focus != m.Cells[m.Selected] {
		m.Focus = m.Cells[m.Selected]
		m.layout()
	}
}
