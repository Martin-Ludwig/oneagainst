package core

import (
	"fmt"
	"slices"
	"time"
)

// Part is something the ship has lost. The boss of an area has it until it is
// beaten for the first time.
type Part struct {
	Key     string // also names its picture
	Area    string // the id of the area where it is
	Name    string
	Clue    string // what it tells about the crash
	Speaker string // who says the line when it is found
	Line    string
	Log     string // what the ship writes down about its boss, for whoever reads on
}

// bossKey is the challenge to beat the boss, the first one of every area.
const bossKey = "boss"

// finaleDone is the challenge that is reached when the ship can leave.
const finaleDone = "dawn/" + bossKey

// PartOf is the part to be found in an area, nil if there is none.
func PartOf(area string) *Part {
	for i := range Parts {
		if Parts[i].Area == area {
			return &Parts[i]
		}
	}
	return nil
}

// PartByKey returns the part with a key, nil if there is none.
func PartByKey(key string) *Part {
	for i := range Parts {
		if Parts[i].Key == key {
			return &Parts[i]
		}
	}
	return nil
}

// Has reports whether the player has found the part. Nothing is saved for it,
// because the challenge says the same.
func (p *Profile) Has(part *Part) bool {
	return p.beaten(part.Area)
}

// PartsFound is how many parts of the ship are back.
func (p *Profile) PartsFound() int {
	n := 0
	for i := range Parts {
		if p.Has(&Parts[i]) {
			n++
		}
	}
	return n
}

// Aim is what the player is after in the whole game.
func (p *Profile) Aim() string {
	switch {
	case slices.Contains(p.Challenges, finaleDone):
		return textFlies
	case p.PartsFound() == len(Parts):
		return textRoof
	}
	return fmt.Sprintf(textFindParts, len(Parts))
}

// PartCount says how many parts are back, like "2 of 6 parts".
func (p *Profile) PartCount() string {
	return fmt.Sprintf(textPartCount, p.PartsFound(), len(Parts))
}

// Place is the area where the part is.
func (p *Part) Place() Area {
	return Areas[slices.IndexFunc(Areas, func(a Area) bool { return a.ID == p.Area })]
}

// Whereabouts says who has the part as long as it is missing.
func (p *Part) Whereabouts() string {
	a := p.Place()
	return fmt.Sprintf(textHasPart, a.Boss.Name, a.Set.Place)
}

// Ship is the screen that shows all parts and describes one of them. The hero
// lives here, so this is also where the equipment is.
type Ship struct {
	ButtonList
	Heading string
	Focus   *Part
	game    *Game
	back    func()
}

// showShip shows the parts and goes on with back.
func (g *Game) showShip(back func()) {
	s := &Ship{Heading: textShip, Focus: &Parts[0], game: g, back: back}
	for i := range Parts {
		part, x, y := &Parts[i], int32(i%3), int32(i/3)
		s.Buttons = append(s.Buttons, Button{
			Label: part.Name, Area: Rect{16 + 206*x, 72 + 130*y, 196, 122}, Do: func() { s.choose(part) },
		})
	}
	s.Buttons = append(s.Buttons,
		Button{Label: textEquipment, Area: Rect{434, 336, 190, 136}, Do: func() {
			g.showEquipment(false, 0, func() {
				g.showShip(back)
				g.Screen.(*Ship).Selected = len(Parts)
			})
		}},
		Button{Label: textBack, Area: Corner, Do: back},
	)
	g.Screen = s
}

// choose describes a part. Whoever presses the same one again learns what there
// is to do about it.
func (s *Ship) choose(part *Part) {
	if s.Focus == part {
		note := part.Whereabouts()
		if s.game.Profile.Has(part) {
			note = fmt.Sprintf(textPartBack, part.Name)
		}
		s.game.tell(note)
	}
	s.Focus = part
}

// Update handles one frame of input.
func (s *Ship) Update(in Input, _ time.Duration) {
	if in.Back {
		s.back()
		return
	}
	s.press(in)
	if in.moved() && s.Selected < len(Parts) {
		s.Focus = &Parts[s.Selected]
	}
}

// Discovery is the scene after a boss was beaten for the first time: the part, what
// it tells and what the boss has to say.
type Discovery struct {
	ButtonList
	Part *Part
	Age  time.Duration
	back func()
}

// showFound shows the scene of a part and goes on with back.
func (g *Game) showFound(part *Part, back func()) {
	f := &Discovery{Part: part, back: back}
	f.layout()
	g.Screen = f
}

func (f *Discovery) layout() {
	f.Buttons = []Button{{
		Label: textContinue, Area: Rect{452, 388, 184, 88},
		Disabled: f.Age < continueAfter, Do: f.back,
	}}
}

// Update handles one frame: input first, then time passes.
func (f *Discovery) Update(in Input, dt time.Duration) {
	if in.Back && f.Age >= continueAfter {
		f.back()
		return
	}
	f.press(in)
	f.Age += dt
	f.layout()
}
