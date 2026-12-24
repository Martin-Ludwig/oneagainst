package core

// ButtonID says what a button does.
type ButtonID int

const (
	ButtonFight ButtonID = iota
	ButtonQuit
	ButtonAttack
	ButtonMenu
	ButtonContinue
)

// Button is something on screen that can be tapped or selected.
type Button struct {
	ID    ButtonID
	Label string
	Area  Rect
}

// ButtonList is the set of buttons of a screen, one of them selected.
type ButtonList struct {
	Buttons  []Button
	Selected int
}

// press applies in to the list and returns the button that was activated.
func (l *ButtonList) press(in Input) (ButtonID, bool) {
	if in.Tap != nil {
		for i, b := range l.Buttons {
			if b.Area.Contains(*in.Tap) {
				l.Selected = i
				return b.ID, true
			}
		}
		return 0, false
	}
	if in.Prev && l.Selected > 0 {
		l.Selected--
	}
	if in.Next && l.Selected < len(l.Buttons)-1 {
		l.Selected++
	}
	if in.Confirm && len(l.Buttons) > 0 {
		return l.Buttons[l.Selected].ID, true
	}
	return 0, false
}
