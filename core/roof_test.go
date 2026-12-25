package core

import (
	"slices"
	"testing"
)

// complete is a game with so many parts of the ship.
func complete(parts int) *Game {
	g := NewGame(Options{})
	for _, part := range Parts[:parts] {
		g.Profile.Challenges = append(g.Profile.Challenges, part.Area+"/"+bossKey)
	}
	return g
}

func TestTheRoofOpensWithTheSixthPart(t *testing.T) {
	for parts := range len(Parts) + 1 {
		g := complete(parts)
		g.Profile.Rank = 50 // which does not help
		if parts == len(Parts) {
			g.Profile.Rank = 1 // and is not needed
		}
		g.showMap("ship")
		if g.Screen.(*Map).Spot().Key != firstLight.ID { // it is chosen once the story leads there
			tap(t, g, firstLight.Place)
		}
		tap(t, g, textGo)
		if m, ok := g.Screen.(*Menu); (ok && m.Kind == Briefing) != (parts == len(Parts)) {
			t.Errorf("with %d parts the roof is open: %v", parts, ok)
		}
		if note, _ := g.Note(); parts < len(Parts) && note != "Needs 6 ship parts. The bosses have them" {
			t.Errorf("the closed roof answers %q", note)
		}
	}
}

func TestTheRoofHasNoScouts(t *testing.T) {
	g := complete(len(Parts))
	g.Profile.Gold = 1000
	g.showBriefing(firstLight)
	if i := g.Screen.(*Menu).with(KeyY); i >= 0 {
		t.Error("a scout can be hired")
	}
}

// The talk comes before the first fight, the epilogue after the first victory.
func TestTheFinaleTellsItsStoryOnce(t *testing.T) {
	g := complete(len(Parts))
	slides := func(want []Slide) {
		t.Helper()
		for i := range want {
			s, ok := g.Screen.(*Story)
			if !ok || s.Slide().Key != want[i].Key {
				t.Fatalf("%T instead of slide %s", g.Screen, want[i].Key)
			}
			wait(g, slideAfter+frame)
			tap(t, g, textContinue)
		}
	}
	fight := func(win bool) {
		t.Helper()
		r, ok := g.Screen.(*Run)
		if !ok || !r.Area.Mirror {
			t.Fatalf("%T instead of the fight", g.Screen)
		}
		if win {
			r.Enemy.HP = 0
		} else {
			r.Hero.HP = 0
		}
		wait(g, continueAfter+2*frame)
		tap(t, g, textContinue)
	}
	atTheRoof := func() {
		t.Helper()
		if m, ok := g.Screen.(*Menu); !ok || m.Kind != Briefing || !m.Area.Mirror {
			t.Fatalf("%T instead of the briefing", g.Screen)
		}
	}
	g.showBriefing(firstLight)
	tap(t, g, textStart)
	slides(meeting)
	fight(false)
	atTheRoof()

	tap(t, g, textStart) // they have met
	fight(true)
	slides(epilogue)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Fatalf("the epilogue leads to %T", g.Screen)
	}
	if g.Profile.Aim() != textFlies {
		t.Errorf("the aim is still %q", g.Profile.Aim())
	}

	g.met = false // the game was closed
	g.showBriefing(firstLight)
	tap(t, g, textStart)
	fight(true)
	atTheRoof()
	g.Update(Input{Back: true}, 0)
	if m, ok := g.Screen.(*Map); !ok || m.Spot().Key != firstLight.ID {
		t.Error("back does not lead to the roof on the map")
	}
}

func TestEveryChallengeOfTheWorldCounts(t *testing.T) {
	w := &Worlds[0]
	i := slices.IndexFunc(w.Achievements, func(a Achievement) bool { return a.Key == "challenges" })
	if _, need := w.Achievements[i].Progress(&Profile{}, w); need != 5*len(Places()) {
		t.Errorf("%q needs %d, want %d", w.Achievements[i].Text, need, 5*len(Places()))
	}
}
