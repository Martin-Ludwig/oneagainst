package core

import (
	"math/rand/v2"
	"slices"
	"testing"
)

const fire = 1 // an area with seven skills, none of which a new player owns

func TestTheFirstVictoryBringsATin(t *testing.T) {
	for i, tins := range []bool{false, true, true} {
		g := NewGame(Options{})
		beat(t, g, i)
		if p := &g.Profile; len(p.Pack) > 0 != tins || (p.Scouted(Areas[i]) == 0) != tins {
			t.Errorf("%s: %d skills, %d steps", Areas[i].Place, len(p.Pack), p.Scouted(Areas[i]))
		}
		g.Profile.Pack, g.Profile.Loot = nil, ""
		if beat(t, g, i); len(g.Profile.Pack) > 0 {
			t.Errorf("%s: another tin at once", Areas[i].Place)
		}
	}
}

func TestWinningPaysOnlyGoldAndXP(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Skills = append(g.Profile.Skills, "fire_sunfall") // the boss may drop it
	owned := len(g.Profile.Skills)
	r := beat(t, g, fire)
	if r.Gold != r.Area.Gold*bossGoldFactor || r.XP == 0 {
		t.Errorf("gold %d, XP %d", r.Gold, r.XP)
	}
	if len(g.Profile.Skills) != owned {
		t.Errorf("%d skills, want no new one before the tin is open", len(g.Profile.Skills))
	}
	g.Profile.Pack, g.Profile.Loot = nil, "" // that of the first victory
	tap(t, g, textContinue)
	wait(g, continueAfter+frame)
	tap(t, g, textContinue) // past the part of the ship
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0) // and what the boss says
	pastStory(t, g)
	if _, ok := g.Screen.(*Map); !ok {
		t.Errorf("screen = %T, want the map after the first victory", g.Screen)
	}
	if beat(t, g, fire); len(g.Profile.Skills) != owned || g.Profile.Scouted(r.Area) != 1 {
		t.Errorf("%d skills, %d steps; want no new skill and one step", len(g.Profile.Skills), g.Profile.Scouted(r.Area))
	}
	tap(t, g, textContinue)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Briefing {
		t.Errorf("screen = %T, want the area", g.Screen)
	}
}

func TestLosingBringsNoStep(t *testing.T) {
	g := NewGame(Options{})
	g.startRun(Areas[fire])
	g.Screen.(*Run).Hero.HP = 0
	wait(g, 2*frame)
	if n := g.Profile.Scouted(Areas[fire]); n != 0 {
		t.Errorf("%d steps after a defeat", n)
	}
}

func TestFinishedTaskBringsAPack(t *testing.T) {
	store := &memStore{}
	g := wise(store)
	for range ScoutSteps {
		beat(t, g, fire)
	}
	if g.Profile.Scouted(Areas[fire]) != 0 {
		t.Error("the next task does not start afresh")
	}
	g.Profile.hearAll()
	g.save()
	g = NewGame(Options{Store: store}) // closing the game must not lose the pack
	p, ok := g.Screen.(*Pack)
	if !ok || len(p.Cards) != skillsPerPack {
		t.Fatalf("screen %T, want a pack of %d", g.Screen, skillsPerPack)
	}
	g.Update(Input{Back: true}, frame) // a closed pack cannot be skipped
	tap(t, g, textOpen)
	for _, c := range p.Cards {
		if !g.Profile.Owns(c.ID) {
			t.Errorf("%s is still missing after the pack", c.Name)
		}
	}
	if g.Profile.Boosters != 1 {
		t.Errorf("%d packs counted, want 1", g.Profile.Boosters)
	}
	if g.Profile.Scrap != scrapPerPack || g.Profile.Raw["fire"] != rawPerPack {
		t.Errorf("%d scrap, %d raw stones after a pack", g.Profile.Scrap, g.Profile.Raw["fire"])
	}
	tap(t, g, textContinue) // too early, the skills still come out
	if g.Screen != Screen(p) {
		t.Fatal("the new skills were gone at once")
	}
	wait(g, g.Screen.(*Pack).Plan.End+frame)
	tap(t, g, textContinue)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Errorf("screen %T, want the town", g.Screen)
	}
	if p := NewGame(Options{Store: store}).Profile; len(p.Pack) != 0 || p.Loot != "" {
		t.Error("the pack can be opened twice")
	}
}

func TestDoublesTurnIntoScrap(t *testing.T) {
	for seed := range uint64(50) {
		store := &memStore{}
		g := wise(store)
		g.rng = rand.New(rand.NewPCG(seed, 1))
		g.Profile.hearAll()
		g.Profile.Skills = append(g.Profile.Skills, "fire_ash")
		g.Profile.ScrapParts = 9
		g.Profile.Loot, g.Profile.Pack = "fire", []string{"fire_ash", "fire_sear", "fire_sear"}
		g.save()
		g = NewGame(Options{Store: store}) // doubles must outlast the loading
		p := g.Screen.(*Pack)
		tap(t, g, textOpen)
		sum := p.PartsBefore
		for i, double := range []bool{true, false, true} {
			parts := p.Cards[i].Parts
			sum += parts
			if double && (parts < doubleParts || parts > doublePartsMost) || !double && parts != 0 {
				t.Errorf("card %d gave %d parts", i, parts)
			}
		}
		if p.Focus != 1 {
			t.Errorf("card %d is described, want the new one", p.Focus)
		}
		profile := NewGame(Options{Store: store}).Profile
		if p.PartsBefore != 9 || p.PartsScrap != sum/PartsPerScrap || p.PartsNow != sum%PartsPerScrap {
			t.Errorf("%d parts became %d scrap and %d parts", sum, p.PartsScrap, p.PartsNow)
		}
		if profile.ScrapParts != p.PartsNow || profile.Scrap != scrapPerPack+p.PartsScrap {
			t.Errorf("saved are %d scrap and %d parts", profile.Scrap, profile.ScrapParts)
		}
	}
}

func TestHiringFinishesATask(t *testing.T) {
	g := NewGame(Options{})
	a := Areas[fire]
	g.Profile.Rank = a.Rank
	g.Profile.Gold = ScoutSteps*ScoutPrice(a) + 1
	back := 0
	for i := range ScoutSteps {
		if !g.canHire(a) {
			t.Fatalf("cannot hire scout %d", i+1)
		}
		g.hire(a, func() { back++ })
	}
	if g.Profile.Gold != 1 || back != ScoutSteps-1 || g.canHire(a) {
		t.Errorf("gold %d, back %d times", g.Profile.Gold, back)
	}
	p, ok := g.Screen.(*Pack)
	if !ok {
		t.Fatalf("screen %T, want the pack", g.Screen)
	}
	g.Update(Input{Confirm: true}, 0) // with a gamepad
	wait(g, g.Screen.(*Pack).Plan.End+frame)
	s := p.Cards[p.Focus].Skill
	if p.State(s) != Found {
		t.Fatalf("%s is not new", s.Name)
	}
	if p.Action() >= 0 {
		t.Error("the pack only shows its skills, they are equipped elsewhere")
	}
	g.Update(Input{Confirm: true}, 0) // on to the way out
	g.Update(Input{Confirm: true}, 0)
	if back != ScoutSteps {
		t.Errorf("screen %T, want the one from before the pack", g.Screen)
	}
}

func TestScoutsNeedTheRank(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Gold = 1000
	if g.canHire(Areas[fire]) || !g.canHire(Areas[0]) {
		t.Error("scouts go only where the player may go")
	}
}

func TestPacksFollowTheLootTable(t *testing.T) {
	g := wise(nil)
	const packs = 4000
	count := func() map[string]int {
		seen := map[string]int{}
		for range packs {
			for _, id := range g.fillPack("fire") {
				seen[id]++
			}
		}
		return seen
	}
	seen := count()
	if n := seen["fire_sunfall"] + seen["fire_haze"]; n != 0 {
		t.Errorf("%d skills in the packs that must not be there", n)
	}
	if great, plain := seen["fire_kindling"], seen["fire_flash"]; great == 0 || great*3 > plain*2 {
		t.Errorf("a great skill came %d times, a plain one %d times", great, plain)
	}
	g.Profile.Skills = append(g.Profile.Skills, "fire_flash")
	if double, fresh := count()["fire_flash"], seen["fire_flash"]; double == 0 || double*3 > fresh*2 {
		t.Errorf("a skill came %d times as a double and %d times before", double, fresh)
	}
	if n := len(NewGame(Options{}).fillPack("basic")); n != skillsPerPack {
		t.Errorf("%d skills in the first pack of a new player", n)
	}
}

func TestBossesDropTheirRareSkill(t *testing.T) {
	for _, id := range rareSkills {
		if SkillByID(id) == nil {
			t.Errorf("there is no skill %q", id)
		}
	}
	const longest = 100 / bossLootStep
	for seed := range uint64(100) {
		g := wise(nil)
		g.rng = rand.New(rand.NewPCG(seed, 1))
		wins := 1
		for ; g.bossLoot(Areas[fire]) == nil && wins <= longest; wins++ {
		}
		if wins > longest || !g.Profile.Owns("fire_sunfall") {
			t.Errorf("no rare skill after %d victories", wins)
		}
		if g.bossLoot(Areas[fire]) != nil {
			t.Error("the boss dropped its rare skill twice")
		}
	}
	g := wise(nil)
	g.Profile.Hunts["fire"] = longest // now it is certain
	r := beat(t, g, fire)
	if !slices.ContainsFunc(r.News, func(n News) bool { return n.Loot && n.Text == "Sunfall" }) {
		t.Errorf("news = %v, want the rare skill", r.News)
	}
}

func TestRareSkillsWaitForTheirEffect(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Hunts["ritual"] = 100
	if s := g.bossLoot(Areas[3]); s != nil {
		t.Errorf("%s came before its effect", s.Name)
	}
}

func TestTheChanceOfARareSkillIsShown(t *testing.T) {
	const fire = 1
	g := NewGame(Options{})
	if n := g.Profile.RareChance(Areas[0]); n != 0 {
		t.Errorf("chance = %d in an area without a rare skill", n)
	}
	if n := g.Profile.RareChance(Areas[3]); n != 0 {
		t.Errorf("chance = %d before its effect is known", n)
	}
	for _, c := range [...]struct{ wins, want int }{{0, bossLootStep}, {2, 3 * bossLootStep}, {50, 100}} {
		g.Profile.Hunts["fire"] = c.wins
		if n := g.Profile.RareChance(Areas[fire]); n != c.want {
			t.Errorf("chance = %d after %d victories, want %d", n, c.wins, c.want)
		}
	}
	g.Profile.Skills = append(g.Profile.Skills, "fire_sunfall")
	if n := g.Profile.RareChance(Areas[fire]); n != 0 {
		t.Errorf("chance = %d for a skill that is found", n)
	}
}

// Whoever loses against the boss still gets a step from the scouts, but no gold
// and no experience.
func TestLosingToTheBossIsNotForNothing(t *testing.T) {
	const fire = 1
	for _, c := range [...]struct {
		name        string
		stage, want int
	}{
		{"boss", Areas[fire].Stages, 1},
		{"before the boss", Areas[fire].Stages - 1, 0},
	} {
		t.Run(c.name, func(t *testing.T) {
			g := NewGame(Options{})
			gold, xp := g.Profile.Gold, g.Profile.XP
			g.startRun(Areas[fire])
			r := g.Screen.(*Run)
			r.Stage = c.stage - 1
			r.nextStage()
			if r.Speaking() {
				r.heard()
			}
			r.Hero.HP = 0
			wait(g, continueAfter+2*frame)
			if r.Outcome != Lost {
				t.Fatal("the run is not lost")
			}
			if n := g.Profile.Scouted(r.Area); n != c.want || r.Scouted != c.want {
				t.Errorf("steps = %d, shown %d, want %d", n, r.Scouted, c.want)
			}
			if g.Profile.Gold != gold || g.Profile.XP != xp {
				t.Error("a lost run paid something")
			}
		})
	}
}
