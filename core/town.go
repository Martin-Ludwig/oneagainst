package core

import (
	"fmt"
	"slices"
	"time"
)

// MenuKind tells the menus apart.
type MenuKind int

const (
	Town MenuKind = iota
	AreaList
	OptionList
	Briefing // an area with its challenges
	Trophies // a world with its achievements
)

// Menu is a screen that only has a headline and buttons: the town, the area
// list, the options and whatever lists goals.
type Menu struct {
	ButtonList
	Kind    MenuKind
	Heading string
	Page    int    // of the area list
	Area    Area   // of the briefing
	World   *World // of the area list and the trophies
	back    func() // nil on the town screen
}

// Update handles one frame of input.
func (m *Menu) Update(in Input, _ time.Duration) {
	if in.Back && m.back != nil {
		m.back()
		return
	}
	// Walking on at the edge of the areas turns the page.
	if m.Kind == AreaList && m.Selected < len(m.Areas()) {
		if in.Left && m.Selected == 0 {
			in = Input{Key: KeyL}
		} else if in.Right && m.Selected == len(m.Areas())-1 {
			in = Input{Key: KeyR}
		}
	}
	m.press(in)
}

func (g *Game) showTown() {
	m := &Menu{Kind: Town, Heading: Title}
	m.Buttons = []Button{
		{Label: textExplore, Area: Rect{300, 284, 324, 80}, Do: func() { g.showAreas(g.area) }},
		{Label: textEquipment, Do: func() { g.showEquipment(false, 0, g.showTown) }},
		{Label: textShip, Do: g.showShip},
		{Label: textTraining, Do: g.showTraining},
		{Label: textOptions, Do: g.showOptions},
	}
	for i := range m.Buttons[1:] {
		m.Buttons[i+1].Area = Rect{160 * int32(i), 368, 160, 112}
	}
	if g.options.CanQuit {
		m.Buttons = append(m.Buttons, Button{Label: textQuit, Area: Corner, Do: func() { g.quit = true }})
	}
	for i, b := range m.Buttons { // whoever comes back finds the same one selected
		m.Buttons[i].Do = func() {
			g.item = i
			b.Do()
		}
	}
	m.Selected = g.item
	g.Screen = m
}

// areasPerPage is how many areas fit next to each other.
const areasPerPage = 3

// Areas are the ones on the page that is open.
func (m *Menu) Areas() []Area {
	first := m.Page * areasPerPage
	all := Places()
	return all[first:min(first+areasPerPage, len(all))]
}

// Pages is the number of pages of the area list.
func (m *Menu) Pages() int {
	return (len(Places()) + areasPerPage - 1) / areasPerPage
}

// showAreas opens the page with an area, the index is that in Places.
func (g *Game) showAreas(selected int) {
	page := selected / areasPerPage
	m := &Menu{Kind: AreaList, Page: page, back: g.showTown}
	m.World = WorldOf(m.Areas()[0])
	m.Heading = m.World.Name
	left := int32(16)
	if len(m.Areas()) == 1 {
		left += 206 // in the middle
	}
	for i, a := range m.Areas() {
		m.Buttons = append(m.Buttons, Button{
			Label:    a.Place,
			Area:     Rect{left + int32(i)*206, 76, 196, 306},
			Disabled: !g.Profile.MayEnter(a),
			Why:      a.needs(),
			Do:       func() { g.showBriefing(a) },
		})
	}
	m.Buttons = append(m.Buttons, Button{Label: textTrophies, Area: Rect{124, 392, 392, 88}, Key: KeyY, Do: func() { g.showTrophies(m.World, selected) }})
	if page > 0 {
		m.Buttons = append(m.Buttons, Button{Label: textPrevious, Area: Rect{0, 392, 116, 88}, Key: KeyL, Do: func() { g.showAreas(page*areasPerPage - 1) }})
	}
	if page < m.Pages()-1 {
		m.Buttons = append(m.Buttons, Button{Label: textNext, Area: Rect{524, 392, 116, 88}, Key: KeyR, Do: func() { g.showAreas((page + 1) * areasPerPage) }})
	}
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: Corner, Do: g.showTown})
	m.Selected = selected % areasPerPage
	g.Screen = m
}

// MayEnter reports whether an area is open.
func (p *Profile) MayEnter(a Area) bool {
	return p.Rank >= a.Rank && p.PartsFound() >= a.Parts
}

// needs says what it takes to open the area.
func (a Area) needs() string {
	if a.Parts > 0 {
		return fmt.Sprintf(textNeedParts, a.Parts)
	}
	return fmt.Sprintf(textNeedRank, a.Rank)
}

// showBriefing is the last stop before an area: its challenges, its scouts and
// the supplies it takes.
func (g *Game) showBriefing(a Area) {
	g.area = max(slices.IndexFunc(Places(), func(b Area) bool { return b.ID == a.ID }), 0)
	back := func() { g.showAreas(g.area) }
	m := &Menu{Kind: Briefing, Heading: a.Place, Area: a, back: back}
	// After a purchase the same button is ready for the next one.
	again := func(key Key) {
		g.showBriefing(a)
		m := g.Screen.(*Menu)
		if i := m.with(key); !m.Buttons[i].Disabled {
			m.Selected = i
		}
	}
	short := g.Profile.Supplies < a.Supplies
	start := Rect{424, 380, 212, 96}
	if a.Supplies == 0 {
		start = Rect{214, 380, 422, 96}
	}
	if !a.Scoutable() {
		start = Rect{4, 380, 632, 96}
	}
	m.Buttons = []Button{
		{Label: textStart, Area: start, Disabled: short, Why: textNeedSupply, Do: func() { g.enter(a) }},
		{Label: textBack, Area: Corner, Do: back},
	}
	if a.Scoutable() {
		m.Buttons = append(m.Buttons, Button{Label: textHire, Area: Rect{4, 380, 200, 96}, Key: KeyY, Disabled: !g.canHire(a), Why: fmt.Sprintf(textNeedGold, ScoutPrice(a)), Do: func() {
			g.hire(a, func() { again(KeyY) })
		}})
	}
	if a.Supplies > 0 {
		m.Buttons = append(m.Buttons, Button{Label: textBuy, Area: Rect{214, 380, 200, 96}, Key: KeyX, Disabled: g.Profile.Gold < SupplyPrice, Why: fmt.Sprintf(textNeedGold, SupplyPrice), Do: func() {
			g.Profile.Gold -= SupplyPrice
			g.Profile.Supplies++
			g.save()
			g.tell(textBought)
			again(KeyX)
			if g.Profile.Supplies == a.Supplies { // that was the last one missing
				g.Screen.(*Menu).Selected = 0
			}
		}})
		if i := m.with(KeyX); short && !m.Buttons[i].Disabled {
			m.Selected = i
		}
	}
	g.Screen = m
}

// with is the button that has a key.
func (m *Menu) with(key Key) int {
	return slices.IndexFunc(m.Buttons, func(b Button) bool { return b.Key == key })
}

// showTrophies lists the achievements of a world.
func (g *Game) showTrophies(w *World, area int) {
	back := func() { g.showAreas(area) }
	g.Screen = &Menu{
		Kind: Trophies, Heading: textTrophies, World: w, back: back,
		ButtonList: ButtonList{Buttons: []Button{{Label: textBack, Area: Corner, Do: back}}},
	}
}

func (g *Game) showOptions() {
	attack, sound := "tap", "off"
	if g.Profile.AutoAttack {
		attack = "auto"
	}
	if g.Profile.Sound {
		sound = "on"
	}
	toggle := func(option *bool) func() {
		return func() {
			*option = !*option
			g.save()
			selected := g.Screen.(*Menu).Selected
			g.showOptions()
			g.Screen.(*Menu).Selected = selected
		}
	}
	m := &Menu{Kind: OptionList, Heading: textOptions, back: g.showTown}
	m.Buttons = []Button{
		{Label: "Attack: " + attack, Area: Rect{60, 150, 520, 96}, Do: toggle(&g.Profile.AutoAttack)},
		{Label: "Sound: " + sound, Area: Rect{60, 270, 520, 96}, Do: toggle(&g.Profile.Sound)},
		{Label: textBack, Area: Corner, Do: g.showTown},
	}
	g.Screen = m
}
