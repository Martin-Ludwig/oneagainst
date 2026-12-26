package core

import (
	"math/rand/v2"
	"reflect"
	"testing"
	"time"
)

// roaming is a trip over the free map.
func roaming(t *testing.T) (*Game, *Roam) {
	t.Helper()
	g := NewGame(Options{})
	tap(t, g, textOptions)
	tap(t, g, textPrototypes)
	tap(t, g, textRoam)
	return g, g.Screen.(*Roam)
}

// send lets the hero go to a tile and wins every fight on the way at once.
func send(t *testing.T, g *Game, r *Roam, to Point) {
	t.Helper()
	for range 60 * 240 {
		if run, ok := g.Screen.(*Run); ok {
			run.Enemy.HP = 0
		} else if !r.Moving() && r.Burst == 0 {
			if r.path = r.route(to); len(r.path) == 0 {
				return
			}
		}
		g.Update(Input{}, frame)
	}
	t.Fatalf("the hero does not get to %v", to)
}

// act presses what the spot beside the hero offers and wins what comes of it.
func act(t *testing.T, g *Game, r *Roam, label string) {
	t.Helper()
	g.Update(Input{}, frame)
	if !r.Offers() || r.Buttons[0].Label != label {
		t.Fatalf("at %v there is no %q", r.At, label)
	}
	g.Update(Input{Confirm: true}, frame)
	for range 60 * 30 {
		if run, ok := g.Screen.(*Run); ok {
			run.Enemy.HP = 0
		} else if r.Burst == 0 {
			return
		}
		g.Update(Input{}, frame)
	}
	t.Fatal("the fight does not end")
}

func TestAcres(t *testing.T) {
	if len(acres) != 2*RoamH {
		t.Fatalf("%d rows", len(acres))
	}
	for y, row := range acres {
		if len(row) != RoamW {
			t.Fatalf("row %d has %d tiles", y, len(row))
		}
	}
	for _, s := range roamSpots {
		if acres[s.At.Y][s.At.X] == '#' {
			t.Errorf("the place at %v is shut", s.At)
		}
	}
	_, r := roaming(t)
	reaches := func(to Point) bool {
		path := r.route(to)
		return len(path) > 0 && away(path[len(path)-1], to) <= 2
	}
	for _, s := range r.Spots {
		inside := s.At == (Point{34, 24}) || s.Kind == Fort
		if reaches(s.At) == inside {
			t.Errorf("with the gates shut, reaching %v is %v", s.At, inside)
		}
	}
	for i := range r.Spots {
		if r.Spots[i].Kind == Guard {
			r.Spots[i].Done = true
		}
	}
	for y := range int32(RoamH) {
		for x := range int32(RoamW) {
			if p := (Point{x, y}); r.free(p) && p != r.At && !reaches(p) {
				t.Errorf("nobody gets to %v", p)
			}
		}
	}
}

func TestRoamFromStartToChest(t *testing.T) {
	g, r := roaming(t)
	before := g.Profile.copied()
	send(t, g, r, Point{28, 28})
	act(t, g, r, TextFightFoe)
	send(t, g, r, Point{31, 21})
	act(t, g, r, textTakeQuests)
	g.Update(Input{Back: true}, frame) // the map
	for i := range r.Spots {
		if s := &r.Spots[i]; s.On {
			for s.Kind == Thicket && !s.Done {
				send(t, g, r, r.grass(s.At))
			}
			if s.Kind != Thicket {
				send(t, g, r, s.At)
				act(t, g, r, map[SpotKind]string{Champion: TextFightFoe, Candle: textLight, Find: textOpen}[s.Kind])
			}
			if !s.Done {
				t.Errorf("%v is not done", s.At)
			}
		}
	}
	send(t, g, r, Point{31, 21})
	act(t, g, r, TextFightFoe)
	act(t, g, r, textOpen)
	wait(g, ChestOpens)
	if r.Outcome != Won {
		t.Error("the trip does not end")
	}
	if want := 1 + r.Beaten/foesPerLevel + questsPerTrip + 1; r.Level != want {
		t.Errorf("level %d, want %d", r.Level, want)
	}
	if !reflect.DeepEqual(before, g.Profile.copied()) {
		t.Error("the trip changed the saved game")
	}
	g.Update(Input{}, frame)
	tap(t, g, textBack)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != PrototypeList {
		t.Error("the way back leads somewhere else")
	}
}

func TestRoamDefeat(t *testing.T) {
	g, r := roaming(t)
	for fires := 2; fires >= -1; fires-- {
		send(t, g, r, Point{28, 28})
		g.Update(Input{}, frame)
		g.Update(Input{Confirm: true}, frame)
		wait(g, BurstShown+2*frame)
		g.Screen.(*Run).Hero.HP = 0
		wait(g, backAfter+4*frame)
		if g.Screen != Screen(r) {
			t.Fatal("the fight goes on")
		}
		if want := max(fires, 0); r.Fires() != want {
			t.Errorf("%d fires, want %d", r.Fires(), want)
		}
		if over := r.Outcome == Lost; over != (fires < 0) || !over && r.HP != r.MaxHP {
			t.Errorf("with %d fires left: outcome %v, HP %d", fires, r.Outcome, r.HP)
		}
	}
}

func TestRoamInput(t *testing.T) {
	g, r := roaming(t)
	at := r.At
	for range 60 {
		g.Update(Input{Held: Pad{Left: true}}, frame)
	}
	if r.At.X >= at.X-3 {
		t.Errorf("one second to the left leads from %v to %v", at, r.At)
	}
	// The thumb may come down beside the picture. It pulls the hero along.
	thumb := &Point{-60, 300}
	at = r.At
	g.Update(Input{Tap: thumb, Touch: thumb}, frame)
	for range 60 {
		g.Update(Input{Touch: &Point{thumb.X + 90, thumb.Y + 10}}, frame)
	}
	if r.At.X <= at.X+3 {
		t.Errorf("pulling to the right leads from %v to %v", at, r.At)
	}
	g.Update(Input{Touch: &Point{thumb.X + 20, thumb.Y + 10}}, frame) // the stick came along
	if p := r.Thumb().pad(); p != (Pad{Left: true}) {
		t.Errorf("turning back is %+v", p)
	}
	wait(g, time.Second)
	at = r.At
	wait(g, time.Second)
	if r.At != at || r.Thumb() != nil {
		t.Error("the hero walks on without a thumb")
	}
	// A short tap names a place.
	x, y := r.Camera()
	hx, hy := r.Spot()
	place := &Point{int32(hx-x) - 4*TileSize, int32(hy - y)}
	g.Update(Input{Tap: place, Touch: place}, frame)
	wait(g, 2*time.Second)
	if r.At != (Point{at.X - 4, at.Y}) {
		t.Errorf("a tap leads from %v to %v", at, r.At)
	}
	g.Update(Input{Back: true}, frame)
	g.Update(Input{Back: true}, frame)
	if _, ok := g.Screen.(*Menu); !ok {
		t.Error("back twice does not leave")
	}
}

func TestGrassKeepsCount(t *testing.T) {
	const field = 8 // the one beside the start
	g, r := roaming(t)
	fights, steps := 0, 0
	last, fighting := r.At, false
	for range 60 * 60 * 3 {
		run, ok := g.Screen.(*Run)
		if ok {
			run.Enemy.HP = 0
			if !fighting {
				fights++
				if steps < quietLeast || steps > quietMost {
					t.Errorf("foes after %d steps", steps)
				}
				steps = 0
			}
		} else if len(r.path) == 0 {
			r.path = r.route(Point{20 + rand.Int32N(4), 36 + rand.Int32N(3)})
		}
		fighting = ok
		was := r.Moving()
		g.Update(Input{}, frame)
		if (r.At != last || was && !r.Moving()) && FieldAt(last) == field {
			steps++ // it got there
		}
		last = r.At
		if !r.Moving() {
			last = Point{}
		}
	}
	if fights != groupsPerField || r.Groups[field] != 0 {
		t.Errorf("%d fights in one field, %d groups left", fights, r.Groups[field])
	}
}

// How hard the trip is for a simulated player who takes the safe ways and rests.
func TestRoamBalance(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	for _, b := range bots {
		won, took, fires, beaten := 0, time.Duration(0), 0, 0
		lost := map[RoamPhase]int{}
		const trips = 40
		for seed := range uint64(trips) {
			b := b.fresh(seed)
			g := NewGame(Options{})
			for _, a := range Worlds[0].places() {
				g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
			}
			g.rng = rand.New(rand.NewPCG(seed, 3))
			g.showRoam()
			r := g.Screen.(*Roam)
			for range 60 * 60 * 40 {
				in := Input{}
				if run, ok := g.Screen.(*Run); ok {
					if run.Outcome == Fighting && !run.Between() {
						in = b.play(&run.Hero, &run.Enemy.Fighter, frame)
					}
				} else if r.Outcome != Fighting {
					break
				} else if r.ShowsMap {
					in.Back = true
				} else if !r.Moving() && r.Burst == 0 && len(r.path) == 0 {
					in = r.next()
				}
				g.Update(in, frame)
			}
			if r.Outcome == Won {
				won++
			} else {
				lost[r.Phase]++
			}
			took += r.Time
			beaten += r.Beaten
			fires += 3 - r.Fires()
		}
		t.Logf("%-8s wins %d of %d, %v, %d foes, %.1f fires, lost in %v", b.name, won, trips, (took / trips).Round(time.Second), beaten/trips, float64(fires)/trips, lost)
	}
}

// grass is any tile in the field around a place.
func (r *Roam) grass(at Point) Point {
	for {
		if p := (Point{r.own.rng.Int32N(RoamW), r.own.rng.Int32N(RoamH)}); FieldAt(p) == FieldAt(at) && p != r.At {
			return p
		}
	}
}

// next is what a simple player does on the map.
func (r *Roam) next() Input {
	var to *RoamSpot
	for i := range r.Spots {
		s := &r.Spots[i]
		use := false
		switch s.Kind {
		case Guard:
			use = r.Phase == AtGate
		case Champion, Candle, Thicket:
			use = r.Seen(s) && !s.Done
		case Fort:
			use = r.Phase != AtGate && r.Phase != OnQuests
		case Campfire:
			use = !s.Done && r.HP*2 < r.MaxHP && r.Fires() > 1 && r.Phase != AtGate
		}
		if use && (to == nil || s.Kind == Campfire && to.Kind != Campfire || (s.Kind == Campfire) == (to.Kind == Campfire) && away(s.At, r.At) < away(to.At, r.At)) {
			to = s
		}
	}
	if r.near() == to && r.Offers() {
		return Input{Confirm: true}
	}
	if to.Kind == Thicket && FieldAt(r.At) == FieldAt(to.At) {
		r.path = r.route(r.grass(to.At))
		return Input{}
	}
	r.path = r.route(to.At)
	return Input{}
}
