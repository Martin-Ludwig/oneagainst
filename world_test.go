package main

import (
	"testing"

	"oneagainst/core"
)

// A figure that is missing in the atlas would stop the game at the first fight.
func TestEveryAreaIsPainted(t *testing.T) {
	for _, a := range core.Areas {
		s, ok := sceneries[a.Place]
		if !ok {
			t.Errorf("%s has no scenery", a.Place)
		}
		for _, e := range append([]core.EnemyKind{a.Boss}, a.Enemies...) {
			l, ok := looks[e.Name]
			if !ok || atlas[l.figure]["idle"] == nil || atlas[l.figure]["slash"] == nil {
				t.Errorf("%s: %s has no figure", a.Place, e.Name)
			}
		}
		for _, name := range picturesOf(a.Set) {
			if !have(name) {
				t.Errorf("%s: no picture %s", a.Place, name)
			}
		}
		if props[s.flower][0].W == 0 || props[s.tufts][0].W == 0 {
			t.Errorf("%s: no %s or %s among the props", a.Place, s.flower, s.tufts)
		}
	}
}

// Without one of these the browser version would never start.
func TestStartPictures(t *testing.T) {
	for _, name := range startPictures {
		if !have(name) {
			t.Errorf("no picture %s", name)
		}
	}
}
