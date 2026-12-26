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
	tap(t, g, b.Buttons[1].Label) // not done yet, but they tell why they ask
	b.Talk.Lines = nil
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
			for _, a := range Places() {
				p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
			}
			for _, w := range Worlds {
				for _, q := range w.Host {
					p.Told = append(p.Told, q.Key)
				}
			}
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
			for _, q := range everyQuest() {
				if !seen[q.Key] {
					t.Errorf("%q is never asked", q.Key)
				}
			}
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

// The thanks for a part of a tale wait until they are read, but the reward is safe at once.
func TestThanksWaitToBeRead(t *testing.T) {
	g := atVillage(t, Profile{})
	p := &g.Profile
	q := &Tales[0][0]
	p.Errands[1] = Errand{Key: q.Key, Have: q.Need}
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
