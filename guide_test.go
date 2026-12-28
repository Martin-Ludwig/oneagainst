package main

import (
	"testing"

	"oneagainst/core"
)

// Every entry of the guide has a sign, all its letters and enough room, for a new player
// and for one who has done everything.
func TestGuideFits(t *testing.T) {
	for _, c := range append(chaptersOf(t, `{"rank": 1}`), chaptersOf(t, allDone)...) {
		if _, ok := marks[c.Key]; !ok {
			t.Errorf("%s has no sign", c.Name)
		}
		for _, e := range c.Entries {
			for _, r := range e.Name + e.Text {
				if _, ok := faces[0].letters[r]; !ok && r != ' ' {
					t.Errorf("%q: there is no %q", e.Text, r)
				}
			}
			if n := len(lines(e.Name, 2, 134)); n > 3 {
				t.Errorf("%q needs %d lines", e.Name, n)
			}
			z, width, rows := float32(3), float32(600), 4
			switch {
			case !e.Known:
				width = 450
			case e.Foe != nil:
				z, width, rows = 2, 460, 1
			case e.Status != 0:
				z, rows = 2, 2
			case e.Area != nil:
				rows = 2
			}
			if n := len(lines(e.Text, z, width)); n > rows {
				t.Errorf("%q needs %d lines", e.Text, n)
			}
			if e.Key == "" {
				continue
			}
			if _, ok := guideMarks[e.Key]; ok {
				if _, ok := marks[guideMarks[e.Key]]; !ok {
					t.Errorf("%q has a sign that is not there", e.Name)
				}
			} else if _, ok := termMarks[e.Key]; !ok {
				t.Errorf("%q has no sign", e.Name)
			}
		}
	}
}

const allDone = `{"rank": 9, "seen": ["ending", "case"], "nights": {"ritual": 1}, "challenges": ["basic/boss", "fire/boss", "wild/boss", "ritual/boss", "clockwork/boss", "neon/boss", "dawn/boss"]}`

// saved is a store with a fixed game.
type saved string

func (s saved) Load() ([]byte, error) { return []byte(s), nil }
func (s saved) Save([]byte) error     { return nil }
func (s saved) Aside([]byte) error    { return nil }

// chaptersOf opens the guide in a saved game.
func chaptersOf(t *testing.T, game string) []core.Chapter {
	t.Helper()
	g := core.NewGame(core.Options{Store: saved(game)})
	for _, b := range g.Screen.(*core.Menu).Buttons {
		if b.Label == "Guide" {
			b.Do()
			return g.Screen.(*core.Guide).Chapters
		}
	}
	t.Fatal("no guide in the main menu")
	return nil
}
