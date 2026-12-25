package core

import "time"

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
	m.press(in)
}

func (g *Game) showTown() {
	m := &Menu{Kind: Town, Heading: Title}
	items := []Button{
		{Label: textExplore, Do: func() { g.showAreas(0) }},
		{Label: textEquipment, Do: func() { g.showEquipment(false, 0, g.showTown) }},
		{Label: textTraining, Do: g.showTraining},
		{Label: textOptions, Do: g.showOptions},
	}
	for i := range items {
		items[i].Area = skillSlot(i)
	}
	items = append(items, Button{Label: textWorkshop, Area: Rect{492, 218, 148, 106}, Do: func() { g.showWorkshop(g.showTown) }})
	if g.options.CanQuit {
		items = append(items, Button{Label: textQuit, Area: corner, Do: func() { g.quit = true }})
	}
	m.Buttons = items
	g.Screen = m
}

// areasPerPage is how many areas fit next to each other.
const areasPerPage = 3

// Areas are the ones on the page that is open.
func (m *Menu) Areas() []Area {
	first := m.Page * areasPerPage
	return Areas[first:min(first+areasPerPage, len(Areas))]
}

func (g *Game) showAreas(page int) {
	m := &Menu{Kind: AreaList, Page: page, back: g.showTown}
	m.World = WorldOf(m.Areas()[0])
	m.Heading = m.World.Name
	for i, a := range m.Areas() {
		m.Buttons = append(m.Buttons, Button{
			Label:    a.Place,
			Area:     Rect{16 + int32(i)*206, 76, 196, 316},
			Disabled: g.Profile.Rank < a.Rank,
			Do:       func() { g.showBriefing(a, page) },
		})
	}
	m.Buttons = append(m.Buttons,
		Button{Label: textPrevious, Area: Rect{0, 400, 150, 80}, Disabled: page == 0, Do: func() { g.showAreas(page - 1) }},
		Button{Label: textBuy, Area: Rect{190, 400, 260, 80}, Disabled: g.Profile.Gold < SupplyPrice, Do: g.buySupply},
		Button{Label: textNext, Area: Rect{490, 400, 150, 80}, Disabled: (page+1)*areasPerPage >= len(Areas), Do: func() { g.showAreas(page + 1) }},
		Button{Label: textBack, Area: corner, Do: g.showTown},
		Button{Label: textTrophies, Area: Rect{76, 0, 330, 72}, Do: func() { g.showTrophies(m.World, page) }},
	)
	g.Screen = m
}

// showBriefing lists the challenges of an area before the player enters it.
func (g *Game) showBriefing(a Area, page int) {
	back := func() { g.showAreas(page) }
	m := &Menu{Kind: Briefing, Heading: a.Place, Area: a, back: back}
	m.Buttons = []Button{
		{Label: textStart, Area: Rect{190, 392, 260, 88}, Disabled: g.Profile.Supplies < a.Supplies, Do: func() { g.startRun(a) }},
		{Label: textHire, Area: Rect{456, 392, 184, 88}, Disabled: !g.canHire(a), Do: func() {
			g.hire(a, func() {
				g.showBriefing(a, page)
				g.Screen.(*Menu).Selected = 1 // ready to hire the next one
			})
		}},
		{Label: textBack, Area: corner, Do: back},
	}
	g.Screen = m
}

// showTrophies lists the achievements of a world.
func (g *Game) showTrophies(w *World, page int) {
	back := func() { g.showAreas(page) }
	g.Screen = &Menu{
		Kind: Trophies, Heading: w.Name, World: w, back: back,
		ButtonList: ButtonList{Buttons: []Button{{Label: textBack, Area: corner, Do: back}}},
	}
}

// buySupply works in the area list, where the player sees what is missing.
func (g *Game) buySupply() {
	g.Profile.Gold -= SupplyPrice
	g.Profile.Supplies++
	g.save()
	old := g.Screen.(*Menu)
	g.showAreas(old.Page)
	g.Screen.(*Menu).Selected = old.Selected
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
		{Label: textBack, Area: corner, Do: g.showTown},
	}
	g.Screen = m
}
