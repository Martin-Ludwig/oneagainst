package core

import (
	"testing"
	"time"
)

const frame = time.Second / 60

type memStore struct{ data []byte }

func (m *memStore) Load() ([]byte, error) { return m.data, nil }
func (m *memStore) Save(d []byte) error   { m.data = d; return nil }

// tap taps the button with the given label.
func tap(t *testing.T, g *Game, label string) {
	t.Helper()
	var list ButtonList
	switch s := g.Screen.(type) {
	case *Menu:
		list = s.ButtonList
	case *Run:
		list = s.ButtonList
	case *Training:
		list = s.ButtonList
	}
	for _, b := range list.Buttons {
		if b.Label == label {
			g.Update(Input{Tap: &Point{b.Area.X + 1, b.Area.Y + 1}}, 0)
			return
		}
	}
	t.Fatalf("no button %q", label)
}

func wait(g *Game, d time.Duration) {
	for ; d > 0; d -= frame {
		g.Update(Input{}, frame)
	}
}

func startMeadow(t *testing.T, g *Game) *Run {
	t.Helper()
	tap(t, g, textExplore)
	tap(t, g, Areas[0].Name)
	return g.Screen.(*Run)
}

func TestTapModeAttacksOncePerTap(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	tap(t, g, "Attack")
	wait(g, 3*time.Second)
	if r.Hero.Energy != startEnergy+1 {
		t.Errorf("energy = %d, want %d after a single attack", r.Hero.Energy, startEnergy+1)
	}
}

func TestAutoModeKeepsAttacking(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.AutoAttack = true
	r := startMeadow(t, g)
	wait(g, 2*time.Second)
	if r.Enemy.HP >= r.Enemy.MaxHP-2*heroDamageMin && r.Stage == 1 {
		t.Errorf("enemy HP = %d of %d, want several hits", r.Enemy.HP, r.Enemy.MaxHP)
	}
}

func TestSwitchingActionLosesProgress(t *testing.T) {
	f := Fighter{Energy: startEnergy, Times: heroTimes}
	f.start(Attack)
	f.Charged = 400 * time.Millisecond
	f.start(Attack)
	if f.Charged == 0 {
		t.Error("tapping the same action again reset it")
	}
	f.start(Heal)
	if f.Charged != 0 {
		t.Error("switching kept the progress")
	}
}

func TestAbilityNeedsEnergy(t *testing.T) {
	f := Fighter{Energy: abilityCost - 1, Times: heroTimes}
	f.start(Poison)
	if f.Action != Idle {
		t.Errorf("action = %v, want idle", f.Action)
	}
}

func TestAreasNeedRankAndSupplies(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textExplore)
	m := g.Screen.(*Menu)
	if m.Buttons[0].Disabled || !m.Buttons[1].Disabled {
		t.Error("a new player should reach exactly the first area")
	}
}

func TestBuyingSuppliesIsSaved(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":2,"gold":45}`)}
	g := NewGame(Options{Store: store})
	tap(t, g, textSupplies)
	buy := "Buy 1 - 20 gold"
	tap(t, g, buy)
	tap(t, g, buy)
	tap(t, g, buy) // only 5 gold left
	p := NewGame(Options{Store: store}).Profile
	if p.Gold != 5 || p.Supplies != 2 {
		t.Errorf("gold = %d, supplies = %d, want 5 and 2", p.Gold, p.Supplies)
	}
}

func TestDefeatLosesTheRun(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	r.gold, r.Level = 30, 3
	r.Hero.HP = 1
	wait(g, 5*time.Second)
	if r.Outcome != Lost {
		t.Fatalf("outcome = %v, want Lost", r.Outcome)
	}
	if p := g.Profile; p.Gold != 0 || p.Points != 0 || p.XP != 0 {
		t.Errorf("profile after defeat = %+v, want nothing gained", p)
	}
}

func TestFleeAsksOnce(t *testing.T) {
	g := NewGame(Options{})
	startMeadow(t, g)
	tap(t, g, textFlee)
	if _, ok := g.Screen.(*Run); !ok {
		t.Fatal("first tap already left the run")
	}
	tap(t, g, textConfirm)
	if _, ok := g.Screen.(*Menu); !ok {
		t.Fatalf("screen = %T, want *Menu", g.Screen)
	}
}

// play lets a simple player clear an area: react after a moment, heal when
// low, use poison when there is energy to spare.
func play(g *Game, a Area) Outcome {
	g.startRun(a)
	r := g.Screen.(*Run)
	var idle time.Duration
	for range 60 * 600 {
		if r.Outcome != Fighting {
			break
		}
		if r.Hero.Action == Idle {
			idle += frame
		}
		if idle >= 250*time.Millisecond {
			idle = 0
			switch {
			case r.Hero.HP*2 < r.Hero.MaxHP && r.Hero.Energy >= abilityCost:
				r.Hero.start(Heal)
			case r.Hero.Energy >= 3*abilityCost && !r.Enemy.Poisoned():
				r.Hero.start(Poison)
			default:
				r.Hero.start(Attack)
			}
		}
		g.Update(Input{}, frame)
	}
	return r.Outcome
}

// The balance numbers in content.go must keep the first area winnable.
func TestBalance(t *testing.T) {
	for _, a := range Areas {
		const runs = 200
		wins := 0
		for range runs {
			g := NewGame(Options{})
			g.Profile.Supplies = a.Supplies
			if play(g, a) == Won {
				wins++
			}
		}
		t.Logf("%s: won %d of %d", a.Name, wins, runs)
		if a.Supplies == 0 && wins < runs*3/4 {
			t.Errorf("%s: won only %d of %d", a.Name, wins, runs)
		}
	}
}
