package core

import "slices"

// Evening is what waits at home after a lost run: one picture and a line or two. Nobody
// talks about the fight.
type Evening struct {
	Key   string // saved: never rename it
	Slide Slide
}

// Evenings are those of a world. Each comes once before one of them comes again.
type Evenings struct {
	Usual []Evening
	Rare  Slide // instead of them when lostInARow runs in a row were lost
}

// evenings are those where the ship is by now.
func (p *Profile) evenings() Evenings {
	w := p.Here()
	if w == &Worlds[0] && p.Duo() {
		return firstEvenings
	}
	return w.Evenings
}

// evening is what to see after a lost run. It remembers what was told.
func (p *Profile) evening() (Slide, bool) {
	e := p.evenings()
	if p.LostInARow == lostInARow {
		return e.Rare, true
	}
	if len(e.Usual) == 0 {
		return Slide{}, false
	}
	told := func(e Evening) bool { return slices.Contains(p.Evenings, e.Key) }
	i := slices.IndexFunc(e.Usual, func(e Evening) bool { return !told(e) })
	if i < 0 { // all of them again
		i = 0
		p.Evenings = slices.DeleteFunc(p.Evenings, func(key string) bool {
			return slices.ContainsFunc(e.Usual, func(e Evening) bool { return e.Key == key })
		})
	}
	p.Evenings = append(p.Evenings, e.Usual[i].Key)
	return e.Usual[i].Slide, true
}

// comeHome goes on with then after a run. What has to be told comes first, and after a
// lost run it is evening.
func (r *Run) comeHome(then func()) {
	g := r.game
	if scenes := g.Profile.untold(g.Profile.afterwards()); len(scenes) > 0 && r.Outcome != Fighting {
		g.tellOnce(scenes, then)
		return
	}
	if r.Outcome != Lost {
		then()
		return
	}
	if slide, ok := g.Profile.evening(); ok {
		g.save()
		g.showStory([]Slide{slide}, then)
		return
	}
	then()
}
