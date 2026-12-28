package core

import (
	"slices"
	"testing"
)

// Nothing leads to a gate that is still shut, but to where the player gets it open.
func TestASequelNeverLeadsToAShutGate(t *testing.T) {
	for i := range sequels {
		s := &sequels[i]
		for n, id := range s.areas {
			a := areaByID(id)
			if n == 0 || a.Quest == "" {
				continue
			}
			g := NewGame(Options{Store: &memStore{}})
			p := &g.Profile
			*p = upTo(id)
			p.Told = slices.DeleteFunc(p.Told, func(key string) bool { return key == a.Quest })
			w := worldByID(s.World)
			if p.MayEnter(a) || p.sequel() != s {
				t.Fatalf("%s: the player is not in front of the gate", id)
			}
			g.showMap(id)
			m := g.Screen.(*Map)
			if want := questByKey(a.Quest).Area; m.Next == nil || m.Next.Key != want || !p.MayEnter(areaByID(want)) {
				t.Errorf("%s is shut and the map leads to %v, want %s", id, m.Next, want)
			}
			if p.Waits(w) == "" {
				t.Errorf("%s: nobody says what is missing", id)
			}
			p.Told = append(p.Told, a.Quest)
			if next := p.next(w); next == nil || next.Key != id {
				t.Errorf("%s is open, but the map leads to %v", id, next)
			}
		}
	}
}
