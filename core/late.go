package core

// A version can add something to a part of the story that a player already knows. It is
// told once, when the game starts the next time.

// addition is a scene that came to be a part of another one later.
type addition struct {
	Scene
	In   string // the key of that other one: whoever saw it has missed the scene
	Lead string // tells whoever sees it late when that was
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
	first.Lines = []string{a.Lead}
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
	return scenes
}
