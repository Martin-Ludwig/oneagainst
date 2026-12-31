package core

// Button is something on screen that can be tapped or selected.
type Button struct {
	Label    string
	Area     Rect
	Disabled bool
	Why      string // it is disabled, told to whoever presses it anyway
	Key      Key    // triggers it from anywhere on the screen
	Passed   bool   // the d-pad goes on to the next one
	Do       func()
}

// ButtonList is the set of buttons of a screen, one of them selected.
type ButtonList struct {
	Buttons  []Button
	Selected int
	Skills   int    // so many of the first buttons belong to the four skills
	refused  string // why the last press did nothing
}

// setSkills makes the skills of hero the first buttons and drops all others. The basic
// attack is not among them, because it goes on by itself.
// They are named after their next move and always stay in the same place.
func (l *ButtonList) setSkills(hero, foe *Fighter) {
	l.Buttons = l.Buttons[:0]
	for i := 1; i < len(hero.Chains); i++ {
		at := hero.Place(i)
		b := Button{Label: hero.Chains[i].Next().Name, Area: skillSlot(at), Key: Key(at + 1), Do: func() { hero.press(i, foe) }}
		if hero.InVain(i, foe) { // not disabled, because every button finishes the running move
			b.Why = TextFoeSteady
		}
		l.Buttons = append(l.Buttons, b)
	}
	l.Skills = len(l.Buttons)
}

// places are where the skills of the pieces stand, counted from the left, two for each
// thumb. The basic attack has no place among them.
var places = [len(Pieces)]int{-1, 2, 1, 3, 0}

// PlaceOf is the place of a piece on every screen that shows all of them side by side,
// the weapon first.
func PlaceOf(slot int) int { return places[slot] + 1 }

// Place is where the button of the i-th skill stands, counted from the left.
func (f *Fighter) Place(i int) int {
	if f.Mirrored {
		return len(places) - 2 - places[i]
	}
	return places[i]
}

// skillSlot is the fixed place of the i-th of four buttons at the bottom, two
// for each thumb.
func skillSlot(i int) Rect {
	return Rect{[...]int32{0, 138, 380, 502}[i], 330, [...]int32{138, 122, 122, 138}[i], 150}
}

// clockArea is the clock of the basic attack, between the thumbs.
var clockArea = Rect{260, 330, 120, 150}

// Corner is where every screen is left.
var Corner = Rect{0, 0, 72, 72}

// PauseCorner is where a fight is paused.
var PauseCorner = Rect{568, 0, 72, 72}

// press applies in to the list and runs the button that was activated.
func (l *ButtonList) press(in Input) {
	if in.Key != NoKey {
		for _, b := range l.Buttons {
			if b.Key == in.Key {
				l.do(b)
				return
			}
		}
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
	l.move(in)
	if in.Confirm {
		l.activate()
	}
}

// move selects the closest button in the direction of in and reports whether
// there is one.
func (l *ButtonList) move(in Input) bool {
	if !in.moved() || l.Selected >= len(l.Buttons) {
		return false
	}
	from, best, least := l.Buttons[l.Selected].Area, -1, int32(0)
	for i, b := range l.Buttons {
		if way, ok := in.distance(from, b.Area); ok && i != l.Selected && !b.Passed && (best < 0 || way < least) {
			best, least = i, way
		}
	}
	if best < 0 {
		return false
	}
	l.Selected = best
	return true
}

// distance is how far b is from a in the direction of in. It is not ok if b lies
// somewhere else. What is straight ahead counts as closer.
func (in Input) distance(a, b Rect) (way int32, ok bool) {
	if in.Up || in.Down { // the same as left and right, with the screen turned
		a, b = Rect{a.Y, a.X, a.H, a.W}, Rect{b.Y, b.X, b.H, b.W}
	}
	if in.Left || in.Up {
		a, b = b, a
	}
	const overlap = 8 // that much two neighbors may overlap
	ahead := b.X - (a.X + a.W)
	if ahead < -overlap {
		return 0, false
	}
	aside := max(a.Y-(b.Y+b.H), b.Y-(a.Y+a.H), 0)
	offset := (a.Y + a.H/2) - (b.Y + b.H/2)
	return 10*max(ahead, 0) + 30*aside + max(offset, -offset), true
}

func (l *ButtonList) activate() {
	if l.Selected < len(l.Buttons) {
		l.do(l.Buttons[l.Selected])
	}
}

func (l *ButtonList) do(b Button) {
	if b.Disabled {
		l.refused = b.Why
		return
	}
	b.Do()
}

// refusal is why the last press did nothing, once.
func (l *ButtonList) refusal() string {
	why := l.refused
	l.refused = ""
	return why
}

// follow describes the cell that somebody has walked to with keys: focus is what is described,
// and whoever reads wants that before choosing. It reports whether that has changed.
func follow[T comparable](l *ButtonList, in Input, cells []T, focus *T) bool {
	if !in.moved() || l.Selected >= len(cells) || cells[l.Selected] == *focus {
		return false
	}
	*focus = cells[l.Selected]
	return true
}
