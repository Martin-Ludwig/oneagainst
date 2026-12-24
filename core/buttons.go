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
	Skills   int // so many of the first buttons are skills with their own keys
}

// setSkills makes the skills of hero the first buttons and drops all others.
// They are named after their next move and always stay in the same place.
func (l *ButtonList) setSkills(hero, foe *Fighter) {
	l.Buttons = l.Buttons[:0]
	add := func(name string, do func()) {
		l.Buttons = append(l.Buttons, Button{Label: name, Area: skillSlot(len(l.Buttons)), Do: do})
	}
	for i := range hero.Chains {
		add(hero.Chains[i].Next().Name, func() { hero.press(i, foe) })
	}
	if hero.Instant != nil {
		add(hero.Instant.Move.Name, func() { hero.useInstant(foe) })
	}
	l.Skills = len(l.Buttons)
}

// skillSlot is the fixed place of the i-th of four buttons at the bottom, two
// for each thumb.
func skillSlot(i int) Rect {
	return Rect{[...]int32{0, 148, 344, 492}[i], 330, 148, 150}
}

// corner is where every screen is left.
var corner = Rect{0, 0, 72, 72}

// press applies in to the list and runs the button that was activated.
func (l *ButtonList) press(in Input) {
	if in.Skill > 0 && in.Skill <= l.Skills {
		l.Buttons[in.Skill-1].Do()
		return
	}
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
