package core

// Menu is the title screen with a list of choices.
type Menu struct {
	ButtonList
}

func newMenu(o Options) *Menu {
	m := &Menu{}
	m.Buttons = []Button{{ID: ButtonFight, Label: "Fight", Area: Rect{190, 210, 260, 72}}}
	if o.CanQuit {
		m.Buttons = append(m.Buttons, Button{ID: ButtonQuit, Label: "Quit", Area: Rect{190, 302, 260, 72}})
	}
	return m
}

// Update handles one frame of input.
func (m *Menu) Update(g *Game, in Input) {
	id, ok := m.press(in)
	if !ok {
		return
	}
	switch id {
	case ButtonFight:
		g.Screen = newBattle()
	case ButtonQuit:
		g.quit = true
	}
}
