package core

import (
	"fmt"
	"time"
)

// MenuKind tells the menus apart.
type MenuKind int

const (
	Town MenuKind = iota
	AreaList
	Shop
	OptionList
)

// Menu is a screen that only has a headline and buttons: the town, the area
// list, the shop and the options.
type Menu struct {
	ButtonList
	Kind    MenuKind
	Heading string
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
		{Label: textExplore, Do: g.showAreas},
		{Label: textSupplies, Do: g.showShop},
		{Label: textTraining, Do: g.showTraining},
		{Label: textOptions, Do: g.showOptions},
	}
	for i := range items {
		items[i].Area = skillSlot(i)
	}
	if g.options.CanQuit {
		items = append(items, Button{Label: textQuit, Area: corner, Do: func() { g.quit = true }})
	}
	m.Buttons = items
	g.Screen = m
}

func (g *Game) showAreas() {
	m := &Menu{Kind: AreaList, Heading: textExplore, back: g.showTown}
	for i, a := range Areas {
		label := a.Name
		switch {
		case g.Profile.Rank < a.Rank:
			label = fmt.Sprintf("%s - rank %d", a.Name, a.Rank)
		case a.Supplies > 0:
			label = fmt.Sprintf("%s - %d supplies", a.Name, a.Supplies)
		}
		m.Buttons = append(m.Buttons, Button{
			Label:    label,
			Area:     Rect{16 + int32(i)*206, 84, 196, 380},
			Disabled: g.Profile.Rank < a.Rank || g.Profile.Supplies < a.Supplies,
			Do:       func() { g.startRun(a) },
		})
	}
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: corner, Do: g.showTown})
	g.Screen = m
}

func (g *Game) showShop() {
	m := &Menu{Kind: Shop, Heading: textSupplies, back: g.showTown}
	m.Buttons = []Button{
		{
			Label:    fmt.Sprintf("Buy 1 - %d gold", SupplyPrice),
			Area:     Rect{220, 330, 200, 150},
			Disabled: g.Profile.Gold < SupplyPrice,
			Do: func() {
				g.Profile.Gold -= SupplyPrice
				g.Profile.Supplies++
				g.save()
				g.showShop()
			},
		},
		{Label: textBack, Area: corner, Do: g.showTown},
	}
	g.Screen = m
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
