package core

import (
	"fmt"
	"slices"
	"time"
)

// GemList is the screen with the gems for one piece of equipment. It works like
// the list of its skills.
type GemList struct {
	ButtonList
	Slot  int // of the piece
	Page  int
	Cells []*Gem // the gems on the page, their buttons come first
	Focus *Gem   // the one described
	gems  []*Gem // all that the player can use
	back  func()
	game  *Game
}

// showGems opens the gems for the piece of a slot. It describes the one in there,
// or else the first that the player can have.
func (g *Game) showGems(slot int, back func()) {
	m := &GemList{Slot: slot, gems: g.Profile.gems(), back: back, game: g}
	i := slices.IndexFunc(m.gems, func(gem *Gem) bool { return m.State(gem) == InUse })
	if i < 0 {
		i = max(slices.IndexFunc(m.gems, func(gem *Gem) bool { return m.State(gem) != Unfound }), 0)
	}
	m.Page, m.Focus = i/cellsPerPage, m.gems[i]
	m.layout()
	m.Selected = i % cellsPerPage
	g.Screen = m
}

// State is how far the player is with a gem for this piece: Found means there
// are enough shards to make one.
func (m *GemList) State(gem *Gem) Known {
	p := &m.game.Profile
	switch {
	case p.GemIn(m.Slot) == gem:
		return InUse
	case p.Spare(gem) > 0:
		return Ready
	case p.Raw[gem.ID] >= CutPrice:
		return Found
	}
	return Unfound
}

// GemPrice is what it takes to get a gem into a piece: shards to make one if
// none is spare, and scrap for the socket if the piece has none yet.
func (p *Profile) GemPrice(gem *Gem, slot int) (scrap, raw int) {
	if !p.Open(slot) {
		scrap = SocketPrice
	}
	if p.Spare(gem) == 0 {
		raw = CutPrice
	}
	return scrap, raw
}

// equipGem pays for whatever is missing and puts the gem into the piece.
func (p *Profile) equipGem(gem *Gem, slot int) {
	scrap, raw := p.GemPrice(gem, slot)
	p.Scrap -= scrap
	if raw > 0 {
		p.Raw[gem.ID] -= raw
		p.Gems[gem.ID]++
	}
	p.set(gem, slot)
}

// Pages is the number of pages to look through.
func (m *GemList) Pages() int { return pagesFor(len(m.gems)) }

func (m *GemList) turn(pages int) {
	m.Page = (m.Page + pages + m.Pages()) % m.Pages()
	m.Focus = m.gems[m.Page*cellsPerPage]
	m.layout()
	m.Selected = 0
}

// do puts the gem into the piece, or takes it out if it is in there.
func (m *GemList) do() {
	p := &m.game.Profile
	if m.State(m.Focus) == InUse {
		p.set(nil, m.Slot)
		m.game.tell(fmt.Sprintf(textTakenOut, m.Focus.Stone))
	} else {
		p.equipGem(m.Focus, m.Slot)
		m.game.tell(fmt.Sprintf(textEquipped, m.Focus.Stone))
	}
	m.game.save()
	m.layout()
	m.Selected = slices.Index(m.Cells, m.Focus)
}

func (m *GemList) layout() {
	m.Cells, m.Buttons = m.Cells[:0], m.Buttons[:0]
	first := m.Page * cellsPerPage
	for i := first; i < min(first+cellsPerPage, len(m.gems)); i++ {
		gem := m.gems[i]
		m.Cells = append(m.Cells, gem)
		m.Buttons = append(m.Buttons, Button{Label: gem.Stone, Area: cellArea(i - first), Do: func() {
			m.Focus = gem
			m.layout()
			m.next(m.game.Keys)
		}})
	}
	p := &m.game.Profile
	action := Button{Label: textTakeOut, Area: actionArea, Do: m.do}
	if m.State(m.Focus) != InUse {
		scrap, raw := p.GemPrice(m.Focus, m.Slot)
		action.Label, action.Why = textEquip, textTooLittle
		action.Disabled = p.Scrap < scrap || p.Raw[m.Focus.ID] < raw
	}
	m.Buttons = append(m.Buttons, action)
	m.Buttons = append(m.Buttons, pageButtons(m.Pages(), m.turn)...)
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: Corner, Do: m.back})
}

// Update handles one frame of input.
func (m *GemList) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
	if in.moved() && m.Selected < len(m.Cells) && m.Focus != m.Cells[m.Selected] {
		m.Focus = m.Cells[m.Selected]
		m.layout()
	}
}
