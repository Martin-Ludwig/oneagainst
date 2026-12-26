package core

import (
	"slices"
	"testing"
	"time"
)

// lose loses a run into an area and goes home.
func lose(t *testing.T, g *Game, a Area) {
	t.Helper()
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake, r.Hero.HP = Shake{}, 0
	wait(g, continueAfter+2*frame)
	tap(t, g, textContinue)
}

// told is the picture of the scene that is shown, empty if there is none.
func told(g *Game) string {
	if s, ok := g.Screen.(*Story); ok {
		return s.Slide().Key
	}
	return ""
}

func TestTheFirstRunEndsAlone(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	r.leave() // given up
	if told(g) != "" {
		t.Error("a run that was given up ends with a scene")
	}
	lose(t, g, Areas[0])
	if told(g) != "fist" {
		t.Fatalf("%T after the first run", g.Screen)
	}
	pastStory(t, g)
	beat(t, g, 0)
	g.Screen.(*Run).leave()
	if told(g) == "fist" {
		t.Error("it is told twice")
	}
}

// Whoever has seen a scene before something was added to it sees that at the next start.
func TestAdditionsAreCaughtUp(t *testing.T) {
	for name, c := range map[string]struct {
		seen []string
		want []string
	}{
		"new":          {nil, nil},
		"first world":  {[]string{"ending"}, []string{"fist"}},
		"side by side": {[]string{"ending", "duo", "dusk"}, []string{"fist", "nudge"}},
		"at the fair":  {[]string{"ending", "duo", "six"}, []string{"fist", "nudge", "whom"}},
		"all of it":    {[]string{"ending", "duo", "six", "bowls", "deep", "chairs", "basin"}, []string{"fist", "nudge", "whom", "room", "quarrel"}},
		"told already": {[]string{"ending", "fist", "duo", "nudge"}, nil},
	} {
		g := NewGame(Options{})
		g.Profile.Seen = append([]string{prologueKey}, c.seen...)
		g.Open()
		g.Update(Input{Confirm: true}, 0)
		var got []string
		if s, ok := g.Screen.(*Story); ok {
			for _, slide := range s.Slides {
				if !slices.Contains(got, slide.Key) {
					got = append(got, slide.Key)
				}
				if len(slide.Lines) > 2 {
					t.Errorf("%s: %q has too many lines", name, slide.Key)
				}
			}
			pastStory(t, g)
		}
		if !slices.Equal(got, c.want) {
			t.Errorf("%s: %q, want %q", name, got, c.want)
		}
		if left := g.Profile.missed(); len(left) > 0 {
			t.Errorf("%s: %d scenes come again", name, len(left))
		}
	}
}

// Between the quarrel and its end lies a run, also for whoever sees both late.
func TestTheQuarrelLastsForARun(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Seen = []string{prologueKey, "ending", "duo", "deep", chairs}
	g.Open()
	g.Update(Input{Confirm: true}, 0)
	pastStory(t, g)
	if !g.Profile.shake().Averse || g.Profile.saw(promise) {
		t.Fatal("the quarrel is over at once")
	}
	lose(t, g, Areas[0])
	if told(g) != "promise" {
		t.Fatalf("%T after the run", g.Screen)
	}
	pastStory(t, g)
	if g.Profile.shake().Averse {
		t.Error("they still do not look at each other")
	}
}

// Whoever plays it now sees both in their places and not again.
func TestAdditionsArePartsOfTheirScenes(t *testing.T) {
	g := NewGame(Options{})
	scenes := append(slices.Clone(visits), ending, partners, sixOpening, twoBowls)
	home := g.Screen
	g.tellOnce(scenes, func() { g.Screen = home })
	pastStory(t, g)
	for told(g) != "" { // some wait for a deed
		wait(g, slideAfter+frame)
		g.Update(Input{Confirm: true}, 0)
	}
	for _, a := range append(slices.Clone(additions), lateMakeUp) {
		if a.Key != firstFist.Key && !g.Profile.saw(a.Scene) {
			t.Errorf("%s is not told with %s", a.Key, a.In)
		}
	}
}

func TestEvenings(t *testing.T) {
	for _, w := range Worlds {
		for _, seen := range [][]string{{firstFist.Key}, {firstFist.Key, "ending"}} {
			g := NewGame(Options{})
			g.Profile.Seen = append(seen, w.Arrival.Key)
			usual := g.Profile.evenings().Usual
			var got []string
			for range 2 * len(usual) {
				g.Profile.LostInARow = 0
				lose(t, g, Areas[0])
				if s, ok := g.Screen.(*Story); ok {
					got = append(got, s.Slide().Lines[0])
				}
				pastStory(t, g)
				if m, ok := g.Screen.(*Menu); !ok || m.Kind != Briefing {
					t.Fatalf("%s: the evening leads to %T", w.Name, g.Screen)
				}
			}
			n := len(usual)
			if len(got) != 2*n || !slices.Equal(got[:n], got[n:]) {
				t.Errorf("%s: %q", w.Name, got)
			}
			slices.Sort(got[:n])
			if len(slices.Compact(got[:n])) != n {
				t.Errorf("%s: one comes again before all were there: %q", w.Name, got)
			}
		}
	}
}

func TestThreeLostRunsBringTheRareEvening(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Seen = []string{firstFist.Key}
	rare := Worlds[0].Evenings.Rare.Key
	for i, want := range []bool{false, false, true, false} {
		lose(t, g, Areas[0])
		if got := told(g) == rare; got != want {
			t.Errorf("lost %d times: rare %v", i+1, got)
		}
		pastStory(t, g)
	}
	beat(t, g, 0)
	if g.Profile.LostInARow != 0 {
		t.Error("a victory does not count")
	}
}

// The greeting never keeps anybody waiting: a press ends it and counts.
func TestTheHandshake(t *testing.T) {
	g := NewGame(Options{})
	if startMeadow(t, g).Shake.On() {
		t.Fatal("he greets nobody")
	}
	g.Profile.Seen = []string{"ending", "duo", "nudge"}
	g.startRun(Areas[0])
	r := g.Screen.(*Run)
	if !r.Shake.On() || shakeLasts >= time.Second {
		t.Fatal("no greeting, or a long one")
	}
	wait(g, shakeLasts/2)
	if r.Time > 0 {
		t.Error("the fight goes on without them")
	}
	g.Update(Input{Key: KeyL}, frame)
	if r.Shake.On() || r.Hero.Bar.Move == nil {
		t.Error("a press does not begin the fight")
	}
	r.nextStage()
	if r.Shake.On() {
		t.Error("they greet each other before every foe")
	}
	g.startRun(goodNight)
	if g.Screen.(*Run).Shake.On() {
		t.Error("she is asleep")
	}
}

func TestGestures(t *testing.T) {
	his, hers := &Move{Big: true, Skill: SkillByID("basic_blade")}, &Move{Skill: SkillByID("basic_breather")}
	his.Effects = []Effect{{Do: doDamage, Amount: 1}}
	blow := &Move{Big: true, Skill: his.Skill, Effects: his.Effects}
	for name, c := range map[string]struct {
		set  func(r *Run)
		low  bool
		want Gesture
	}{
		"nothing": {func(r *Run) {}, true, NoGesture},
		"healed in need": {func(r *Run) {
			r.Hero.Last, r.Hero.Hits = Landing{Move: hers}, []Hit{{HP: 9}}
		}, true, Thanks},
		"healed": {func(r *Run) {
			r.Hero.Last, r.Hero.Hits = Landing{Move: hers}, []Hit{{HP: 9}}
		}, false, NoGesture},
		"shielded":  {func(r *Run) { r.Enemy.Last = Landing{Move: blow, Blocked: 3} }, false, Relief},
		"hit":       {func(r *Run) { r.Enemy.Last = Landing{Move: blow} }, false, NoGesture},
		"finished":  {func(r *Run) { r.Hero.Last, r.Enemy.HP = Landing{Move: his}, 0 }, false, Praise},
		"by poison": {func(r *Run) { r.Enemy.HP = 0 }, false, NoGesture},
		"close":     {func(r *Run) { r.Hero.Last, r.Hero.HP, r.Enemy.HP = Landing{Move: his}, narrowHP, 0 }, true, Rest},
	} {
		g := NewGame(Options{})
		g.Profile.Seen = []string{"ending", "duo"}
		g.startRun(Areas[0])
		r := g.Screen.(*Run)
		c.set(r)
		if r.react(c.low, frame); r.Moment.Gesture != c.want {
			t.Errorf("%s: %v, want %v", name, r.Moment.Gesture, c.want)
		}
		r.Moment, r.Hero.Duo = Moment{}, false
		if r.react(c.low, frame); r.Moment.Gesture != NoGesture {
			t.Errorf("%s: a gesture for nobody", name)
		}
	}
}
