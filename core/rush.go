package core

import (
	"fmt"
	"time"
)

// Rush is the reward for a world in which nothing is left to do: all its bosses in a row
// with one health bar. The screen before it is also the one after it.
type Rush struct {
	ButtonList
	World   *World
	Bosses  []Area
	Beaten  int
	Time    time.Duration // spent fighting
	Outcome Outcome       // Fighting as long as none is over
	Record  bool          // it was the fastest one
	First   bool          // and the first that was won
	Trial   bool          // among the prototypes, nothing of it is kept

	hp   int // for the next boss
	back func()
	game *Game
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

// BestRush is the best time against all bosses of a world, 0 if there is none.
func (p *Profile) BestRush(w *World) time.Duration { return p.Rushes[w.ID] }

func (g *Game) showRush(w *World, trial bool, back func()) {
	m := &Rush{World: w, Bosses: w.places(), Trial: trial, back: back, game: g}
	m.layout()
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
			m.game.showEquipment(false, 0, func() { m.game.Screen = m })
		}},
		{Label: textBack, Area: Corner, Do: m.back},
	}
	m.Selected = 0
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
	m.Beaten, m.Time, m.Outcome, m.Record, m.First, m.hp = 0, 0, Fighting, false, false, 0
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
	r := &Run{Area: a, Stage: a.Stages - 1, Level: rushLevel, Hero: hero, game: m.game, rush: m}
	r.open()
}

// after is called when one of the fights is over.
func (m *Rush) after(r *Run) {
	m.Time += r.Time
	p := &m.game.Profile
	if r.Outcome != Won {
		m.end(Lost)
		return
	}
	m.hp = min(r.Hero.HP+r.Hero.MaxHP*RushHeals/100, r.Hero.MaxHP)
	if m.Beaten++; m.Beaten < len(m.Bosses) {
		m.next()
		return
	}
	if !m.Trial {
		best := p.BestRush(m.World)
		m.First = best == 0
		if m.Record = m.First || m.Time < best; m.Record {
			p.Rushes[m.World.ID] = m.Time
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

// Way is how many fights there are in a row, and which one this is.
func (r *Run) Way() (stages, stage int) {
	if r.rush != nil {
		return len(r.rush.Bosses), r.rush.Beaten + 1
	}
	return r.Area.Stages, r.Stage
}
