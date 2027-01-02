package core

import (
	"slices"
	"testing"
)

// fairly tries places with builds that somebody has thrown together, and the skills everyone
// starts out with, all on Normal and with the casual player. It returns percentages.
func fairly(a Area, tries int) (first, builds int) {
	b := casual
	b.level, b.knows = Normal, true
	kinds := [len(Loadout{})]string{Auto, Heal, Elite, Support, Attack}
	all := someBuilds(choices(a), kinds, tries)
	for i, l := range all {
		builds += one(b.explore(a, l, uint64(i)).won)
	}
	for seed := range uint64(tries) {
		first += one(b.explore(a, defaultLoadout, seed).won)
	}
	return 100 * first / tries, 100 * builds / len(all)
}

// Normal is made for a player on a phone who is often late and does not always press what is
// best. They need not win every time, and these have neither gems nor the smith,
// which a player has by then: TestPace shows how those do. All areas are
// measured with -search:
//
//	go test ./core -run NormalIsFair -v -search
func TestNormalIsFair(t *testing.T) {
	places := slices.DeleteFunc(slices.Clone(Places()), func(a Area) bool {
		return !*search && !slices.Contains([]string{"neon", "forest", "earth", "storm"}, a.ID)
	})
	for _, a := range places {
		t.Run(a.ID, func(t *testing.T) {
			t.Parallel()
			first, builds := fairly(a, 60)
			t.Logf("casual player: %d%% with the first skills, %d%% with any build", first, builds)
			if !*search && (first < 55 || builds < 25) {
				t.Error("too hard")
			}
		})
	}
}
