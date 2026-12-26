package core

import (
	"slices"
	"testing"
	"time"
)

func TestRevealEndsWithWhatThePlayerHas(t *testing.T) {
	blade := SkillByID("basic_blade")
	for before := range PartsPerScrap {
		for _, parts := range [][]int{{0, 0}, {0, 4}, {7, 0}, {7, 7}} {
			cards := []Card{{blade, parts[0]}, {blade, parts[1]}}
			r, sum := planReveal(cards, before), before+parts[0]+parts[1]
			if n, pressed := r.Notches(before, r.End), r.Pressed(r.End); n != sum%PartsPerScrap || pressed != sum/PartsPerScrap {
				t.Errorf("%d and %v: %d parts and %d scrap in the end", before, parts, n, pressed)
			}
			for at := time.Duration(0); at < r.End; at += frame {
				if n := r.Notches(before, at); n < 0 || n > PartsPerScrap {
					t.Fatalf("%d and %v: %d full notches at %v", before, parts, n, at)
				}
			}
			if r.End > 7*time.Second || !slices.IsSorted(r.Falls) {
				t.Errorf("%d and %v: rivets fall at %v, the end is at %v", before, parts, r.Falls, r.End)
			}
		}
	}
}

func TestSecondPressShowsEverything(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Loot, g.Profile.Pack = "fire", []string{"fire_ash", "fire_ash"}
	g.goHome()
	p := g.Screen.(*Pack)
	tap(t, g, textOpen)
	wait(g, 5*frame)
	if g.Update(Input{Back: true}, 0); g.Screen != Screen(p) || p.Age < p.Plan.End {
		t.Fatalf("screen %T at %v of %v, want the whole tin", g.Screen, p.Age, p.Plan.End)
	}
	if g.Update(Input{Back: true}, 0); g.Screen == Screen(p) {
		t.Error("the way out is still shut")
	}
}

func TestScoutSaysEveryLineOnce(t *testing.T) {
	g := NewGame(Options{})
	for _, want := range []string{textFirstTin, textScout + ": " + scoutLines["fire"], textRattle} {
		g.Profile.Loot, g.Profile.Pack = "fire", []string{"fire_ash", "fire_sear"}
		g.goHome()
		if p := g.Screen.(*Pack); p.Line != want {
			t.Errorf("%q, want %q", p.Line, want)
		}
		tap(t, g, textOpen)
	}
	for _, a := range Areas {
		if a.Scoutable() && scoutLines[a.ID] == "" {
			t.Errorf("no line for %s", a.Set.Place)
		}
	}
}
