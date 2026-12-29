package core

import (
	"fmt"
	"slices"
	"time"
)

// Mould holds the follow-up of one skill for another one. There is only one. From leaves
// nothing behind as long as it is in there, and what Into would leave behind sleeps. The two
// are keys of skills, both empty if the mould is.
type Mould struct {
	From string `json:"from,omitempty"`
	Into string `json:"into,omitempty"`
}

// Pours reports whether the player has a mould.
func (p *Profile) Pours() bool { return p.has(guideMouldAfter) }

// springs reports whether what s leaves behind can be poured into another skill.
func (p *Profile) springs(s *Skill) bool {
	l := p.lore()
	return p.Owns(s.ID) && s.ready(l) && s.under(l).Stages[0].Follow != nil
}

// holds reports whether something can be poured into s.
func (p *Profile) holds(s *Skill) bool {
	return p.Owns(s.ID) && s.ready(p.lore()) && s.Energy() < 0 && s.Lasting == nil && len(s.Stages) == 1
}

// mendMould empties the mould if a skill in it is gone or has changed too much.
func (p *Profile) mendMould() {
	from, into := SkillByID(p.Mould.From), SkillByID(p.Mould.Into)
	if from == nil || into == nil || from == into || !p.springs(from) || !p.holds(into) {
		p.Mould = Mould{}
	}
}

// poured is s with what the mould changes about it, s itself if that is nothing. s knows
// only what the player knows.
func (p *Profile) poured(s *Skill) *Skill {
	if p.Mould.From == "" || s.ID != p.Mould.From && s.ID != p.Mould.Into {
		return s
	}
	c := *s
	c.Stages = slices.Clone(s.Stages)
	m := &c.Stages[0]
	if s.ID == p.Mould.From {
		m.Follow, m.Lent = nil, SkillByID(p.Mould.Into)
	} else {
		from := SkillByID(p.Mould.From)
		m.Follow, m.Pours, m.From = p.pours(from), max(from.Cooldown, pourRest), from
	}
	c.link()
	return &c
}

// pours is what from leaves behind once it was poured, and its text says how often.
func (p *Profile) pours(from *Skill) *Follow {
	f := *from.under(p.lore()).Stages[0].Follow
	f.Text += fmt.Sprintf(textPourRests, paced(max(from.Cooldown, pourRest), heroPace).Round(time.Second).Seconds())
	return &f
}

// leaves reports whether m would leave something behind now. What was poured into it does so
// only every now and then.
func (f *Fighter) leaves(m *Move) bool {
	return m.Follow != nil && (m.Pours == 0 || f.Poured == 0)
}

// Caster is the screen with the mould. Its two halves open a list each, and nothing changes
// before Pour is pressed.
type Caster struct {
	ButtonList
	From, Into *Skill // chosen so far, nil if there is none
	back       func()
	game       *Game
}

func (g *Game) showMould(back func()) {
	p := &g.Profile
	c := &Caster{From: SkillByID(p.Mould.From), Into: SkillByID(p.Mould.Into), back: back, game: g}
	c.layout()
	g.Screen = c
}

// Poured reports whether the mould holds just what is shown.
func (c *Caster) Poured() bool {
	return c.From != nil && c.Into != nil && c.game.Profile.Mould == Mould{c.From.ID, c.Into.ID}
}

// Text is what happens, or what the player has to do first.
func (c *Caster) Text() string {
	switch {
	case c.From == nil:
		return textChooseFrom
	case c.Into == nil:
		return textChooseInto
	}
	return fmt.Sprintf(textPours, c.Into.Name, c.game.Profile.pours(c.From).Says())
}

func (c *Caster) layout() {
	p, g := &c.game.Profile, c.game
	c.Buttons = append(c.Buttons[:0],
		Button{Label: textPourFrom, Area: Rect{116, 72, 192, 220}, Do: func() { c.choose(false) }},
		Button{Label: textPourInto, Area: Rect{332, 72, 192, 220}, Disabled: c.From == nil, Why: textChooseFrom, Do: func() { c.choose(true) }},
		Button{Label: textTakeItOut, Area: Rect{112, 388, 200, 84}, Disabled: p.Mould == Mould{}, Why: textMouldEmpty, Do: func() {
			p.Mould = Mould{}
			g.save()
			g.tell(textTookOut)
			c.From, c.Into, c.Selected = nil, nil, 0
			c.layout()
		}},
	)
	pour := Button{Label: textPour, Area: Rect{328, 388, 200, 84}, Do: func() {
		p.Mould = Mould{c.From.ID, c.Into.ID}
		g.save()
		g.tell(fmt.Sprintf(textPoured, c.From.Name, c.Into.Name))
		c.layout()
	}}
	switch {
	case c.From == nil || c.Into == nil:
		pour.Disabled, pour.Why = true, c.Text()
	case c.Poured():
		pour.Disabled, pour.Why = true, textIsPoured
	}
	c.Buttons = append(c.Buttons, pour, Button{Label: textBack, Area: Corner, Do: c.back})
}

// choose opens the list for one half.
func (c *Caster) choose(into bool) {
	p := &c.game.Profile
	list := &Moulds{Into: into, game: c.game}
	now := c.From
	if into {
		now = c.Into
	}
	for _, s := range Skills {
		if into && s != c.From && p.holds(s) || !into && p.springs(s) {
			list.skills = append(list.skills, s)
		}
	}
	list.back = func() { c.game.Screen = c }
	list.pick = func(s *Skill) {
		c.Selected = 1
		if into {
			c.Into, c.Selected = s, 3
		} else if c.From = s; c.Into == s {
			c.Into = nil
		} else if c.Into != nil {
			c.Selected = 3
		}
		c.layout()
		c.game.Screen = c
	}
	if len(list.skills) == 0 {
		c.game.tell(textNothingToPour)
		return
	}
	i := max(slices.Index(list.skills, now), 0)
	list.Page, list.Focus = i/cellsPerPage, list.skills[i]
	list.layout()
	list.Selected = i % cellsPerPage
	c.game.Screen = list
}

// Update handles one frame of input.
func (c *Caster) Update(in Input, _ time.Duration) {
	if in.Back {
		c.back()
		return
	}
	c.press(in)
}

// Moulds is the list of skills for one half of the mould. Choosing one only describes it, a
// button of its own takes it.
type Moulds struct {
	ButtonList
	Into  bool // for the right half
	Page  int
	Cells []*Skill // on the page, their buttons come first
	Focus *Skill   // the one described

	skills []*Skill
	pick   func(*Skill)
	back   func()
	game   *Game
}

// Pages is the number of pages to look through.
func (m *Moulds) Pages() int { return pagesFor(len(m.skills)) }

// Title says what to choose.
func (m *Moulds) Title() string {
	if m.Into {
		return textChooseInto
	}
	return textChooseFrom
}

// Plain is what the described skill is without the mould.
func (m *Moulds) Plain() *Skill { return m.game.Profile.Upgraded(m.Focus).under(m.game.Profile.lore()) }

func (m *Moulds) layout() {
	first := m.Page * cellsPerPage
	m.Cells = m.skills[first:min(first+cellsPerPage, len(m.skills))]
	m.Buttons = m.Buttons[:0]
	for i, s := range m.Cells {
		m.Buttons = append(m.Buttons, Button{Label: s.Name, Area: cellArea(i), Do: func() {
			if m.Focus == s {
				m.pick(s)
				return
			}
			m.Focus = s
			m.layout()
			if m.game.Keys {
				m.Selected = len(m.Cells)
			}
		}})
	}
	m.Buttons = append(m.Buttons, Button{Label: textChoose, Area: actionArea, Do: func() { m.pick(m.Focus) }})
	m.Buttons = append(m.Buttons, pageButtons(m.Pages(), func(by int) {
		m.Page = (m.Page + by + m.Pages()) % m.Pages()
		m.Focus, m.Selected = m.skills[m.Page*cellsPerPage], 0
		m.layout()
	})...)
	m.Buttons = append(m.Buttons, Button{Label: textBack, Area: Corner, Do: m.back})
}

// Update handles one frame of input.
func (m *Moulds) Update(in Input, _ time.Duration) {
	if in.Back {
		m.back()
		return
	}
	m.press(in)
	if in.moved() && m.Selected < len(m.Cells) && m.Focus != m.Cells[m.Selected] {
		m.Focus = m.Cells[m.Selected]
		m.layout()
	}
}
