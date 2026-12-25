package core

import (
	"fmt"
	"slices"
	"time"
)

// Gem is a stone that adds a little to the skill it is set in. Every area has
// its own, and its set gives the gem its id.
type Gem struct {
	*Set
	Stone  string // its name
	Text   string // what it does, with a %d for the amount
	Effect Effect // of the gem in the attack, elsewhere it works twice as much
}

// GemOf is the gem of a set, nil if it has none.
func GemOf(set string) *Gem {
	i := slices.IndexFunc(Gems, func(g Gem) bool { return g.ID == set })
	if i < 0 {
		return nil
	}
	return &Gems[i]
}

// power is what the gem does in a slot of the loadout and how long it rests
// then. The attack in the first slot strikes all the time, so a gem works
// there more often but only half as much.
func (g *Gem) power(slot int) (Effect, time.Duration) {
	e := g.Effect
	if slot == 0 {
		return e, gemRestWeapon
	}
	e.Amount *= 2
	return e, gemRestOther
}

// Describe says what the gem does in a slot.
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

// hero returns the hero with a loadout and the gems the player has set.
func (p *Profile) hero(l Loadout) Fighter {
	f := newHero(l)
	for i := range f.Chains {
		f.Chains[i].Gem = p.GemIn(l[i])
	}
	return f
}

// Open reports whether a skill has a socket for a gem.
func (p *Profile) Open(skill string) bool {
	_, open := p.Sockets[skill]
	return open
}

// GemIn is the gem set in a skill, nil if there is none.
func (p *Profile) GemIn(skill string) *Gem {
	return GemOf(p.Sockets[skill])
}

// Spare is how many cut gems of a kind can be set: all but those in the skills
// of the loadout.
func (p *Profile) Spare(gem *Gem) int {
	n := p.Gems[gem.ID]
	for _, id := range p.Loadout {
		if p.GemIn(id) == gem {
			n--
		}
	}
	return n
}

// set puts a spare gem into a skill. If all of them sit in skills that are not
// equipped, one of those gives it away.
func (p *Profile) set(gem *Gem, skill string) {
	used := 0
	for _, id := range p.Sockets {
		if id == gem.ID {
			used++
		}
	}
	if used >= p.Gems[gem.ID] {
		for id := range p.Sockets {
			if p.GemIn(id) == gem && !slices.Contains(p.Loadout[:], id) {
				p.Sockets[id] = ""
				break
			}
		}
	}
	p.Sockets[skill] = gem.ID
}

// gather adds the material of a booster pack from a set.
func (p *Profile) gather(set string) {
	p.Scrap += scrapPerPack
	p.Raw[set] += rawPerPack
}

// Step is what the player can do next in the workshop with a skill and a gem.
type Step int

const (
	OpenSocket Step = iota
	CutGem
	SetGem
	RemoveGem
)

// Workshop is the screen for gems: the skills of the loadout on top, below them
// the gems, and one button for the next step.
type Workshop struct {
	ButtonList
	Slot  int  // of the skill chosen
	Focus *Gem // the one described
	game  *Game
	back  func()
}

// FirstGem is the button of the first gem. The skills come before it.
const FirstGem = len(slotKinds)

// StepButton is the button that does the next step.
func (w *Workshop) StepButton() int { return FirstGem + len(Gems) }

func (g *Game) showWorkshop(back func()) {
	w := &Workshop{Focus: &Gems[0], game: g, back: back}
	w.choose(0)
	g.Screen = w
}

// Skill is the one chosen.
func (w *Workshop) Skill() *Skill {
	return SkillByID(w.game.Profile.Loadout[w.Slot])
}

// choose turns to a slot and to the gem in its skill.
func (w *Workshop) choose(slot int) {
	w.Slot = slot
	if gem := w.game.Profile.GemIn(w.Skill().ID); gem != nil {
		w.Focus = gem
	}
	w.layout()
}

// Step is what comes next for the chosen skill and gem.
func (w *Workshop) Step() Step {
	p, id := &w.game.Profile, w.Skill().ID
	switch {
	case !p.Open(id):
		return OpenSocket
	case p.GemIn(id) == w.Focus:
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
	p, id := &w.game.Profile, w.Skill().ID
	switch w.Step() {
	case OpenSocket:
		p.Scrap -= SocketPrice
		p.Sockets[id] = ""
	case CutGem:
		p.Raw[w.Focus.ID] -= CutPrice
		p.Gems[w.Focus.ID]++
	case SetGem:
		p.set(w.Focus, id)
	case RemoveGem:
		p.Sockets[id] = ""
	}
	w.game.save()
	w.layout()
}

func (w *Workshop) layout() {
	w.Buttons = w.Buttons[:0]
	for i, kind := range slotKinds {
		w.Buttons = append(w.Buttons, Button{Label: kind, Area: ringSlot(i), Do: func() { w.choose(i) }})
	}
	w.Skills = len(w.Buttons)
	x := int32(0)
	for i := range Gems { // a long name needs more room; the scrap lies next to them
		gem := &Gems[i]
		width := 54 + 7*int32(len(gem.Stone))
		w.Buttons = append(w.Buttons, Button{Label: gem.Stone, Area: Rect{x, 256, width, 118}, Do: func() {
			w.Focus = gem
			w.layout()
		}})
		x += width
	}
	w.Buttons = append(w.Buttons,
		Button{Label: stepNames[w.Step()], Area: Rect{454, 384, 180, 92}, Disabled: !w.affordable(), Do: w.do},
		Button{Label: textBack, Area: corner, Do: w.back},
	)
}

// Update handles one frame of input.
func (w *Workshop) Update(in Input, _ time.Duration) {
	if in.Back {
		w.back()
		return
	}
	w.press(in)
}
