package core

import (
	"fmt"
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

// Scoutable reports whether there is something to find in the area.
func (a Area) Scoutable() bool { return GemOf(a.ID) != nil }

// canHire reports whether a scout is of use in a and the player can pay.
func (g *Game) canHire(a Area) bool {
	return g.Profile.Rank >= a.Rank && g.Profile.Gold >= ScoutPrice(a)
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

// fillPack draws skills of a set that the player can use and does not own yet, the
// rare ones last.
func (g *Game) fillPack(set string) []string {
	var left []*Skill
	lots, l := 0, g.Profile.lore()
	for _, s := range Skills {
		if s.Set == set && !g.Profile.Owns(s.ID) && s.ready(l) {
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
// that was in it. New skills can be equipped right here.
type Pack struct {
	ButtonList
	Set    *Set // where it comes from
	Skills []*Skill
	Focus  *Skill // the one described, nil if there are none
	Scrap  int
	Raw    int // shards of the gem of the set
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
	if len(p.Skills) == 0 {
		p.Buttons = []Button{{Label: textContinue, Area: Rect{190, 392, 260, 88}, Disabled: early, Do: p.back}}
		return
	}
	p.Buttons = p.Buttons[:0]
	left := 320 - 106*int32(len(p.Skills))
	for i, s := range p.Skills {
		p.Buttons = append(p.Buttons, Button{Label: s.Name, Area: Rect{left + 212*int32(i) + 2, 76, 208, 208}, Disabled: early, Do: func() {
			p.Focus = s
			p.layout()
			p.next(p.game.Keys)
		}})
	}
	p.Buttons = append(p.Buttons, Button{Label: textContinue, Area: Rect{464, 0, 176, 72}, Disabled: early, Do: p.back})
	if b, ok := p.game.equipButton(p.Focus, false, actionArea, func() {
		p.layout()
		p.Selected = len(p.Skills) // on to the way out
	}); ok {
		b.Disabled = b.Disabled || early
		p.Buttons = append(p.Buttons, b)
	}
	info := p.game.infoButton(p.Focus)
	info.Disabled = early
	p.Buttons = append(p.Buttons, info)
}

// State is how far the player has come with one of the skills.
func (p *Pack) State(s *Skill) Known { return p.game.known(s, false) }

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
	p.Open, p.Age, p.Selected = true, 0, 0
	if len(p.Skills) > 0 {
		p.Focus = p.Skills[0]
	}
	p.layout()
}

// Update handles one frame: input first, then time passes.
func (p *Pack) Update(in Input, dt time.Duration) {
	if in.Back && p.Open && p.Age >= packShown {
		p.back()
		return
	}
	p.press(in)
	if in.moved() && p.Selected < len(p.Skills) {
		p.Focus = p.Skills[p.Selected]
	}
	p.Age += dt
	p.layout()
}
