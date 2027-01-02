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
	if m := g.Screen.(*Menu); has(m.ButtonList, textVillage) || len(m.Signs) != 5 {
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

func TestTheBasicAttackRepeats(t *testing.T) {
	hero, foe := duel(5)
	hero.Tireless = true
	for range 3 {
		if hero.goOn(foe); hero.Bar.Move == nil {
			t.Fatal("the bar rests")
		}
		pass(hero, foe, hero.Bar.Move.Time+20*time.Millisecond)
	}
	if hero.Bar.Counter < 3 {
		t.Errorf("counter %d", hero.Bar.Counter)
	}
}

// A skill takes the place of the basic attack in the bar, which starts over afterwards. Its
// combo goes on.
func TestTheBasicAttackStartsOverAfterASkill(t *testing.T) {
	hero, foe := duel(5)
	hero.Tireless, hero.Energy = true, MaxEnergy
	hero.goOn(foe)
	pass(hero, foe, hero.Bar.Time)
	hero.goOn(foe)
	pass(hero, foe, hero.Bar.Time/2)
	stage := hero.Chains[0].Stage
	at, big := hero.Bar.Charged, hero.chain("basic_poison")
	hero.press(0, foe)
	if hero.Bar.Charged != at {
		t.Error("the basic attack can be pressed")
	}
	hero.press(big, foe)
	if hero.charging != big || hero.Basic() != 0 || hero.Lost.Move != nil {
		t.Fatalf("skill %d loads, the basic attack is at %v", hero.charging, hero.Basic())
	}
	pass(hero, foe, hero.Bar.Time+20*time.Millisecond)
	hero.goOn(foe)
	if !hero.Strikes() || hero.Bar.Charged != 0 || stage == 0 || hero.Chains[0].Stage != stage {
		t.Errorf("the basic attack goes on at %v with stage %d, want the start of stage %d", hero.Bar.Charged, hero.Chains[0].Stage, stage)
	}

	// The same for a skill that works at once.
	pass(hero, foe, hero.Bar.Time/2)
	now := hero.with(&Skill{ID: "now", Slot: Free, Stages: []Move{{Name: "Now"}}})
	hero.Chains[now].Skill.Stages[0].Skill = hero.Chains[now].Skill
	if hero.press(now, foe); !hero.Strikes() || hero.Bar.Charged != 0 {
		t.Errorf("the basic attack is at %v", hero.Bar.Charged)
	}
}

// At the end of the ring any skill finishes the move early, even one that is not ready.
func TestAnySkillFinishesEarly(t *testing.T) {
	for _, energy := range []int{0, MaxEnergy} {
		hero, foe := duel(5)
		hero.Tireless, hero.Energy = true, energy
		big := hero.chain("basic_poison")
		hero.goOn(foe)
		hero.Bar.Charged = hero.Bar.Time * 95 / 100
		hero.press(big, foe)
		if !hero.Last.Early || hero.Last.Move != &hero.Chains[0].Skill.Stages[0] {
			t.Errorf("with %d energy: landed %+v", energy, hero.Last)
		}
		if starts := hero.Bar.Move != nil; starts != (energy > 0) || hero.Chains[big].Refused != 0 {
			t.Errorf("with %d energy the skill starts: %v", energy, starts)
		}
	}
}

func TestSkillKeys(t *testing.T) {
	g := NewGame(Options{})
	g.startRun(Areas[0])
	r := g.Screen.(*Run)
	for range 400 {
		if r.Hero.charging != 0 || r.Hero.Last.Move != nil && r.Hero.Last.Move.Skill.ID == "basic_kick" {
			return
		}
		g.Update(Input{Key: KeyL}, frame)
	}
	t.Error("the first key does not use the shoes")
}

// The equipment is one press away from the main menu, from every spot of a map and from
// the last stop before an area, and the way back leads to the same place.
func TestTheEquipmentIsNear(t *testing.T) {
	g := NewGame(Options{})
	area := Areas[0]
	for _, show := range []func(){g.showTown, func() { g.showMap(area.ID) }, func() { g.showBriefing(area) }} {
		show()
		from := g.Screen
		tap(t, g, textEquipment)
		if _, ok := g.Screen.(*Equipment); !ok {
			t.Fatalf("%T instead of the equipment", g.Screen)
		}
		g.Update(Input{Back: true}, frame)
		if m, ok := g.Screen.(*Map); ok {
			if m.Spot().Key != area.ID {
				t.Errorf("back at %s", m.Spot().Key)
			}
			continue
		}
		if m, ok := g.Screen.(*Menu); !ok || m.Kind != from.(*Menu).Kind {
			t.Errorf("back on %T", g.Screen)
		}
	}
}

// A second press on a piece opens its skills, a second one on a skill equips it if that is free.
func TestASecondPressGoesOn(t *testing.T) {
	g := NewGame(Options{})
	g.showEquipment(0, g.showTown)
	at := pieceSlot(1)
	tapAt := func(a Rect) { g.Update(Input{Tap: &Point{a.X + a.W/2, a.Y + a.H/2}}, frame) }
	tapAt(at)
	if _, ok := g.Screen.(*Equipment); !ok {
		t.Fatalf("the first press opens %T", g.Screen)
	}
	tapAt(at)
	if m, ok := g.Screen.(*SkillList); !ok || m.Slot != 1 {
		t.Fatalf("the second press opens %T", g.Screen)
	}

	g.showSkills(SkillByID(g.Profile.Loadout[0]), g.showTown)
	m := g.Screen.(*SkillList)
	for i, s := range m.Cells {
		if state := m.State(s); state != InUse {
			tapAt(cellArea(i))
			tapAt(cellArea(i))
			if used := g.Profile.Loadout[0] == s.ID; used != (state == Ready) {
				t.Errorf("%s in state %d is equipped: %v", s.Name, state, used)
			}
		}
	}
}

// A found skill calls from its piece while it can be unlocked, until the player looks at it.
func TestNewSkillsCall(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	p := &g.Profile
	var s *Skill
	for _, one := range Skills {
		if one.Kind() != Elite && !p.Owns(one.ID) && one.ready(p.lore()) {
			s = one
			break
		}
	}
	if s == nil || p.NewSkills() {
		t.Fatalf("a new game: skill %v, new %v", s, p.NewSkills())
	}
	p.Skills, p.Scrap = append(p.Skills, s.ID), 0
	if p.NewSkills() {
		t.Error("it calls although it cannot be paid")
	}
	p.Scrap = 99
	if slot := PieceFor(s); !p.NewSkill(slot) || p.NewSkill((slot+1)%len(Pieces)) {
		t.Error("the wrong piece calls")
	}
	g.showSkills(s, g.showTown)
	if p.NewSkills() || NewGame(Options{Store: store}).Profile.NewSkills() {
		t.Error("it still calls")
	}
}
