package core

import (
	"slices"
	"testing"
	"time"
)

// heldDoor is right after the finale was won, before what follows is told.
func heldDoor(t *testing.T) (*Game, *memStore) {
	t.Helper()
	store := &memStore{}
	g := NewGame(Options{Store: store})
	p := &g.Profile
	*p = upTo("notneeded")
	p.Challenges = append(p.Challenges, "notneeded/"+bossKey)
	p.Seen = append(p.Seen, "take_it_anyway", flightHome.Key)
	for _, s := range p.untold(p.interrupted()) { // of older acts
		if ActOf(s.Key) != ActOf("notneeded") {
			p.Seen = append(p.Seen, s.Key)
		}
	}
	g.save()
	return g, store
}

// intoTheFight tells the scene before it.
func intoTheFight(t *testing.T, g *Game) *Run {
	t.Helper()
	for range 20000 {
		if r, ok := g.Screen.(*Run); ok {
			return r
		}
		s, ok := g.Screen.(*Story)
		if !ok {
			t.Fatalf("%T instead of the scene", g.Screen)
		}
		if s.Slide().Key != "jar_they_all_want_to_go_home" && s.Slide().Key != "jar_me_first" && s.Slide().Key != "jar_one_after_the_other" {
			t.Fatalf("%s comes before the fight", s.Slide().Key)
		}
		g.Update(Input{Confirm: true}, frame)
	}
	t.Fatal("the fight does not begin")
	return nil
}

func rushOf(t *testing.T, r *Run) *RushHour {
	t.Helper()
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*RushHour); ok {
			return x
		}
	}
	t.Fatal("it is not there")
	return nil
}

func TestNobodyWinsAtTheDoor(t *testing.T) {
	for _, plays := range []bool{false, true} {
		g, _ := heldDoor(t)
		p := &g.Profile
		g.tellOnce(p.interrupted(), g.goHome)
		r := intoTheFight(t, g)
		x := rushOf(t, r)
		day, supplies, gold, defeats, lost, trips := p.Day, p.Supplies, p.Gold, p.Defeats, g.lost, len(p.Trips)
		counts := len(p.Counts)
		for n := 0; !x.Over && n < 3000; n++ {
			if i := n/40%4 + 1; plays && n%40 == 0 && r.Hero.CanPress(i) {
				r.Hero.press(i, &r.Enemy.Fighter)
			}
			if plays && n == 300 {
				r.Enemy.change(Hit{HP: -9999})
			}
			g.Update(Input{}, frame)
			for i, b := range x.Bars {
				if b.Progress() < 0 || b.Progress() > 1 || x.Strikes == 0 && b.Progress() == 0 {
					t.Fatalf("bar %d is at %v", i, b.Progress())
				}
			}
			if r.Hero.HP < nowLeast || !r.Enemy.Alive() {
				t.Fatalf("somebody falls after %v", x.Clock)
			}
		}
		if x.Clock < nowLasts || x.Clock > nowLasts+2*frame || x.Strikes != 3 {
			t.Errorf("it ends after %v with %d strikes", x.Clock, x.Strikes)
		}
		if hp := r.Hero.HP; hp < nowLeast || hp > nowMost {
			t.Errorf("plays %v: %d HP are left", plays, hp)
		}
		if r.Twist.Text != "" {
			t.Errorf("%q stands there as the result", r.Twist.Text)
		}
		if !r.Leaves || len(r.Buttons) > 0 || p.saw(Scene{Key: "hold_the_door"}) {
			t.Error("there is a screen for the result")
		}
		wait(g, backAfter+4*frame)
		if s, ok := g.Screen.(*Story); !ok || s.Slide().Key != "jar_on_the_stairs" {
			t.Fatalf("%T afterwards", g.Screen)
		}
		if p.Day != day || p.Supplies != supplies || p.Gold != gold || p.Defeats != defeats || g.lost != lost || len(p.Trips) != trips || len(p.Counts) != counts {
			t.Error("the game has counted it")
		}
		if !p.has("hold_the_door") || p.occasion() != nil {
			t.Error("the evening comes too early, or the fight comes again")
		}
		for n := 0; n < 40000 && !p.has("a_hat_on_a_duck"); n++ {
			g.Update(Input{Confirm: true}, frame)
		}
		if o := p.occasion(); o == nil || o.Key != "two_bowls" {
			t.Errorf("%v is for the evening", o)
		}
		if len(p.untold(p.runVisits())) != 0 {
			t.Error("something is told again")
		}
	}
}

func TestWhoeverLeavesTheDoorComesBack(t *testing.T) {
	g, store := heldDoor(t)
	g.tellOnce(g.Profile.interrupted(), g.goHome)
	r := intoTheFight(t, g)
	wait(g, 2*time.Second)
	again := NewGame(Options{Store: store})
	if s, ok := again.Screen.(*Story); !ok || s.Slide().Key != "jar_they_all_want_to_go_home" {
		t.Errorf("%T after closing the game", again.Screen)
	}
	r.togglePause()
	r.leave()
	if _, ok := g.Screen.(*Map); !ok || g.Profile.has("hold_the_door") {
		t.Errorf("%T after leaving", g.Screen)
	}
	if !slices.ContainsFunc(g.Profile.untold(g.Profile.afterwards()), func(s Scene) bool { return s.Key == "hold_the_door" }) {
		t.Error("it does not come again")
	}
}

func TestWhatOneTakesIsBackASecondLater(t *testing.T) {
	r, x := ring[*RushHour](t, newRushHour)
	letPass(r, frame) // it sees the HP of the test
	x.Clock = 0
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	hp := r.Enemy.HP
	b.Harm(50)
	letPass(r, 500*time.Millisecond)
	b.Harm(30)
	if letPass(r, 400*time.Millisecond); r.Enemy.HP != hp-80 {
		t.Errorf("%d HP are missing, want 80", hp-r.Enemy.HP)
	}
	if letPass(r, 200*time.Millisecond); r.Enemy.HP != hp-30 {
		t.Errorf("%d HP are missing, want 30", hp-r.Enemy.HP)
	}
	if letPass(r, 500*time.Millisecond); r.Enemy.HP != hp {
		t.Errorf("%d HP are missing in the end", hp-r.Enemy.HP)
	}
	r.Enemy.give(Burn, 3, &r.Hero)
	letPass(r, 6*time.Second)
	r.Enemy.drop(Burn)
	letPass(r, throngMends+2*frame)
	if r.Enemy.HP != hp {
		t.Errorf("a burn leaves %d HP missing", hp-r.Enemy.HP)
	}
}
