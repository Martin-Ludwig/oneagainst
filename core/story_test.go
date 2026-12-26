package core

import "testing"

// Only a game that was never saved begins with the story.
func TestTheStoryBeginsOnce(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	chooseEasy(t, g)
	s, ok := g.Screen.(*Story)
	if !ok {
		t.Fatalf("a new game begins with %T", g.Screen)
	}
	for i := range prologue {
		if s.Now != i {
			t.Fatalf("slide %d, want %d", s.Now, i)
		}
		g.Update(Input{Confirm: true}, 0) // too early
		if s.Now != i {
			t.Fatal("a stray press skips a slide")
		}
		wait(g, slideAfter+frame)
		g.Update(Input{Tap: &Point{300, 300}}, 0)
	}
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Fatalf("the story leads to %T", g.Screen)
	}
	if _, ok := NewGame(Options{Store: store}).Screen.(*Menu); !ok {
		t.Error("the story begins again")
	}
}

func TestTheStoryCanBeSkipped(t *testing.T) {
	for name, in := range map[string]Input{"back": {Back: true}, "tap": {Tap: &Point{600, 30}}} {
		g := NewGame(Options{Store: &memStore{}})
		chooseEasy(t, g)
		wait(g, slideAfter+frame)
		g.Update(in, 0)
		if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
			t.Errorf("%s does not skip the story", name)
		}
	}
}

func TestOldGamesGoOnWithoutTheStory(t *testing.T) {
	for _, data := range []string{`{"rank":3}`, `{}`, `broken`} {
		if _, ok := NewGame(Options{Store: &memStore{data: []byte(data)}}).Screen.(*Menu); !ok {
			t.Errorf("%s begins with the story", data)
		}
	}
}

func TestSlidesHaveAtMostTwoLines(t *testing.T) {
	for _, s := range prologue {
		if len(s.Lines) > 2 {
			t.Errorf("%s has %d lines", s.Key, len(s.Lines))
		}
	}
}

// Whoever knows only an older prologue sees the new one once, behind the title.
func TestOldPlayersSeeTheNewPrologueOnce(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":3,"difficulty":"easy"}`)}
	for _, want := range []bool{true, false} {
		g := NewGame(Options{Store: store})
		g.Open()
		g.Update(Input{Confirm: true}, 0)
		_, told := g.Screen.(*Story)
		if told != want {
			t.Fatalf("prologue %v, want %v", told, want)
		}
		if told {
			wait(g, slideAfter+frame)
			g.Update(Input{Back: true}, 0)
			if _, still := g.Screen.(*Story); still || g.Profile.Rank != 3 {
				t.Errorf("%T with rank %d after it", g.Screen, g.Profile.Rank)
			}
		}
	}
}

// A second press of B right after a screen must not take away a scene for good.
func TestNoStrayPressSkipsAScene(t *testing.T) {
	for name, in := range map[string]Input{"B": {Back: true}, "Skip": {Tap: &Point{600, 20}}} {
		g, past := NewGame(Options{}), false
		g.showStory(prologue, func() { past = true })
		g.Update(in, frame)
		if past {
			t.Errorf("%s skips a story that nobody saw", name)
		}
		wait(g, slideAfter+frame)
		if g.Update(in, frame); !past {
			t.Errorf("%s does not skip it later", name)
		}
	}
}
