package core

import (
	"slices"
	"testing"
	"time"
)

// forked is an area with three forks, whatever the real ones have.
func forked() Area {
	a := Areas[slices.IndexFunc(Areas, func(a Area) bool { return a.Stages == 10 && len(NightsOf(a.Set)) > 0 })]
	a.Forks = Forks{Before: []int{3, 6, 8}, Names: [2]string{"Cleared", "Drifted"}}
	a.Words, a.Opening = nil, Scene{}
	return a
}

// atFork starts a run and goes on to its next fork. Every foe falls by itself.
func atFork(t *testing.T, g *Game, a Area) *Run {
	t.Helper()
	g.startRun(a)
	r := g.Screen.(*Run)
	toFork(r)
	if !r.Forking() {
		t.Fatal("no fork")
	}
	return r
}

// toFork beats everybody until the next fork or the end of the run.
func toFork(r *Run) {
	for !r.Forking() && r.Outcome == Fighting {
		if r.Speaking() {
			r.skip()
		}
		if !r.Between() {
			r.Enemy.HP = 0
		}
		r.game.Update(Input{}, frame)
	}
}

func TestForksOfARun(t *testing.T) {
	special := 0
	for i := range 40 {
		g := NewGame(Options{})
		a := forked()
		if i%2 == 1 { // on a special trip as well
			g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
			g.Profile.Nights = map[string]int{a.ID: i}
		}
		r := atFork(t, g, a)
		if r.Night != nil {
			special++
		}
		var parcels []Parcel
		for r.Outcome == Fighting {
			stage, clear, drift := r.Stage+1, r.Fork.Roads[0], r.Fork.Roads[1]
			if stage != a.Forks.Before[len(parcels)] {
				t.Fatalf("a fork before fight %d", stage)
			}
			if clear.Foe.Name == drift.Foe.Name || clear.Foe.Name == r.Enemy.Name || drift.Foe.Name == r.Enemy.Name {
				t.Fatalf("%s or %s after %s", clear.Foe.Name, drift.Foe.Name, r.Enemy.Name)
			}
			if clear.Parcel != NoParcel || clear.Drifted || !drift.Drifted {
				t.Fatalf("roads %+v", r.Fork.Roads)
			}
			parcels = append(parcels, drift.Parcel)
			want := r.Fork.Roads[i%2].Foe.Name
			r.take(i % 2)
			if r.Stage != stage || r.Enemy.Name != want || r.Forking() {
				t.Fatalf("fight %d against %s, want %d against %s", r.Stage, r.Enemy.Name, stage, want)
			}
			toFork(r)
		}
		slices.Sort(parcels)
		if !slices.Equal(parcels, []Parcel{Lunch, ScrapParcel, Tip}) {
			t.Errorf("parcels %v", parcels)
		}
	}
	if special == 0 {
		t.Error("never on a special trip")
	}
}

func TestDriftedFoeIsStronger(t *testing.T) {
	r := atFork(t, NewGame(Options{}), forked())
	drifted := r.Fork.Roads[1].Foe
	kinds := slices.Concat(r.Area.Enemies, r.Area.Guests)
	plain := kinds[slices.IndexFunc(kinds, func(k EnemyKind) bool { return k.ID == drifted.ID })]
	if drifted.HP != plain.HP*driftedHP/100 || drifted.Power != plain.Power*driftedPower/100 {
		t.Errorf("%d HP and power %d, usually %d and %d", drifted.HP, drifted.Power, plain.HP, plain.Power)
	}
}

// A level comes at once, all else only with the victory.
func TestParcels(t *testing.T) {
	for _, won := range []bool{true, false} {
		g := NewGame(Options{})
		r := atFork(t, g, forked())
		p := &g.Profile
		p.Challenges = append(p.Challenges, r.Area.ID+"/"+bossKey) // no tin for the first victory
		scrap, steps := p.Scrap, 0
		for r.Outcome == Fighting {
			level := r.Level
			parcel := r.Fork.Roads[1].Parcel
			r.take(1)
			r.xp = 0
			r.Enemy.HP = 0
			g.Update(Input{}, frame)
			gained := one(r.xp < 100*r.Hero.HP/r.Hero.MaxHP) // the usual one
			if parcel == Lunch && r.Level != level+gained+1 {
				t.Errorf("level %d after the lunch at level %d", r.Level, level)
			}
			if p.Scrap != scrap || p.Scouted(r.Area) != steps {
				t.Error("a parcel is paid before the end")
			}
			if won || len(r.carried) < 2 {
				toFork(r)
			}
			for !won && len(r.carried) == 2 && r.Outcome == Fighting {
				if !r.Between() {
					r.Hero.HP = 0
				}
				g.Update(Input{}, frame)
			}
		}
		wantScrap, wantSteps := 0, 0
		if won {
			wantScrap, wantSteps = parcelScrap, 2
		}
		if p.Scrap != scrap+wantScrap || r.Scrap != wantScrap {
			t.Errorf("won %v: %d scrap", won, p.Scrap-scrap)
		}
		if p.Scouted(r.Area) != wantSteps || r.Scouted != wantSteps {
			t.Errorf("won %v: %d steps, %d shown", won, p.Scouted(r.Area), r.Scouted)
		}
		if p.Drifted == 0 {
			t.Error("drifted roads are not counted")
		}
	}
}

// Two steps in one run fill at most one tin, the rest counts for the next one.
func TestTipAfterAFullTin(t *testing.T) {
	g := NewGame(Options{})
	a := forked()
	g.Profile.Scouts[a.ID] = ScoutSteps - 1
	r := atFork(t, g, a)
	for r.Outcome == Fighting {
		r.take(1)
		toFork(r)
	}
	if r.Scouted != ScoutSteps || g.Profile.Scouted(a) != 1 || g.Profile.Loot != a.ID {
		t.Errorf("%d steps shown, %d for the next tin, tin %q", r.Scouted, g.Profile.Scouted(a), g.Profile.Loot)
	}
}

func TestForkWaits(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	r := atFork(t, g, forked())
	fork, spent := r.Fork, r.Time
	if !fork.First || r.Selected < len(r.Buttons) {
		t.Errorf("first %v, button %d is selected", fork.First, r.Selected)
	}
	left := r.Buttons[0].Area
	tap := &Point{left.X + left.W/2, left.Y + left.H/2}
	g.Update(Input{Tap: tap}, 0)
	if r.Fork != fork {
		t.Fatal("a stray tap takes a road")
	}
	wait(g, time.Second)
	if r.Fork != fork || r.Time != spent {
		t.Fatal("the time does not stand still")
	}
	g.Update(Input{Confirm: true}, 0)
	if note, _ := g.Note(); r.Fork != fork || note == "" {
		t.Error("A without a road does nothing and says nothing")
	}
	g.Update(Input{Pause: true}, 0)
	if !r.Paused || len(r.Buttons) != 2 {
		t.Fatal("no pause")
	}
	g.Update(Input{Pause: true}, 0)
	if r.Paused || r.Selected != roadless {
		t.Errorf("paused %v, button %d is selected", r.Paused, r.Selected)
	}
	g.Update(Input{Back: true}, 0)
	if !r.Fleeing() {
		t.Error("B does not ask to give up")
	}
	g.Update(Input{Right: true}, 0)
	g.Update(Input{Confirm: true}, 0)
	if r.Forking() || r.Road == nil || !r.Road.Drifted || r.Fleeing() || r.Selected != 0 {
		t.Fatalf("road %+v, button %d", r.Road, r.Selected)
	}
	toFork(r)
	if r.Road != nil && r.Fork == nil || r.Fork.First {
		t.Error("the second fork is explained again")
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Tap: tap}, 0)
	if r.Forking() || r.Road.Drifted {
		t.Error("a tap on the left takes no cleared road")
	}
	if !slices.ContainsFunc(g.Profile.guideLater(), func(e Entry) bool { return e.Key == guideForks.Key }) {
		t.Error("the guide does not know forks")
	}
}

func TestNoForksInARush(t *testing.T) {
	r := &Run{Area: forked(), venture: &Rush{}}
	for _, a := range allAreas {
		at := a.Forks.Before
		if len(at) > 0 && (slices.Max(at) >= a.Stages || slices.Contains(at, a.Stages/2) || !slices.IsSorted(at) || slices.Contains(a.Forks.Names[:], "")) {
			t.Errorf("%s: forks before %v of %d, called %q", a.Place, at, a.Stages, a.Forks.Names)
		}
	}
	if !r.Passes() {
		t.Error("a rush has forks")
	}
}

// The quest counts a road once its foe is beaten.
func TestForkPoints(t *testing.T) {
	g := NewGame(Options{})
	r := atFork(t, g, forked())
	r.take(1)
	if r.walked != 0 {
		t.Error("a road counts before the fight")
	}
	r.passed()
	if r.walked != driftedPoints {
		t.Errorf("%d points", r.walked)
	}
}
