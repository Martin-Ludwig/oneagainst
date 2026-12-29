package core

import (
	"fmt"
	"slices"
	"strings"
	"time"
)

// Gem is a stone in a piece of equipment that adds a little to the skill there.
// Every area has its own, and its set gives the gem its id.
type Gem struct {
	*Set
	After  string // the area whose boss has to be beaten before, empty if it is not there yet
	Quest  string // the trader sells a cut one after this quest, empty if nobody does
	Price  int    // in favours
	Stone  string // its name
	Talk   string // what the trader says about it
	Text   string // what it does, with a %d for the amount if that matters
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
	text := g.Text
	if strings.Contains(text, "%d") {
		text = fmt.Sprintf(text, e.Amount)
	}
	return heroic(fmt.Sprintf("%s, every %d seconds", text, int(rest.Seconds())))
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
	c.gemRest, c.Sparkled = f.takes(rest), firedShown
	t := f.todo(e)
	t.passive = true
	f.do(t, foe)
}

// Open reports whether the piece in a slot has a socket for a gem.
func (p *Profile) Open(slot int) bool {
	_, open := p.Sockets[Pieces[slot].ID]
	return open
}

// GemIn is the gem at work in the piece of a slot, nil if there is none. One that the
// player got before gems were unlocked stays there and waits.
func (p *Profile) GemIn(slot int) *Gem {
	if gem := GemOf(p.Sockets[Pieces[slot].ID]); gem != nil && p.Unlocked(gem) {
		return gem
	}
	return nil
}

// Unlocked reports whether the player can use a gem.
func (p *Profile) Unlocked(gem *Gem) bool {
	return gem.After != "" && p.beaten(gem.After) || slices.Contains(p.Bought, gem.ID)
}

// ForSale is the cut gem that the trader offers, nil if there is none. Every one is there
// only once, more have to be made.
func (p *Profile) ForSale() *Gem {
	for i := range Gems {
		if gem := &Gems[i]; gem.Quest != "" && slices.Contains(p.Told, gem.Quest) && !slices.Contains(p.Bought, gem.ID) {
			return gem
		}
	}
	return nil
}

// gems are those the player can use, none until the second act.
func (p *Profile) gems() []*Gem {
	var all []*Gem
	for i := range Gems {
		if p.Unlocked(&Gems[i]) {
			all = append(all, &Gems[i])
		}
	}
	return all
}

// HasGems reports whether there are gems for the player at all.
func (p *Profile) HasGems() bool { return len(p.gems()) > 0 }

// GemFits reports whether the piece in a slot has no gem yet and the player has all it
// takes to put one there.
func (p *Profile) GemFits(slot int) bool {
	return p.GemIn(slot) == nil && slices.ContainsFunc(p.gems(), func(gem *Gem) bool {
		scrap, raw := p.GemPrice(gem, slot)
		return p.Scrap >= scrap && p.Raw[gem.ID] >= raw
	})
}

// RoomForGem is the first slot in the order of the screen that a gem fits into, or -1.
func (p *Profile) RoomForGem() int {
	first := -1
	for slot := range Pieces {
		if p.GemFits(slot) && (first < 0 || PlaceOf(slot) < PlaceOf(first)) {
			first = slot
		}
	}
	return first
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
