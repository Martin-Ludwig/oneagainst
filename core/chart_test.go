package core

import (
	"slices"
	"testing"
)

func chartOf(t *testing.T, g *Game) *Chart {
	t.Helper()
	c, ok := g.Screen.(*Chart)
	if !ok {
		t.Fatalf("%T instead of the star chart", g.Screen)
	}
	return c
}

func TestEveryWorldIsOnTheChart(t *testing.T) {
	for i := range Worlds {
		n := 0
		for _, r := range Regions {
			for _, s := range r.Sites {
				if s.World == Worlds[i].ID {
					n++
				}
			}
		}
		if n != 1 {
			t.Errorf("%s has %d sites in Regions", Worlds[i].Name, n)
		}
	}
}

// The chart shows how much is still to come, but neither names nor that the story comes
// back to a planet.
func TestTheChartGivesNothingAway(t *testing.T) {
	g := landed(t)
	g.showChart(&Worlds[0])
	c := chartOf(t, g)
	seen := map[int]bool{}
	for i, s := range c.Sites {
		if seen[s.Planet] {
			t.Error("the chart tells that the ship will come back")
		}
		seen[s.Planet] = true
		if state := g.Profile.Site(s); state == SiteDark && c.Buttons[i].Label != textUnknown {
			t.Errorf("%q is not known yet", c.Buttons[i].Label)
		}
	}
	if c.Site().World != Worlds[1].ID || !c.game.Profile.Flies() {
		t.Errorf("the chart opens at %q", c.Site().World)
	}
}

// As soon as a world is known, its site is there, also on a planet that has one already.
func TestASecondSiteOnAPlanet(t *testing.T) {
	r := &Region{Planets: make([]Planet, 1), Sites: []Site{{World: "green"}, {}, {World: "dusk", At: Point{40, 0}}}}
	g := landed(t)
	if all := g.Profile.sites(r); len(all) != 2 {
		t.Errorf("%d sites, want 2", len(all))
	}
	c := &Chart{Region: r, Sites: g.Profile.sites(r), game: g}
	if c.Alone(c.Sites[0]) || c.At(c.Sites[1]) != (Point{40, 0}) {
		t.Errorf("the second site is at %v", c.At(c.Sites[1]))
	}
}

func TestTheChartLeadsFromWorldToWorld(t *testing.T) {
	g := complete(0)
	g.showMap("")
	if m := g.Screen.(*Map); slices.ContainsFunc(m.Buttons, func(b Button) bool { return b.Area == worldArea }) {
		t.Error("there is a chart before the ship can fly")
	}
	g = landed(t)
	g.Profile.Seen = append(g.Profile.Seen, "dusk")
	for _, press := range []Input{{Key: KeyR}, {Key: KeyL}, {Tap: &Point{150, 30}}} {
		g.showMap("eventide")
		g.Update(press, 0)
		c := chartOf(t, g)
		if c.Site().World != "dusk" {
			t.Fatalf("%+v: the chart opens at %q", press, c.Site().World)
		}
		g.Update(Input{Tap: &Point{c.At(c.Sites[0]).X, c.At(c.Sites[0]).Y}}, 0)
		if _, _, flies, left := c.Ship(); !flies || !left {
			t.Error("the ship does not fly back")
		}
		g.Update(Input{Confirm: true}, 0)
		if m, ok := g.Screen.(*Map); !ok || m.World != &Worlds[0] {
			t.Errorf("%+v: %T instead of the first world", press, g.Screen)
		}
	}
	g.showMap("eventide") // looking does not land
	g.Update(Input{Key: KeyR}, 0)
	g.Update(Input{Left: true}, 0)
	g.Update(Input{Back: true}, 0)
	if at(t, g) != "eventide" {
		t.Errorf("back at %q", at(t, g))
	}
}

// The d-pad reaches every site and every button of every page.
func TestTheChartByGamepad(t *testing.T) {
	g := landed(t)
	g.Profile.Seen = append(g.Profile.Seen, "dusk")
	for page := range Regions {
		reached := map[int]bool{}
		open := func() *Chart {
			g.showChart(&Worlds[1])
			for range page {
				g.Update(Input{Key: KeyR}, 0)
			}
			return chartOf(t, g)
		}
		paths := [][]Input{nil}
		for len(paths) > 0 {
			path := paths[0]
			paths = paths[1:]
			c := open()
			for _, in := range path {
				g.Update(in, 0)
			}
			if reached[c.Selected] {
				continue
			}
			reached[c.Selected] = true
			for _, in := range []Input{{Up: true}, {Down: true}, {Left: true}, {Right: true}} {
				paths = append(paths, append(slices.Clone(path), in))
			}
		}
		for i, b := range open().Buttons {
			if !b.Passed && !reached[i] {
				t.Errorf("%s: button %d %q cannot be reached", Regions[page].Name, i, b.Label)
			}
		}
	}
}

// Fingers need room: neither two sites nor a site and the headline may overlap.
func TestSitesHaveRoom(t *testing.T) {
	for _, r := range Regions {
		var all []Rect
		single := map[int]int{}
		for _, s := range r.Sites {
			single[s.Planet]++
		}
		for _, s := range r.Sites {
			at := r.Planets[s.Planet].At
			if single[s.Planet] > 1 {
				at = Point{at.X + s.At.X, at.Y + s.At.Y}
			}
			if at.Y < 72+siteSize/2 || at.Y > 392-siteSize/2 || at.X < siteSize/2 || at.X > 640-siteSize/2 {
				t.Errorf("%s: a site at %v is too close to the edge", r.Name, at)
			}
			for _, o := range all {
				if apart(at, Point{o.X, o.Y}) < siteSize {
					t.Errorf("%s: %v is too close to %v", r.Name, at, o)
				}
			}
			all = append(all, Rect{X: at.X, Y: at.Y})
		}
	}
}
