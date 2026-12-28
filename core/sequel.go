package core

import "slices"

// Sequel is an act that leads back to a world where the player is done already: one more
// area there, with an arrival of its own. The world itself stays done, and nothing shows
// the area before the story comes to it.
type Sequel struct {
	World string
	Area  string // its After and its Rank say when the act begins
	From  string // the spot where the arrival waits
	Scene Scene  // the arrival
	Aim   string
	Left  string // the aim after it as long as somebody there has a wish, empty if nobody has
	Done  string // the aim after that

	// Only where whoever lives there asks for something at once, and the end waits for it.
	Wish string // the aim while the boss is beaten and the wish is not done
	Home Scene  // the end

	Gentle bool   // the end does not wait for any wish
	Search string // the aim until the scene in the middle of its first run was told, and
	Found  string // after that
}

// area is the one that the act is about.
func (s *Sequel) area() Area { return areaByID(s.Area) }

// ends reports whether the end of the act can be told now, once.
func (p *Profile) ends(s *Sequel) bool {
	return s.Home.Key != "" && !p.saw(s.Home) && p.beaten(s.Area) && p.granted(s.Area)
}

// granted reports whether nobody who lives in an area of a sequel has a wish left.
func (p *Profile) granted(area string) bool {
	return sequelTo(area).Gentle || !slices.ContainsFunc(worldByID(sequelTo(area).World).Host, func(q Quest) bool { return q.Area == area && !slices.Contains(p.Told, q.Key) })
}

func worldByID(id string) *World {
	return &Worlds[slices.IndexFunc(Worlds, func(w World) bool { return w.ID == id })]
}

// sequelTo is the act that added an area to its world later, nil for all other areas.
func sequelTo(area string) *Sequel {
	if i := slices.IndexFunc(sequels, func(s Sequel) bool { return s.Area == area }); i >= 0 {
		return &sequels[i]
	}
	return nil
}

// sequel is the act of this kind that the story has come to, nil if it is somewhere else.
func (p *Profile) sequel() *Sequel {
	for i := range sequels {
		s := &sequels[i]
		left := slices.ContainsFunc(Worlds, func(w World) bool { return w.After == s.Area && p.Arrived(&w) })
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
		return &homeStep{Spot: s.Area, Label: textVisit, Aim: s.Aim, Scene: func(*Profile) Scene { return s.Home }}
	case p.reached(s.area()) || p.Rank < s.area().Rank:
		return nil
	}
	label := textGoAboard
	if s.From == s.Area {
		label = textVisit
	}
	return &homeStep{Spot: s.From, To: s.Area, Label: label, Aim: s.Aim, Scene: func(*Profile) Scene { return s.Scene }}
}

// follows reports whether the story leads from w right to the next world.
func (w *World) follows(next *World) bool {
	return next.After == w.End() || slices.ContainsFunc(sequels, func(s Sequel) bool { return s.World == w.ID && s.Area == next.After })
}
