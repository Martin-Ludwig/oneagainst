package core

import (
	"testing"
	"time"
)

func TestEveryAreaHasAGem(t *testing.T) {
	for _, a := range Areas {
		if GemOf(a.ID) == nil {
			t.Errorf("%s has no gem", a.Place)
		}
	}
}

func TestWorkshopFromScrapToGem(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	g.Profile.Scrap, g.Profile.Raw["basic"] = SocketPrice, CutPrice
	g.showTown()
	tap(t, g, textWorkshop)
	for _, step := range []Step{OpenSocket, CutGem, SetGem} {
		tap(t, g, stepNames[step])
	}
	blade := defaultLoadout[0]
	p := NewGame(Options{Store: store}).Profile
	if gem := p.GemIn(blade); gem == nil || gem.Stone != "Amber" || p.Scrap != 0 || p.Raw["basic"] != 0 {
		t.Fatalf("gem %v, %d scrap, %d raw", gem, p.Scrap, p.Raw["basic"])
	}
	tap(t, g, stepNames[RemoveGem]) // costs nothing and loses nothing
	if g.Profile.GemIn(blade) != nil || !g.Profile.Open(blade) || g.Profile.Spare(&Gems[0]) != 1 {
		t.Error("taking a gem out should give it back")
	}
	w := g.Screen.(*Workshop)
	w.choose(1)
	tap(t, g, stepNames[OpenSocket])
	if g.Profile.Open(defaultLoadout[1]) || g.Profile.Scrap != 0 {
		t.Error("a socket without scrap")
	}
}

// A gem in a skill that is not equipped can be used again, but never twice.
func TestGemsMoveFromUnusedSkills(t *testing.T) {
	g := NewGame(Options{})
	p := &g.Profile
	amber := &Gems[0]
	p.Gems["basic"] = 1
	p.Sockets = map[string]string{"basic_jab": "basic", "basic_blade": "", "basic_kick": ""}
	if p.Spare(amber) != 1 {
		t.Fatalf("%d spare, want the one in Quick Jab", p.Spare(amber))
	}
	p.set(amber, "basic_blade")
	if p.GemIn("basic_jab") != nil || p.GemIn("basic_blade") != amber || p.Spare(amber) != 0 {
		t.Errorf("sockets %v", p.Sockets)
	}
}

func TestGemsRest(t *testing.T) {
	// Every use of a skill comes a second after the last.
	for _, c := range []struct{ slot, uses, want int }{{0, 1, 1}, {0, 4, 1}, {0, 5, 2}, {2, 8, 2}, {2, 9, 4}} {
		f, foe := newHero(defaultLoadout), newHero(defaultLoadout)
		f.Chains[c.slot].Gem = &Gems[0]
		f.Energy = 0
		for i := range c.uses {
			if i > 0 {
				f.Chains[c.slot].gemRest = max(f.Chains[c.slot].gemRest-time.Second, 0)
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
	const runs = 24
	measure := func(gems [4]string) float64 {
		b := bots[1]
		b.sockets = map[string]string{}
		for i, id := range defaultLoadout {
			b.sockets[id] = gems[i]
		}
		won := 0
		for _, a := range Areas {
			for seed := range uint64(runs) {
				if b.explore(tougher(a, 130), defaultLoadout, seed).won {
					won++
				}
			}
		}
		return float64(100*won) / float64(runs*len(Areas))
	}
	won := measure([4]string{})
	t.Logf("%.0f%% won without gems", won)
	for _, gem := range Gems {
		for slot, name := range []string{0: "attack", 2: "free"} {
			if name == "" {
				continue
			}
			var gems [4]string
			gems[slot] = gem.ID
			more := measure(gems) - won
			t.Logf("%-12s %-6s %+5.1f", gem.Stone, name, more)
			if more > 30 {
				t.Errorf("%s in the %s skill wins %.0f points more", gem.Stone, name, more)
			}
		}
	}
}
