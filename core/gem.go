package core

import (
	"fmt"
	"slices"
	"time"
)

// Gem is a stone in a piece of equipment that adds a little to the skill there.
// Every area has its own, and its set gives the gem its id.
type Gem struct {
	*Set
	Stone  string // its name
	Text   string // what it does, with a %d for the amount
	Effect Effect // of the gem in the weapon, elsewhere it works twice as much
}

// GemOf is the gem of a set, nil if it has none.
func GemOf(set string) *Gem {
	i := slices.IndexFunc(Gems, func(g Gem) bool { return g.ID == set })
	if i < 0 {
		return nil
	}
	return &Gems[i]
}

// power is what the gem does in a piece of equipment and how long it rests
// then. The weapon in the first slot strikes all the time, so a gem works
// there more often but only half as much.
func (g *Gem) power(slot int) (Effect, time.Duration) {
	e := g.Effect
	if slot == 0 {
		return e, gemRestWeapon
	}
	e.Amount *= 2
	return e, gemRestOther
}

// Describe says what the gem does in the piece of a slot.
func (g *Gem) Describe(slot int) string {
	e, rest := g.power(slot)
	return fmt.Sprintf(g.Text, e.Amount) + fmt.Sprintf(", every %d seconds", int(rest.Seconds()))
}

// sparkle lets the gem of skill i work after a move, if it does not rest.
func (f *Fighter) sparkle(i int, foe *Fighter, missed bool) {
	c := &f.Chains[i]
	if c.Gem == nil || c.gemRest > 0 {
		return
	}
	e, rest := c.Gem.power(i)
	if e.aims() && (missed || !foe.Alive()) {
		return // it waits for a hit
	}
	c.gemRest, c.Sparkled = rest, firedShown
	f.do(todo{Effect: e, passive: true}, foe)
}

// Open reports whether the piece in a slot has a socket for a gem.
func (p *Profile) Open(slot int) bool {
	_, open := p.Sockets[Pieces[slot].ID]
	return open
}

// GemIn is the gem in the piece of a slot, nil if there is none.
func (p *Profile) GemIn(slot int) *Gem {
	return GemOf(p.Sockets[Pieces[slot].ID])
}

// set puts a gem into the piece of a slot, or takes it out if it is nil.
func (p *Profile) set(gem *Gem, slot int) {
	id := ""
	if gem != nil {
		id = gem.ID
	}
	p.Sockets[Pieces[slot].ID] = id
}

// Spare is how many cut gems of a kind can be set: all that are in no piece.
func (p *Profile) Spare(gem *Gem) int {
	n := p.Gems[gem.ID]
	for i := range Pieces {
		if p.GemIn(i) == gem {
			n--
		}
	}
	return n
}

// gather adds the material of a booster pack from a set.
func (p *Profile) gather(set string) {
	p.Scrap += scrapPerPack
	p.Raw[set] += rawPerPack
}

// Step is what the player can do next in the workshop with a piece and a gem.
type Step int

const (
	OpenSocket Step = iota
	CutGem
	SetGem
	RemoveGem
)

// Workshop is the screen for gems: the equipment on top, below it the gems, and one button for the next step.
type Workshop struct {
	ButtonList
	Slot  int  // of the piece chosen
	Focus *Gem // the one described
	game  *Game
	back  func()
}

// FirstGem is the button of the first gem. The equipment comes before it.
const FirstGem = len(Pieces)

// StepButton is the button that does the next step.
func (w *Workshop) StepButton() int { return FirstGem + len(Gems) }

func (g *Game) showWorkshop(back func()) {
	w := &Workshop{Focus: &Gems[0], game: g, back: back}
	w.choose(0)
	g.Screen = w
}

// choose turns to a slot and to the gem in its piece.
func (w *Workshop) choose(slot int) {
	w.Slot = slot
	if gem := w.game.Profile.GemIn(w.Slot); gem != nil {
		w.Focus = gem
	}
	w.layout()
}

// Step is what comes next for the chosen piece and gem.
func (w *Workshop) Step() Step {
	p := &w.game.Profile
	switch {
	case !p.Open(w.Slot):
		return OpenSocket
	case p.GemIn(w.Slot) == w.Focus:
		return RemoveGem
	case p.Spare(w.Focus) > 0:
		return SetGem
	}
	return CutGem
}

// affordable reports whether there is enough material for the next step.
func (w *Workshop) affordable() bool {
	switch w.Step() {
	case OpenSocket:
		return w.game.Profile.Scrap >= SocketPrice
	case CutGem:
		return w.game.Profile.Raw[w.Focus.ID] >= CutPrice
	}
	return true
}

func (w *Workshop) do() {
	p := &w.game.Profile
	switch w.Step() {
	case OpenSocket:
		p.Scrap -= SocketPrice
		p.set(nil, w.Slot)
	case CutGem:
		p.Raw[w.Focus.ID] -= CutPrice
		p.Gems[w.Focus.ID]++
	case SetGem:
		p.set(w.Focus, w.Slot)
	case RemoveGem:
		p.set(nil, w.Slot)
	}
	w.game.save()
	w.layout()
}

func (w *Workshop) layout() {
	w.Buttons = w.Buttons[:0]
	for i, piece := range Pieces {
		w.Buttons = append(w.Buttons, Button{Label: piece.Name, Area: pieceSlot(i), Key: Key(i + 1), Do: func() {
			w.choose(i)
			w.Selected = i
		}})
	}
	w.Skills = len(w.Buttons)
	x := int32(0)
	for i := range Gems { // a long name needs more room
		gem := &Gems[i]
		width := 54 + 7*int32(len(gem.Stone))
		w.Buttons = append(w.Buttons, Button{Label: gem.Stone, Area: Rect{x, 256, width, 118}, Do: func() {
			w.Focus = gem
			w.layout()
			if b := w.StepButton(); w.game.Keys && !w.Buttons[b].Disabled {
				w.Selected = b // so that the next press does it
			}
		}})
		x += width
	}
	w.Buttons = append(w.Buttons,
		Button{Label: stepNames[w.Step()], Area: Rect{454, 384, 180, 92}, Disabled: !w.affordable(), Do: w.do},
		Button{Label: textBack, Area: Corner, Do: w.back},
	)
}

// Update handles one frame of input.
func (w *Workshop) Update(in Input, _ time.Duration) {
	if in.Back {
		w.back()
		return
	}
	w.press(in)
	// Whoever walks along the gems with keys sees every one described.
	if i := w.Selected - FirstGem; in.moved() && i >= 0 && i < len(Gems) {
		w.Focus = &Gems[i]
		w.layout()
	}
}
