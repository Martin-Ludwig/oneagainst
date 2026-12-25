package core

import "testing"

const fire = 1 // an area with seven skills, none of which a new player owns

func TestWinningPaysOnlyGoldAndXP(t *testing.T) {
	g := NewGame(Options{})
	owned := len(g.Profile.Skills)
	r := beat(t, g, fire)
	if r.Gold != r.Area.Gold*bossGoldFactor || r.XP == 0 {
		t.Errorf("gold %d, XP %d", r.Gold, r.XP)
	}
	if len(g.Profile.Skills) != owned || g.Profile.Scouted(r.Area) != 1 {
		t.Errorf("%d skills, %d steps; want no new skill and one step", len(g.Profile.Skills), g.Profile.Scouted(r.Area))
	}
	tap(t, g, textContinue)
	wait(g, continueAfter+frame)
	tap(t, g, textContinue) // past the part of the ship
	if _, ok := g.Screen.(*Map); !ok {
		t.Errorf("screen = %T, want the map after the first victory", g.Screen)
	}
	beat(t, g, fire)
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
	g := NewGame(Options{Store: store})
	for _, want := range []int{3, 3, 1} { // all seven of the fire set
		for range ScoutSteps {
			beat(t, g, fire)
		}
		if g.Profile.Scouted(Areas[fire]) != 0 {
			t.Error("the next task does not start afresh")
		}
		g = NewGame(Options{Store: store}) // closing the game must not lose the pack
		p, ok := g.Screen.(*Pack)
		if !ok || len(p.Skills) != want {
			t.Fatalf("screen %T, want a pack of %d", g.Screen, want)
		}
		before, _ := g.Profile.Found(Areas[fire].Set)
		g.Update(Input{Back: true}, frame) // a closed pack cannot be skipped
		tap(t, g, textOpen)
		if now, _ := g.Profile.Found(Areas[fire].Set); now != before+want {
			t.Errorf("%d skills after the pack, want %d", now, before+want)
		}
		tap(t, g, textContinue) // too early, the skills still come out
		if g.Screen != Screen(p) {
			t.Fatal("the new skills were gone at once")
		}
		wait(g, packShown+frame)
		tap(t, g, textContinue)
		if len(NewGame(Options{Store: store}).Profile.Pack) != 0 {
			t.Error("the pack can be opened twice")
		}
	}
	for range ScoutSteps {
		beat(t, g, fire)
	}
	if p, ok := g.Screen.(*Pack); ok || g.Profile.Loot != "fire" {
		t.Fatalf("screen %T %v, loot %q; want a pack waiting", g.Screen, p, g.Profile.Loot)
	}
	g = NewGame(Options{Store: store})
	if p, ok := g.Screen.(*Pack); !ok || len(p.Skills) != 0 {
		t.Fatalf("screen %T, want a pack with nothing but material", g.Screen)
	}
	tap(t, g, textOpen)
	if p := g.Profile; p.Scrap != 4*scrapPerPack || p.Raw["fire"] != 4*rawPerPack {
		t.Errorf("%d scrap, %d raw stones after four packs", p.Scrap, p.Raw["fire"])
	}
	wait(g, packShown+frame)
	tap(t, g, textContinue)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Errorf("screen %T, want the town", g.Screen)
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
	wait(g, packShown+frame)
	s := p.Focus
	if p.State(s) != Found {
		t.Fatalf("%s is not new", s.Name)
	}
	g.Update(Input{Confirm: true}, 0) // on to the button
	g.Profile.Raw[a.ID] = 1
	g.Profile.Scrap = imprintScrap
	g.Update(Input{Confirm: true}, 0)
	if g.Screen != Screen(p) || p.State(s) != InUse || g.Profile.Scrap != 0 {
		t.Errorf("screen %T, %d scrap; want the skill equipped without leaving the pack", g.Screen, g.Profile.Scrap)
	}
	g.Update(Input{Confirm: true}, 0) // the way out comes next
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

func TestRareSkillsComeSeldom(t *testing.T) {
	for _, id := range rareSkills {
		if SkillByID(id) == nil {
			t.Errorf("there is no skill %q", id)
		}
	}
	g := NewGame(Options{})
	const packs = 2000
	seen := map[string]int{}
	for range packs {
		for _, id := range g.fillPack("fire") {
			seen[id]++
		}
	}
	if rare, common := seen["fire_sunfall"], seen["fire_ash"]; rare == 0 || rare*2 > common {
		t.Errorf("in %d packs the rare skill came %d times, a common one %d times", packs, rare, common)
	}
}
