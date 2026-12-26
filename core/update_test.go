package core

import "testing"

// A newer version starts by itself on the title, waits for the player in town and is
// never mentioned anywhere else.
func TestUpdate(t *testing.T) {
	ready, renewed := false, 0
	g := NewGame(Options{
		Store: &memStore{data: []byte(`{"seen":["` + prologueKey + `"]}`)},
		Newer: func() bool { return ready }, Renew: func() { renewed++ },
	})
	g.showTown()
	usual := len(g.Screen.(*Menu).Buttons)
	wait(g, frame)
	if n := len(g.Screen.(*Menu).Buttons); n != usual {
		t.Errorf("%d buttons without an update instead of %d", n, usual)
	}

	ready = true
	wait(g, 2*frame)
	if n := len(g.Screen.(*Menu).Buttons); n != usual+1 || renewed > 0 {
		t.Fatalf("%d buttons with an update instead of %d, started %d times", n, usual+1, renewed)
	}
	g.Update(Input{Tap: &Point{UpdateArea.X + 9, UpdateArea.Y + 9}}, frame)
	if renewed != 1 {
		t.Errorf("the button started it %d times", renewed)
	}

	g.showOptions()
	usual = len(g.Screen.(*Menu).Buttons)
	wait(g, frame)
	if n := len(g.Screen.(*Menu).Buttons); n != usual || renewed != 1 {
		t.Error("the options offer the update as well")
	}

	g.showTown()
	g.Screen = &Opening{game: g, next: g.Screen}
	wait(g, frame)
	if renewed < 2 {
		t.Error("the title does not start it")
	}
}
