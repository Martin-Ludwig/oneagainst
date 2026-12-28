package core

import (
	"strings"
	"testing"
	"time"
)

// Everything that an act shows can be looked at, and it goes on from there for a while.
func TestShots(t *testing.T) {
	for _, a := range acts {
		id := a.World.ID
		if a.Sequel != nil {
			id = a.Sequel.Area
		}
		for _, name := range Shots(id) {
			t.Run(name, func(t *testing.T) {
				t.Parallel()
				g := NewGame(Options{Store: &memStore{}})
				g.Shoot(name)
				for range 120 {
					g.Update(Input{}, time.Second/60)
				}
				if r, ok := g.Screen.(*Run); strings.HasPrefix(name, "boss/") && (!ok || r.Outcome == Lost) {
					t.Error("the fight is over")
				}
			})
		}
	}
}

// Whoever stands in front of an area can go in, and has not been there.
func TestUpTo(t *testing.T) {
	for _, a := range acts {
		id := a.first()
		p := upTo(id)
		if area := areaByID(id); p.beaten(id) || !p.MayEnter(area) || !p.Together() {
			t.Errorf("%s: beaten %v, may enter %v, together %v", id, p.beaten(id), p.MayEnter(area), p.Together())
		}
	}
}
