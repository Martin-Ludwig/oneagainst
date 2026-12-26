package core

import (
	"slices"
	"strings"
	"testing"
)

func atVillage(t *testing.T, p Profile) *Game {
	t.Helper()
	g := NewGame(Options{})
	g.Profile.Rank, g.Profile.Gold, g.Profile.Scrap = max(p.Rank, 1), p.Gold, p.Scrap
	tap(t, g, textVillage)
	if _, ok := g.Screen.(*Village); !ok {
		t.Fatalf("the village is not open, but %T", g.Screen)
	}
	return g
}

func TestTheVillageIsOnTheMap(t *testing.T) {
	g := NewGame(Options{})
	g.showMap("") // the story goes first
	g.showMap(village().Key)
	m := g.Screen.(*Map)
	m.do(m.Buttons[m.Action()])
	if _, ok := g.Screen.(*Village); !ok {
		t.Fatalf("a new player cannot go to the village, but sees %T", g.Screen)
	}
	g.Update(Input{Back: true}, 0)
	if _, ok := g.Screen.(*Map); !ok {
		t.Errorf("the village does not lead back to the map")
	}
}

func TestTheTraderSells(t *testing.T) {
	g := atVillage(t, Profile{Gold: 100})
	tap(t, g, TextTrader)
	tap(t, g, textBuyThis)
	tap(t, g, TextScrap)
	if g.Profile.Scrap != 0 {
		t.Error("choosing something buys it")
	}
	tap(t, g, textBuyThis)
	tap(t, g, "Amber")
	tap(t, g, textBuyThis)
	p := &g.Profile
	if p.Supplies != 1 || p.Scrap != 1 || p.Raw["basic"] != 1 || p.Gold != 100-SupplyPrice-ScrapPrice-50 {
		t.Errorf("%d supplies, %d scrap, %d shards, %d gold", p.Supplies, p.Scrap, p.Raw["basic"], p.Gold)
	}
	tap(t, g, textBuyThis)
	if note, _ := g.Note(); p.Raw["basic"] != 1 || !strings.Contains(note, "50 gold") {
		t.Errorf("without enough gold: %d shards, %q", p.Raw["basic"], note)
	}
	p.Gold = 1000
	tap(t, g, "Opal")
	tap(t, g, textBuyThis)
	if note, _ := g.Note(); p.Raw["neon"] != 0 || !strings.Contains(note, "Neon Alley") {
		t.Errorf("shards of a shut area are for sale: %q", note)
	}
}

func TestTheSmithImproves(t *testing.T) {
	g := atVillage(t, Profile{Gold: 60, Scrap: 3})
	tap(t, g, TextSmith)
	before := g.Profile.hero(defaultLoadout).Traits
	tap(t, g, Pieces[3].Name)
	tap(t, g, TextImprove)
	after := g.Profile.hero(defaultLoadout).Traits
	if before[3].Amount != -5 || after[3].Amount != -7 || after[0] != before[0] {
		t.Errorf("before %v, after %v", before, after)
	}
	if g.Profile.Gold != 0 || g.Profile.Scrap != 0 {
		t.Error("it was free")
	}
	tap(t, g, TextImprove)
	if g.Profile.Level(3) != 1 {
		t.Error("the smith works without pay")
	}
	g.Profile.Gold, g.Profile.Scrap = 9999, 999
	wait(g, frame)
	for range 9 {
		tap(t, g, TextImprove)
	}
	if g.Profile.Level(3) != len(Improvements) {
		t.Errorf("level %d", g.Profile.Level(3))
	}
	tap(t, g, textSkill)
	g.Update(Input{Back: true}, 0)
	if e, ok := g.Screen.(*Equipment); !ok || !e.Smith || e.Slot != 3 {
		t.Error("the skills do not lead back to the smith")
	}
}

func TestQuestsCountAndPay(t *testing.T) {
	g := atVillage(t, Profile{})
	p := &g.Profile
	if len(p.Errands) != questsShown {
		t.Fatalf("%d quests", len(p.Errands))
	}
	first := p.Errands[0]
	if part, _ := first.Quest().Part(); part != 0 {
		t.Fatalf("the board starts with %+v", first)
	}
	p.Errands[1], p.Errands[2] = Errand{Key: "clean"}, Errand{Key: "loud"}
	p.advance("fire", deed{foe: true})
	if p.Errands[0].Have != 0 {
		t.Error("foes of another area count")
	}
	for range 30 {
		p.advance("basic", deed{foe: true})
	}
	if !p.Errands[0].Done() || p.Errands[0].Have != first.Quest().Need || p.QuestsDone() != 1 {
		t.Errorf("after 30 foes: %+v", p.Errands[0])
	}
	tap(t, g, TextQuests)
	b := g.Screen.(*QuestBoard)
	tap(t, g, b.Buttons[1].Label) // not done yet
	if p.Gold != 0 {
		t.Error("a quest pays before it is done")
	}
	tap(t, g, b.Buttons[0].Label)
	if p.Gold != first.Quest().Gold || p.Scrap != first.Quest().Scrap {
		t.Errorf("%d gold, %d scrap", p.Gold, p.Scrap)
	}
	if p.Errands[0].Key == first.Key || len(p.Errands) != questsShown {
		t.Errorf("the next quest is %+v", p.Errands[0])
	}
}

// Whoever has just started always has something to do, and nothing in a shut area.
func TestQuestsNeverRunOut(t *testing.T) {
	for _, rank := range []int{1, 2, 9} {
		g := NewGame(Options{})
		p := &g.Profile
		p.Rank = rank
		if rank == 9 {
			p.Challenges = []string{"dawn/" + bossKey}
		}
		seen := map[string]bool{}
		for turn := range 150 {
			for i, e := range p.Errands {
				q := e.Quest()
				seen[q.Key] = true
				if q.Area != "" && !p.MayEnter(areaByID(q.Area)) {
					t.Fatalf("rank %d: %q is asked for too early", rank, q.Text)
				}
				if slices.ContainsFunc(p.Errands[:i], func(o Errand) bool { return o.Key == e.Key }) {
					t.Fatalf("rank %d: %q hangs there twice", rank, q.Text)
				}
			}
			p.collect(turn % questsShown)
		}
		if all := len(everyQuest()); rank == 9 && len(seen) != all {
			t.Errorf("only %d of %d quests are ever asked", len(seen), all)
		}
	}
}

func everyQuest() []Quest {
	all := slices.Clone(Quests)
	for _, t := range Tales {
		all = append(all, t...)
	}
	return all
}

// Every tale is told once, part after part, and an everyday quest always hangs
// beside it.
func TestTalesAreToldInOrder(t *testing.T) {
	g := NewGame(Options{})
	p := &g.Profile
	p.Rank = 9
	told := map[string]int{} // parts by who tells them
	for turn := range 150 {
		alone := 0
		people := map[string]bool{}
		for _, e := range p.Errands {
			q := e.Quest()
			part, _ := q.Part()
			alone += one(part == 0)
			if part > 0 && people[q.Who] {
				t.Fatalf("%s tells two parts at once", q.Who)
			}
			people[q.Who] = people[q.Who] || part > 0
		}
		if alone == 0 {
			t.Fatalf("only tales on the board: %+v", p.Errands)
		}
		q := p.collect(turn % questsShown)
		if part, _ := q.Part(); part > 0 {
			if part != told[q.Who]+1 {
				t.Fatalf("%s tells part %d after part %d", q.Who, part, told[q.Who])
			}
			told[q.Who] = part
		}
	}
	for _, tale := range Tales {
		if told[tale[0].Who] != len(tale) {
			t.Errorf("%s got to part %d", tale[0].Who, told[tale[0].Who])
		}
	}
	if len(p.Told) != 4*len(Tales) {
		t.Errorf("told %v", p.Told)
	}
}

// The thanks for a part of a tale stay on the board until they are read, but the
// reward is safe at once.
func TestThanksWaitToBeRead(t *testing.T) {
	g := atVillage(t, Profile{})
	p := &g.Profile
	q := &Tales[0][0]
	p.Errands[1] = Errand{Key: q.Key, Have: q.Need}
	tap(t, g, TextQuests)
	b := g.Screen.(*QuestBoard)
	tap(t, g, q.Text)
	if b.Rows[1].Thanks != q || p.Gold != q.Gold {
		t.Fatalf("thanks %v, %d gold", b.Rows[1].Thanks, p.Gold)
	}
	wait(g, 10*noteShown)
	tap(t, g, TextNextQuest)
	if b.Rows[1].Thanks != nil || p.Gold != q.Gold || b.Buttons[1].Label != p.Errands[1].Quest().Text {
		t.Errorf("the next quest is not there: %+v", b.Buttons[1])
	}
}

func TestPeopleTalkAboutTheLatest(t *testing.T) {
	g := NewGame(Options{})
	p, v := &g.Profile, village()
	hear := func() string { return g.saying(v)[0] }
	after := func(what string) (all []string) {
		for _, n := range v.News {
			if n.After == what {
				all = append(all, n.Line)
			}
		}
		return all
	}
	if hear() != v.Lines[0] {
		t.Errorf("at the start: %q", hear())
	}
	for i, area := range []string{"fire", "basic", "neon", "wild", "ritual", "clockwork"} {
		p.Challenges = append(p.Challenges, area+"/"+bossKey, area+"/time")
		want := area
		if i == 5 {
			want = allParts("green")
		}
		if all := after(want); !slices.Contains(all, hear()) {
			t.Errorf("after %s: %q", want, hear())
		}
	}
	p.Challenges = append(p.Challenges, Worlds[0].Finale.ID+"/"+bossKey)
	heard := map[string]bool{}
	for foes := range 6 {
		p.Tallies = map[string]Tally{Worlds[0].ID: {Foes: foes}}
		heard[hear()] = true
	}
	if len(heard) != 3 {
		t.Errorf("after the finale they say %v", heard)
	}
}

func TestQuestsAreSound(t *testing.T) {
	keys := map[string]bool{}
	for _, q := range everyQuest() {
		if part, _ := q.Part(); (part > 0) != (q.Thanks != "") {
			t.Errorf("%q: only parts of a tale end with thanks", q.Key)
		}
		if keys[q.Key] || q.Need < 1 || q.rewardText() == "" {
			t.Errorf("%q is broken", q.Key)
		}
		keys[q.Key] = true
		if q.Shards > 0 && GemOf(q.Area) == nil {
			t.Errorf("%q pays shards of nothing", q.Key)
		}
	}
}

// A run counts for the quests, also the boss and the victory.
func TestARunCountsForQuests(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Errands = []Errand{{Key: "hat"}, {Key: "evening"}, {Key: "road"}}
	r := beat(t, g, 0)
	if e := g.Profile.Errands; e[0].Have != 1 || !e[1].Done() || e[2].Have != 1 {
		t.Errorf("%+v", e)
	}
	if !slices.ContainsFunc(r.News, func(n News) bool { return n.Quest }) {
		t.Error("nobody hears that a quest is done")
	}
}

// Older saved games get quests, and quests that are gone disappear.
func TestQuestsOfOlderGames(t *testing.T) {
	p := Profile{Rank: 1, Errands: []Errand{{Key: "gone", Have: 3}}}
	p.mend()
	if len(p.Errands) != questsShown || slices.ContainsFunc(p.Errands, func(e Errand) bool { return e.Key == "gone" }) {
		t.Errorf("%+v", p.Errands)
	}
}
