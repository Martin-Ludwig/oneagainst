package core

import "testing"

// The title stands before the town and before the story of a new player, and
// every kind of press leads on.
func TestTitleComesFirst(t *testing.T) {
	for name, in := range map[string]Input{
		"tap": {Tap: &Point{320, 240}}, "A": {Confirm: true}, "B": {Back: true}, "start": {Pause: true}, "X": {Key: KeyX},
	} {
		for _, store := range []Store{&memStore{data: []byte(`{"difficulty":"easy","seen":["` + prologueKey + `"]}`)}, &memStore{}} {
			g := NewGame(Options{Store: store})
			first := g.Screen
			g.Open()
			wait(g, frame)
			if _, ok := g.Screen.(*Opening); !ok {
				t.Fatalf("%T instead of the title", g.Screen)
			}
			g.Update(in, frame)
			if g.Screen != first {
				t.Errorf("%s leads to %T instead of %T", name, g.Screen, first)
			}
		}
	}
}
