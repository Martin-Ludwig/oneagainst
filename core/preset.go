package core

import (
	"fmt"
	"slices"
	"time"
)

// Preset is a loadout that the player keeps under a name. The name is the key of a skill
// or of an effect, so it stays right when what the player reads changes.
type Preset struct {
	Name   string  `json:"name"` // empty if nothing hangs on the hook
	Skills Loadout `json:"skills"`
}

// Hooks is how many presets there is room for.
const Hooks = 6

// Presetting reports whether the player can keep loadouts.
func (p *Profile) Presetting() bool { return p.beaten(hooksAfter) }

// Title is what the player reads as the name.
func (t Preset) Title() string { return nameOf(t.Name) }

func nameOf(key string) string {
	if s := SkillByID(key); s != nil {
		return s.Name
	}
	var s Status
	if s.UnmarshalText([]byte(key)) == nil {
		return s.Name()
	}
	return ""
}

// mendPresets drops names that are gone. Skills that are gone give way when a preset
// is loaded.
func (p *Profile) mendPresets() {
	if len(p.Presets) > Hooks {
		p.Presets = p.Presets[:Hooks]
	}
	for i := range p.Presets {
		if t := &p.Presets[i]; t.Name != "" && t.Title() == "" {
			*t = Preset{}
		}
	}
}

// Preset is what hangs on a hook.
func (p *Profile) Preset(hook int) Preset {
	if hook >= len(p.Presets) {
		return Preset{}
	}
	return p.Presets[hook]
}

func (p *Profile) hang(hook int, t Preset) {
	for len(p.Presets) <= hook {
		p.Presets = append(p.Presets, Preset{})
	}
	p.Presets[hook] = t
}

// free reports whether no preset has the name yet.
func (p *Profile) free(name string) bool {
	return !slices.ContainsFunc(p.Presets, func(t Preset) bool { return t.Name == name })
}

// Fit is the loadout that a preset gives now. A skill that cannot be used gives way to
// the one the piece came with.
func (p *Profile) Fit(t Preset, practice bool) Loadout {
	l := p.lore()
	return t.Skills.sorted(func(id string) bool {
		s := SkillByID(id)
		return s.ready(l) && (practice || p.Imprinted(s))
	})
}

// uses are the known effects in the moves of a skill.
func (p *Profile) uses(s *Skill) []Status {
	l := p.lore()
	return slices.DeleteFunc(s.missing(lore{}), func(st Status) bool { return st == noStatus || !l[st] })
}

// autoName names a loadout after an effect that at least two of its skills have, or else
// after a skill, first of all the one in the jewelry.
func (p *Profile) autoName(l Loadout) string {
	count := map[Status]int{}
	for _, id := range l {
		for _, st := range p.uses(SkillByID(id)) {
			if count[st]++; count[st] == 2 && p.free(st.String()) {
				return st.String()
			}
		}
	}
	first := slices.IndexFunc(Pieces[:], func(piece Piece) bool { return piece.Kind == Elite })
	for _, id := range append([]string{l[first]}, append(l[:], p.Skills...)...) {
		if p.free(id) {
			return id
		}
	}
	return l[first] // there are far more skills than hooks
}

// Rack is the screen with the presets. Choosing one only describes it, the buttons act.
type Rack struct {
	ButtonList
	Hook     int // the one described
	Practice bool
	sure     bool // to delete it
	game     *Game
	back     func()
}

func (g *Game) showRack(practice bool, hook int, back func()) {
	r := &Rack{Hook: hook, Practice: practice, game: g, back: back}
	r.layout()
	r.Selected = hook
	g.Screen = r
}

// Preset is what hangs on a hook, On reports whether the hero wears just that.
func (r *Rack) Preset(hook int) Preset { return r.game.Profile.Preset(hook) }

func (r *Rack) On(hook int) bool {
	t, p := r.Preset(hook), &r.game.Profile
	return t.Name != "" && p.Fit(t, r.Practice) == *p.loadout(r.Practice)
}

// Loadout is the one that is described: what hangs on the hook, or what would.
func (r *Rack) Loadout() Loadout {
	p := &r.game.Profile
	if t := r.Preset(r.Hook); t.Name != "" {
		return p.Fit(t, r.Practice)
	}
	return *p.loadout(r.Practice)
}

func (r *Rack) layout() {
	r.Buttons = r.Buttons[:0]
	for i := range Hooks {
		label := TextEmptyHook
		if t := r.Preset(i); t.Name != "" {
			label = t.Title()
		}
		r.Buttons = append(r.Buttons, Button{Label: label, Area: Rect{4 + 318*int32(i%2), 78 + 80*int32(i/2), 314, 76}, Do: func() { r.choose(i) }})
	}
	g, p := r.game, &r.game.Profile
	left, middle, right := Rect{8, 398, 200, 78}, Rect{220, 398, 200, 78}, Rect{432, 398, 200, 78}
	switch t := r.Preset(r.Hook); {
	case t.Name == "":
		b := Button{Label: textKeep, Area: right, Do: r.keep}
		if r.Practice {
			b.Disabled, b.Why = true, textKeepAtHome
		}
		r.Buttons = append(r.Buttons, b)
	default:
		remove := textDelete
		if r.sure {
			remove = textReallyDelete
		}
		r.Buttons = append(r.Buttons,
			Button{Label: textLoadIt, Area: right, Disabled: r.On(r.Hook), Why: textIsOn, Do: r.load},
			Button{Label: textRename, Area: middle, Do: func() {
				g.showNames(r.Hook, func() { g.showRack(r.Practice, r.Hook, r.back) })
			}},
			Button{Label: remove, Area: left, Do: func() {
				if !r.sure {
					r.sure = true
					r.layout()
					return
				}
				p.hang(r.Hook, Preset{})
				g.save()
				r.sure, r.Selected = false, r.Hook
				g.tell(fmt.Sprintf(textDeleted, t.Title()))
				r.layout()
			}},
		)
	}
	r.Buttons = append(r.Buttons, Button{Label: textBack, Area: Corner, Do: r.back})
}

// Action is the index of the first button that acts.
func (r *Rack) Action() int { return Hooks }

func (r *Rack) choose(hook int) {
	r.describe(hook)
	if r.game.Keys && !r.Buttons[Hooks].Disabled {
		r.Selected = Hooks
	}
}

func (r *Rack) describe(hook int) {
	r.Hook, r.sure = hook, false
	r.layout()
}

func (r *Rack) keep() {
	p := &r.game.Profile
	t := Preset{p.autoName(p.Loadout), p.Loadout}
	p.hang(r.Hook, t)
	r.game.save()
	r.game.tell(fmt.Sprintf(textKept, t.Title()))
	r.Selected = r.Hook
	r.layout()
}

func (r *Rack) load() {
	p, t := &r.game.Profile, r.Preset(r.Hook)
	*p.loadout(r.Practice) = p.Fit(t, r.Practice)
	r.game.save()
	r.game.tell(fmt.Sprintf(textEquipped, t.Title()))
	r.Selected = r.Hook
	r.layout()
}

// Update handles one frame of input.
func (r *Rack) Update(in Input, _ time.Duration) {
	if in.Back {
		r.back()
		return
	}
	r.press(in)
	if in.moved() && r.Selected < Hooks && r.Selected != r.Hook {
		r.describe(r.Selected)
	}
}

// Names is the screen that renames a preset with the words of the game, because there
// is no keyboard. It has three tabs, and none of them shows a word that the player has
// not come across. Names in use are left out.
type Names struct {
	ButtonList
	Hook  int
	Tab   int
	Page  int
	names []string // keys
	game  *Game
	back  func()
}

const (
	namesPerPage = 12
	namesPerRow  = 3
)

func (g *Game) showNames(hook int, back func()) {
	n := &Names{Hook: hook, game: g, back: back}
	n.open(0)
	g.Screen = n
}

func (n *Names) open(tab int) {
	n.Tab, n.Page, n.names = tab, 0, nil
	p := &n.game.Profile
	add := func(key string) {
		if p.free(key) && !slices.Contains(n.names, key) {
			n.names = append(n.names, key)
		}
	}
	switch tab {
	case 0:
		own := p.Preset(n.Hook).Skills
		for _, id := range own {
			if SkillByID(id) != nil {
				add(id)
			}
		}
		for _, id := range own {
			if s := SkillByID(id); s != nil {
				for _, st := range p.uses(s) {
					add(st.String())
				}
			}
		}
	case 1:
		for _, s := range Skills {
			if p.Owns(s.ID) {
				add(s.ID)
			}
		}
	case 2:
		for st, known := range p.lore() {
			if known && Status(st) != noStatus {
				add(Status(st).String())
			}
		}
	}
	n.layout()
	n.Selected = len(NameTabs)
}

// Now is the name that the preset has.
func (n *Names) Now() string { return n.game.Profile.Preset(n.Hook).Title() }

// Key is what the i-th name on the page belongs to.
func (n *Names) Key(i int) string { return n.names[n.Page*namesPerPage+i] }

// Cells is how many names are on the page. Their buttons come after the tabs.
func (n *Names) Cells() int { return min(namesPerPage, len(n.names)-n.Page*namesPerPage) }

// Pages is the number of pages to look through.
func (n *Names) Pages() int { return (len(n.names) + namesPerPage - 1) / namesPerPage }

func (n *Names) layout() {
	n.Buttons = n.Buttons[:0]
	for i, label := range NameTabs {
		n.Buttons = append(n.Buttons, Button{Label: label, Area: Rect{4 + 212*int32(i), 78, 208, 74}, Do: func() { n.open(i) }})
	}
	for i := range n.Cells() {
		key := n.Key(i)
		n.Buttons = append(n.Buttons, Button{
			Label: nameOf(key), Area: Rect{4 + 212*int32(i%namesPerRow), 160 + 80*int32(i/namesPerRow), 208, 76}, Do: func() { n.call(key) },
		})
	}
	n.Buttons = append(n.Buttons, pageButtons(n.Pages(), func(by int) {
		n.Page = (n.Page + by + n.Pages()) % n.Pages()
		n.layout()
		n.Selected = len(NameTabs)
	})...)
	n.Buttons = append(n.Buttons, Button{Label: textBack, Area: Corner, Do: n.back})
}

func (n *Names) call(key string) {
	p := &n.game.Profile
	t := p.Preset(n.Hook)
	t.Name = key
	p.hang(n.Hook, t)
	n.game.save()
	n.game.tell(fmt.Sprintf(textRenamed, t.Title()))
	n.back()
}

// Update handles one frame of input.
func (n *Names) Update(in Input, _ time.Duration) {
	if in.Back {
		n.back()
		return
	}
	n.press(in)
}
