package core

import (
	"slices"
	"time"
)

// Loadout is the ids of the four skills the hero fights with, one for each
// piece of equipment.
type Loadout [4]string

// Piece is something the hero wears. It brings a small trait, and one of the
// skills imprinted into it.
type Piece struct {
	ID    string
	Kind  string // of the skills it takes
	Name  string
	Text  string // what the trait does
	Trait Effect // always at work
}

// fits reports whether s can be imprinted into the piece.
func (p *Piece) fits(s *Skill) bool {
	return s.Kind() == p.Kind
}

// PieceFor is the slot of the piece that takes s.
func PieceFor(s *Skill) int {
	return slices.IndexFunc(Pieces[:], func(p Piece) bool { return p.fits(s) })
}

// sorted returns the loadout with every skill in the piece it fits. What is not
// usable gives way to the skill the piece came with. Until 0.15 there were two
// free slots that took everything, there the first one that fits stays.
func (l Loadout) sorted(usable func(id string) bool) Loadout {
	out := defaultLoadout
	for _, id := range slices.Backward(l[:]) {
		if s := SkillByID(id); s != nil && usable(id) {
			out[PieceFor(s)] = id
		}
	}
	return out
}

// Imprinted reports whether a skill is in its piece, ready to be used.
func (p *Profile) Imprinted(s *Skill) bool {
	return slices.Contains(p.Imprints[Pieces[PieceFor(s)].ID], s.ID)
}

// ImprintPrice is the scrap it takes to imprint a skill, and the raw stones of
// its area for a great one.
func ImprintPrice(s *Skill) (scrap, raw int) {
	if s.Kind() == Elite {
		return imprintScrap, imprintRaw
	}
	return imprintScrap, 0
}

func (p *Profile) canImprint(s *Skill) bool {
	scrap, raw := ImprintPrice(s)
	return p.Owns(s.ID) && !p.Imprinted(s) && p.Scrap >= scrap && p.Raw[s.Set] >= raw
}

// imprint pays for a skill and uses it from now on. The piece keeps all others.
func (p *Profile) imprint(s *Skill) {
	scrap, raw := ImprintPrice(s)
	p.Scrap -= scrap
	p.Raw[s.Set] -= raw
	slot := PieceFor(s)
	id := Pieces[slot].ID
	p.Imprints[id] = append(p.Imprints[id], s.ID)
	p.Loadout[slot] = s.ID
}

// mendEquipment sorts imprints, loadouts and sockets. In games from before there
// was equipment every skill found is imprinted for free, and a socket belonged
// to a skill: those in use move to the piece, the others are paid back.
func (p *Profile) mendEquipment() {
	if p.Imprints == nil {
		p.Imprints = map[string][]string{}
		for _, id := range p.Skills {
			piece := Pieces[PieceFor(SkillByID(id))].ID
			p.Imprints[piece] = append(p.Imprints[piece], id)
		}
	}
	for i := range Pieces {
		piece := &Pieces[i]
		ids := slices.DeleteFunc(p.Imprints[piece.ID], func(id string) bool {
			return !p.Owns(id) || !piece.fits(SkillByID(id))
		})
		if !slices.Contains(ids, defaultLoadout[i]) {
			ids = append(ids, defaultLoadout[i])
		}
		p.Imprints[piece.ID] = ids
	}

	if p.Practice == (Loadout{}) {
		p.Practice = p.Loadout
	}
	p.Loadout = p.Loadout.sorted(func(id string) bool { return p.Imprinted(SkillByID(id)) })
	p.Practice = p.Practice.sorted(func(string) bool { return true })

	sockets := map[string]string{}
	for id, gem := range p.Sockets {
		if slices.ContainsFunc(Pieces[:], func(piece Piece) bool { return piece.ID == id }) {
			sockets[id] = gem
		} else if i := slices.Index(p.Loadout[:], id); i >= 0 {
			sockets[Pieces[i].ID] = gem
		} else {
			p.Scrap += SocketPrice
		}
	}
	p.Sockets = sockets
}

// hero returns the hero with a loadout in the equipment of the player: with its
// traits and its gems.
func (p *Profile) hero(l Loadout) Fighter {
	f := newHero(l)
	for i := range f.Chains {
		f.Chains[i].Gem = p.GemIn(i)
		f.Traits = append(f.Traits, Pieces[i].Trait)
	}
	return f
}

// Equipment is the screen that shows the four pieces, each with its skill and
// its gem. Everything the player changes about them starts here.
type Equipment struct {
	ButtonList
	Slot     int  // the one described
	Practice bool // the loadout of the training
	back     func()
	game     *Game
}

func (g *Game) showEquipment(practice bool, slot int, back func()) {
	e := &Equipment{Practice: practice, back: back, game: g}
	for i, piece := range Pieces {
		e.Buttons = append(e.Buttons, Button{Label: piece.Name, Area: pieceSlot(i), Key: Key(i + 1), Do: func() {
			if g.Keys && e.Slot == i { // a second press goes on to its skill
				e.Selected = e.Skills
				return
			}
			e.Slot, e.Selected = i, i
		}})
	}
	e.Skills = len(e.Buttons)
	e.Slot, e.Selected = slot, slot
	e.layout()
	g.Screen = e
}

// layout adds the buttons for the chosen piece.
func (e *Equipment) layout() {
	e.Buttons = append(e.Buttons[:e.Skills], Button{Label: textSkill, Area: actionArea, Do: e.skills})
	if !e.Practice { // the training uses the gems of the runs
		label := textAddGem
		if e.game.Profile.GemIn(e.Slot) != nil {
			label = textGem
		}
		e.Buttons = append(e.Buttons, Button{Label: label, Area: Rect{454, 280, 180, 92}, Do: e.gems})
	}
	e.Buttons = append(e.Buttons, Button{Label: textBack, Area: Corner, Do: e.back})
}

// pieceSlot is the place of a piece on the screen. They lie in the same order as
// the buttons of a fight.
func pieceSlot(i int) Rect {
	return Rect{76 + 141*int32(i), 4, 141, 250}
}

// Loadout is the one shown.
func (e *Equipment) Loadout() *Loadout {
	return e.game.Profile.loadout(e.Practice)
}

func (p *Profile) loadout(practice bool) *Loadout {
	if practice {
		return &p.Practice
	}
	return &p.Loadout
}

// again shows the same piece after the player was elsewhere.
func (e *Equipment) again() { e.game.showEquipment(e.Practice, e.Slot, e.back) }

func (e *Equipment) skills() {
	e.game.showSkills(e.Practice, SkillByID(e.Loadout()[e.Slot]), e.again)
}

func (e *Equipment) gems() { e.game.showGems(e.Slot, e.again) }

// Update handles one frame of input.
func (e *Equipment) Update(in Input, _ time.Duration) {
	if in.Back {
		e.back()
		return
	}
	e.press(in)
	// Whoever walks along the pieces with keys sees every one described.
	if in.moved() && e.Selected < e.Skills {
		e.Slot = e.Selected
	}
	e.layout()
}
