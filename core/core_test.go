package core

import (
	"fmt"
	"strings"
	"testing"
	"time"
)

const frame = time.Second / 60

type memStore struct{ data, aside []byte }

func (m *memStore) Load() ([]byte, error) { return m.data, nil }
func (m *memStore) Save(d []byte) error   { m.data = d; return nil }
func (m *memStore) Aside(d []byte) error  { m.aside = d; return nil }

// tap taps the button with the given label.
func tap(t *testing.T, g *Game, label string) {
	t.Helper()
	var list ButtonList
	switch s := g.Screen.(type) {
	case *Map:
		list = s.ButtonList
	case *Chart:
		list = s.ButtonList
	case *Menu:
		list = s.ButtonList
	case *Run:
		list = s.ButtonList
	case *Training:
		list = s.ButtonList
	case *SkillList:
		list = s.ButtonList
	case *Form:
		list = s.ButtonList
	case *BoxSearch:
		list = s.ButtonList
	case *Pack:
		list = s.ButtonList
	case *Equipment:
		list = s.ButtonList
	case *Guide:
		list = s.ButtonList
	case *Rack:
		list = s.ButtonList
	case *Names:
		list = s.ButtonList
	case *GemList:
		list = s.ButtonList
	case *Ship:
		list = s.ButtonList
	case *Village:
		list = s.ButtonList
	case *Shop:
		list = s.ButtonList
	case *QuestBoard:
		list = s.ButtonList
	case *Story:
		list = s.ButtonList
	case *Lesson:
		list = s.ButtonList
	case *Rush:
		list = s.ButtonList
	case *AcresGate:
		list = s.ButtonList
	case *Roam:
		list = s.ButtonList
	case *Neighbors:
		list = s.ButtonList
	case *Discovery:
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

// pastStory skips what is told at home.
func pastStory(t *testing.T, g *Game) {
	t.Helper()
	if _, ok := g.Screen.(*Story); !ok {
		t.Fatalf("%T instead of a scene", g.Screen)
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
}

func startMeadow(t *testing.T, g *Game) *Run {
	t.Helper()
	tap(t, g, textExplore)
	tap(t, g, Areas[0].Place)
	tap(t, g, textStart)
	return g.Screen.(*Run)
}

func TestTapModeAttacksOncePerTap(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	tap(t, g, "Strike")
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
	if r.Hero.Bar.Counter < 3 {
		t.Errorf("counter = %d, want several attacks", r.Hero.Bar.Counter)
	}
}

func TestNextStageKeepsHPAndEnergy(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	r.Hero.HP, r.Hero.Energy = 40, 9
	r.Hero.give(Poison, 1, &r.Hero)
	r.Hero.Chains[0].Stage = 2
	r.Enemy.HP = 0
	wait(g, stagePause+2*frame)
	if r.Stage != 2 || r.Hero.HP != 40 || r.Hero.Energy != 9 {
		t.Errorf("stage %d, HP %d, energy %d; want 2, 40, 9", r.Stage, r.Hero.HP, r.Hero.Energy)
	}
	if r.Hero.Has(Poison) != 0 || r.Hero.Chains[0].Stage != 0 {
		t.Error("poison and chains should end with the fight")
	}
}

func TestAreasNeedRankAndSupplies(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textExplore)
	for i := range Worlds[0].Spots {
		s := &Worlds[0].Spots[i]
		if open := g.Profile.Spot(s) != SpotShut; s.Area() != nil && open != (s.Key == Areas[0].ID) {
			t.Errorf("%s is open for a new player: %v", s.Title(), open)
		}
	}
}

func TestBuyingSuppliesIsSaved(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":2,"gold":45}`)}
	g := NewGame(Options{Store: store})
	tap(t, g, textExplore)
	tap(t, g, Areas[1].Place)
	tap(t, g, textGo)
	m := g.Screen.(*Menu)
	both := fmt.Sprintf(textBuyMore, 2)
	if !m.Buttons[0].Disabled || m.Buttons[m.Selected].Label != both {
		t.Error("without supplies the next step should be to buy all that are missing")
	}
	tap(t, g, both)
	if m = g.Screen.(*Menu); m.Buttons[m.Selected].Label != textStart || m.Buttons[0].Disabled {
		t.Error("with enough supplies the next step should be to start")
	}
	tap(t, g, textBuy) // only 5 gold left
	p := NewGame(Options{Store: store}).Profile
	if p.Gold != 5 || p.Supplies != 2 {
		t.Errorf("gold = %d, supplies = %d, want 5 and 2", p.Gold, p.Supplies)
	}
}

// Whoever cannot pay for the supplies has to learn where gold is to be had.
func TestWithoutGoldTheFirstAreaIsNamed(t *testing.T) {
	g := NewGame(Options{Store: &memStore{data: []byte(`{"rank":2,"gold":5}`)}})
	g.showBriefing(Areas[1])
	tap(t, g, textStart)
	if note, _ := g.Note(); !strings.Contains(note, Areas[0].Place) {
		t.Errorf("the note says %q", note)
	}
}

func TestDefeatLosesTheRun(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":1}`)}
	g := NewGame(Options{Store: store})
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
	if n := NewGame(Options{Store: store}).Profile.Defeats; n != 1 {
		t.Errorf("%d defeats are saved, want 1", n)
	}
}

// Whoever falls does not strike back, not even with poison that was due.
func TestTheLastHitWins(t *testing.T) {
	g, r := atBoss(t, "basic")
	r.Enemy.HP, r.Hero.HP = 1, 1
	r.Hero.press(0, &r.Enemy.Fighter)
	r.Hero.Bar.Charged = r.Hero.Bar.Time - 1
	r.Hero.give(Poison, 1, &r.Enemy.Fighter)
	r.Hero.states[Poison].stacks[0].since = time.Second - 1
	g.Update(Input{Key: KeyL}, frame)
	if r.Outcome != Won {
		t.Errorf("outcome %v with %d HP against %d, want a victory", r.Outcome, r.Hero.HP, r.Enemy.HP)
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

func TestSoundIsOffUntilTurnedOn(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":1,"muted":false}`)} // saved by 0.4.0
	g := NewGame(Options{Store: store})
	if g.Profile.Sound {
		t.Fatal("sound is on without being asked for")
	}
	tap(t, g, textOptions)
	tap(t, g, "Sound: off")
	if !NewGame(Options{Store: store}).Profile.Sound {
		t.Error("turning the sound on was not saved")
	}
}

func TestDoubleTapOnFleeStays(t *testing.T) {
	g := NewGame(Options{})
	startMeadow(t, g)
	for range 2 {
		g.Update(Input{Tap: &Point{Corner.X + 30, Corner.Y + 30}}, 0)
		wait(g, 100*time.Millisecond)
	}
	if _, ok := g.Screen.(*Run); !ok {
		t.Error("a double tap in the corner gave up the run")
	}
}

func TestResultIgnoresStrayTaps(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	r.Hero.HP = 0
	wait(g, 2*frame)
	tap(t, g, textContinue)
	if g.Screen != Screen(r) {
		t.Fatal("the result was gone at once")
	}
	wait(g, continueAfter+frame)
	tap(t, g, textContinue)
	pastStory(t, g)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Briefing || m.Area.ID != r.Area.ID {
		t.Error("continue does not lead back to the area")
	}
}

func TestSelectionShowsOnlyForKeys(t *testing.T) {
	g := NewGame(Options{})
	if g.Keys {
		t.Error("selection is shown before any key")
	}
	g.Update(Input{Right: true}, 0)
	if !g.Keys {
		t.Error("selection is hidden from a player with keys")
	}
	g.Update(Input{Tap: &Point{320, 200}}, 0)
	if g.Keys {
		t.Error("selection stays after a tap")
	}
}
