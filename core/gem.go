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
	Talk   string // what the trader says about it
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
