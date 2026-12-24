package core

import (
	"fmt"
	"time"
)

// Menu is a screen that only has a headline, some text and buttons:
// the town, the area list, the shop and the options.
type Menu struct {
	ButtonList
	Heading string
	Lines   []string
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

// column returns the area of the i-th button in a centered column.
func column(i int, top int32) Rect {
	return Rect{170, top + int32(i)*84, 300, 72}
}

func (g *Game) status() string {
	p := g.Profile
	return fmt.Sprintf("Rank %d (%d/%d)   Gold %d   Supplies %d   Points %d",
		p.Rank, p.XP, p.NextRankXP(), p.Gold, p.Supplies, p.Points)
}

func (g *Game) showTown() {
	m := &Menu{Heading: Title, Lines: []string{g.status()}}
	items := []Button{
		{Label: textExplore, Do: g.showAreas},
		{Label: textSupplies, Do: g.showShop},
		{Label: textTraining, Do: g.showTraining},
		{Label: textOptions, Do: g.showOptions},
	}
	items[0].Area = column(0, 130)
	items[1].Area = column(1, 130)
	items[2].Area = Rect{170, 298, 146, 72} // the third row holds two
	items[3].Area = Rect{324, 298, 146, 72}
	if g.options.CanQuit {
		items = append(items, Button{Label: textQuit, Area: column(3, 130), Do: func() { g.quit = true }})
	}
	m.Buttons = items
	g.Screen = m
}

func (g *Game) showAreas() {
	m := &Menu{Heading: textExplore, Lines: []string{g.status()}, back: g.showTown}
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
			Area:     Rect{60, 130 + int32(i)*84, 520, 72},
			Disabled: g.Profile.Rank < a.Rank || g.Profile.Supplies < a.Supplies,
			Do:       func() { g.startRun(a) },
		})
	}
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: column(0, 392), Do: g.showTown})
	g.Screen = m
}

func (g *Game) showShop() {
	m := &Menu{
		Heading: textSupplies,
		Lines:   []string{g.status(), "Areas cost supplies to enter."},
		back:    g.showTown,
	}
	m.Buttons = []Button{
		{
			Label:    fmt.Sprintf("Buy 1 - %d gold", supplyPrice),
			Area:     column(0, 190),
			Disabled: g.Profile.Gold < supplyPrice,
			Do: func() {
				g.Profile.Gold -= supplyPrice
				g.Profile.Supplies++
				g.save()
				g.showShop()
			},
		},
		{Label: textBack, Area: column(1, 190), Do: g.showTown},
	}
	g.Screen = m
}

func (g *Game) showOptions() {
	attack, sound := "tap", "on"
	if g.Profile.AutoAttack {
		attack = "auto"
	}
	if g.Profile.Muted {
		sound = "off"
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
	m := &Menu{Heading: textOptions, back: g.showTown}
	m.Buttons = []Button{
		{Label: "Attack: " + attack, Area: column(0, 130), Do: toggle(&g.Profile.AutoAttack)},
		{Label: "Sound: " + sound, Area: column(1, 130), Do: toggle(&g.Profile.Muted)},
		{Label: textBack, Area: column(2, 130), Do: g.showTown},
	}
	g.Screen = m
}
