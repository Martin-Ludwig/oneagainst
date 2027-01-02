package core

import (
	"slices"
	"strings"
	"time"
)

// Slide is a still of the story. What is said there runs through the window line by line.
type Slide struct {
	Key    string // names its picture
	Lines  []string
	Button string // what the player does to go on, maybe nothing

	Other   string        // a second thing to do, maybe none
	Count   string        // the key under which Profile.Counts has how often Other was pressed, maybe none
	Reply   []string      // what is said after that instead, and only Button is left. Without it both go on
	Asks    string        // saves which of the two was pressed under this key: never rename it
	Choices []string      // instead of the two: three things to choose from
	After   string        // the key of such a question. The answer is added to the name of the picture
	Beaten  string        // an area: once its boss is beaten, the picture is another one, with "_too" in its name
	Again   []Look        // what Other shows instead, one after the other: the label names the picture. After the last only Button is left
	Looks   []Look        // things to look at as often as one likes, each with a line of its own
	Quiet   string        // what happens instead if the player presses neither for quietFor, then it goes on
	Stands  time.Duration // it cannot be left before, for what has to be quiet
	Leave   time.Duration // it goes on by itself once nobody has pressed Button for so long, and never before. After three presses Button is gone
	Back    string        // the picture for a moment after Button was pressed there
}

// Look is one of several things in a still, and what is said about it.
type Look struct{ Label, Line string }

// answer is how a question and what was pressed are saved.
func answer(asks, label string) string { return asks + "/" + strings.ToLower(label) }

// Answered is what the player chose when a scene asked, in small letters, or empty.
func (p *Profile) Answered(asks string) string {
	for _, a := range p.Answers {
		if rest, ok := strings.CutPrefix(a, asks+"/"); ok {
			return rest
		}
	}
	return ""
}

// chosen is the label that was pressed when the slide asked, the first one if nobody was
// asked.
func (s *Slide) chosen(p *Profile) string {
	i := slices.IndexFunc(s.Choices, func(c string) bool { return strings.ToLower(c) == p.Answered(s.Asks) })
	return s.Choices[max(i, 0)]
}

// told is the slide with the picture that fits to what the player chose. Whoever was
// never asked sees the first one.
func (p *Profile) told(s Slide) Slide {
	if s.After != "" {
		a := p.Answered(s.After)
		if a == "" {
			a = firstAnswers[s.After]
		}
		if a == "" { // it will be asked in a moment, see decide
			return s
		}
		s.Key += "_" + strings.ReplaceAll(a, " ", "_")
		s.After = ""
	}
	if s.Key == dentsKey {
		s.Lines = p.dents()
	}
	if s.Beaten != "" && p.beaten(s.Beaten) {
		s.Key += "_too"
	}
	return s
}

// Scene is a part of the story that is told once.
type Scene struct {
	Key    string // saved: never rename it
	Parts  int    // of the ship that have to be found before
	Slides []Slide
	After  string // the area whose boss has to be beaten before, maybe none
	Tells  string // the key of another scene that is a part of it
	Gives  string // a skill that the player gets with it, maybe none

	Fight   *Area                 // comes right after it. The scene is only told once that is over, see now.go
	Evening bool                  // a visit that takes the place of the next evening, once the end of its act was told
	When    func(p *Profile) bool // a visit right after the run with which this becomes true, nil for all others
}

// saw reports whether the player has seen the scene.
func (p *Profile) saw(s Scene) bool { return p.has(s.Key) }

// Over reports whether the ending of a world was told.
func (p *Profile) Over(w *World) bool { return w.Ending.Key != "" && p.saw(w.Ending) }

func (p *Profile) has(scene string) bool { return slices.Contains(p.Seen, scene) }

// first remembers a key and reports whether it is new. Whoever calls it outside of a fight
// has to save.
func (p *Profile) first(key string) bool {
	if p.has(key) {
		return false
	}
	p.Seen = append(p.Seen, key)
	return true
}

// met reports whether the first finale has shown who the other one is.
func (p *Profile) met() bool { return p.saw(ending) }

// Gone reports whether she has left. The end of the next act brings her back.
func (p *Profile) Gone() bool { return p.saw(verdict) && !p.Returned() }

// Duo reports whether both heroes fight. While he is alone he uses all four pieces.
// Everything that shows or names her goes by this.
func (p *Profile) Duo() bool { return p.met() && !p.Gone() }

// alone reports whether he has not met her yet.
func (p *Profile) alone() bool { return !p.met() }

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

// runVisits are those that wait for something the player does, not for a victory alone.
func (p *Profile) runVisits() (due []Scene) {
	for _, s := range caseVisits {
		if s.When != nil && !s.Evening && p.beaten(s.After) && s.When(p) {
			due = append(due, s)
		}
	}
	return due
}

// introductions are what has to be told before they fight side by side.
func (p *Profile) introductions() []Scene {
	if !p.met() {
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
		if p.beaten(s.After) && s.When == nil && !s.Evening {
			due = append(due, s)
		}
	}
	for i := range sequels {
		if p.ends(&sequels[i]) {
			due = append(due, sequels[i].end(p))
		}
	}
	return append(due, deliveries[:p.delivered()]...)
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
	all := scenes
	scenes = p.withLast(p.untold(scenes))
	if i := slices.IndexFunc(scenes, func(s Scene) bool { return s.Fight != nil }); i >= 0 {
		last := scenes[i]
		scenes = scenes[:i+1]
		after := then
		then = func() {
			g.hold(last, func() {
				p.Seen = append(p.Seen, last.Key)
				g.save()
				g.tellOnce(all, after)
			})
		}
	}
	var slides []Slide
	for _, s := range scenes {
		for _, slide := range s.Slides {
			slides = append(slides, p.told(slide))
		}
	}
	if len(slides) == 0 {
		then()
		return
	}
	g.showStory(slides, func() {
		for _, s := range scenes {
			if s.Fight != nil {
				continue
			}
			p.Seen = append(p.Seen, s.Key)
			if s.Tells != "" && !slices.Contains(p.Seen, s.Tells) {
				p.Seen = append(p.Seen, s.Tells)
			}
			p.receive(s.Gives)
		}
		g.save()
		then()
	})
}

// receive hands out a skill that lies in no tin, imprinted already.
func (p *Profile) receive(id string) {
	if id == "" || p.Owns(id) {
		return
	}
	p.Skills = append(p.Skills, id)
	if p.Imprints != nil {
		piece := Pieces[PieceFor(SkillByID(id))].ID
		p.Imprints[piece] = append(p.Imprints[piece], id)
	}
}

// Midway is a scene that waits in the middle of a run, once. The time of the fight stands
// still for it.
type Midway struct {
	After int // so many fights
	Scene Scene
}

// meets tells the scene in the middle of the run if it is time for it, and goes on with
// the next fight. What was told counts, even if the run is lost afterwards.
func (r *Run) meets() bool {
	g, m := r.game, r.Area.Midway
	if m.After == 0 || r.Stage != m.After || r.Passes() || r.Behind || g.Profile.saw(m.Scene) {
		return false
	}
	g.save() // what was counted so far
	g.tellOnce([]Scene{m.Scene}, func() {
		r.Hero.Duo, r.Hero.Strange = g.Profile.Duo(), false
		r.nextStage()
		r.layout()
		g.Screen = r
	})
	return true
}

// Story shows slides one after the other. Any press goes on, and whoever does
// not want to see them skips them all.
type Story struct {
	ButtonList
	Slides []Slide
	Now    int
	Age    time.Duration // of the slide
	Line   int           // of the slide, the one that is being said
	Spoken time.Duration // how long it has been said
	silent time.Duration // how long the player has left a question open
	called int           // how often Button was pressed on a slide that waits for silence
	backed time.Duration // left in which its other picture is shown
	then   func()
	game   *Game
}

// showStory shows slides and goes on with then.
func (g *Game) showStory(slides []Slide, then func()) {
	s := &Story{Slides: slides, then: then, game: g}
	s.layout()
	g.Screen = s
}

// Slide is the one to see now.
func (s *Story) Slide() Slide { return s.Slides[s.Now] }

// early reports whether the slide still has to stay.
func (s *Story) early() bool { return s.Age < max(slideAfter, s.Slide().Stands) }

// Saying is the line that is being said, empty if there is none.
func (s *Story) Saying() string {
	if lines := s.Slide().Lines; s.Line < len(lines) {
		return lines[s.Line]
	}
	return ""
}

// said reports whether the last line of the slide is there.
func (s *Story) said() bool {
	_, all := Heard(s.Saying(), s.Spoken)
	return all && s.Line+1 >= len(s.Slide().Lines)
}

// Asking reports whether the buttons are there with which the player does something. They
// come with the end of the last line.
func (s *Story) Asking() bool { slide := s.Slide(); return slide.waits() && s.said() }

// onward shows the rest of a line, or goes on to the next one or the next slide.
func (s *Story) onward() {
	switch {
	case rush(s.Saying(), &s.Spoken):
	case !s.said():
		s.Line, s.Spoken = s.Line+1, 0
	case !s.early():
		s.next()
	}
}

func (s *Story) layout() {
	slide := s.Slide()
	if slide.Leave > 0 {
		s.Buttons = nil
		if s.called < callsMost && s.backed == 0 && !s.early() {
			s.Buttons = []Button{{Label: slide.Button, Area: deedArea, Do: s.call}}
		}
		return
	}
	early := s.early()
	above := int32(0)
	if len(slide.Lines) > 0 { // the window lies below
		above = deedAbove
	}
	if len(slide.Looks) == 0 && !s.Asking() {
		early := s.Age < slideAfter
		s.Buttons = []Button{ // the whole screen goes on
			{Label: textContinue, Area: Rect{0, 72, 640, 408}, Disabled: early, Do: s.onward},
			{Label: TextSkip, Area: skipArea, Disabled: s.early(), Do: s.skip},
		}
		if len(s.Slides) == 1 && len(slide.Lines) < 2 { // there is nothing to skip
			s.Buttons = []Button{{Label: textContinue, Area: Rect{0, 0, 640, 480}, Disabled: early, Do: s.onward}}
		}
		return
	}
	if len(slide.Choices) > 0 {
		s.Buttons = nil
		for i, label := range slide.Choices {
			s.Buttons = append(s.Buttons, Button{Label: label, Area: choiceAreas[i].up(above), Disabled: early, Do: func() { s.decide(label) }})
		}
		return
	}
	if len(slide.Looks) > 0 {
		s.Buttons = nil
		for i, look := range slide.Looks {
			s.Buttons = append(s.Buttons, Button{Label: look.Label, Area: Rect{10 + 157*int32(i), 250, 148, 72}, Disabled: early, Do: func() { s.Slides[s.Now].Lines, s.Spoken = []string{look.Line}, 0 }})
		}
		s.Buttons = append(s.Buttons, Button{Label: slide.Button, Area: Rect{10, 332, 620, 72}, Disabled: early, Do: s.next})
		return
	}
	s.Buttons = []Button{{Label: slide.Button, Area: deedArea.up(above), Disabled: early, Do: func() { s.decide(slide.Button) }}}
	if slide.Other != "" {
		if slide.Count != "" { // what is always there lies at the top, clear of the faces
			above = deedAreas[0].Y - 8
		}
		s.Buttons[0].Area = deedAreas[0].up(above)
		s.Buttons = append(s.Buttons, Button{Label: slide.Other, Area: deedAreas[1].up(above), Disabled: early, Do: func() { s.decide(slide.Other) }})
	}
}

// deedAbove is how much higher the buttons are above the window.
const deedAbove = 152

// up is the same area so many pixels higher.
func (r Rect) up(by int32) Rect { return Rect{r.X, r.Y - by, r.W, r.H} }

// deedArea is where the button for a deed lies that a story waits for, deedAreas are
// those for two, choiceAreas those for three.
var (
	deedArea    = Rect{150, 392, 340, 76}
	deedAreas   = [2]Rect{{40, 392, 272, 76}, {328, 392, 272, 76}}
	choiceAreas = [3]Rect{{8, 392, 204, 76}, {218, 392, 204, 76}, {428, 392, 204, 76}}
)

// quietFor is how long nobody has to say anything.
const quietFor = 6 * time.Second

// waits reports whether the player has to do something here before it goes on.
func (s *Slide) waits() bool { return s.Button != "" || len(s.Choices) > 0 }

// call is what the player does on a slide that waits for silence.
func (s *Story) call() {
	s.called, s.silent, s.backed = s.called+1, 0, backShown
}

// Picture names the picture to see now.
func (s *Story) Picture() string {
	if s.backed > 0 {
		return s.Slide().Back
	}
	return s.Slide().Key
}

// hush lets time pass on a slide that waits for silence.
func (s *Story) hush(dt time.Duration) {
	s.backed = max(s.backed-dt, 0)
	if s.silent += dt; s.silent >= s.Slide().Leave {
		s.next()
	}
}

// decide is what happens when a slide waits for a deed and the player does it.
func (s *Story) decide(label string) {
	slide := &s.Slides[s.Now]
	if slide.Asks != "" && s.game.Profile.Answered(slide.Asks) == "" {
		s.game.Profile.Answers = append(s.game.Profile.Answers, answer(slide.Asks, label))
		s.game.save()
		for i := range s.Slides[s.Now+1:] {
			later := &s.Slides[s.Now+1+i]
			*later = s.game.Profile.told(*later)
		}
	}
	if label == slide.Other && slide.Count != "" {
		p := &s.game.Profile
		if p.Counts == nil {
			p.Counts = map[string]int{}
		}
		p.Counts[slide.Count]++
		s.game.save()
	}
	if label == slide.Other && len(slide.Again) > 0 {
		next := slide.Again[0]
		slide.Key, slide.Lines, slide.Again = next.Label, nil, slide.Again[1:]
		if next.Line != "" {
			slide.Lines = []string{next.Line}
		}
		if len(slide.Again) == 0 {
			slide.Other = ""
		}
		s.begin()
		return
	}
	if label == slide.Other && len(slide.Reply) > 0 {
		slide.Lines, slide.Other = slide.Reply, ""
		s.begin()
		return
	}
	s.next()
}

// fallSilent lets somebody do something because the player has not said anything.
func (s *Story) fallSilent() {
	slide := &s.Slides[s.Now]
	slide.Lines, slide.Button, slide.Other, slide.Quiet = []string{slide.Quiet}, "", "", ""
	s.begin()
}

// begin starts what is said on a slide.
func (s *Story) begin() {
	s.Age, s.Line, s.Spoken, s.Selected, s.silent = 0, 0, 0, 0, 0
	s.called, s.backed = 0, 0
	s.layout()
}

// skip goes to the end, or to the next thing that the player has to do or that has to be
// quiet.
func (s *Story) skip() {
	for i, slide := range s.Slides[s.Now:] {
		if slide.waits() || i > 0 && slide.Stands > 0 {
			if i > 0 {
				s.Now += i
				s.begin()
			}
			if slide.waits() {
				s.last()
			}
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
	s.begin()
}

// last goes to the end of what is said on the slide, for whoever skips the rest.
func (s *Story) last() {
	s.Line, s.Spoken = max(len(s.Slide().Lines)-1, 0), 0
	rush(s.Saying(), &s.Spoken)
	s.layout()
}

// Update handles one frame: input first, then time passes.
func (s *Story) Update(in Input, dt time.Duration) {
	if in.Back && !s.early() && len(s.Slide().Looks) > 0 {
		s.next()
		return
	}
	if in.Back && !s.early() && s.Slide().Leave == 0 {
		s.skip()
		return
	}
	s.press(in)
	s.Age += dt
	s.Spoken += dt
	if s.Slide().Leave > 0 {
		s.hush(dt)
		s.layout()
		return
	}
	if s.Asking() && s.Slide().Quiet != "" {
		if s.silent += dt; s.silent >= quietFor {
			s.fallSilent()
		}
	}
	s.layout()
}

// Named reports whether the plate with the rest of its name is back on the ship.
func (p *Profile) Named() bool { return slices.Contains(p.Seen, twoBowls.Key) }
