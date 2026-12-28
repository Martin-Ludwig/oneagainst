package core

import (
	"slices"
	"time"
)

// The end of the first saga. The last fight is not over when its foe stops fighting,
// because the loser still owes something: there is a form to hand in, and only the empty
// one is right. After that the story is played and not only read: the way home, a hatch
// in the floor of a mill and a meal on board. Each step is saved.

// Form is the sheet that asks what the loser owes.
type Form struct {
	ButtonList
	Ticked [len(FormBoxes)]bool
	Line   string // what was said when it came back, empty at first
	Tries  int    // so often it was handed in with something on it
	Age    time.Duration
	then   func()
}

// showForm waits until the form is handed in empty and goes on with then.
func (g *Game) showForm(then func()) {
	f := &Form{then: then}
	f.layout()
	g.Screen = f
}

func (f *Form) layout() {
	f.Buttons = f.Buttons[:0]
	for i, label := range FormBoxes {
		f.Buttons = append(f.Buttons, Button{Label: label, Area: Rect{150, 112 + 80*int32(i), 340, 76}, Do: func() { f.Ticked[i] = !f.Ticked[i] }})
	}
	f.Buttons = append(f.Buttons, Button{Label: textHandIn, Area: deedArea, Disabled: f.Age < slideAfter, Do: f.handIn})
}

func (f *Form) handIn() {
	if !slices.Contains(f.Ticked[:], true) {
		f.then()
		return
	}
	f.Tries++
	f.Line = textAlwaysSo
	if f.Tries >= hintsAt {
		f.Line = textLeaveEmpty
	}
	f.Ticked, f.Age, f.Selected = [len(FormBoxes)]bool{}, 0, 0
}

// Update handles one frame: input first, then time passes. There is no way back.
func (f *Form) Update(in Input, dt time.Duration) {
	f.press(in)
	f.Age += dt
	f.layout()
}

// handOver leads from the last fight to the form, the first time it is won. The result of
// the fight comes after it, for until then nothing is decided.
func (r *Run) handOver() {
	if g := r.game; !r.Passes() && !g.Profile.Returned() {
		g.settleCase(func() { g.Screen = r })
	}
}

// settleCase tells what comes between the last fight and its result.
func (g *Game) settleCase(then func()) {
	g.tellOnce([]Scene{lastDrawer}, func() {
		g.showForm(func() { g.tellOnce([]Scene{g.Profile.nothingOwed()}, then) })
	})
}

// resume goes on where the end of the saga was left when the game was closed.
func (g *Game) resume() {
	home := func() { g.tellOnce([]Scene{flightHome}, g.goHome) }
	switch p := &g.Profile; {
	case p.owes():
		g.settleCase(home)
	case p.Returned() && !p.saw(flightHome):
		home()
	default:
		if left := p.untold(p.interrupted()); len(left) > 0 {
			g.tellOnce(left, g.resume)
			return
		}
		g.goHome()
	}
}

// owes reports whether the last fight was won and the form still lies there, because the
// game was closed in between.
func (p *Profile) owes() bool { return p.beaten(lowestDrawer.ID) && p.Gone() }

// Returned reports whether she is back after she had left.
func (p *Profile) Returned() bool { return p.has(owedKey) }

// nothingOwed is the end of all cases. What she says about her bowl depends on what the
// player did while she was away.
func (p *Profile) nothingOwed() Scene {
	s := Scene{Key: owedKey, Slides: slices.Clone(owedSlides)}
	bowl := &s.Slides[len(s.Slides)-1]
	if bowl.Lines = []string{textBowlKept}; p.has(soupKey) {
		bowl.Lines = []string{textBowlWarm}
	}
	return s
}

// The steps after the last fight.

// homeStep is a scene that waits at a spot of the first world.
type homeStep struct {
	Spot  string
	To    string // the spot that the scene leads to, empty if it is the same
	Label string
	Aim   string
	Scene func(p *Profile) Scene
}

// homeSteps are in the order in which they come.
var homeSteps = [...]homeStep{
	{Spot: "millstead", Label: textVisit, Aim: textMillAim, Scene: func(*Profile) Scene { return underTheMill }},
	{Spot: shipSpot, Label: textGoAboard, Aim: textFeastAim, Scene: (*Profile).feast},
}

// home is the step that waits now, nil if there is none. A sequel begins with one as well.
func (p *Profile) home() *homeStep {
	if !p.has(flightHome.Key) {
		return nil
	}
	if step := p.begin(); step != nil {
		return step
	}
	if step := p.farewell(); step != nil {
		return step
	}
	for i := range homeSteps {
		if s := &homeSteps[i]; !p.saw(s.Scene(p)) {
			return s
		}
	}
	return nil
}

// farewell is the end of a world without a finale. It waits in the last of its areas until
// that is won and nobody there has a wish left.
func (p *Profile) farewell() *homeStep {
	for i := range Worlds {
		w := &Worlds[i]
		if w.Finale.Set != nil || w.Ending.Key == "" || p.saw(w.Ending) {
			continue
		}
		wish := slices.ContainsFunc(w.Host, func(q Quest) bool { return !slices.Contains(p.Told, q.Key) })
		if last := w.Areas[len(w.Areas)-1]; p.beaten(last.ID) && !wish {
			return &homeStep{Spot: last.ID, Label: textVisit, Aim: w.Aims.Find, Scene: func(*Profile) Scene { return w.Ending }}
		}
	}
	return nil
}

// Calls reports whether the way home goes on at a spot.
func (p *Profile) Calls(s *Spot) bool {
	step := p.home()
	return step != nil && step.Spot == s.Key
}

// feast is the last scene of the saga. A line about the window comes only if somebody got
// it once.
func (p *Profile) feast() Scene {
	s := Scene{Key: feastKey, Slides: slices.Clone(feastSlides)}
	line := map[string]string{"riva": textSundaysRiva, "tau": textSundaysTau}[p.Answered("window")]
	i := slices.IndexFunc(s.Slides, func(s Slide) bool { return s.Key == "recipe" })
	if line != "" {
		s.Slides[i].Lines = append(slices.Clone(s.Slides[i].Lines), line)
	}
	return s
}

// BoxSearch is the way to the one box out of many that holds the rest of a sea. The frozen
// drop around the neck of the hero pulls into its direction. A wrong box costs nothing.
type BoxSearch struct {
	ButtonList
	Line   string
	Opened [searchBoxes]bool
	Found  bool
	Age    time.Duration
	right  int
	then   func()
	game   *Game
}

// showSearch lets the player look for the box and goes on with then.
func (g *Game) showSearch(then func()) {
	s := &BoxSearch{Line: textDropPulls, right: 1 + g.rng.IntN(searchBoxes-2), then: then, game: g}
	s.layout()
	g.Screen = s
}

// At is the box that is looked for.
func (s *BoxSearch) At() int { return s.right }

func (s *BoxSearch) layout() {
	s.Buttons = s.Buttons[:0]
	if s.Found {
		s.Buttons = []Button{{Label: textContinue, Area: Rect{0, 0, 640, 480}, Disabled: s.Age < continueAfter, Do: s.then}}
		return
	}
	for i := range searchBoxes {
		s.Buttons = append(s.Buttons, Button{Label: textOneSea, Area: Rect{10 + 124*int32(i), 196, 120, 150}, Do: func() { s.open(i) }})
	}
}

func (s *BoxSearch) open(i int) {
	s.Opened[i] = true
	switch {
	case i < s.right:
		s.Line = textPullsRight
	case i > s.right:
		s.Line = textPullsLeft
	default:
		s.Line, s.Found, s.Age, s.Selected = textDropWarm, true, 0, 0
		s.game.Profile.Seen = append(s.game.Profile.Seen, searchKey)
		s.game.save()
	}
}

// Update handles one frame: input first, then time passes.
func (s *BoxSearch) Update(in Input, dt time.Duration) {
	if in.Back && !s.Found {
		s.game.showMap(s.game.at)
		return
	}
	s.press(in)
	s.Age += dt
	s.layout()
}

// warm heats the soup in the bowl of the one who is gone. It brings nothing, and nobody
// suggests it.
func (g *Game) warm() {
	g.tell(textWarmSoup)
	if p := &g.Profile; !p.has(soupKey) {
		p.Seen = append(p.Seen, soupKey)
		g.save()
	}
}

// helperAtHome is what whoever stood at the ring says after a lost run, once each.
func (p *Profile) helperAtHome() (Slide, bool) {
	for i := range Helpers {
		h := &Helpers[i]
		if h.Key != p.Aided || h.Lost == "" || slices.Contains(p.Evenings, h.Key) {
			continue
		}
		p.Evenings = append(p.Evenings, h.Key)
		return Slide{Key: "care_" + h.Key, Lines: []string{h.Lost}}, true
	}
	return Slide{}, false
}

// aided remembers who has to look after the hero tonight.
func (r *Run) aided() {
	p := &r.game.Profile
	if p.Aided = ""; r.Ring == nil {
		return
	}
	h := r.Ring.Next()
	if r.Ring.Last != nil {
		h = r.Ring.Last
	}
	if h.Lost == "" {
		h = &Helpers[0]
	}
	p.Aided = h.Key
}
