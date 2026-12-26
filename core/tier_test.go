package core

import (
	"slices"
	"testing"
)

// atTheSmith is a player with all pieces improved as far as it goes.
func atTheSmith(t *testing.T) (*Game, *Equipment) {
	t.Helper()
	g := afterTheHill()
	p := &g.Profile
	p.Heard = append(p.Heard, crumbsKey)
	p.Levels = map[string]int{}
	for i := range Pieces {
		p.Levels[Pieces[i].ID] = len(Improvements)
	}
	p.mend()
	g.showSmith(0, func() {})
	return g, g.Screen.(*Equipment)
}

func TestTheSmithRaises(t *testing.T) {
	g, e := atTheSmith(t)
	p := &g.Profile
	price := tiers[1].Price
	p.Gold, p.Scrap, p.Crumbs = price.Gold, price.Scrap, price.Crumbs-1
	e.layout()
	if tap(t, g, TextRaise); p.Tier(0) != 0 || e.Raise != nil {
		t.Fatal("one crumb short, and it is raised")
	}
	p.Crumbs++
	e.layout()
	before := p.hero(defaultLoadout).Traits[0].Amount
	tap(t, g, TextRaise)
	if p.Gold != 0 || p.Scrap != 0 || p.Crumbs != 0 || p.Tier(0) != 1 || p.TierName(0) != "Common" {
		t.Errorf("%d gold, %d scrap, %d crumbs, tier %q", p.Gold, p.Scrap, p.Crumbs, p.TierName(0))
	}
	if after := p.hero(defaultLoadout).Traits[0].Amount; after != before+tierStep {
		t.Errorf("its trait goes from %d to %d", before, after)
	}
	if e.Raise == nil || e.Raise.Value() != e.Raise.From || e.Raise.Share() != 0 {
		t.Fatalf("it begins with %+v", e.Raise)
	}
	wait(g, RaiseShown+2*frame)
	if note, _ := g.Note(); e.Raise != nil || note != TextSmith+": "+tiers[1].Talks[0] {
		t.Errorf("then %+v and %q", e.Raise, note)
	}
	if p.Raises(0) || !p.Raises(1) {
		t.Error("there is one tier for every piece")
	}
}

func TestAPressEndsTheRaising(t *testing.T) {
	g, e := atTheSmith(t)
	g.Profile.Gold, g.Profile.Scrap, g.Profile.Crumbs = 9999, 99, 99
	e.layout()
	tap(t, g, TextRaise)
	g.Update(Input{Confirm: true}, frame)
	if e.Raise != nil || g.Profile.Tier(0) != 1 {
		t.Errorf("%+v", e.Raise)
	}
}

func TestNoTiersBeforeTheKing(t *testing.T) {
	p := &onTheHill().Profile
	p.Levels = map[string]int{Pieces[0].ID: len(Improvements)}
	p.mend()
	if p.Rarity() || p.Raises(0) || p.Called() || p.CrumbWaits(&Areas[0]) {
		t.Error("too early")
	}
	if p.boast(&Areas[0]) != 0 || p.Crumbs != 0 || len(p.Since) != 0 {
		t.Errorf("%d crumbs, %v", p.Crumbs, p.Since)
	}
}

// TestBossesFindCrumbs: one for every boss, and the next one after three others.
func TestBossesFindCrumbs(t *testing.T) {
	p := &afterTheHill().Profile
	if p.Crumbs != starCrumbsGift || p.CrumbWaits(&picnicAreas[0]) {
		t.Fatalf("%d crumbs to begin with", p.Crumbs)
	}
	at := func(i int) *Area { return &Areas[i] }
	for i := range 3 {
		if !p.CrumbWaits(at(i)) || p.boast(at(i)) != 1 || p.CrumbWaits(at(i)) {
			t.Errorf("%s had none", at(i).Place)
		}
	}
	if p.boast(at(2)) != 0 {
		t.Error("the same boss gives two")
	}
	if !p.CrumbWaits(&picnicAreas[0]) { // three others and one of them twice
		t.Error("the king has none after three others")
	}
	if p.CrumbWaits(at(0)) == p.CrumbWaits(at(1)) { // three victories since the first, two since the second
		t.Errorf("%v", p.Since)
	}
	if p.Crumbs != starCrumbsGift+3 {
		t.Errorf("%d crumbs", p.Crumbs)
	}
}

func TestTheRunBringsTheCrumb(t *testing.T) {
	g := afterTheHill()
	if r := beat(t, g, 0); r.Crumbs != 1 || g.Profile.Crumbs != starCrumbsGift+1 {
		t.Errorf("%d in the run, %d in all", r.Crumbs, g.Profile.Crumbs)
	}
	if r := beat(t, g, 0); r.Crumbs != 0 {
		t.Error("there is one every time")
	}
}

// TestTheSmithSpeaksOfThemOnce, and there is a sign at the village until then.
func TestTheSmithSpeaksOfThemOnce(t *testing.T) {
	g := afterTheHill()
	p := &g.Profile
	market := village()
	if !p.Called() || !p.Rewards(&Worlds[0], market) {
		t.Error("nobody calls")
	}
	g.showSmith(0, func() {})
	if note, _ := g.Note(); note != textFirstCrumbs || p.Called() || !slices.Contains(p.Heard, crumbsKey) {
		t.Errorf("he says %q", note)
	}
}

func TestSavedTiersAreMended(t *testing.T) {
	p := Profile{}
	p.mend()
	if p.Tiers == nil || p.Since == nil || p.Tier(0) != 0 || p.TierName(0) != "Basic" {
		t.Errorf("%+v", p.Tiers)
	}
}
