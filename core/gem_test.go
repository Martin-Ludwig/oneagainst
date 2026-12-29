package core

import (
	"slices"
	"strings"
	"testing"
	"time"
)

// openGems lets the last boss there is bring all gems, as later acts will do one by
// one.
func openGems(t *testing.T) {
	all := slices.Clone(Gems)
	t.Cleanup(func() { copy(Gems, all) })
	for i := range Gems {
		Gems[i].After = firstLight.ID
	}
}

// The first act has no gem, not even at its end.
func TestTheFirstActHasNoGems(t *testing.T) {
	if g := wise(nil); g.Profile.HasGems() {
		t.Error("there is a gem after the last boss of the first act")
	}
}

func TestEveryAreaHasAGem(t *testing.T) {
	for _, a := range Areas {
		if GemOf(a.ID) == nil {
			t.Errorf("%s has no gem", a.Place)
		}
	}
}

// Gems are only changed at the smith, whose sign and first piece show where one fits.
func TestOnlyTheSmithSetsGems(t *testing.T) {
	openGems(t)
	g := wise(nil)
	p := &g.Profile
	offers := func() bool {
		return slices.ContainsFunc(g.Screen.(*Equipment).Buttons, func(b Button) bool { return b.Label == TextAddGem || b.Label == textGem })
	}
	g.showEquipment(0, g.showTown)
	if offers() {
		t.Error("the equipment changes gems")
	}
	p.Scrap = 0
	if p.RoomForGem() >= 0 {
		t.Error("a gem fits without anything to pay for it")
	}
	p.Scrap, p.Raw["basic"] = SocketPrice, 3*CutPrice
	p.equipGem(&Gems[0], 0)
	if p.RoomForGem() >= 0 {
		t.Error("a gem fits without scrap for a socket")
	}
	p.Scrap = SocketPrice
	if slot := p.RoomForGem(); slot < 0 || PlaceOf(slot) != 1 || p.GemFits(0) {
		t.Errorf("a gem fits first into slot %d, want the shoes", slot)
	}
	g.showVillage(village(), theBoard, g.showTown)
	tap(t, g, TextSmith)
	if e := g.Screen.(*Equipment); !e.Smith || PlaceOf(e.Slot) != 1 || !offers() {
		t.Errorf("the smith starts with slot %d", e.Slot)
	}
}

// One press makes the gem, opens the socket and puts the gem in.
func TestFromScrapToGem(t *testing.T) {
	openGems(t)
	store := &memStore{data: []byte("{}")}
	g := wise(store)
	g.Profile.Scrap, g.Profile.Raw["basic"] = SocketPrice, CutPrice
	g.showSmith(0, g.showTown)
	tap(t, g, TextAddGem)
	tap(t, g, "Amber") // only describes it
	if g.Profile.GemIn(0) != nil || g.Profile.Scrap != SocketPrice {
		t.Fatal("looking at a gem already paid for it")
	}
	tap(t, g, textEquip)
	p := NewGame(Options{Store: store}).Profile
	if gem := p.GemIn(0); gem == nil || gem.Stone != "Amber" || p.Scrap != 0 || p.Raw["basic"] != 0 {
		t.Fatalf("gem %v, %d scrap, %d raw", gem, p.Scrap, p.Raw["basic"])
	}
	tap(t, g, textTakeOut) // costs nothing and loses nothing
	if g.Profile.GemIn(0) != nil || !g.Profile.Open(0) || g.Profile.Spare(&Gems[0]) != 1 {
		t.Error("taking a gem out should give it back")
	}
	if scrap, raw := g.Profile.GemPrice(&Gems[0], 0); scrap != 0 || raw != 0 {
		t.Errorf("putting it back costs %d scrap and %d shards", scrap, raw)
	}
	g.showGems(1, g.showTown)
	tap(t, g, "Amber")
	tap(t, g, textEquip) // the gloves have no socket, and there is no scrap left
	if g.Profile.GemIn(1) != nil || g.Profile.Scrap != 0 {
		t.Error("a socket without scrap")
	}
	if note, _ := g.Note(); note != textTooLittle {
		t.Errorf("note %q does not say why nothing happened", note)
	}
}

// A gem is in one piece at a time, whatever skill that uses.
func TestGemsStayInTheirPiece(t *testing.T) {
	openGems(t)
	g := wise(nil)
	p, amber := &g.Profile, &Gems[0]
	p.Gems["basic"] = 1
	p.set(amber, 0)
	p.Loadout[0] = "basic_jab"
	if p.Spare(amber) != 0 || p.hero(p.Loadout).Chains[0].Gem != amber {
		t.Errorf("%d spare, sockets %v", p.Spare(amber), p.Sockets)
	}
	p.set(nil, 0)
	if p.Spare(amber) != 1 || !p.Open(0) {
		t.Errorf("%d spare, sockets %v", p.Spare(amber), p.Sockets)
	}
}

func TestGemsRest(t *testing.T) {
	// Every use of a skill comes two seconds after the last.
	for _, c := range []struct{ slot, uses, want int }{{0, 1, 1}, {0, 4, 1}, {0, 5, 2}, {2, 8, 2}, {2, 9, 4}} {
		f, foe := newHero(defaultLoadout), newHero(defaultLoadout)
		f.Chains[c.slot].Gem = &Gems[0]
		f.Energy = 0
		for i := range c.uses {
			if i > 0 {
				f.Chains[c.slot].gemRest = max(f.Chains[c.slot].gemRest-2*time.Second, 0)
			}
			f.sparkle(c.slot, &foe, false)
		}
		if f.Energy != c.want {
			t.Errorf("slot %d used %d times: %d energy, want %d", c.slot, c.uses, f.Energy, c.want)
		}
	}
}

func TestGemsThatAimWaitForAHit(t *testing.T) {
	f, foe := newHero(defaultLoadout), newHero(defaultLoadout)
	f.Chains[0].Gem = GemOf("fire")
	f.give(Blind, 1, &foe)
	f.land(0, &foe, false)
	if foe.Has(Burn) != 0 {
		t.Error("a missed strike set the foe on fire")
	}
	f.land(0, &foe, false)
	if foe.Has(Burn) != 1 {
		t.Errorf("%d burn, want 1", foe.Has(Burn))
	}
}

// A pack saved before there was material brings some as well.
func TestOldPackHoldsMaterial(t *testing.T) {
	g := NewGame(Options{Store: &memStore{data: []byte(`{"rank":2,"finds":["fire_ash"]}`)}})
	tap(t, g, textOpen)
	if p := g.Profile; !p.Owns("fire_ash") || p.Raw["fire"] != rawPerPack {
		t.Errorf("skills %v, raw %v", p.Skills, p.Raw)
	}
}

// Gems should help, but no single one may decide a run.
// go test ./core -run GemBalance -v shows by how much.
func TestGemBalance(t *testing.T) {
	const runs = 12 // in each area
	areas := someAreas(24)
	measure := func(gems [len(Pieces)]string) float64 {
		b := bots[1]
		b.beaten = Places()
		b.sockets = map[string]string{}
		for i, piece := range Pieces {
			b.sockets[piece.ID] = gems[i]
		}
		won := 0
		for _, a := range areas {
			for seed := range uint64(runs) {
				if b.explore(tougher(a, 185), defaultLoadout, seed).won {
					won++
				}
			}
		}
		return float64(100*won) / float64(runs*len(areas))
	}
	openGems(t)
	won := measure([len(Pieces)]string{})
	t.Logf("%.0f%% won without gems", won)
	for _, gem := range Gems {
		for slot, name := range []string{0: "weapon", 2: "jewelry"} {
			if name == "" {
				continue
			}
			t.Run(gem.Stone+" "+name, func(t *testing.T) {
				t.Parallel()
				var gems [len(Pieces)]string
				gems[slot] = gem.ID
				more := measure(gems) - won
				t.Logf("%-12s %-7s %+5.1f", gem.Stone, name, more)
				if more > 30 {
					t.Errorf("%s in the %s wins %.0f points more", gem.Stone, name, more)
				}
			})
		}
	}
}

func TestEveryGemDescribesItself(t *testing.T) {
	for i := range Gems {
		for slot := range Pieces {
			if text := Gems[i].Describe(slot); strings.Contains(text, "%") {
				t.Errorf("%s: %q", Gems[i].Stone, text)
			}
		}
	}
}
