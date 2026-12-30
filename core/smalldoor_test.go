package core

import "testing"

// lockedIn is a game in which the small door has just been shut, whatever act opens it.
func lockedIn(t *testing.T) *Game {
	t.Helper()
	was := locksIn
	locksIn = true
	t.Cleanup(func() { locksIn = was })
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
