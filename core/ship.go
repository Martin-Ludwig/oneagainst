package core

import (
	"fmt"
	"slices"
	"time"
)

// Part is something the ship has lost, or something else that was taken away. The boss of an area has it until it is
// beaten for the first time.
type Part struct {
	Key     string // also names its picture
	Area    string // the id of the area where it is
	Name    string
	Clue    string // what it tells about the crash
	Speaker string // who says the line when it is found
	Line    string
	Talk    []string // the whole conversation with whoever had it, instead of the line
	Log     string   // what the ship writes down about its boss, for whoever reads on
	Before  Scene    // what is told before anybody looks at it, maybe nothing
}

// bossKey is the challenge to beat the boss, the first one of every area.
const bossKey = "boss"

// parts are those that lie in a world.
func (w *World) parts() []*Part {
	var all []*Part
	for i := range finds {
		if slices.ContainsFunc(w.Areas, func(a Area) bool { return a.ID == finds[i].Area }) {
			all = append(all, &finds[i])
		}
	}
	return all
}

// parts are those of a world that the story has come to.
func (p *Profile) parts(w *World) []*Part {
	return slices.DeleteFunc(w.parts(), func(part *Part) bool { return !p.reached(part.Place()) })
}

// PartOf is the part to be found in an area, nil if there is none.
func PartOf(area string) *Part {
	for i := range finds {
		if finds[i].Area == area {
			return &finds[i]
		}
	}
	return nil
}

// PartByKey returns the part with a key, nil if there is none.
func PartByKey(key string) *Part {
	for i := range finds {
		if finds[i].Key == key {
			return &finds[i]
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
	if step := p.home(); step != nil {
		return step.Aim
	}
	w := p.Here()
	missing := 0
	for _, part := range p.parts(w) {
		missing += one(!p.Has(part))
	}
	if s := p.sequel(); s != nil && p.Ahead() == nil {
		switch {
		case !p.reached(s.area()):
			return fmt.Sprintf(textRankOpens, s.area().Rank, s.area().Place)
		case p.beaten(s.Area) && s.Wish != "" && !p.granted(s.Area):
			return s.Wish
		case p.beaten(s.Area):
			return s.Done
		case s.Search != "" && !p.saw(s.area().Midway.Scene):
			return s.Search
		case s.Found != "":
			return s.Found
		}
		return s.Aim
	}
	switch ahead := p.Ahead(); {
	case p.shutAhead(w) != nil:
		return fmt.Sprintf(textRankOpens, ahead.Rank, ahead.Name)
	case p.won(w) && ahead != nil:
		return ahead.Aims.Fly
	case p.won(w) && (missing == 0 || w.Finale.Set != nil):
		return w.Aims.Done
	case missing == 1 && w.Aims.Last != "":
		return w.Aims.Last
	case missing > 0 && missing <= len(w.Aims.Each):
		return w.Aims.Each[len(w.Aims.Each)-missing]
	case missing > 0:
		return w.Aims.Find
	case w.Finale.Set == nil && w.Ending.Key != "":
		return w.Aims.Find
	case w.Finale.Set == nil:
		return TextMoreToCome
	}
	return w.Aims.Fight
}

// Serving is the number on the board of a world that counts its cases, 0 if it has none.
// It goes up when a find is back and the quest about it is done as well.
func (p *Profile) Serving(w *World) int {
	n := w.Serving
	for _, q := range w.Host {
		if n > 0 && p.beaten(q.Area) && slices.Contains(p.Told, q.Key) {
			n++
		}
	}
	return n
}

// Complete reports whether PartCount has nothing left to count.
func (p *Profile) Complete() bool {
	return p.Here() == &Worlds[0] && p.PartsFound() >= len(Worlds[0].parts())
}

// PartCount says how many parts are back, like "2 of 6 parts". In the first world only
// those count that it takes to fly at all.
func (p *Profile) PartCount() string {
	if w := p.Here(); w.Serving > 0 {
		return fmt.Sprintf(textServing, p.Serving(w))
	}
	all := shipParts
	if p.Here() == &Worlds[0] {
		all = len(Worlds[0].parts())
	}
	return fmt.Sprintf(textPartCount, p.PartsFound(), all)
}

// Place is the area where the part is.
func (p *Part) Place() Area { return areaByID(p.Area) }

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
	World   *World  // whose parts are on this page
	Parts   []*Part // their buttons come first
	Focus   *Part
	game    *Game
	back    func()
}

// showShip shows the parts of the world the player came to last and goes on with back.
func (g *Game) showShip(back func()) { g.showParts(g.Profile.Here(), back) }

func (g *Game) showParts(w *World, back func()) {
	s := &Ship{Heading: textShip, World: w, Parts: g.Profile.parts(w), game: g, back: back}
	s.Focus = s.Parts[0]
	for i, part := range s.Parts {
		x, y := int32(i%3), int32(i/3)
		s.Buttons = append(s.Buttons, Button{
			Label: part.Name, Area: Rect{16 + 206*x, 72 + 130*y, 196, 122}, Do: func() { s.choose(part) },
		})
	}
	s.Buttons = append(s.Buttons,
		Button{Label: textEquipment, Area: Rect{434, 336, 190, 136}, Do: func() {
			g.showEquipment(0, func() {
				g.showParts(w, back)
				g.Screen.(*Ship).Selected = len(s.Parts)
			})
		}},
		Button{Label: textBack, Area: Corner, Do: back},
	)
	if p := &g.Profile; w == p.Here() && p.Gone() && len(w.parts()) <= 3 { // there is room for it
		s.Buttons = append(s.Buttons, Button{Label: TextBowl, Area: BowlArea, Do: g.warm})
	}
	s.Buttons = append(s.Buttons, g.worldButton(w, func(other *World) { g.showParts(other, back) })...)
	g.Screen = s
}

// worldButton is the name of a world in the headline, which leads to the next one. There
// is none until the player has been in two.
func (g *Game) worldButton(w *World, show func(*World)) []Button {
	all := g.Profile.worlds()
	if len(all) < 2 {
		return nil
	}
	i := slices.Index(all, w)
	turn := func(by int) func() { return func() { show(all[(i+by+len(all))%len(all)]) } }
	return []Button{
		{Label: textOtherWorld, Area: worldArea, Key: KeyR, Do: turn(1)},
		{Label: textOtherWorld, Key: KeyL, Passed: true, Do: turn(-1)},
	}
}

// BowlArea is where the second bowl stands while somebody is gone.
var BowlArea = Rect{16, 202, 196, 122}

// worldArea is where the name of a world stands.
var worldArea = Rect{76, 0, 236, 72}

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
	if in.moved() && s.Selected < len(s.Parts) {
		s.Focus = s.Parts[s.Selected]
	}
}

// Discovery is the scene after a boss was beaten for the first time: the part, what
// it tells and what the boss has to say.
type Discovery struct {
	ButtonList
	Part *Part
	Age  time.Duration
	Talk Talk // with whoever had it, after the part itself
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
		Disabled: f.Age < continueAfter, Do: f.speak,
	}}
}

// speak lets the one who had the part say something, and then it goes on.
func (f *Discovery) speak() {
	lines := f.Part.Talk
	if len(lines) == 0 {
		lines = []string{f.Part.Speaker + ": " + f.Part.Line}
	}
	f.Talk.say(lines, f.back)
}

// Update handles one frame: input first, then time passes.
func (f *Discovery) Update(in Input, dt time.Duration) {
	if f.Talk.Speaking() {
		f.Talk.listen(in, dt)
		return
	}
	if in.Back && f.Age >= continueAfter {
		f.back()
		return
	}
	f.press(in)
	f.Age += dt
	f.layout()
}
