package core

import (
	"fmt"
	"maps"
	"slices"
	"time"
)

// Loadout is the ids of the five skills the hero fights with, one for each
// piece of equipment.
type Loadout [5]string

// Piece is something the hero wears. It brings a small trait, and one of the
// skills imprinted into it.
type Piece struct {
	ID    string
	Kind  string // of the skills it takes
	Hers  bool   // it belongs to the partner of the hero
	Name  string
	Text  string // what the trait does, with a %d for the amount
	Trait Effect // always at work, the smith makes it stronger
}

// trait is what the piece does after the smith improved it and raised it so many times.
func (p *Piece) trait(level, tier int) Effect {
	e := p.Trait
	more := level*improveStep + tier*tierStep
	if e.Amount < 0 {
		more = -more
	}
	e.Amount += more
	return e
}

// amount is the number of the trait without its sign.
func (p *Piece) amount(level, tier int) int {
	n := p.trait(level, tier).Amount
	return max(n, -n)
}

// Describe says what the trait does at a level and a tier.
func (p *Piece) Describe(level, tier int) string {
	return fmt.Sprintf(p.Text, p.amount(level, tier))
}

// Level is how many times the piece in a slot was improved.
func (p *Profile) Level(slot int) int { return p.Levels[Pieces[slot].ID] }

// ImprovePrice is what the smith takes for the next level of the piece in a slot, or for
// the next tier after the last one. It is not ok if the piece is as good as it gets.
func (p *Profile) ImprovePrice(slot int) (price Improvement, ok bool) {
	level := p.Level(slot)
	if p.Raises(slot) {
		return tiers[p.Tier(slot)+1].Price, true
	}
	if level >= len(Improvements) {
		return Improvement{}, false
	}
	return Improvements[level], true
}

// Improvement is the price of a level and what the smith says about the work.
type Improvement struct {
	Gold, Scrap int
	Crumbs      int // Star Crumbs, only for a tier
	Talk        string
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
	return p.Owns(s.ID) && s.ready(p.lore()) && !p.Imprinted(s) && p.Scrap >= scrap && p.Raw[s.Set] >= raw
}

// NewSkill reports whether there is a skill for the piece in a slot that the player could
// unlock now and has not looked at yet.
func (p *Profile) NewSkill(slot int) bool {
	return slices.ContainsFunc(p.Skills, func(id string) bool {
		s := SkillByID(id)
		return s != nil && PieceFor(s) == slot && p.canImprint(s) && !slices.Contains(p.Looked, id)
	})
}

// NewSkills reports whether there is one for any piece.
func (p *Profile) NewSkills() bool {
	for i := range Pieces {
		if p.NewSkill(i) {
			return true
		}
	}
	return false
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
	for _, id := range slices.Concat(slices.Collect(maps.Values(p.Imprints))...) { // some moved from the armor to the shoes
		if s := SkillByID(id); s != nil {
			if piece := Pieces[PieceFor(s)].ID; !slices.Contains(p.Imprints[piece], id) {
				p.Imprints[piece] = append(p.Imprints[piece], id)
			}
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

	l := p.lore() // a skill that waits is not lost, but its piece needs another one
	p.Loadout = p.Loadout.sorted(func(id string) bool { s := SkillByID(id); return s.ready(l) && p.Imprinted(s) })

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
// traits and its gems, and with the effects that are known.
func (p *Profile) hero(l Loadout) Fighter {
	f := newHero(l)
	for i := range f.Chains {
		f.Chains[i].Skill = p.Upgraded(f.Chains[i].Skill)
	}
	f.know(p.lore())
	for i := range f.Chains {
		f.Chains[i].Skill = p.poured(f.Chains[i].Skill)
	}
	f.Duo = p.Duo()
	f.Tireless = true
	for i := range f.Chains {
		f.Chains[i].Gem = p.GemIn(i)
		f.Traits = append(f.Traits, Pieces[i].trait(p.Level(i), p.Tier(i)))
	}
	return f
}

// Equipment is the screen that shows the five pieces, each with its skill and
// its gem. The skills can be changed everywhere, the gems only at the smith.
type Equipment struct {
	ButtonList
	Slot  int      // the one described
	Smith bool     // is here and can improve the pieces
	Raise *Raising // while a piece gets its frame
	back  func()
	game  *Game
}

func (g *Game) showEquipment(slot int, back func()) {
	e := &Equipment{back: back, game: g}
	for i, piece := range Pieces {
		e.Buttons = append(e.Buttons, Button{Label: piece.Name, Area: pieceSlot(i), Key: Key(places[i] + 1), Do: func() {
			switch { // a second press goes on
			case e.Slot != i:
			case !e.Smith:
				e.skills()
				return
			case g.Keys:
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
	if e.Hooks() && !slices.Contains(g.Profile.Heard, "hooks") {
		g.Profile.Heard = append(g.Profile.Heard, "hooks")
		g.save()
		g.tell(textHooks)
	}
}

// showSmith is the equipment with the smith at hand.
func (g *Game) showSmith(slot int, back func()) {
	g.showEquipment(slot, back)
	e := g.Screen.(*Equipment)
	e.Smith = true
	e.layout()
	if p := &g.Profile; p.Called() {
		p.Heard = append(p.Heard, crumbsKey)
		g.save()
		g.tell(textFirstCrumbs)
	}
}

// layout adds the buttons for the chosen piece.
func (e *Equipment) layout() {
	e.Buttons = e.Buttons[:e.Skills]
	gems := e.Smith && e.game.Profile.HasGems()
	skill, gem := actionArea, Rect{}
	if e.Smith {
		if gems { // three buttons
			skill, gem = Rect{454, 334, 180, 72}, Rect{454, 407, 180, 72}
		}
		e.Buttons = append(e.Buttons, e.improvement())
	}
	e.Buttons = append(e.Buttons, Button{Label: textSkill, Area: skill, Do: e.skills})
	if gems {
		label := TextAddGem
		if e.game.Profile.GemIn(e.Slot) != nil {
			label = textGem
		}
		e.Buttons = append(e.Buttons, Button{Label: label, Area: gem, Do: e.gems})
	}
	if e.Hooks() {
		e.Buttons = append(e.Buttons, Button{Label: TextLoadouts, Area: Rect{0, 74, 76, 74}, Do: func() {
			e.game.showRack(0, e.again)
		}})
	}
	if !e.Smith && e.game.Profile.Pours() {
		e.Buttons = append(e.Buttons, Button{Label: TextMould, Area: Rect{0, 187, 76, 74}, Do: func() {
			e.game.showMould(e.again)
		}})
	}
	if !e.Smith && e.game.Profile.Riding() != nil {
		e.Buttons = append(e.Buttons, Button{Label: TextPocket, Area: Rect{454, 268, 180, 110}, Do: func() {
			e.game.showPockets(e.again)
		}})
	}
	info := e.game.infoButton(SkillByID(e.Loadout()[e.Slot]))
	info.Area, info.Key = Rect{6, 344, 72, 72}, NoKey // on the picture of the skill, the keys are the pieces
	e.Buttons = append(e.Buttons, Button{Label: textBack, Area: Corner, Do: e.back}, info)
}

// Hooks reports whether there is a button for the loadouts. The smith has no use for it.
func (e *Equipment) Hooks() bool { return !e.Smith && e.game.Profile.Presetting() }

// pieceSlot is the place of a piece on the screen. They lie in the same order as
// the buttons of a fight, behind the weapon.
func pieceSlot(i int) Rect {
	return Rect{78 + 112*int32(PlaceOf(i)), 4, 112, 250}
}

// Loadout is the one shown.
func (e *Equipment) Loadout() *Loadout {
	return &e.game.Profile.Loadout
}

// again shows the same piece after the player was elsewhere.
func (e *Equipment) again() {
	if e.Smith {
		e.game.showSmith(e.Slot, e.back)
		return
	}
	e.game.showEquipment(e.Slot, e.back)
}

// improvement is the button of the smith.
func (e *Equipment) improvement() Button {
	p, name := &e.game.Profile, Pieces[e.Slot].Name
	b := Button{Label: TextImprove, Area: Rect{454, 256, 180, 77}}
	price, ok := p.ImprovePrice(e.Slot)
	switch {
	case !ok:
		b.Disabled, b.Why = true, fmt.Sprintf(textBest, name)
	case p.Gold < price.Gold:
		b.Disabled, b.Why = true, fmt.Sprintf(textNeedGold, price.Gold)
	case p.Scrap < price.Scrap:
		b.Disabled, b.Why = true, fmt.Sprintf(textNeedScrap, price.Scrap)
	case p.Crumbs < price.Crumbs:
		b.Disabled, b.Why = true, fmt.Sprintf(textNeedCrumbs, price.Crumbs)
	}
	raises := p.Raises(e.Slot)
	if raises {
		b.Label = TextRaise
	}
	b.Do = func() {
		p.Gold -= price.Gold
		p.Scrap -= price.Scrap
		p.Crumbs -= price.Crumbs
		if raises {
			e.raise()
			return
		}
		p.Levels[Pieces[e.Slot].ID]++
		e.game.save()
		e.game.tell(TextSmith + ": " + price.Talk) // the piece itself shows what it can do now
	}
	return b
}

func (e *Equipment) skills() {
	e.game.showSkills(SkillByID(e.Loadout()[e.Slot]), e.again)
	if e.Smith {
		m := e.game.Screen.(*SkillList)
		m.Smith = true
		m.layout()
	}
}

func (e *Equipment) gems() { e.game.showGems(e.Slot, e.again) }

// Update handles one frame of input.
func (e *Equipment) Update(in Input, dt time.Duration) {
	if e.Raise != nil {
		if e.Raise.Age += dt; e.Raise.Age >= RaiseShown || in.pressed() || in.Back {
			e.raised()
		}
		return
	}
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
