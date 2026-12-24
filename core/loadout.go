package core

import (
	"slices"
	"time"
)

// Loadout is the ids of the four skills the hero fights with.
type Loadout [4]string

// valid reports whether every skill fits its slot and none is there twice.
func (l Loadout) valid() bool {
	for i, id := range l {
		s := SkillByID(id)
		if s == nil || !fits(s, i) || slices.Contains(l[:i], id) {
			return false
		}
	}
	return true
}

// fits reports whether s may be in a slot.
func fits(s *Skill, slot int) bool {
	return slotKinds[slot] == Free || s.Slot == slotKinds[slot]
}

// SideHeal reports whether s is a heal in a free slot. There it heals half as
// much, or whoever takes nothing but heals could not lose.
func SideHeal(s *Skill, slot int) bool {
	return s.Slot == Heal && slotKinds[slot] == Free
}

// Blocked is the slot that a skill cannot leave for another one, or -1. If a
// skill is equipped already, the two trade places, but the first two slots do
// not take everything.
func (l *Loadout) Blocked(slot int, id string) int {
	i := slices.Index(l[:], id)
	if i < 0 || fits(SkillByID(l[slot]), i) {
		return -1
	}
	return i
}

// put equips a skill, if nothing blocks it.
func (l *Loadout) put(slot int, id string) {
	if l.Blocked(slot, id) >= 0 {
		return
	}
	if i := slices.Index(l[:], id); i >= 0 {
		l[i] = l[slot]
	}
	l[slot] = id
}

// Picker is the screen where the player puts a loadout together: the four slots
// on top, below them the skills of one set that fit the chosen slot.
type Picker struct {
	ButtonList
	Slot     int // the one to fill
	Page     int
	Cells    []*Skill // the skills on the page
	Focus    *Skill   // the one described
	Practice bool     // for the training, where the player may use everything

	sets  []*Set
	pages []page
	back  func()
	game  *Game
}

// page is a set, or a part of one that has too many skills for a row.
type page struct {
	set    *Set
	skills []*Skill
}

// perPage is how many skills fit side by side.
const perPage = 7

// FirstCell is the button of the first skill in the grid. The slots and the
// arrows come before it.
const FirstCell = len(slotKinds) + 2

func (g *Game) showPicker(practice bool, back func()) *Picker {
	p := &Picker{Practice: practice, back: back, game: g}
	if practice {
		p.sets = Sets
	} else {
		for _, a := range Areas {
			p.sets = append(p.sets, a.Set)
		}
	}
	p.choose(0)
	g.Screen = p
	return p
}

// Loadout is the one the player works on.
func (p *Picker) Loadout() *Loadout {
	if p.Practice {
		return &p.game.Profile.Practice
	}
	return &p.game.Profile.Loadout
}

// Usable reports whether the player may equip s.
func (p *Picker) Usable(s *Skill) bool {
	return p.Practice || p.game.Profile.Owns(s.ID)
}

// Set is the one shown.
func (p *Picker) Set() *Set {
	return p.pages[p.Page].set
}

// Pages is the number of pages to look through.
func (p *Picker) Pages() int {
	return len(p.pages)
}

// sort puts everything that fits the chosen slot on pages, what is made for the
// slot first.
func (p *Picker) sort() {
	p.pages = p.pages[:0]
	for _, set := range p.sets {
		var all []*Skill
		for _, kind := range [...]string{Free, Heal, Auto} {
			for _, s := range Skills {
				if s.Set == set.ID && s.Slot == kind && fits(s, p.Slot) {
					all = append(all, s)
				}
			}
		}
		parts := (len(all) + perPage - 1) / perPage
		for i := range parts {
			p.pages = append(p.pages, page{set, all[i*len(all)/parts : (i+1)*len(all)/parts]})
		}
	}
}

// choose turns to a slot and to the skill in it.
func (p *Picker) choose(slot int) {
	p.Slot = slot
	p.sort()
	p.look(SkillByID(p.Loadout()[slot]))
}

// look describes s and opens the page it is on.
func (p *Picker) look(s *Skill) {
	p.Focus = s
	p.Page = max(slices.IndexFunc(p.pages, func(g page) bool { return slices.Contains(g.skills, s) }), 0)
	p.layout()
}

func (p *Picker) turn(pages int) {
	p.Page = (p.Page + pages + len(p.pages)) % len(p.pages)
	p.layout()
}

// take describes s and equips it, if the player may.
func (p *Picker) take(s *Skill) {
	p.Focus = s
	if p.Usable(s) {
		p.Loadout().put(p.Slot, s.ID)
		p.game.save()
	}
}

// layout rebuilds the buttons for the chosen slot and page.
func (p *Picker) layout() {
	p.Cells = p.pages[p.Page].skills
	p.Buttons = p.Buttons[:0]
	for i, kind := range slotKinds {
		p.Buttons = append(p.Buttons, Button{Label: kind, Area: Rect{88 + int32(i)*138, 0, 136, 98}, Do: func() { p.choose(i) }})
	}
	p.Skills = len(p.Buttons)
	p.Buttons = append(p.Buttons,
		Button{Label: textPrevious, Area: Rect{0, 102, 110, 72}, Do: func() { p.turn(-1) }},
		Button{Label: textNext, Area: Rect{530, 102, 110, 72}, Do: func() { p.turn(1) }},
	)
	width := min(106, 636/int32(len(p.Cells)))
	left := 320 - int32(len(p.Cells))*width/2
	for i, s := range p.Cells {
		p.Buttons = append(p.Buttons, Button{Label: s.Name, Area: Rect{left + int32(i)*width, 178, width, 118}, Do: func() { p.take(s) }})
	}
	p.Buttons = append(p.Buttons, Button{Label: textBack, Area: corner, Do: p.back})
	p.Selected = min(p.Selected, len(p.Buttons)-1)
}

// Update handles one frame of input.
func (p *Picker) Update(in Input, _ time.Duration) {
	if in.Back {
		p.back()
		return
	}
	p.press(in)
	// Whoever walks through the grid with keys wants to read before choosing.
	if i := p.Selected - FirstCell; (in.Prev || in.Next) && i >= 0 && i < len(p.Cells) {
		p.Focus = p.Cells[i]
	}
}

// Finds is the screen after a boss: the player keeps one of a few skills.
type Finds struct {
	ButtonList
	Skills []*Skill
	Chosen int // -1 before the first choice
	game   *Game
}

// findSkills draws skills of a set that the player does not own yet.
func (g *Game) findSkills(set string) []string {
	var left []string
	for _, s := range Skills {
		if s.Set == set && !g.Profile.Owns(s.ID) {
			left = append(left, s.ID)
		}
	}
	g.rng.Shuffle(len(left), func(i, j int) { left[i], left[j] = left[j], left[i] })
	return left[:min(len(left), findsPerBoss)]
}

// goHome leads back to town, past the skills that still wait to be picked.
func (g *Game) goHome() {
	if len(g.Profile.Finds) == 0 {
		g.showTown()
		return
	}
	f := &Finds{Chosen: -1, game: g}
	for _, id := range g.Profile.Finds {
		f.Skills = append(f.Skills, SkillByID(id))
	}
	f.layout()
	g.Screen = f
}

func (f *Finds) layout() {
	f.Buttons = f.Buttons[:0]
	left := 320 - int32(len(f.Skills))*103
	for i, s := range f.Skills {
		f.Buttons = append(f.Buttons, Button{Label: s.Name, Area: Rect{left + int32(i)*206 + 5, 64, 196, 320}, Do: func() {
			f.Chosen = i
			f.layout()
			f.Selected = len(f.Skills) // the next step for those with keys
		}})
	}
	f.Buttons = append(f.Buttons, Button{Label: textTake, Area: Rect{190, 392, 260, 88}, Disabled: f.Chosen < 0, Do: f.take})
}

// take keeps the chosen skill and shows where it fits.
func (f *Finds) take() {
	s, p := f.Skills[f.Chosen], &f.game.Profile
	p.Skills = append(p.Skills, s.ID)
	p.Finds = nil
	for i := range Worlds {
		p.award(&Worlds[i]) // for the one about skills
	}
	f.game.save()
	picker := f.game.showPicker(false, f.game.showTown)
	picker.choose(slices.Index(slotKinds[:], s.Slot))
	picker.look(s)
}

// Update handles one frame of input.
func (f *Finds) Update(in Input, _ time.Duration) {
	f.press(in)
}

// Found is how many skills of a set the player owns, and how many there are.
func (p *Profile) Found(set *Set) (owned, all int) {
	for _, s := range Skills {
		if s.Set == set.ID {
			all++
			if p.Owns(s.ID) {
				owned++
			}
		}
	}
	return owned, all
}
