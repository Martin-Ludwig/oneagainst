package core

import (
	"reflect"
	"testing"
)

// played is a game with progress, in the options.
func played(t *testing.T) (*Game, *memStore) {
	t.Helper()
	store := &memStore{data: []byte(`{"rank":7,"gold":300,"scrap":9,"autoAttack":true,"skills":["fire_ash"]}`)}
	g := NewGame(Options{Store: store})
	tap(t, g, textOptions)
	return g, store
}

func TestResetStartsOver(t *testing.T) {
	g, store := played(t)
	tap(t, g, textReset)
	tap(t, g, textErase)
	if len(store.data) > 0 {
		t.Error("the saved game is still there")
	}
	want := newProfile()
	want.AutoAttack = true // an option, not progress, but the difficulty is asked for again
	if !reflect.DeepEqual(g.Profile, want) {
		t.Errorf("left over: %+v", g.Profile)
	}
	chooseEasy(t, g)
	if _, ok := g.Screen.(*Story); !ok {
		t.Fatalf("a new game begins with %T", g.Screen)
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0) // skips the story
	p := NewGame(Options{Store: store}).Profile
	if p.Rank != 1 || p.Gold != 0 || !p.AutoAttack {
		t.Errorf("saved after the reset: %+v", p)
	}
}

func TestResetAsksFirst(t *testing.T) {
	for name, press := range map[string]func(*Game){
		"back":       func(g *Game) { g.Update(Input{Back: true}, 0) },
		"cancel":     func(g *Game) { tap(t, g, textCancel) },
		"confirm":    func(g *Game) { g.Update(Input{Confirm: true}, 0) },
		"double tap": func(g *Game) { g.Update(Input{Tap: &Point{320, 430}}, 0) },
	} {
		g, store := played(t)
		g.Update(Input{Tap: &Point{320, 430}}, 0)
		if m := g.Screen.(*Menu); m.Kind != ResetQuestion {
			t.Fatal("nobody asks")
		}
		press(g)
		if m, ok := g.Screen.(*Menu); !ok || m.Kind != OptionList || g.Profile.Rank != 7 || len(store.data) == 0 {
			t.Errorf("%s does not lead back to the options with everything kept", name)
		}
	}
}
