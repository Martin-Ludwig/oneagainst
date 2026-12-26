package core

import (
	"fmt"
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
	for parts := range firstLight.Parts + 1 {
		g := complete(parts)
		g.Profile.Rank = 50 // which does not help
		if parts == firstLight.Parts {
			g.Profile.Rank = 1 // and is not needed
		}
		g.showMap("ship")
		if g.Screen.(*Map).Spot().Key != firstLight.ID { // it is chosen once the story leads there
			tap(t, g, firstLight.Place)
		}
		tap(t, g, textGo)
		if m, ok := g.Screen.(*Menu); (ok && m.Kind == Briefing) != (parts == firstLight.Parts) {
			t.Errorf("with %d parts the roof is open: %v", parts, ok)
		}
		if note, _ := g.Note(); parts < firstLight.Parts && note != "Needs 6 ship parts" {
			t.Errorf("the closed roof answers %q", note)
		}
	}
}

func TestTheRoofHasNoScouts(t *testing.T) {
	g := complete(firstLight.Parts)
	g.Profile.Gold = 1000
	g.showBriefing(firstLight)
	if i := g.Screen.(*Menu).with(KeyY); i >= 0 {
		t.Error("a scout can be hired")
	}
}

// The talk comes before the first fight, the epilogue after the first victory.
func TestTheFinaleTellsItsStoryOnce(t *testing.T) {
	g := complete(firstLight.Parts)
	slides := func(want []Slide) {
		t.Helper()
		for i := range want {
			s, ok := g.Screen.(*Story)
			if !ok || s.Slide().Key != want[i].Key {
				t.Fatalf("%T instead of slide %s", g.Screen, want[i].Key)
			}
			wait(g, max(slideAfter, s.Slide().Stands)+frame)
			tap(t, g, textContinue)
		}
	}
	fight := func(win bool) {
		t.Helper()
		r, ok := g.Screen.(*Run)
		if !ok || !r.Area.Duel {
			t.Fatalf("%T instead of the fight", g.Screen)
		}
		r.Shake = Shake{}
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
		if m, ok := g.Screen.(*Menu); !ok || m.Kind != Briefing || !m.Area.Duel {
			t.Fatalf("%T instead of the briefing", g.Screen)
		}
	}
	g.Profile.Rank = Worlds[1].Rank
	g.Profile.Seen = []string{"visit", "shadow"}
	g.showBriefing(firstLight)
	tap(t, g, textStart)
	slides(meeting.Slides)
	fight(false)
	slides(firstFist.Slides) // it is the first run of this game
	atTheRoof()
	g.Profile.Day = Day{} // the nights are not about this

	tap(t, g, textStart) // they have met
	fight(true)
	slides(ending.Slides)
	slides(afterRoof.Slides)
	for _, want := range []string{"Burn"} { // what the victory brings
		l, ok := g.Screen.(*Lesson)
		if !ok || l.Name != want {
			t.Fatalf("%T instead of the lesson about %s", g.Screen, want)
		}
		wait(g, continueAfter+frame)
		tap(t, g, textContinue)
	}
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Fatalf("the epilogue leads to %T", g.Screen)
	}
	if g.Profile.Aim() != Worlds[1].Aims.Fly {
		t.Errorf("the aim is still %q", g.Profile.Aim())
	}

	g.showBriefing(firstLight)
	tap(t, g, textStart)
	slides(partners.Slides) // this time she fights, too
	fight(true)
	atTheRoof()
	g.Update(Input{Back: true}, 0)
	if m, ok := g.Screen.(*Map); !ok || m.Spot().Key != shipSpot {
		t.Error("the map does not show that the ship flies")
	}
}

// Whoever had won the finale before it was new sees its pictures once, too.
func TestOlderGamesSeeTheFinale(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":9,"challenges":["basic/boss","fire/boss","wild/boss","ritual/boss","clockwork/boss","neon/boss","dawn/boss"]}`)}
	g := NewGame(Options{Store: store})
	if !g.Profile.beaten(firstLight.ID) {
		t.Fatal("the old victory is gone")
	}
	skip := func(first string) {
		t.Helper()
		s, ok := g.Screen.(*Story)
		if !ok || s.Slide().Key != first {
			t.Fatalf("%T instead of the scene %s", g.Screen, first)
		}
		wait(g, lastAfter+frame)
		g.Update(Input{Back: true}, 0)
	}
	win := func() {
		t.Helper()
		r := g.Screen.(*Run)
		r.Shake, r.Enemy.HP = Shake{}, 0
		wait(g, continueAfter+2*frame)
		tap(t, g, textContinue)
	}
	g.enter(firstLight)
	skip(meeting.Slides[0].Key) // no visits, for the ship flies already
	win()
	skip(ending.Slides[0].Key)
	skip(afterRoof.Slides[0].Key) // it does not go with the rest
	g = NewGame(Options{Store: store})
	g.enter(firstLight)
	skip(partners.Slides[0].Key)
	win()
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Briefing {
		t.Errorf("%T, but all of it is known", g.Screen)
	}
}

func TestVisitsComeWithTheParts(t *testing.T) {
	due := func(parts int, seen ...string) (keys []string) {
		g := complete(parts)
		g.Profile.Seen = seen
		g.tellOnce(g.Profile.visits(), func() {})
		if s, ok := g.Screen.(*Story); ok {
			for _, slide := range s.Slides {
				keys = append(keys, slide.Key)
			}
		}
		return keys
	}
	for _, c := range []struct {
		got  []string
		want string
	}{{due(2), "[]"}, {due(3), "[visit]"}, {due(4, "visit"), "[]"}, {due(5, "visit"), "[shadow]"}, {due(5), "[visit shadow]"}} {
		if fmt.Sprint(c.got) != c.want {
			t.Errorf("%v, want %s", c.got, c.want)
		}
	}
}

func TestEveryChallengeOfTheWorldCounts(t *testing.T) {
	w := &Worlds[0]
	i := slices.IndexFunc(w.Achievements, func(a Achievement) bool { return a.Key == "challenges" })
	if _, need := w.Achievements[i].Progress(&Profile{}, w); need != 5*len(w.places()) {
		t.Errorf("%q needs %d, want %d", w.Achievements[i].Text, need, 5*len(w.places()))
	}
}
