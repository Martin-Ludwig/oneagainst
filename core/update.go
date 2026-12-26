package core

// UpdateArea is the button for a newer version on the first screen.
var UpdateArea = Rect{8, 36, 168, 76}

// offerUpdate starts a newer version where nothing gets lost: by itself on the title, and
// with a button on the first screen.
func (g *Game) offerUpdate() {
	if g.options.Newer == nil || !g.options.Newer() {
		return
	}
	switch s := g.Screen.(type) {
	case *Opening:
		g.options.Renew()
	case *Menu:
		if s.Kind == Town && s.Buttons[len(s.Buttons)-1].Area != UpdateArea {
			s.Buttons = append(s.Buttons, Button{Label: textUpdate, Area: UpdateArea, Do: g.options.Renew})
		}
	}
}
