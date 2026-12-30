package core

import "slices"

// A version can add something to a part of the story that a player already knows. It is
// told once, when the game starts the next time.

// addition is a scene that came to be a part of another one later.
type addition struct {
	Scene
	In   string // the key of that other one: whoever saw it has missed the scene
	Lead string // tells whoever sees it late when that was
	Last bool   // it comes right after the last slide of that other one
}

// withLast puts behind each scene what comes after the end of its act. "Skip" does not
// jump over that, because it is new to whoever skips the end.
func (p *Profile) withLast(scenes []Scene) []Scene {
	var all []Scene
	for _, s := range scenes {
		all = append(all, s)
		for _, a := range additions {
			if !a.Last || a.In != s.Key || p.saw(a.Scene) {
				continue
			}
			last := a.Scene
			last.Slides = slices.Clone(last.Slides)
			last.Slides[0].Stands = max(last.Slides[0].Stands, lastAfter)
			all = append(all, last)
		}
	}
	return all
}

// late are the slides for whoever sees the scene afterwards.
func (a addition) late() Scene {
	s := a.Scene
	first := s.Slides[0]
	if len(first.Lines) == 1 {
		first.Lines = []string{a.Lead, first.Lines[0]}
		s.Slides = append([]Slide{first}, s.Slides[1:]...)
		return s
	}
	first.Lines, first.Stands = []string{a.Lead}, 0
	s.Slides = append([]Slide{first}, s.Slides...)
	return s
}

// missed are the additions to what the player had seen before they were there.
func (p *Profile) missed() []Scene {
	var scenes []Scene
	for _, a := range additions {
		if p.has(a.In) && !p.saw(a.Scene) {
			scenes = append(scenes, a.late())
		}
	}
	return scenes
}

// interrupted are the scenes that the victories so far lead to. Some are still to be told
// if the game was closed between the victory and its scene. What comes after the last
// fight of the saga has its own steps, see resume.
func (p *Profile) interrupted() []Scene {
	var scenes []Scene
	for i := range Worlds {
		w := &Worlds[i]
		for _, part := range w.parts() {
			if p.Has(part) && part.Before.Key != "" {
				scenes = append(scenes, part.Before)
			}
		}
		if w.Finale.Set != nil && p.beaten(w.Finale.ID) && w.Finale.ID != lowestDrawer.ID {
			scenes = append(scenes, w.Ending)
		}
	}
	return append(scenes, p.runVisits()...)
}

// afterwards are the scenes that a run leads to, whatever its area was: the first one of
// all, and the end of the quarrel for whoever had finished that act before there was one,
// so that a run lies between the two. In Whitecap something lies on the deck afterwards.
func (p *Profile) afterwards() []Scene {
	if p.alone() {
		return []Scene{firstFist}
	}
	var scenes []Scene
	if p.saw(quarrel) && p.has(chairs) {
		scenes = append(scenes, lateMakeUp.late())
	}
	if p.saw(augustArrival) {
		scenes = append(scenes, boardParcel)
	}
	return append(append(scenes, p.runVisits()...), p.uncovered()...)
}
