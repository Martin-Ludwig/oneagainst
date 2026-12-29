package core

import (
	"fmt"
	"slices"
	"time"
)

// Upgrade is what the smith can make of a skill, once and for good: it does something new,
// not the same with higher numbers. Only the player has it, the foes keep the skill as it is.
type Upgrade struct {
	Text     string        // of the better skill
	Cooldown time.Duration // instead of the usual one, 0 if it stays. With charges it is that of each
	Charges  int           // 0 if it has none
	Effects  []Effect      // besides those that it has already
}

func (u *Upgrade) check(s *Skill) error {
	switch {
	case u.Text == "":
		return fmt.Errorf("has no text")
	case s.Slot == Auto || len(s.Stages) != 1:
		return fmt.Errorf("only a skill of one stage that is no basic attack can have one")
	case u.Cooldown < 0 || u.Charges < 0 || u.Charges == 1:
		return fmt.Errorf("has the wrong numbers")
	case u.Charges > 0 && u.Cooldown == 0 && s.Cooldown == 0:
		return fmt.Errorf("charges need a cooldown")
	case u.Cooldown == 0 && u.Charges == 0 && len(u.Effects) == 0:
		return fmt.Errorf("changes nothing")
	case len(u.Effects) == 0:
		return nil
	}
	return checkEffects(u.Effects, false)
}

// upgraded is s as the smith makes it.
func (s *Skill) upgraded() *Skill {
	c, u := *s, s.Upgrade
	c.Text, c.Charges, c.Upgraded = u.Text, u.Charges, true
	if u.Cooldown > 0 {
		c.Cooldown = u.Cooldown
	}
	c.Stages = slices.Clone(s.Stages)
	c.Stages[0].Effects = slices.Concat(s.Stages[0].Effects, u.Effects)
	c.link()
	return &c
}

// Upgraded is s with what the smith has done to it, s itself if that is nothing. It leaves out
// what the player does not know and what was poured, ask View for that.
func (p *Profile) Upgraded(s *Skill) *Skill {
	if s.Upgrade == nil || s.Upgraded || !slices.Contains(p.Upgrades, s.ID) {
		return s
	}
	return s.upgraded()
}

// Rivets reports whether the smith can make skills better.
func (p *Profile) Rivets() bool { return p.has(guideUpgradeAfter) }

// Loose reports whether the smith can make s better now, for whoever can pay.
func (p *Profile) Loose(s *Skill) bool {
	return p.Rivets() && s.Upgrade != nil && p.Imprinted(s) && !slices.Contains(p.Upgrades, s.ID)
}

// upgradeKey is how it is saved in Profile.Heard that the player had a look at an upgrade.
func upgradeKey(s *Skill) string { return "upgrade/" + s.ID }

// NewUpgrade reports whether a skill for the piece in a slot can be made better and the player
// has not looked at that yet.
func (p *Profile) NewUpgrade(slot int) bool {
	return p.Rivets() && slices.ContainsFunc(p.Skills, func(id string) bool {
		s := SkillByID(id)
		return s != nil && s.Upgrade != nil && PieceFor(s) == slot && p.Loose(s) && !slices.Contains(p.Heard, upgradeKey(s))
	})
}

// UpgradePrice is what the smith takes for any skill: gold, scrap and shards of its area.
func UpgradePrice() (gold, scrap, raw int) { return upgradeGold, upgradeScrap, upgradeRaw }

// upgradeNeeds says what is missing to pay for s, nothing if the player can.
func (p *Profile) upgradeNeeds(s *Skill) string {
	switch {
	case p.Gold < upgradeGold:
		return fmt.Sprintf(textNeedGold, upgradeGold)
	case p.Scrap < upgradeScrap:
		return fmt.Sprintf(textNeedScrap, upgradeScrap)
	case p.Raw[s.Set] < upgradeRaw:
		return fmt.Sprintf(TextShardsFrom, setByID(s.Set).Place)
	}
	return ""
}

// upgrade pays for s and makes it better.
func (p *Profile) upgrade(s *Skill) {
	p.Gold -= upgradeGold
	p.Scrap -= upgradeScrap
	p.Raw[s.Set] -= upgradeRaw
	p.Upgrades = append(p.Upgrades, s.ID)
}

// mendUpgrades drops skills that are gone or that the smith can do nothing for any more.
func (p *Profile) mendUpgrades() {
	seen := map[string]bool{}
	p.Upgrades = slices.DeleteFunc(p.Upgrades, func(id string) bool {
		s, again := SkillByID(id), seen[id]
		seen[id] = true
		return again || s == nil || s.Upgrade == nil
	})
}

// Rivet is the screen on which the smith makes a skill better. It shows the skill as it is and
// as it would be, and nothing changes before Upgrade is pressed.
type Rivet struct {
	ButtonList
	Now, Then *Skill
	Done      bool
	Talk      Talk
	skill     *Skill
	back      func()
	game      *Game
}

func (g *Game) showUpgrade(s *Skill, back func()) {
	p := &g.Profile
	better := *p
	better.Upgrades = append(slices.Clone(p.Upgrades), s.ID)
	r := &Rivet{Now: p.View(s), Then: better.View(s), skill: s, back: back, game: g}
	if !slices.ContainsFunc(Skills, func(s *Skill) bool { return slices.Contains(p.Heard, upgradeKey(s)) }) { // he says it once
		r.Talk.say([]string{textLoose}, func() {})
	}
	if key := upgradeKey(s); !slices.Contains(p.Heard, key) {
		p.Heard = append(p.Heard, key)
		g.save()
	}
	r.layout()
	g.Screen = r
}

func (r *Rivet) layout() {
	p := &r.game.Profile
	b := Button{Label: TextUpgrade, Area: Rect{180, 380, 280, 96}, Do: func() {
		p.upgrade(r.skill)
		r.Done, r.Selected = true, 1
		r.game.save()
		r.Talk.say([]string{textTight}, func() {})
		r.layout()
	}}
	if b.Why = p.upgradeNeeds(r.skill); r.Done {
		b.Why = fmt.Sprintf(textBest, r.skill.Name)
	}
	b.Disabled = b.Why != ""
	r.Buttons = []Button{b, {Label: textBack, Area: Corner, Do: r.back}}
}

// Update handles one frame of input.
func (r *Rivet) Update(in Input, dt time.Duration) {
	if r.Talk.Speaking() {
		r.Talk.listen(in, dt)
		return
	}
	if in.Back {
		r.back()
		return
	}
	r.press(in)
}

// shootUpgrade goes to one of the shots about upgrades: the smith, his two lists, both skills
// before and after, the better ones in the equipment and in the info, and a fight with them.
func (g *Game) shootUpgrade(n int) {
	g.Profile = upTo("")
	p := &g.Profile
	kick, breather := SkillByID("basic_kick"), SkillByID("basic_breather")
	p.Raw["basic"], p.Heard = 9, append(p.Heard, crumbsKey, "hooks")
	if n > 1 && n != 3 { // he has said it already
		p.Heard = append(p.Heard, upgradeKey(kick))
	}
	if n > 4 {
		p.Upgrades = []string{kick.ID, breather.ID}
	}
	switch n {
	case 0:
		g.showSmith(PieceFor(kick), func() {})
	case 1:
		g.showSmith(PieceFor(kick), func() {})
		g.Screen.(*Equipment).skills()
	case 2:
		p.Skills = append(p.Skills, "basic_recovery")
		p.Imprints[Pieces[PieceFor(breather)].ID] = append(p.Imprints[Pieces[PieceFor(breather)].ID], "basic_recovery")
		p.Loadout[PieceFor(breather)] = "basic_blood"
		g.showSmith(PieceFor(breather), func() {})
		e := g.Screen.(*Equipment)
		e.skills()
		m := g.Screen.(*SkillList)
		m.Focus = breather
		m.layout()
	case 3:
		g.showUpgrade(kick, func() {})
	case 4:
		g.showUpgrade(breather, func() {})
	case 5:
		g.showEquipment(PieceFor(kick), func() {})
	case 6:
		g.showInfo(kick, func() {})
	case 7, 8: // too poor, and done
		if p.Upgrades = nil; n == 7 {
			p.Raw["basic"] = 1
		}
		g.showUpgrade(kick, func() {})
		r := g.Screen.(*Rivet)
		if n == 8 {
			r.Buttons[0].Do()
			r.Talk = Talk{}
		}
	default: // one charge fills up and the foe is steady, or none is left
		g.startRun(areaByID("cooling"))
		r := g.Screen.(*Run)
		r.Night, r.Shake, r.Hero.Safe = nil, Shake{}, true
		r.probe(time.Second)
		c := &r.Hero.Chains[PieceFor(kick)]
		if c.Filling = c.Rest() * 2 / 3; n == 9 {
			r.Enemy.steady = steadyTime
		} else {
			c.Filling, c.Cooldown = c.Rest(), c.Rest()/3
		}
		r.layout()
	}
}
