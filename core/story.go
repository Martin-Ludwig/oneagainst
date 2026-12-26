package core

import (
	"slices"
	"time"
)

// Slide is a still of the story with at most two lines of text.
type Slide struct {
	Key    string // names its picture
	Lines  []string
	Button string // what the player does to go on, maybe nothing
}

// Scene is a part of the story that is told once.
type Scene struct {
	Key    string // saved: never rename it
	Parts  int    // of the ship that have to be found before
	Slides []Slide
	After  string // the area whose boss has to be beaten before, maybe none
	Tells  string // the key of another scene that is a part of it
}

// saw reports whether the player has seen the scene.
func (p *Profile) saw(s Scene) bool { return p.has(s.Key) }

func (p *Profile) has(scene string) bool { return slices.Contains(p.Seen, scene) }

// Duo reports whether both heroes fight. Until the first finale has shown who the
// other one is, he fights alone and uses all four pieces.
func (p *Profile) Duo() bool { return p.saw(ending) }

// alone is the opposite of Duo.
func (p *Profile) alone() bool { return !p.Duo() }

// outfit is what one of the two got in a scene.
type outfit struct {
	scene, figure string
	hers          bool
}

// Outfits names the figures of Tau and Riva in what they wear by now.
func (p *Profile) Outfits() (his, hers string) {
	his, hers = "hero", "partner"
	for _, o := range outfits {
		switch {
		case !slices.Contains(p.Seen, o.scene):
		case o.hers:
			hers = o.figure
		default:
			his = o.figure
		}
	}
	return his, hers
}

// introductions are what has to be told before they fight side by side.
func (p *Profile) introductions() []Scene {
	if !p.Duo() {
		return nil
	}
	return []Scene{unmasking, partners}
}

// visits are those that are due by now.
func (p *Profile) visits() []Scene {
	var due []Scene
	for _, s := range visits {
		if p.PartsFound() >= s.Parts {
			due = append(due, s)
		}
	}
	for _, s := range caseVisits {
		if p.beaten(s.After) {
			due = append(due, s)
		}
	}
	return due
}

// untold are those of the scenes that are new to the player and no part of another one of them.
func (p *Profile) untold(scenes []Scene) []Scene {
	return slices.DeleteFunc(slices.Clone(scenes), func(s Scene) bool {
		told := func(other Scene) bool { return other.Tells == s.Key && !p.saw(other) }
		return p.saw(s) || slices.ContainsFunc(scenes, told)
	})
}

// tellOnce shows the scenes that are new to the player and goes on with then.
func (g *Game) tellOnce(scenes []Scene, then func()) {
	p := &g.Profile
	scenes = p.untold(scenes)
	var slides []Slide
	for _, s := range scenes {
		slides = append(slides, s.Slides...)
	}
	if len(slides) == 0 {
		then()
		return
	}
	g.showStory(slides, func() {
		for _, s := range scenes {
			p.Seen = append(p.Seen, s.Key)
			if s.Tells != "" && !slices.Contains(p.Seen, s.Tells) {
				p.Seen = append(p.Seen, s.Tells)
			}
		}
		g.save()
		then()
	})
}

// Story shows slides one after the other. Any press goes on, and whoever does
// not want to see them skips them all.
type Story struct {
	ButtonList
	Slides []Slide
	Now    int
	Age    time.Duration // of the slide
	then   func()
}

// showStory shows slides and goes on with then.
func (g *Game) showStory(slides []Slide, then func()) {
	s := &Story{Slides: slides, then: then}
	s.layout()
	g.Screen = s
}

// Slide is the one to see now.
func (s *Story) Slide() Slide { return s.Slides[s.Now] }

func (s *Story) layout() {
	if label := s.Slide().Button; label != "" {
		s.Buttons = []Button{{Label: label, Area: deedArea, Disabled: s.Age < slideAfter, Do: s.next}}
		return
	}
	if len(s.Slides) == 1 { // there is nothing to skip
		s.Buttons = []Button{{Label: textContinue, Area: Rect{0, 0, 640, 480}, Disabled: s.Age < slideAfter, Do: s.next}}
		return
	}
	s.Buttons = []Button{ // the whole screen goes on
		{Label: textContinue, Area: Rect{0, 72, 640, 408}, Disabled: s.Age < slideAfter, Do: s.next},
		{Label: textSkip, Area: Rect{528, 0, 112, 72}, Disabled: s.Age < slideAfter, Do: s.skip},
	}
}

// deedArea is where the button for a deed lies that a story waits for.
var deedArea = Rect{150, 392, 340, 76}

// skip goes to the end, or to the next thing that the player has to do.
func (s *Story) skip() {
	for i, slide := range s.Slides[s.Now:] {
		if slide.Button != "" {
			if i > 0 {
				s.Now, s.Age = s.Now+i, 0
			}
			s.layout()
			return
		}
	}
	s.then()
}

func (s *Story) next() {
	if s.Now+1 == len(s.Slides) {
		s.then()
		return
	}
	s.Now++
	s.Age = 0
	s.layout()
}

// Update handles one frame: input first, then time passes.
func (s *Story) Update(in Input, dt time.Duration) {
	if in.Back && s.Age >= slideAfter {
		s.skip()
		return
	}
	s.press(in)
	s.Age += dt
	s.layout()
}

// Named reports whether the plate with the rest of its name is back on the ship.
func (p *Profile) Named() bool { return slices.Contains(p.Seen, twoBowls.Key) }
