package core

import (
	"slices"
	"testing"
)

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
			} else if s.Name == "" || (s.Stop == nil && j > 0 && !s.Soon && !s.Town()) {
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
	g.Profile.Challenges = []string{"basic/" + bossKey}
	g.showMap("basic")
	tap(t, g, "Millstead")
	if at(t, g) != "millstead" {
		t.Fatalf("at %q", at(t, g))
	}
	tap(t, g, "Millstead") // the same again goes there
	if s, ok := g.Screen.(*Story); !ok || s.Slide().Key != "town_millstead" {
		t.Fatalf("%T instead of the town", g.Screen)
	}
	hearOut(g)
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
		if note, _ := g.Note(); note != "Opens at rank 3" || at(t, g) != "ritual" {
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
		{9, []string{"basic", "fire", "wild", "ritual", "clockwork", "neon", "dawn"}, shipSpot},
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
	g.Profile.Challenges = []string{"basic/" + bossKey}
	tap(t, g, textExplore)
	tap(t, g, "Highbough")
	g.Update(Input{Back: true}, 0)
	tap(t, g, textExplore)
	if at(t, g) != "highbough" {
		t.Errorf("at %q", at(t, g))
	}
	g.Profile.Rank = 2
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
	g.Profile.Rank = 9
	for i, s := range m.Spots {
		if g.Profile.Spot(s) == SpotShut {
			continue
		}
		m.focus(i)
		wait(g, walkTime+frame)
		if x, y, walks, _ := m.Hero(); x != float32(s.At.X) || y != float32(s.At.Y) || walks {
			t.Errorf("%s: at %v, %v, walks %v", s.Key, x, y, walks)
		}
	}
	m.focus(0)
	wait(g, walkTime-2*frame) // the last bit from the meadow to the ship
	if _, _, walks, left := m.Hero(); !walks || !left {
		t.Errorf("walks %v, left %v", walks, left)
	}
}

// The hero neither goes to a shut area nor through one, wherever they start.
func TestTheHeroKeepsOutOfShutAreas(t *testing.T) {
	for rank := 1; rank <= 5; rank++ {
		g := NewGame(Options{})
		g.Profile.Rank = rank
		if rank > 1 { // nobody rises without beating the first boss
			g.Profile.Challenges = []string{"basic/" + bossKey}
		}
		g.showMap("basic")
		m := g.Screen.(*Map)
		for from := range m.Spots {
			for to, s := range m.Spots {
				m.focus(from)
				wait(g, walkTime/3) // also from half way
				before := g.at
				m.focus(to)
				if g.Profile.Spot(s) == SpotShut {
					if g.at != before || m.walk.to == s.Key && before != s.Key || at(t, g) != s.Key {
						t.Fatalf("rank %d: the hero goes to %s", rank, s.Key)
					}
					continue
				}
				if way := m.walk.way; leaps(way) {
					t.Fatalf("rank %d: a leap on the way from %s to %s: %v", rank, m.Spots[from].Key, s.Key, way)
				}
				for _, p := range m.walk.way {
					for _, o := range m.Spots {
						if g.Profile.Spot(o) == SpotShut && p == o.At {
							t.Fatalf("rank %d: to %s through %s", rank, s.Key, o.Key)
						}
					}
				}
				if m.walk.to != s.Key || m.walk.way[len(m.walk.way)-1] != s.At {
					t.Fatalf("rank %d: %s is not reached", rank, s.Key)
				}
			}
		}
	}
}

// leaps reports whether a way skips a piece of road.
func leaps(way []Point) bool {
	for k := range way[1:] {
		if apart(way[k], way[k+1]) > 40 {
			return true
		}
	}
	return false
}

// Turning round on the way is no detour.
func TestTheHeroTurnsRound(t *testing.T) {
	g := NewGame(Options{})
	g.showMap("basic")
	m := g.Screen.(*Map)
	wait(g, walkTime+frame)
	m.focus(m.index("millstead"))
	wait(g, walkTime/2)
	m.focus(m.index("basic"))
	if got := length(m.walk.way); got > 70 {
		t.Errorf("%v pixels back", got)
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

func TestSignsOfAreasStayOnTheScreen(t *testing.T) {
	for i := range Worlds {
		for j := range Worlds[i].Spots {
			s := &Worlds[i].Spots[j]
			if r := s.Sign(); s.Area() != nil && (r.X < 0 || r.X+r.W > 640 || r.Y < 0) {
				t.Errorf("%s: %v", s.Key, r)
			}
		}
	}
}

func stops(w *World) []*Spot {
	var all []*Spot
	for i := range w.Spots {
		if w.Spots[i].Stop != nil {
			all = append(all, &w.Spots[i])
		}
	}
	return all
}

func TestStopsLieOnTheRoadAndHoldSomething(t *testing.T) {
	for i := range Worlds {
		road, at, _ := Worlds[i].road()
		for _, s := range stops(&Worlds[i]) {
			k := at[slices.IndexFunc(Worlds[i].Spots, func(o Spot) bool { return o.Key == s.Key })]
			if road[k] != s.At {
				t.Errorf("%s: %v is not on the road", s.Key, s.At)
			}
			if stop := s.Stop; (stop.Gold > 0) == (stop.Supplies > 0) || stop.Hint == "" || stop.Text == "" || Worlds[i].spot(stop.Before) == nil {
				t.Errorf("%s: %+v", s.Key, *stop)
			}
		}
	}
}

// A new player sees none, so that the way to the meadow is clear.
func TestStopsShowUpWithTheAreaBehind(t *testing.T) {
	w := &Worlds[0]
	for rank, want := range map[int]int{1: 0, 2: 3, 3: 4, 4: 5} {
		p := Profile{Rank: rank}
		if got := len(p.spots(w)) - len(w.Spots) + len(stops(w)); got != want {
			t.Errorf("rank %d: %d stops, want %d", rank, got, want)
		}
	}
}

func TestLookingPaysOnce(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":9}`)}
	g := NewGame(Options{Store: store})
	g.showMap("ship")
	gold, supplies := 0, 0
	for _, s := range stops(&Worlds[0]) {
		gold, supplies = gold+s.Stop.Gold, supplies+s.Stop.Supplies
		tap(t, g, s.Name)
		if at(t, g) != s.Key {
			t.Fatalf("at %q instead of %q", at(t, g), s.Key)
		}
		tap(t, g, textLook)
		tap(t, g, textLook)
		if note, _ := g.Note(); note != textLooked {
			t.Errorf("%s: looking again says %q", s.Key, note)
		}
	}
	if p := NewGame(Options{Store: store}).Profile; p.Gold != gold || p.Supplies != supplies {
		t.Errorf("%d gold and %d supplies saved, want %d and %d", p.Gold, p.Supplies, gold, supplies)
	}
}

// The d-pad halts at a stop only as long as there is something to see.
func TestTheDPadPassesStopsThatWereSeen(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Rank = 2
	g.next = "basic"
	walk := func() string {
		g.showMap("millstead")
		g.Update(Input{Right: true}, 0)
		return at(t, g)
	}
	if got := walk(); got != "bottle" {
		t.Errorf("first at %q", got)
	}
	g.Update(Input{Confirm: true}, 0)
	if got := walk(); got != "fire" {
		t.Errorf("then at %q", got)
	}
}

// The d-pad reaches every spot and the bar, whether the stops were seen or not.
func TestTheDPadReachesTheWholeMap(t *testing.T) {
	for _, seen := range [...]bool{false, true} {
		g := NewGame(Options{})
		g.Profile.Rank = 9
		if seen {
			for _, s := range stops(&Worlds[0]) {
				g.Profile.Stops = append(g.Profile.Stops, s.Key)
			}
		}
		g.showMap("ship")
		m := g.Screen.(*Map)
		reached, open := map[int]bool{0: true}, []int{0}
		for len(open) > 0 {
			from := open[0]
			open = open[1:]
			for _, in := range [...]Input{{Up: true}, {Down: true}, {Left: true}, {Right: true}} {
				if from < len(m.Spots) {
					m.focus(from)
				}
				m.Selected = from
				g.Update(in, 0)
				if !reached[m.Selected] {
					reached[m.Selected] = true
					open = append(open, m.Selected)
				}
			}
		}
		for i, b := range m.Buttons {
			if reached[i] == b.Passed {
				t.Errorf("seen %v: %q is reached: %v", seen, b.Label, reached[i])
			}
		}
	}
}
