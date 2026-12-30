package core

import (
	"fmt"
	"slices"
	"time"
)

// RushRule changes how the bosses in a row have to be fought. The player chooses it, and
// every rule has a best time of its own. The first one changes nothing.
type RushRule struct {
	Key, Name, Text string
	Heals           int  // percent of all HP after every boss
	Perfect         int  // HP for every perfect finish
	Tires           bool // the skill used most rests until the next boss has lost a quarter of its HP, the basic attack never does
}

// Rush is the reward for a world in which nothing is left to do: all its bosses in a row
// with one health bar. The screen before it is also the one after it.
type Rush struct {
	ButtonList
	plain
	World   *World
	Rule    *RushRule
	Bosses  []Area
	Beaten  int
	Time    time.Duration // spent fighting
	Outcome Outcome       // Fighting as long as none is over
	Record  bool          // it was the fastest one
	First   bool          // and the first that was won
	Tip     Advice        // after a defeat
	Trial   bool          // among the prototypes, nothing of it is kept

	hp    int  // for the next boss
	rest  int  // the skill that rests then, 0 for none
	woken bool // somebody in the pocket has already helped the heroes up
	back  func()
	game  *Game
}

// openRush notices when a world is complete. After that its bosses stay ready, even if a
// later release adds something to be found.
func (p *Profile) openRush(w *World) {
	if _, ok := p.Rushes[w.ID]; !ok && p.Completion(w) == 100 {
		p.Rushes[w.ID] = 0
	}
}

// MayRush reports whether the player may fight all bosses of a world in a row.
func (p *Profile) MayRush(w *World) bool {
	_, ok := p.Rushes[w.ID]
	return ok
}

// BestRush is the best time against all bosses of a world under a rule, 0 if there is none.
func (p *Profile) BestRush(w *World, r *RushRule) time.Duration { return p.Rushes[r.keyOf(w)] }

// rivals are the bosses of a world, but nobody from a later act whom the player has not beaten
// or whose finale stands on its own.
func (p *Profile) rivals(w *World) []Area {
	return slices.DeleteFunc(w.places(), func(a Area) bool { return sequelTo(a.ID) != nil && (a.Duel || !p.beaten(a.ID)) })
}

// keyOf is what the best time is saved under. The plain one says as well that the bosses are open.
func (r *RushRule) keyOf(w *World) string {
	if r.Key == "" {
		return w.ID
	}
	return w.ID + "/" + r.Key
}

func (g *Game) showRush(w *World, trial bool, back func()) {
	m := &Rush{World: w, Rule: &RushRules[0], Bosses: g.Profile.rivals(w), Trial: trial, back: back, game: g}
	m.layout()
	m.Selected = 0
	g.Screen = m
}

func (m *Rush) layout() {
	start := textStart
	if m.Outcome != Fighting {
		start = textAgain
	}
	m.Buttons = []Button{
		{Label: start, Area: Rect{328, 388, 252, 84}, Do: m.start},
		{Label: textEquipment, Area: Rect{60, 388, 252, 84}, Key: KeyX, Do: func() {
			m.game.showEquipment(0, func() { m.Tip, m.game.Screen = m.game.still(m.Tip), m })
		}},
		{Label: textBack, Area: Corner, Do: m.back},
	}
	for i := range RushRules {
		rule := &RushRules[i]
		m.Buttons = append(m.Buttons, Button{Label: rule.Name, Area: Rect{16 + 206*int32(i), 76, 196, 72}, Do: func() {
			if m.Rule != rule {
				m.Rule, m.Outcome = rule, Fighting
			}
			m.layout()
			if !m.game.Keys {
				return
			}
			m.Selected = 0
		}})
	}
}

// Update handles one frame of input.
func (m *Rush) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
}

func (m *Rush) start() {
	m.Beaten, m.Time, m.Outcome, m.Record, m.First, m.hp, m.rest, m.woken = 0, 0, Fighting, false, false, 0, 0, false
	m.next()
}

// next begins the fight with the next boss, in its own place and with all it can do there.
func (m *Rush) next() {
	a := m.Bosses[m.Beaten]
	hero := m.game.Profile.hero(m.game.Profile.Loadout)
	hero.MaxHP += (rushLevel - 1) * heroHPPerLevel
	hero.Power += (rushLevel - 1) * heroPowerPerLevel
	if hero.HP = m.hp; m.Beaten == 0 {
		hero.HP = hero.MaxHP
	}
	r := &Run{Area: a, Stage: a.Stages - 1, Level: rushLevel, Hero: hero, game: m.game, venture: m}
	r.open()
	if k := r.pocket(); k != nil && k.is(smallHush) {
		k.Done = m.woken
	}
	if m.rest > 0 {
		c := &r.Hero.Chains[m.rest]
		c.Rests = true
		r.say(fmt.Sprintf(textTired, c.Skill.Name))
	}
}

// foe is the boss of the place, as it is in a run.
func (m *Rush) foe(r *Run) (string, Enemy) {
	return r.Area.Boss.ID, newEnemy(r.Area.Boss, r.Stage, true)
}

func (m *Rush) fell(*Run) time.Duration { return 0 }

func (m *Rush) way(*Run) (stages, stage int) { return len(m.Bosses), m.Beaten + 1 }

// watch wakes the tired skill once the boss has lost a quarter of its HP, and lets a perfect finish heal
// if the rule says so.
func (m *Rush) watch(r *Run) {
	if c := &r.Hero.Chains[m.rest]; c.Rests && 4*r.Enemy.HP <= 3*r.Enemy.MaxHP {
		c.Rests, c.Fired, m.rest = false, firedShown, 0 // the rule of a place may still make it rest
	}
	n := r.Hero.Deeds.Perfects - r.perfects
	if r.perfects = r.Hero.Deeds.Perfects; n > 0 && m.Rule.Perfect > 0 && r.Hero.Alive() {
		r.Hero.change(Hit{HP: n * m.Rule.Perfect, Tick: true})
	}
}

// tired is the skill that was used most, 0 if it was only the basic attack.
func tired(f *Fighter) int {
	most := 0
	for i := 1; i < len(f.Chains); i++ {
		if n := f.Chains[i].uses; n > 0 && (most == 0 || n > f.Chains[most].uses) {
			most = i
		}
	}
	return most
}

// over goes on with the next boss, or ends the row.
func (m *Rush) over(r *Run) {
	m.Time += r.Time
	if k := r.pocket(); k != nil && k.is(smallHush) {
		m.woken = k.Done
	}
	p := &m.game.Profile
	if r.Outcome != Won {
		if m.Tip = (Advice{}); r.Outcome == Lost {
			m.Tip = m.game.advise()
		}
		m.end(Lost)
		return
	}
	m.hp = min(r.Hero.HP+r.Hero.MaxHP*m.Rule.Heals/100, r.Hero.MaxHP)
	if m.Rule.Tires {
		m.rest = tired(&r.Hero)
	}
	if m.Beaten++; m.Beaten < len(m.Bosses) {
		m.next()
		return
	}
	if !m.Trial {
		best := p.BestRush(m.World, m.Rule)
		m.First = best == 0
		if m.Record = m.First || m.Time < best; m.Record {
			p.Rushes[m.Rule.keyOf(m.World)] = m.Time
		}
		if m.First {
			p.Gold += RushGold
		}
	}
	m.end(Won)
}

func (m *Rush) end(o Outcome) {
	m.Outcome = o
	m.layout()
	m.Selected = 0
	m.game.Screen = m
	m.game.save()
}

// Result says how it went, nothing before the first try.
func (m *Rush) Result() string {
	switch {
	case m.Outcome == Lost:
		return fmt.Sprintf(textRushLost, m.Bosses[m.Beaten].Boss.Name)
	case m.Outcome == Won && m.First:
		return fmt.Sprintf(textRushFirst, RushGold)
	case m.Outcome == Won && m.Record:
		return textRushRecord
	case m.Outcome == Won:
		return textRushWon
	}
	return ""
}
