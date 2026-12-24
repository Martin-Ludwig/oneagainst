package core

import (
	"slices"
	"time"
)

// Every area has a task for scouts. Each run won there completes a step, and
// so does a scout hired for gold. A finished task brings a booster pack.

// ScoutPrice is what a scout costs who completes one step in a.
func ScoutPrice(a Area) int {
	return a.Gold * scoutPriceFactor
}

// Scouted is how many steps of its task are done in a, out of ScoutSteps.
func (p *Profile) Scouted(a Area) int {
	return p.Scouts[a.ID]
}

// canHire reports whether a scout is of use in a and the player can pay.
func (g *Game) canHire(a Area) bool {
	return g.Profile.Rank >= a.Rank && g.Profile.Gold >= ScoutPrice(a)
}

// hire pays for a step and goes on with back, past the pack if that was the
// last step.
func (g *Game) hire(a Area, back func()) {
	g.Profile.Gold -= ScoutPrice(a)
	g.scout(a)
	g.save()
	g.openPack(back)
}

// scout completes a step of the task in a and packs a booster after the last. It
// returns how many steps are done now. The task goes on when all skills are
// found, because a pack always holds material.
func (g *Game) scout(a Area) int {
	p := &g.Profile
	if p.Scouts == nil {
		p.Scouts = map[string]int{}
	}
	p.Scouts[a.ID]++
	done := p.Scouts[a.ID]
	if done >= ScoutSteps {
		delete(p.Scouts, a.ID)
		p.Pack, p.Loot = g.fillPack(a.ID), a.ID
	}
	return done
}

// Rare reports whether scouts seldom find s.
func (s *Skill) Rare() bool {
	return slices.Contains(rareSkills, s.ID)
}

// weight is how many lots a skill has when a pack is filled.
func (s *Skill) weight() int {
	if s.Rare() {
		return 1
	}
	return commonWeight
}

// fillPack draws skills of a set that the player does not own yet, the rare
// ones last.
func (g *Game) fillPack(set string) []string {
	var left []*Skill
	lots := 0
	for _, s := range Skills {
		if s.Set == set && !g.Profile.Owns(s.ID) {
			left = append(left, s)
			lots += s.weight()
		}
	}
	var common, rare []string
	for range min(len(left), skillsPerPack) {
		lot, i := g.rng.IntN(lots), 0
		for ; lot >= left[i].weight(); i++ {
			lot -= left[i].weight()
		}
		s := left[i]
		left = slices.Delete(left, i, i+1)
		lots -= s.weight()
		if s.Rare() {
			rare = append(rare, s.ID)
		} else {
			common = append(common, s.ID)
		}
	}
	return append(common, rare...)
}

// Pack is the screen of a booster pack: closed at first, then with everything
// that was in it.
type Pack struct {
	ButtonList
	Set    *Set // where it comes from
	Skills []*Skill
	Scrap  int
	Raw    int // stones of the set
	Open   bool
	Age    time.Duration // since it was opened, or shown as long as it is closed
	back   func()
	game   *Game
}

// openPack shows the pack that waits to be opened, if there is one, and goes on
// with back.
func (g *Game) openPack(back func()) {
	if g.Profile.Loot == "" {
		back()
		return
	}
	p := &Pack{Set: setByID(g.Profile.Loot), Scrap: scrapPerPack, Raw: rawPerPack, back: back, game: g}
	for _, id := range g.Profile.Pack {
		p.Skills = append(p.Skills, SkillByID(id))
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
		p.Buttons = []Button{{Label: textOpen, Area: Rect{190, 90, 260, 390}, Do: p.open}}
		return
	}
	early := p.Age < packShown
	try := Button{Label: textSkills, Area: Rect{50, 392, 260, 88}, Disabled: early, Do: p.equip}
	if len(p.Skills) == 0 {
		try.Label, try.Do = textWorkshop, func() { p.game.showWorkshop(p.back) }
	}
	p.Buttons = []Button{
		try,
		{Label: textContinue, Area: Rect{330, 392, 260, 88}, Disabled: early, Do: p.back},
	}
}

// open gives the player what is in the pack. Until then it stays in the saved
// game.
func (p *Pack) open() {
	profile := &p.game.Profile
	profile.Skills = append(profile.Skills, profile.Pack...)
	profile.gather(profile.Loot)
	profile.Pack, profile.Loot = nil, ""
	for i := range Worlds {
		profile.award(&Worlds[i]) // for the one about skills
	}
	p.game.save()
	p.Open, p.Age, p.Selected = true, 0, 1
	p.layout()
}

// equip leads to the first new skill in the picker.
func (p *Pack) equip() {
	s := p.Skills[0]
	picker := p.game.showPicker(false, p.back)
	picker.choose(slices.Index(slotKinds[:], s.Slot))
	picker.look(s)
}

// Update handles one frame: input first, then time passes.
func (p *Pack) Update(in Input, dt time.Duration) {
	if in.Back && p.Open && p.Age >= packShown {
		p.back()
		return
	}
	p.press(in)
	p.Age += dt
	p.layout()
}
