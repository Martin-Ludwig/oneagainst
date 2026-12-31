package core

import (
	"fmt"
	"math/rand/v2"
	"testing"
)

// lockedIn is a game in which the small door has just been shut.
func lockedIn(t *testing.T) *Game {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile = upTo("coach")
	g.Profile.Challenges = append(g.Profile.Challenges, "coach/"+bossKey)
	g.Profile.Seen = append(g.Profile.Seen, doorShut)
	return g
}

func TestTheSmallDoorLocksThemIn(t *testing.T) {
	g := lockedIn(t)
	p := &g.Profile
	here := worldByID("oldsun")
	if !p.Locked() || p.Here() != here {
		t.Fatal("they can go wherever they want")
	}
	g.showChart(here)
	c := g.Screen.(*Chart)
	for i, s := range c.Sites {
		c.focus(i)
		b := c.Buttons[c.Action()]
		if home := s.World == here.ID; b.Disabled == home {
			t.Errorf("%s: disabled %v", s.World, b.Disabled)
		} else if !home && s.Where() != nil && b.Why != textDoorLocked {
			t.Errorf("%s: %q", s.World, b.Why)
		}
	}
	if g.raided() != nil {
		t.Error("somebody attacks a village where they are not")
	}
	if got := p.Where("at the smith in Highbough"); got != "at the smith in the fallen box" {
		t.Error(got)
	}
	p.Seen = append(p.Seen, doorOpens)
	if p.Locked() {
		t.Error("the door stays shut")
	}
}

func TestTheFallenBoxIsShopAndSmithy(t *testing.T) {
	g := lockedIn(t)
	g.showMap("") // the first look at a map goes where the story goes on
	g.showMap("boxshop")
	m := g.Screen.(*Map)
	m.do(m.Buttons[m.Action()])
	if _, ok := g.Screen.(*Village); !ok {
		t.Fatalf("%T instead of the box", g.Screen)
	}
	if _, lines := g.saying(village()); lines[0] != inTheBox[0] {
		t.Error(lines)
	}
	g.showQuests(func() {})
	if b := g.Screen.(*QuestBoard); b.World == nil || b.World.ID != "oldsun" {
		t.Error("nobody there asks for anything")
	}
}

func TestNobodyFromAboveIsAtTheTable(t *testing.T) {
	p := &lockedIn(t).Profile
	for range 60 {
		if l := p.lineOf(evenings); l.World == "" && !l.among() {
			t.Errorf("%s: %s", l.Key, l.Lines)
		}
	}
}

func TestSheDoesNotHoldOutHerHand(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile = upTo("coach")
	p := &g.Profile
	p.Seen = append(p.Seen, crankVisits[0].Key)
	if s := p.shake(); !s.Unmet || !s.On() {
		t.Error("they greet each other as if nothing had happened")
	}
	p.Seen = append(p.Seen, fingers)
	if p.shake().Unmet {
		t.Error("she still does not")
	}
}

// Whatever the player presses, nothing leads to another map, and no way ends there.
func TestNoButtonLeadsOutOfTheSmallDoor(t *testing.T) {
	g := lockedIn(t)
	g.rng = rand.New(rand.NewPCG(4, 7))
	here := g.Profile.Here()
	g.showTown()
	seen := map[string]int{}
	for n := range 6000 {
		buttons := buttonsOf(g.Screen).Buttons
		switch s := g.Screen.(type) {
		case *Map:
			if seen["map"]++; s.World != here {
				t.Fatalf("on the map of %s", s.World.ID)
			}
		case *Chart:
			seen["chart"]++
		case *Village:
			seen["box"]++
			s.Talk = Talk{}
		case *QuestBoard:
			s.Talk = Talk{}
		case *Menu:
			if s.Kind == Briefing {
				if seen["briefing"]++; WorldOf(s.Area) != here {
					t.Fatalf("on the way to %s", s.Area.ID)
				}
			}
			if s.Kind == ResetQuestion || s.Kind == PrototypeList { // these have no place in the story
				g.showTown()
				continue
			}
		case *Run:
			if seen["run"]++; WorldOf(s.Area) != here {
				t.Fatalf("a run in %s", s.Area.ID)
			}
			g.showTown()
			continue
		case *Rush:
			if seen["rush"]++; s.World != here {
				t.Fatalf("the bosses of %s", s.World.ID)
			}
		}
		if n%50 == 0 || len(buttons) == 0 {
			g.showTown()
			continue
		}
		if b := buttons[g.rng.IntN(len(buttons))]; !b.Disabled && b.Do != nil {
			b.Do()
		}
	}
	for _, what := range []string{"map", "chart", "box", "briefing", "run"} {
		if seen[what] == 0 {
			t.Errorf("never saw the %s: %v", what, seen)
		}
	}
}

func TestQuestsOfTheDayStayBehindTheSmallDoor(t *testing.T) {
	g := lockedIn(t)
	p := &g.Profile
	p.Errands, p.Board = nil, Board{Area: "basic", Left: questsPerDay}
	p.hangUp()
	p.Evenings = append(p.Evenings, "act47_never_threw_out", "act47_move_over_a_bit")
	if p.Day.Trips = 1; !p.early() {
		t.Error("the quests of the day wait where nobody can go")
	}
	for range 20 {
		p.newDay(g.rng)
		if WorldOf(areaByID(p.Board.Area)) != p.Here() || p.early() {
			t.Fatalf("today the quests are in %s", p.Board.Area)
		}
	}
}

func TestSomethingIsAlwaysFreeBehindTheSmallDoor(t *testing.T) {
	g := lockedIn(t)
	p := &g.Profile
	p.Gold, p.Supplies = 0, 0
	free := p.Here().Finale
	if free.Supplies != 0 || !p.MayEnter(free) {
		t.Fatal("whoever has nothing left is stuck")
	}
	g.showBriefing(areaByID("bands"))
	if b := g.Screen.(*Menu).Buttons[0]; !b.Disabled || b.Why != fmt.Sprintf(textNoSupply, free.Place) {
		t.Errorf("%q", b.Why)
	}
}

func TestNoEveningBehindTheSmallDoorIsOnBoard(t *testing.T) {
	p := &lockedIn(t).Profile
	for n := range 60 {
		if p.LostInARow = 0; n == 0 {
			p.LostInARow = lostInARow
		}
		if s := p.evening(); s.Key != p.Here().Table {
			t.Errorf("%s: %s", s.Key, s.Lines)
		}
	}
}

func TestSheKnowsWhatTheCrankIsFrom(t *testing.T) {
	p := upTo("coach")
	p.Seen = append(p.Seen, crankVisits[0].Key)
	for i := range evenings {
		if l := &evenings[i]; (l.Key == "any_crank" || l.Key == "any_six") && l.When(&p) {
			t.Errorf("%s: %s", l.Key, l.Lines)
		}
	}
}

// The next act leads back as well. As long as the rank is missing the map says where to win it.
func TestTheMapLeadsOnWhenOnlyTheRankIsMissing(t *testing.T) {
	p := upTo("crumbs")
	p.Challenges = append(p.Challenges, "crumbs/"+bossKey)
	p.Seen = append(p.Seen, p.sequel().Home.Key)
	s := p.sequel()
	if s == nil || s.Area != "pins" {
		t.Fatal("another act comes next")
	}
	p.Rank = s.area().Rank - 1
	if at := p.next(p.Here()); at == nil || !p.MayEnter(*at.Area()) {
		t.Errorf("nothing says where to go on: %s", p.Aim())
	}
}

func TestTheSmallDoorOpensInTheEvening(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	p := &g.Profile
	*p = upTo("hob")
	p.Seen = append(p.Seen, promise.Key)
	p.Challenges = append(p.Challenges, "hob/"+bossKey)
	p.Seen = append(p.Seen, doorShut, doorOpens)
	if p.Here().ID != "oldsun" {
		t.Fatal(p.Here().ID)
	}
	for i := range evenings { // what is left are the lines of the two
		if l := &evenings[i]; l.World != "" || !l.among() {
			p.Evenings = append(p.Evenings, l.Key)
		}
	}
	seen := map[string]bool{}
	for range 12 {
		g.showStory([]Slide{p.evening()}, func() {})
		s := g.Screen.(*Story)
		s.last()
		s.Age = slideAfter
		s.layout()
		if len(s.Buttons) != 2 || s.Buttons[0].Label != textGoodNight {
			t.Fatalf("%+v %+v", s.Slide(), p.shake())
		}
		s.Buttons[1].Do()
		seen[s.Picture()] = true
		if s.Slide().Other != "" || len(s.Slide().Lines) != 0 {
			t.Errorf("then %+v", s.Slide())
		}
	}
	if p.Counts[SpoonsKey] != spoonsMost || len(seen) != 1+len(behindIt) {
		t.Errorf("%d spoons, %v", p.Counts[SpoonsKey], seen)
	}
}

// Whoever has an old game may have missed the end of the quarrel. There is only one morning
// for those two, and it must not be taken away while they are locked in.
func TestThereIsAlwaysSomethingToSay(t *testing.T) {
	for _, locked := range []bool{false, true} {
		p := newProfile()
		p.Seen = append(p.Seen, ending.Key, "duo", quarrel.Key)
		if locked {
			p.Seen = append(p.Seen, doorShut)
		}
		if !p.shake().Averse || p.Locked() != locked {
			t.Fatal("they do not quarrel, or are not locked in")
		}
		for _, all := range [][]lineOfDay{evenings, mornings} {
			if l := p.lineOf(all); len(l.Lines) == 0 {
				t.Errorf("nothing is said, locked in: %v", locked)
			}
		}
	}
}
