package core

import "testing"

func at(t *testing.T, g *Game) string {
	t.Helper()
	m, ok := g.Screen.(*Map)
	if !ok {
		t.Fatalf("%T instead of the map", g.Screen)
	}
	return m.Spot().Key
}

func TestEveryAreaIsOnTheMap(t *testing.T) {
	for i := range Worlds {
		w := &Worlds[i]
		areas := 0
		for j := range w.Spots {
			if s := &w.Spots[j]; s.Area() != nil {
				areas++
			} else if s.Name == "" || (s.Key != shipSpot && !s.Town()) {
				t.Errorf("%s: %q is neither an area nor a town nor the ship", w.Name, s.Key)
			}
		}
		if want := len(w.places()); areas != want {
			t.Errorf("%s: %d areas on the map, want %d", w.Name, areas, want)
		}
	}
}

// A new player only presses the bright buttons and ends up in the first fight.
func TestTheMapLeadsANewPlayerToTheMeadow(t *testing.T) {
	press := map[string]func(g *Game, label string){
		"tapping": func(g *Game, label string) { tap(t, g, label) },
		"keys":    func(g *Game, _ string) { g.Update(Input{Confirm: true}, 0) },
	}
	for name, press := range press {
		g := NewGame(Options{})
		press(g, textExplore)
		if at(t, g) != "basic" {
			t.Errorf("%s: the map opens at %q", name, at(t, g))
		}
		press(g, textGo)
		press(g, textStart)
		if r, ok := g.Screen.(*Run); !ok || r.Area.ID != "basic" {
			t.Errorf("%s: %T instead of the fight", name, g.Screen)
		}
	}
}

func TestTappingASpotOnlyDescribesIt(t *testing.T) {
	g := NewGame(Options{})
	g.showMap("basic")
	tap(t, g, "Millstead")
	if at(t, g) != "millstead" {
		t.Fatalf("at %q", at(t, g))
	}
	tap(t, g, "Millstead") // the same again goes there
	if s, ok := g.Screen.(*Story); !ok || s.Slide().Key != "town_millstead" {
		t.Fatalf("%T instead of the town", g.Screen)
	}
	wait(g, slideAfter+frame)
	tap(t, g, textContinue)
	if at(t, g) != "millstead" {
		t.Errorf("back from the town at %q", at(t, g))
	}
	tap(t, g, "Tiebreaker")
	tap(t, g, textView)
	if _, ok := g.Screen.(*Ship); !ok {
		t.Fatalf("%T instead of the ship", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	if at(t, g) != shipSpot {
		t.Errorf("back from the ship at %q", at(t, g))
	}
}

func TestAShutSpotSaysWhatItNeeds(t *testing.T) {
	g := NewGame(Options{})
	g.showMap("basic")
	tap(t, g, "Graveyard")
	for _, label := range [...]string{textGo, "Graveyard"} {
		g.note, g.noted = "", 0
		tap(t, g, label)
		if note, _ := g.Note(); note != "Opens at rank 3. Win runs to rank up" || at(t, g) != "ritual" {
			t.Errorf("%s: %q", label, note)
		}
	}
}

// The story goes on in an open area, whatever a saved game looks like.
func TestTheMapShowsWhereTheStoryGoesOn(t *testing.T) {
	tests := []struct {
		rank   int
		beaten []string
		want   string
	}{
		{1, nil, "basic"},
		{1, []string{"basic"}, "basic"}, // to rank up
		{2, []string{"basic"}, "fire"},
		{2, []string{"basic", "fire", "wild"}, "wild"},
		{9, []string{"wild", "neon"}, "basic"},
		{4, []string{"basic", "fire", "wild", "ritual"}, "clockwork"},
		{1, []string{"basic", "fire", "wild", "ritual", "clockwork", "neon"}, "dawn"},
		{9, []string{"basic", "fire", "wild", "ritual", "clockwork", "neon", "dawn"}, ""},
	}
	for _, test := range tests {
		p := Profile{Rank: test.rank}
		for _, a := range test.beaten {
			p.Challenges = append(p.Challenges, a+"/"+bossKey)
		}
		got := ""
		if s := p.next(&Worlds[0]); s != nil {
			got = s.Key
		}
		if got != test.want {
			t.Errorf("rank %d, %v: %q, want %q", test.rank, test.beaten, got, test.want)
		}
	}
}

// Whoever chose another spot finds it again, until the story moves on.
func TestTheMapRemembersTheSpot(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textExplore)
	tap(t, g, "Highbough")
	g.Update(Input{Back: true}, 0)
	tap(t, g, textExplore)
	if at(t, g) != "highbough" {
		t.Errorf("at %q", at(t, g))
	}
	g.Profile.Rank, g.Profile.Challenges = 2, []string{"basic/" + bossKey}
	g.showMap("basic")
	if at(t, g) != "fire" {
		t.Errorf("the story goes on at %q", at(t, g))
	}
}

func TestTheHeroWalksTheRoad(t *testing.T) {
	g := NewGame(Options{})
	g.showMap("basic")
	m := g.Screen.(*Map)
	if x, y, walks, _ := m.Hero(); x != 60 || y != 326 || !walks {
		t.Errorf("starts at %v, %v, walks %v", x, y, walks)
	}
	wait(g, walkTime+frame)
	for i := range m.World.Spots {
		m.focus(i)
		wait(g, walkTime+frame)
		x, y, walks, _ := m.Hero()
		if at := m.Spot().At; apart(Point{int32(x + 0.5), int32(y + 0.5)}, at) > 1 || walks {
			t.Errorf("%s: at %v, %v, walks %v", m.Spot().Key, x, y, walks)
		}
	}
	m.focus(0)
	wait(g, walkTime-2*frame) // the last bit from the meadow to the ship
	if _, _, walks, left := m.Hero(); !walks || !left {
		t.Errorf("walks %v, left %v", walks, left)
	}
}

// From the bar the d-pad leads back to the spot it describes.
func TestUpFromTheBarLeadsBack(t *testing.T) {
	g := NewGame(Options{})
	g.showMap("basic")
	m := g.Screen.(*Map)
	m.Selected = m.Action()
	g.Update(Input{Up: true}, 0)
	if m.Selected != m.Focus {
		t.Errorf("at %q", m.Buttons[m.Selected].Label)
	}
}

// The sign of an area hangs beside it, and that is what everybody taps.
func TestTappingTheSignOfAnArea(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Rank = 9
	g.showMap("ship")
	for i := range Worlds[0].Spots {
		s := &Worlds[0].Spots[i]
		if s.Area() == nil || g.Profile.Spot(s) != SpotOpen {
			continue
		}
		r := s.Sign()
		for _, p := range [...]Point{{r.X, r.Y}, {r.X + r.W/2, r.Y + r.H/2}, {r.X + r.W - 1, r.Y + r.H - 1}} {
			g.showMap("ship")
			g.Update(Input{Tap: &p}, 0)
			if at(t, g) != s.Key {
				t.Errorf("tapping %v leads to %s, want %s", p, at(t, g), s.Key)
			}
		}
	}
}
