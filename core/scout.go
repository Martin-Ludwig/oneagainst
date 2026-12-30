package core

import (
	"fmt"
	"slices"
	"time"
)

// Every area has a task for scouts. Each fight against its boss completes a step,
// won or lost, and so does a scout hired for gold. A finished task brings a booster
// pack, which the player knows as a lunch tin.

// ScoutPrice is what a scout costs who completes one step in a.
func ScoutPrice(a Area) int {
	return a.Gold * scoutPriceFactor
}

// Scouted is how many steps of its task are done in a, out of ScoutSteps.
func (p *Profile) Scouted(a Area) int {
	return p.Scouts[a.ID]
}

// Scoutable reports whether there is something to find in the area.
func (a Area) Scoutable() bool { return GemOf(a.ID) != nil }

// FirstTin reports whether the first victory in the area brings a pack at once, so that
// everybody sees what can be found there on the way through the story. The very first area
// shows how the task of the scouts goes.
func (a Area) FirstTin() bool { return a.ID != Areas[0].ID }

// canHire reports whether a scout is of use in a and the player can pay.
func (g *Game) canHire(a Area) bool {
	return g.Profile.MayEnter(a) && g.Profile.Gold >= ScoutPrice(a)
}

// hire pays for a step and goes on with back, past the pack if that was the
// last step.
func (g *Game) hire(a Area, back func()) {
	g.Profile.Gold -= ScoutPrice(a)
	if done := g.scout(a); done < ScoutSteps {
		g.tell(fmt.Sprintf(textScoutBack, done, ScoutSteps))
	}
	g.save()
	g.openPack(back)
}

// scout completes a step of the task in a and packs a booster after the last. It
// returns how many steps are done now. The task goes on when all skills are
// found, because a pack always holds material.
func (g *Game) scout(a Area) int {
	p := &g.Profile
	p.Scouts[a.ID]++
	done := p.Scouts[a.ID]
	if done >= ScoutSteps {
		delete(p.Scouts, a.ID)
		p.Pack, p.Loot = g.fillPack(a.ID), a.ID
	}
	return done
}

// Rare reports whether s comes from the boss of its area and never from a pack.
func (s *Skill) Rare() bool {
	return slices.Contains(rareSkills, s.ID)
}

// lots is how many lots a skill has when a pack is filled, none if it is in no pack.
func (p *Profile) lots(s *Skill, l lore) int {
	n := packLots[s.Kind()]
	switch {
	case s.Rare() || given[s.ID] != "" || s.ChestSkill() || !s.ready(l):
		return 0
	case slices.Contains(defaultLoadout[:], s.ID) || slices.Contains(starterSkills, s.ID):
		return starterLot
	case !p.Owns(s.ID):
		return n * newFactor
	}
	return n
}

// fillPack draws skills of a set that the player can use. They may be doubles, even
// of each other.
func (g *Game) fillPack(set string) []string {
	var pack []string
	l := g.Profile.lore()
	for range skillsPerPack {
		all := 0
		for _, s := range Skills {
			if s.Set == set {
				all += g.Profile.lots(s, l)
			}
		}
		if all == 0 {
			break
		}
		lot := g.rng.IntN(all)
		for _, s := range Skills {
			if s.Set != set {
				continue
			}
			if lot -= g.Profile.lots(s, l); lot < 0 {
				pack = append(pack, s.ID)
				break
			}
		}
	}
	return pack
}

// hunted is the rare skill that the boss of a still has for the player, if any.
func (p *Profile) hunted(a Area) *Skill {
	l := p.lore()
	for _, id := range rareSkills {
		if s := SkillByID(id); s.Set == a.ID && !p.Owns(id) && s.ready(l) {
			return s
		}
	}
	return nil
}

// RareChance is how likely the next victory over the boss of a brings its rare skill,
// in percent, and 0 if it has none for the player.
func (p *Profile) RareChance(a Area) int {
	if p.hunted(a) == nil {
		return 0
	}
	return min((p.Hunts[a.ID]+1)*bossLootStep, 100)
}

// bossLoot counts a victory over the boss of a and returns the rare skill if it
// dropped it. The chance grows with every victory, so nobody waits forever.
func (g *Game) bossLoot(a Area) *Skill {
	p := &g.Profile
	s := p.hunted(a)
	if s == nil {
		return nil
	}
	chance := p.RareChance(a)
	p.Hunts[a.ID]++
	if g.rng.IntN(100) >= chance {
		return nil
	}
	delete(p.Hunts, a.ID)
	p.Skills = append(p.Skills, s.ID)
	return s
}

// addParts adds scrap parts and makes scrap of them as soon as there are enough. It
// returns how much.
func (p *Profile) addParts(n int) (scrap int) {
	p.ScrapParts += n
	scrap = p.ScrapParts / PartsPerScrap
	p.ScrapParts %= PartsPerScrap
	p.Scrap += scrap
	return scrap
}

// Pack is the screen of a booster pack: closed at first, then with everything
// that was in it. It only shows them, they are equipped at the ship or at the smith.
type Pack struct {
	ButtonList
	Set   *Set // where it comes from
	Cards []Card
	Focus int // the card described
	Scrap int
	Raw   int // shards of the gem of the set
	Open  bool
	Age   time.Duration // since it was opened, or shown as long as it is closed
	Line  string        // below the closed one
	Note  string        // what lay under the sandwich, once it was lifted
	Plan  Reveal        // what happens once it is open

	// The scrap parts of the player before and after the pack was opened, and the
	// scrap that was made of them on the way.
	PartsBefore, PartsNow, PartsScrap int

	heard string // the key of the line if it comes only once
	back  func()
	game  *Game
}

// Card is one skill in a pack.
type Card struct {
	*Skill
	Parts int // what a double turned into, 0 for a new skill
}

// openPack shows the pack that waits to be opened, if there is one, and goes on
// with back.
func (g *Game) openPack(back func()) {
	if p := &g.Profile; p.Loot == "" && len(p.Tins) > 0 {
		p.Loot, p.Tins = p.Tins[0], p.Tins[1:]
		p.Pack = g.fillPack(p.Loot)
		g.save()
	}
	if g.Profile.Loot == "" {
		back()
		return
	}
	parts := g.Profile.ScrapParts
	p := &Pack{Set: setByID(g.Profile.Loot), Scrap: scrapPerPack, Raw: rawPerPack, PartsBefore: parts, PartsNow: parts, back: func() { g.openPack(back) }, game: g}
	for _, id := range g.Profile.Pack {
		p.Cards = append(p.Cards, Card{Skill: SkillByID(id)})
	}
	if len(p.Cards) == skillsPerPack { // older games may have kept more or less
		p.heard, p.Line = g.Profile.tinLine(p.Set.ID)
	}
	p.layout()
	g.Screen = p
}

// goHome leads back to town, past a pack that is still closed.
func (g *Game) goHome() {
	g.openPack(g.showTown)
}

func (p *Pack) layout() {
	if !p.Open {
		p.Buttons = []Button{{Label: textOpen, Area: Rect{20, 100, 600, 380}, Do: p.open}}
		return
	}
	early := p.Age < p.Plan.End
	if len(p.Cards) == 0 {
		p.Buttons = []Button{{Label: textContinue, Area: Rect{190, 392, 260, 88}, Disabled: early, Do: p.back}}
		return
	}
	p.Buttons = p.Buttons[:0]
	left := 320 - 106*int32(len(p.Cards))
	for i, c := range p.Cards {
		p.Buttons = append(p.Buttons, Button{Label: c.Name, Area: Rect{left + 212*int32(i) + 2, 72, 208, 184}, Disabled: early, Do: func() {
			p.Focus = i
			p.layout()
			if p.game.Keys {
				p.Selected = len(p.Cards) // on to the way out
			}
		}})
	}
	p.Buttons = append(p.Buttons, Button{Label: textContinue, Area: Rect{464, 0, 176, 72}, Disabled: early, Do: p.back})
	info := p.game.infoButton(p.Cards[p.Focus].Skill)
	info.Disabled = early
	p.Buttons = append(p.Buttons, info)
	if p.game.Profile.has(openAgain) && len(p.Cards) == skillsPerPack && p.Note == "" {
		p.Buttons = append(p.Buttons, Button{Label: TextNote, Area: sandwichArea, Key: KeyX, Disabled: early, Do: p.lift})
	}
}

// State is how far the player has come with one of the skills.
func (p *Pack) State(s *Skill) Known { return p.game.known(s) }

// open gives the player what is in the pack. Until then it stays in the saved
// game.
func (p *Pack) open() {
	profile := &p.game.Profile
	for i := range p.Cards {
		c := &p.Cards[i]
		if !profile.Owns(c.ID) {
			profile.Skills = append(profile.Skills, c.ID)
			continue
		}
		c.Parts = doubleParts + p.game.rng.IntN(doublePartsMost-doubleParts+1)
		p.PartsScrap += profile.addParts(c.Parts)
	}
	p.PartsNow = profile.ScrapParts
	p.Plan = planReveal(p.Cards, p.PartsBefore)
	if p.heard != "" {
		profile.Heard = append(profile.Heard, p.heard)
	}
	profile.gather(profile.Loot)
	profile.Boosters++
	profile.Pack, profile.Loot = nil, ""
	for i := range Worlds {
		profile.award(&Worlds[i]) // for the one about skills
	}
	p.game.save()
	p.Open, p.Age, p.Selected = true, 0, 0
	p.Focus = max(slices.IndexFunc(p.Cards, func(c Card) bool { return c.Parts == 0 }), 0) // a new one first
	p.layout()
}

// Update handles one frame: input first, then time passes.
func (p *Pack) Update(in Input, dt time.Duration) {
	if p.Open && p.Age < p.Plan.End && in.pressed() { // whoever cannot wait sees everything at once
		p.Age = p.Plan.End
		p.layout()
		return
	}
	if in.Back && p.Open {
		p.back()
		return
	}
	p.press(in)
	if in.moved() && p.Selected < len(p.Cards) {
		p.Focus = p.Selected
	}
	p.Age += dt
	p.layout()
}
