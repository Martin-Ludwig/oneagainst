package core

// Button is something on screen that can be tapped or selected.
type Button struct {
	Label    string
	Area     Rect
	Disabled bool
	Do       func()
}

// ButtonList is the set of buttons of a screen, one of them selected.
type ButtonList struct {
	Buttons  []Button
	Selected int
}

// press applies in to the list and runs the button that was activated.
func (l *ButtonList) press(in Input) {
	if in.Tap != nil {
		for i, b := range l.Buttons {
			if b.Area.Contains(*in.Tap) {
				l.Selected = i
				l.activate()
				return
			}
		}
		return
	}
	if in.Prev && l.Selected > 0 {
		l.Selected--
	}
	if in.Next && l.Selected < len(l.Buttons)-1 {
		l.Selected++
	}
	if in.Confirm {
		l.activate()
	}
}

func (l *ButtonList) activate() {
	if l.Selected < len(l.Buttons) && !l.Buttons[l.Selected].Disabled {
		l.Buttons[l.Selected].Do()
	}
}
