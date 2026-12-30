package core

import (
	"fmt"
	"slices"
	"strings"
	"testing"
)

func atVillage(t *testing.T, p Profile) *Game {
	t.Helper()
	g := NewGame(Options{})
	g.Profile.Rank, g.Profile.Gold, g.Profile.Scrap = max(p.Rank, 1), p.Gold, p.Scrap
	g.Profile.Challenges = []string{"basic/" + bossKey}
	g.showTown()
	tap(t, g, textVillage)
	if _, ok := g.Screen.(*Village); !ok {
		t.Fatalf("the village is not open, but %T", g.Screen)
	}
	return g
}

func TestTheVillageIsOnTheMap(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Challenges = []string{"basic/" + bossKey}
	g.showMap("") // the story goes first
	g.showMap(village().Key)
	m := g.Screen.(*Map)
	m.do(m.Buttons[m.Action()])
	if _, ok := g.Screen.(*Village); !ok {
		t.Fatalf("the village cannot be visited, but there is %T", g.Screen)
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
	p := &g.Profile
	if p.Supplies != 1 || p.Scrap != 1 || p.Gold != 100-SupplyPrice-ScrapPrice {
		t.Errorf("%d supplies, %d scrap, %d gold", p.Supplies, p.Scrap, p.Gold)
	}
	p.Gold = 0
	tap(t, g, TextSell)
	if p.Scrap != 0 || p.Gold != ScrapSale {
		t.Errorf("sold: %d scrap, %d gold", p.Scrap, p.Gold)
	}
	tap(t, g, TextSell)
	if note, _ := g.Note(); p.Scrap != 0 || p.Gold != ScrapSale || note != textNoneLeft {
		t.Errorf("sold nothing: %d scrap, %d gold, %q", p.Scrap, p.Gold, note)
	}
	tap(t, g, textBuyThis)
	if note, _ := g.Note(); p.Scrap != 0 || note != fmt.Sprintf(textNeedGold, ScrapPrice) {
		t.Errorf("without enough gold: %d scrap, %q", p.Scrap, note)
	}
}

// The first act has no gems, so nobody sells shards there, not even to those who
// have finished it. Later there are the shards of the gems one can make.
func TestShardsAreForSaleWithTheirGem(t *testing.T) {
	g := NewGame(Options{})
	p := &g.Profile
	p.Rank = 9
	for i := range Areas {
		p.Challenges = append(p.Challenges, Areas[i].ID+"/"+bossKey)
	}
	p.Challenges = append(p.Challenges, firstLight.ID+"/"+bossKey)
	if all := p.goods(); len(all) != 2 {
		t.Errorf("%d goods without gems: %+v", len(all), all)
	}
	openGems(t)
	Gems[0].After = ""
	all := p.goods()
	if len(all) != 1+len(Gems) || slices.ContainsFunc(all, func(good Good) bool { return good.Gem == &Gems[0] }) {
		t.Errorf("%d goods with all gems but one", len(all))
	}
}

// Gold cannot be made of gold: neither by buying scrap nor by sending scouts for it,
// even if a tin holds only doubles.
func TestSellingScrapIsNoGoldMine(t *testing.T) {
	if ScrapSale >= ScrapPrice {
		t.Errorf("sells for %d and buys for %d", ScrapPrice, ScrapSale)
	}
	for _, a := range Areas {
		tenths := scrapPerPack*PartsPerScrap + skillsPerPack*doublePartsMost
		if pays, costs := tenths*ScrapSale/PartsPerScrap, ScoutSteps*ScoutPrice(a); pays >= costs {
			t.Errorf("%s: scouts cost %d gold and bring scrap for %d", a.Place, costs, pays)
		}
	}
}

// A great skill needs a shard, which cannot be bought. The game says where it comes
// from, and the next tin has it.
func TestGreatSkillsCanDoWithoutTheTrader(t *testing.T) {
	for _, id := range rareSkills {
		s := SkillByID(id)
		if s.Kind() != Elite || GemOf(s.Set) == nil {
			continue
		}
		g := NewGame(Options{})
		p := &g.Profile
		p.graduate()
		p.Skills, p.Scrap = append(p.Skills, id), imprintScrap
		b, ok := g.equipButton(s, actionArea, func() {})
		if !ok || !b.Disabled || !strings.Contains(b.Why, setByID(s.Set).Place) {
			t.Errorf("%s without a shard: %+v", s.Name, b)
		}
		p.gather(s.Set)
		if b, _ = g.equipButton(s, actionArea, func() {}); b.Disabled {
			t.Errorf("%s: a tin is not enough, %s", s.Name, b.Why)
		}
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
	if len(p.Errands) != questsPerDay+talesShown {
		t.Fatalf("%d quests", len(p.Errands))
	}
	p.Errands = []Errand{{Key: "hat"}, {Key: "clean", Area: "basic"}, {Key: "loud", Area: "basic"}}
	first := p.Errands[0]
	p.advance("fire", deed{foe: true, perfects: 3})
	if p.Errands[0].Have != 0 || p.Errands[1].Have != 0 {
		t.Error("deeds in another area count")
	}
	for range 30 {
		p.advance("basic", deed{foe: true})
	}
	if !p.Errands[0].Done() || p.Errands[0].Have != first.Quest().Need || p.QuestsDone() != 1 {
		t.Errorf("after 30 foes: %+v", p.Errands[0])
	}
	tap(t, g, TextQuests)
	b := g.Screen.(*QuestBoard)
	tap(t, g, b.Buttons[1].Label) // not done yet, but they tell why they ask
	b.Talk.Lines = nil
	if p.Gold != 0 {
		t.Error("a quest pays before it is done")
	}
	tap(t, g, b.Buttons[0].Label)
	if p.Gold != first.Quest().Gold || p.Scrap != first.Quest().Scrap {
		t.Errorf("%d gold, %d scrap", p.Gold, p.Scrap)
	}
	if slices.ContainsFunc(p.Errands, func(e Errand) bool { return e.Key == first.Key }) {
		t.Errorf("it still hangs there: %+v", p.Errands)
	}
}

// everywhere is a player who may go to all areas.
func everywhere() *Game {
	g := NewGame(Options{})
	p := &g.Profile
	p.Rank = 99
	for _, a := range Places() {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	for _, w := range Worlds {
		p.Seen = append(p.Seen, w.Arrival.Key)
		for _, q := range w.Host {
			p.Told = append(p.Told, q.Key)
		}
	}
	return g
}

// Every day has its quests, all in one open area, by different people who want different
// things, and somewhere else than the day before.
func TestADayHasItsQuestsInOneArea(t *testing.T) {
	fresh := NewGame(Options{})
	fresh.Profile.Rank = 3
	for name, g := range map[string]*Game{"new": NewGame(Options{}), "rank 3": fresh, "everywhere": everywhere()} {
		p := &g.Profile
		seen, places := map[string]bool{}, map[string]bool{}
		days := 500
		if name == "everywhere" { // long enough to meet every quest
			days = 3000
		}
		for day := range days {
			last := p.Board.Area
			p.newDay(g.rng)
			if len(p.venues()) > 1 && p.Board.Area == last {
				t.Fatalf("%s: two days in %s", name, last)
			}
			places[p.Board.Area] = true
			who, what := map[string]bool{}, map[string]bool{}
			for _, e := range p.Errands {
				q := e.Quest()
				seen[q.Key] = true
				if !e.daily() {
					continue
				}
				if q.Area != p.Board.Area || !p.MayEnter(areaByID(q.Area)) {
					t.Fatalf("%s, day %d: %q, but today is in %s", name, day, q.Text, p.Board.Area)
				}
				who[q.Who], what[q.What] = true, true
			}
			if len(who) != questsPerDay || len(what) != questsPerDay {
				t.Fatalf("%s, day %d: too much alike: %+v", name, day, p.Errands)
			}
		}
		if name != "everywhere" {
			continue
		}
		for _, q := range Quests {
			if !seen[q.Key] {
				t.Errorf("%q is never asked", q.Key)
			}
		}
		if len(places) != len(p.venues()) {
			t.Errorf("only %d of %d areas", len(places), len(p.venues()))
		}
	}
}

// The night pays for what was begun, and leaves alone what is done and every tale.
func TestTheNightLosesNothing(t *testing.T) {
	g := atVillage(t, Profile{})
	p := &g.Profile
	p.Board = Board{Area: "basic"}
	p.Errands = []Errand{{Key: "hat", Have: 8}, {Key: "crows", Area: "basic", Have: 9}, {Key: "loud", Area: "basic"}, {Key: "flour", Have: 7}}
	said := strings.Join(g.newQuests(), "/")
	if p.Gold != 40*9/15 || !strings.Contains(said, "24 gold") || !strings.Contains(said, areaByID(p.Board.Area).Place) {
		t.Errorf("%d gold, %q", p.Gold, said)
	}
	if len(p.Errands) != 4 || p.Errands[0] != (Errand{Key: "hat", Have: 8}) || p.Errands[3] != (Errand{Key: "flour", Have: 7}) || p.Board.Left != 1 {
		t.Fatalf("%+v, %d left", p.Errands, p.Board.Left)
	}
	p.collect(0) // now there is room for the last one of today
	if len(p.Errands) != 4 || p.Board.Left != 0 || p.Errands[2].Quest().Area != p.Board.Area {
		t.Errorf("%+v", p.Errands)
	}
	for range questsPerDay { // and then there are no more before the night
		p.collect(0)
	}
	if len(p.Errands) != 1 || p.Today() != textQuestsLater {
		t.Errorf("%+v, %q", p.Errands, p.Today())
	}
	p.newDay(g.rng)
	if len(p.Errands) != 4 || p.Errands[3].Key != "flour" {
		t.Errorf("%+v", p.Errands)
	}
}

func everyQuest() []Quest {
	all := slices.Clone(Quests)
	for _, t := range Tales {
		all = append(all, t...)
	}
	return all
}

// Every tale is told once, part after part, whatever happens to the quests of the day.
func TestTalesAreToldInOrder(t *testing.T) {
	g := everywhere()
	p := &g.Profile
	told := map[string]int{} // parts by who tells them
	for range 4 * len(Tales) {
		i := slices.IndexFunc(p.Errands, func(e Errand) bool { return !e.daily() })
		if i < 0 || i != len(p.Errands)-1 {
			t.Fatalf("not one tale below the others: %+v", p.Errands)
		}
		q := p.collect(i)
		if part, _ := q.Part(); part != told[q.Who]+1 {
			t.Fatalf("%s tells part %d after part %d", q.Who, part, told[q.Who])
		}
		told[q.Who]++
		p.newDay(g.rng)
	}
	for _, tale := range Tales {
		if told[tale[0].Who] != len(tale) {
			t.Errorf("%s got to part %d", tale[0].Who, told[tale[0].Who])
		}
	}
	if len(p.Errands) != questsPerDay {
		t.Errorf("all is told, but there hangs %+v", p.Errands)
	}
}

// The thanks for a part of a tale wait until they are read, but the reward is safe at once.
func TestThanksWaitToBeRead(t *testing.T) {
	g := atVillage(t, Profile{})
	p := &g.Profile
	q := &Tales[0][0]
	p.Errands = []Errand{{Key: "hat"}, {Key: q.Key, Have: q.Need}}
	tap(t, g, TextQuests)
	b := g.Screen.(*QuestBoard)
	tap(t, g, q.Text)
	if !slices.Equal(b.Talk.Lines, q.Thanks) || p.Gold != q.Gold {
		t.Fatalf("thanks %v, %d gold", b.Talk.Lines, p.Gold)
	}
	wait(g, 10*noteShown)
	g.Update(Input{Back: true}, 0)
	if b.Talk.Speaking() || p.Gold != q.Gold || b.Buttons[1].Label != p.Errands[1].Quest().Text {
		t.Errorf("the next quest is not there: %+v", b.Buttons[1])
	}
}

func TestPeopleTalkAboutTheLatest(t *testing.T) {
	g := NewGame(Options{})
	p, v := &g.Profile, village()
	hear := func() string {
		_, lines := g.saying(v)
		return lines[0]
	}
	after := func(what string) (all []string) {
		for _, n := range v.News {
			if n.After == what {
				all = append(all, n.Lines[0])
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
		if part, _ := q.Part(); part > 0 && len(q.Thanks) == 0 {
			t.Errorf("%q: a part of a tale ends without thanks", q.Key)
		}
		for _, line := range slices.Concat(q.Asks, q.Thanks) {
			if Speaker(line) == "" {
				t.Errorf("%q: nobody says %q", q.Key, line)
			}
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
	g.Profile.Errands = []Errand{{Key: "hat"}, {Key: "evening"}, {Key: "road", Area: "basic"}}
	r := beat(t, g, 0)
	if e := g.Profile.Errands; e[0].Have != 1 || !e[1].Done() || e[2].Have != 1 {
		t.Errorf("%+v", e)
	}
	if !slices.ContainsFunc(r.News, func(n News) bool { return n.Quest }) {
		t.Error("nobody hears that a quest is done")
	}
}

// Older saved games get quests, and quests that are gone disappear. What was begun goes on,
// also a quest that could be done anywhere and two tales at once.
func TestQuestsOfOlderGames(t *testing.T) {
	p := Profile{Rank: 1, Errands: []Errand{{Key: "gone", Have: 3}}}
	p.mend()
	if len(p.Errands) != questsPerDay+talesShown || slices.ContainsFunc(p.Errands, func(e Errand) bool { return e.Key == "gone" }) {
		t.Errorf("%+v", p.Errands)
	}
	old := []Errand{{Key: "moon"}, {Key: "rhythm", Have: 7}, {Key: "button", Have: 3}}
	p = Profile{Rank: 6, Errands: slices.Clone(old)}
	p.mend()
	for _, e := range old {
		if !slices.Contains(p.Errands, e) {
			t.Errorf("%+v is gone: %+v", e, p.Errands)
		}
	}
	if len(p.Errands) != questsPerDay+2 {
		t.Errorf("%+v", p.Errands)
	}
	p.advance("fire", deed{perfects: 1})
	if i := slices.IndexFunc(p.Errands, func(e Errand) bool { return e.Key == "rhythm" }); p.Errands[i].Have != 8 {
		t.Error("it does not count any more")
	}
}
