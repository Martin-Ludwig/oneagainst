package core

import (
	"cmp"
	"slices"
)

// Sequel is an act that leads back to a world where the player is done already: one more
// area there, with an arrival of its own. The world itself stays done, and nothing shows
// the area before the story comes to it.
type Sequel struct {
	World string
	Area  string // the first one. Its After and its Rank say when the act begins
	Last  string // the one that ends the act, if it has several
	From  string // the spot where the arrival waits
	Scene Scene  // the arrival
	Aim   string
	Each  []string // instead of it: an aim for every area
	Left  string   // the aim after it as long as somebody there has a wish, empty if nobody has
	Done  string   // the aim after that

	// Only where whoever lives there asks for something at once, and the end waits for it.
	Wish string // the aim while the boss is beaten and the wish is not done
	Home Scene  // the end

	Detour Detour // what the end needs in addition if the player has come to it another way

	Gentle bool   // the end does not wait for any wish
	Search string // the aim until the scene in the middle of its first run was told, and
	Found  string // after that

	areas []string // all that the act added, none if that is only Area
}

// last is the area with which the act ends.
func (s *Sequel) last() string { return cmp.Or(s.Last, s.Area) }

// has reports whether the act added an area.
func (s *Sequel) has(area string) bool { return s.Area == area || slices.Contains(s.areas, area) }

// next is the first area that the player has not beaten yet, and how many are done. As
// long as that one is shut, it is the area where the player gets it open.
func (s *Sequel) next(p *Profile) (area string, done int) {
	for i, id := range s.areas {
		if p.beaten(id) {
			done++
			continue
		}
		if a := areaByID(id); i > 0 && !p.MayEnter(a) {
			id = s.areas[i-1]
			if a.Quest != "" && !slices.Contains(p.Told, a.Quest) {
				id = cmp.Or(questByKey(a.Quest).Area, id)
			}
		}
		return id, done
	}
	return s.Area, done
}

// aim is what to do there now.
func (s *Sequel) aim(p *Profile) string {
	if _, done := s.next(p); done < len(s.Each) {
		return s.Each[done]
	}
	return s.Aim
}

// area is the one that the act is about.
func (s *Sequel) area() Area { return areaByID(s.Area) }

// ends reports whether the end of the act can be told now, once.
func (p *Profile) ends(s *Sequel) bool {
	return s.Home.Key != "" && !p.saw(s.Home) && p.beaten(s.last()) && p.granted(s.Area)
}

// Detour are slides that come into the end of an act right behind one of its own.
type Detour struct {
	Behind string // the key of that slide
	Slides []Slide
	When   func(p *Profile) bool
}

// scene is the detour alone, only to look at it.
func (d *Detour) scene(s *Sequel) Scene {
	return Scene{Key: s.Home.Key + "_detour", Slides: d.Slides}
}

// end is the scene with which the act ends.
func (s *Sequel) end(p *Profile) Scene {
	home := s.Home
	if s.Detour.When != nil && s.Detour.When(p) {
		at := slices.IndexFunc(home.Slides, func(l Slide) bool { return l.Key == s.Detour.Behind })
		home.Slides = slices.Insert(slices.Clone(home.Slides), at+1, s.Detour.Slides...)
	}
	return home
}

// granted reports whether nobody who lives in an area of a sequel has a wish left.
func (p *Profile) granted(area string) bool {
	s := sequelTo(area)
	return s.Gentle || !slices.ContainsFunc(worldByID(s.World).Host, func(q Quest) bool { return s.has(q.Area) && !slices.Contains(p.Told, q.Key) })
}

func worldByID(id string) *World {
	return &Worlds[slices.IndexFunc(Worlds, func(w World) bool { return w.ID == id })]
}

// sequelTo is the act that added an area to its world later, nil for all other areas.
func sequelTo(area string) *Sequel {
	if i := slices.IndexFunc(sequels, func(s Sequel) bool { return s.has(area) }); i >= 0 {
		return &sequels[i]
	}
	return nil
}

// sequel is the act of this kind that the story has come to, nil if it is somewhere else.
func (p *Profile) sequel() *Sequel {
	for i := range sequels {
		s := &sequels[i]
		left := slices.ContainsFunc(Worlds, func(w World) bool { return w.After == s.last() && p.Arrived(&w) }) ||
			slices.ContainsFunc(sequels, func(b Sequel) bool { return b.area().After == s.last() && p.past(s.last()) })
		if !left && p.past(s.area().After) {
			return s
		}
	}
	return nil
}

// reached reports whether the story has come to an area, so that it may be shown.
func (p *Profile) reached(a Area) bool {
	s := sequelTo(a.ID)
	return s == nil || p.saw(s.Scene) || p.beaten(a.ID)
}

// Reached reports whether the act of an area has begun.
func (p *Profile) Reached(a *Area) bool { return p.reached(*a) }

// Ended reports whether the end of the act of an area was told.
func (p *Profile) Ended(a *Area) bool {
	s := sequelTo(a.ID)
	return s != nil && s.Home.Key != "" && p.saw(s.Home)
}

// areas are those of a world that the story has come to.
func (p *Profile) areas(w *World) []Area {
	return slices.DeleteFunc(slices.Clone(w.Areas), func(a Area) bool { return !p.reached(a) })
}

// Areas is the same for those who draw.
func (p *Profile) Areas(w *World) []Area { return p.areas(w) }

// all are the areas that the story has come to, and the finale.
func (p *Profile) all(w *World) []Area {
	return slices.DeleteFunc(w.places(), func(a Area) bool { return !p.reached(a) })
}

// first are the areas that a world had from the beginning. It is done with them.
func (w *World) first() []Area {
	return slices.DeleteFunc(slices.Clone(w.Areas), func(a Area) bool { return sequelTo(a.ID) != nil })
}

// begin is the step at which a sequel waits for the player to come along, nil if there
// is none or if the rank is missing. The end of one is such a step as well.
func (p *Profile) begin() *homeStep {
	s := p.sequel()
	switch {
	case s == nil:
		return nil
	case p.ends(s):
		return &homeStep{Spot: s.last(), Label: textVisit, Aim: s.Aim, Scene: s.end}
	case p.reached(s.area()) || p.Rank < s.area().Rank:
		return nil
	}
	label := textGoAboard
	if s.From == s.Area {
		label = textVisit
	}
	return &homeStep{Spot: s.From, To: s.Area, Label: label, Aim: s.aim(p), Scene: func(*Profile) Scene { return s.Scene }}
}

// shutSequel reports whether only the rank is missing for the next act that leads back, while
// the player is in w.
func (p *Profile) shutSequel(w *World) bool {
	s := p.sequel()
	return s != nil && w == p.Here() && !p.reached(s.area()) && p.Rank < s.area().Rank
}

// follows reports whether the story leads from w right to the next world.
func (w *World) follows(next *World) bool {
	return next.After == w.End() || slices.ContainsFunc(sequels, func(s Sequel) bool { return s.World == w.ID && s.last() == next.After })
}
