package core

import (
	"slices"
	"testing"
)

// landed is a game in which the ship has just come to the second world.
func landed(t *testing.T) *Game {
	t.Helper()
	g := complete(firstLight.Parts)
	g.Profile.Challenges = append(g.Profile.Challenges, "dawn/"+bossKey)
	g.Profile.Seen = []string{"visit", "shadow", "magpie", "ending"}
	g.Profile.Rank = Worlds[1].Rank
	g.goHome()
	return g
}

// Whoever has won the first finale only presses the bright buttons and lands in the
// first fight of the next world, past the one who lives there.
func TestTheShipFliesToTheNextWorld(t *testing.T) {
	g := landed(t)
	if g.Profile.Favoured() || g.Profile.PartCount() != "6 of 6 parts" {
		t.Errorf("before the flight: %v, %q", g.Profile.Favoured(), g.Profile.PartCount())
	}
	press := func(label string) {
		t.Helper()
		wait(g, continueAfter+frame)
		tap(t, g, label)
	}
	press(textExplore)
	if at(t, g) != shipSpot {
		t.Fatalf("the story goes on at %q", at(t, g))
	}
	g.Profile.Seen = append(g.Profile.Seen, ending.Key, unmasking.Key) // told on the roof
	press(textFly)
	for range duskArrival.Slides {
		press(textContinue)
	}
	if at(t, g) != "eventide" || g.Profile.Here() != &Worlds[1] || g.Profile.PartCount() != "6 of 13 parts" {
		t.Fatalf("at %q in %s, %q", at(t, g), g.Profile.Here().Name, g.Profile.PartCount())
	}
	press(textVisit)
	press(textContinue)
	b, ok := g.Screen.(*QuestBoard)
	if !ok || !b.Rows[0].Host || len(b.Rows) != questsShown+1 {
		t.Fatalf("%T instead of the quests", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	g.Update(Input{Back: true}, 0)
	press(textExplore)
	if at(t, g) != "shadow" {
		t.Errorf("after the visit it goes on at %q", at(t, g))
	}
}

// The quest of the host counts also for who never read it, and opens what comes next.
func TestTheHostCountsAndPays(t *testing.T) {
	g := landed(t)
	p, w := &g.Profile, &Worlds[1]
	if p.hosts(w) == nil { // the area is open, but nobody was there
		t.Fatal("the quest does not wait")
	}
	p.Seen = append(p.Seen, w.Arrival.Key)
	p.Stops = append(p.Stops, "eventide")
	for range 12 {
		p.advance("shadow", deed{foe: true})
	}
	p.advance("basic", deed{foe: true})
	p.Challenges = append(p.Challenges, "shadow/"+bossKey)
	if got := p.Waits(w); got != "Harbour Master: 12 of 30 foes" || p.next(w).Key != "shadow" {
		t.Errorf("%q at %v", got, p.next(w).Key)
	}
	for range 40 {
		p.advance("shadow", deed{foe: true})
	}
	if p.next(w).Key != "eventide" || !p.HostDone(w) {
		t.Errorf("done, but it goes on at %q", p.next(w).Key)
	}
	if p.ForSale() != nil {
		t.Error("the gem is there before the quest is paid")
	}
	g.showBoard(w, g.showTown)
	b := g.Screen.(*QuestBoard)
	tap(t, g, b.Buttons[0].Label)
	if p.Favours != 1 || b.Rows[0].Thanks == nil || !slices.Contains(p.Told, "thieves") {
		t.Errorf("%d favours, %+v", p.Favours, b.Rows[0])
	}
	tap(t, g, TextNextQuest)
	if p.ForSale() == nil {
		t.Error("the trader has no gem")
	}
}

// Old saved games land in the first world and find the way to the second one.
func TestOldGamesCanFly(t *testing.T) {
	for data, want := range map[string]string{
		`{"rank":1}`: "basic",
		`{"rank":3,"challenges":["basic/boss","fire/boss","wild/boss"]}`:                                                            "ritual",
		`{"rank":9,"challenges":["basic/boss","fire/boss","wild/boss","ritual/boss","clockwork/boss","neon/boss"]}`:                 "dawn",
		`{"rank":9,"challenges":["basic/boss","fire/boss","wild/boss","ritual/boss","clockwork/boss","neon/boss","dawn/boss"]}`:     shipSpot,
		`{"rank":9,"seen":["dusk"],"challenges":["basic/boss","fire/boss","wild/boss","ritual/boss","clockwork/boss","dawn/boss"]}`: "eventide",
	} {
		g := NewGame(Options{Store: &memStore{data: []byte(data)}})
		g.goHome()
		tap(t, g, textExplore)
		if at(t, g) != want {
			t.Errorf("%s: at %q, want %q", data, at(t, g), want)
		}
	}
}

func TestBothWorldsCanBeSeen(t *testing.T) {
	g := landed(t)
	g.showMap("")
	if m := g.Screen.(*Map); m.World != &Worlds[0] || slices.ContainsFunc(m.Buttons, func(b Button) bool { return b.Area == worldArea }) {
		t.Error("there is another world before the first flight")
	}
	g.Profile.Seen = append(g.Profile.Seen, "dusk")
	g.showMap("")
	for _, press := range []Input{{Key: KeyR}, {Key: KeyL}, {Tap: &Point{150, 30}}} {
		before := g.Screen.(*Map).World
		g.Update(press, 0)
		if g.Screen.(*Map).World == before {
			t.Errorf("%+v shows no other world", press)
		}
	}
}

// The first gem of the game is a stone the trader gives for favours, once.
func TestAStoneForFavours(t *testing.T) {
	g := landed(t)
	p := &g.Profile
	p.Seen = append(p.Seen, "dusk")
	p.mend()
	if p.ForSale() != nil {
		t.Error("the stone is there before the first quest of the host")
	}
	p.Told, p.Favours = []string{"thieves"}, 2
	stone := func() (Good, bool) {
		for _, good := range p.goods() {
			if good.Cut {
				return good, true
			}
		}
		return Good{}, false
	}
	good, ok := stone()
	if !ok || good.Name != "Moonstone" {
		t.Fatalf("no stone for sale: %+v", good)
	}
	g.showShop(func() {})
	tap(t, g, good.Name)
	tap(t, g, textBuyThis)
	if len(p.Bought) > 0 {
		t.Error("two favours are enough")
	}
	p.Favours = 4
	g.showShop(func() {})
	tap(t, g, good.Name)
	tap(t, g, textBuyThis)
	if _, ok := g.Screen.(*Lesson); !ok || p.Favours != 1 || !p.HasGems() || p.Spare(GemOf("ritual")) != 1 {
		t.Errorf("%T, %d favours, %+v", g.Screen, p.Favours, p.Gems)
	}
	if _, ok := stone(); ok {
		t.Error("it is sold twice")
	}
}
