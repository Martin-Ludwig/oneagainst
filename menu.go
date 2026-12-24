package main

import rl "github.com/gen2brain/raylib-go/raylib"

// Menu is the title screen with a list of choices.
type Menu struct {
	items    []string
	selected int
}

func NewMenu() *Menu {
	return &Menu{items: []string{"Fight", "Quit"}}
}

func (m *Menu) Update(g *Game) {
	if Pressed(ActionUp) && m.selected > 0 {
		m.selected--
	}
	if Pressed(ActionDown) && m.selected < len(m.items)-1 {
		m.selected++
	}
	if Pressed(ActionConfirm) {
		switch m.items[m.selected] {
		case "Fight":
			g.SetScreen(NewBattle())
		case "Quit":
			g.Quit()
		}
	}
}

func (m *Menu) Draw() {
	rl.DrawText("ONE AGAINST", 200, 120, 40, rl.DarkGray)
	for i, item := range m.items {
		color := rl.Gray
		if i == m.selected {
			color = rl.Maroon
			item = "> " + item
		}
		rl.DrawText(item, 260, int32(220+i*40), 30, color)
	}
}
