package core

import (
	"slices"
	"testing"
	"time"
)

func has(l ButtonList, label string) bool {
	return slices.ContainsFunc(l.Buttons, func(b Button) bool { return b.Label == label })
}

func guideNames(g *Game, key string) []string {
	var names []string
	for _, e := range entriesOf(g, key) {
		names = append(names, e.Name)
	}
	return names
}

// The way to the village opens with the first boss, and everything about it comes then.
func TestTheVillageComesWithTheFirstBoss(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	g.showTown()
	if m := g.Screen.(*Menu); has(m.ButtonList, textVillage) || len(m.Signs) != 4 {
		t.Errorf("a new game starts with %v", m.Signs)
	}
	for _, name := range [...]string{TextTrader, TextQuests, TextSmith} {
		if slices.Contains(guideNames(g, "pack"), name) {
			t.Errorf("the guide tells about the %s", name)
		}
	}
	g.showMap("") // the story goes first
	g.showMap("millstead")
	tap(t, g, textVisit)
	if note, _ := g.Note(); note != "Beat the boss of Green Meadow first" {
		t.Errorf("the shut town says %q", note)
	}

	g.Profile.Errands = []Errand{{Key: "hat", Have: 9}, {Key: "evening"}, {Key: "road"}}
	r := beat(t, g, 0)
	if !r.first {
		t.Fatal("the boss does not count")
	}
	g.showTown()
	if m := g.Screen.(*Menu); !has(m.ButtonList, textVillage) || !g.Profile.NewVillage() {
		t.Error("the village is not there")
	}
	if !slices.Contains(guideNames(g, "pack"), TextTrader) {
		t.Error("the guide does not know the trader")
	}
	tap(t, g, textVillage)
	if _, ok := g.Screen.(*Village); !ok {
		t.Fatalf("%T instead of the village", g.Screen)
	}
	if p := NewGame(Options{Store: store}).Profile; p.NewVillage() || !p.InVillage() {
		t.Error("the visit is not saved")
	}
}

// Whoever wins for the first time hears on the map which towns are open.
func TestTheMapSaysThatTheTownsAreOpen(t *testing.T) {
	g := NewGame(Options{})
	if got := g.Profile.opened(Areas[0]); got != "Millstead and Highbough are open now" {
		t.Errorf("%q", got)
	}
	if got := g.Profile.opened(Areas[1]); got != "" {
		t.Errorf("%q", got)
	}
	r := beat(t, g, 0)
	r.leave()
	for range 40 { // the part, what it teaches and the day come first
		if _, ok := g.Screen.(*Map); ok {
			break
		}
		wait(g, 2*time.Second)
		g.Update(Input{Confirm: true}, frame)
	}
	if note, _ := g.Note(); at(t, g) != "fire" && at(t, g) != "basic" || note != "Millstead and Highbough are open now" {
		t.Errorf("the map says %q", note)
	}
}

// A game from before the menu began to grow loses nothing.
func TestOldGamesKeepTheVillage(t *testing.T) {
	g := NewGame(Options{Store: &memStore{data: []byte(`{"rank":1}`)}})
	g.showTown()
	if !has(g.Screen.(*Menu).ButtonList, textVillage) || g.Profile.NewVillage() {
		t.Error("the village is gone or new")
	}
	if got, want := len(entriesOf(g, "pack")), len(guideTravel); got < want {
		t.Errorf("%d of %d entries", got, want)
	}
}

// The guide lists only the places that are open, and nobody from elsewhere.
func TestTheGuideGrowsWithTheWay(t *testing.T) {
	g := NewGame(Options{})
	if names := guideNames(g, "path"); !slices.Equal(names, []string{Areas[0].Place}) {
		t.Errorf("a new player reads about %v", names)
	}
	if got, want := len(entriesOf(g, foeChapter)), len(Areas[0].Foes())+1; got != want {
		t.Errorf("%d foes, want %d", got, want)
	}
	g.Profile.Rank = 2
	if names := guideNames(g, "path"); !slices.Contains(names, Areas[1].Place) || slices.Contains(names, Areas[3].Place) {
		t.Errorf("at rank 2: %v", names)
	}
}

// The menu selects what was pressed last, also when a button was added in between.
func TestTheMenuRemembersTheButton(t *testing.T) {
	g := NewGame(Options{})
	g.showTown()
	tap(t, g, textOptions)
	g.Profile.Challenges = append(g.Profile.Challenges, "basic/"+bossKey)
	g.showTown()
	if m := g.Screen.(*Menu); m.Buttons[m.Selected].Label != textOptions {
		t.Errorf("%q is selected", m.Buttons[m.Selected].Label)
	}
}

func TestAutoAttackRepeats(t *testing.T) {
	hero, foe := duel(5)
	g := NewGame(Options{})
	g.Profile.AutoAttack = true
	for range 3 {
		if g.autoAttack(hero, foe); hero.Bar.Move == nil {
			t.Fatal("the bar rests")
		}
		pass(hero, foe, hero.Bar.Move.Time+20*time.Millisecond)
	}
	if hero.Bar.Counter < 3 {
		t.Errorf("counter %d", hero.Bar.Counter)
	}
}

func TestSkillKeys(t *testing.T) {
	g := NewGame(Options{})
	g.startRun(Areas[0])
	r := g.Screen.(*Run)
	for range 400 {
		if r.Hero.Bar.Move != nil {
			break
		}
		g.Update(Input{Key: Key(1)}, frame)
	}
	if m := r.Hero.Bar.Move; m == nil || m.Name != SkillByID(defaultLoadout[0]).Stages[0].Name {
		t.Errorf("move = %v", m)
	}
}
