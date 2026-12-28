package core

import (
	"fmt"
	"testing"
)

// The finale is not enough for the next world, it takes the rank as well. Until then
// everything says so, and quests are enough to get there.
func TestAWorldNeedsARank(t *testing.T) {
	g := landed(t)
	p, w := &g.Profile, &Worlds[1]
	p.Rank, p.XP = w.Rank-1, 0
	want := fmt.Sprintf("Rank %d opens Long Dusk", w.Rank)
	if p.Aim() != want || p.Waits(&Worlds[0]) != want {
		t.Errorf("%q and %q, want %q", p.Aim(), p.Waits(&Worlds[0]), want)
	}
	if p.MayEnter(w.Areas[0]) || p.hosts(w) != nil {
		t.Error("its first area is open already")
	}
	if got := p.next(&Worlds[0]).Key; got != "neon" {
		t.Errorf("it goes on at %q", got)
	}
	g.showChart(&Worlds[0])
	c := g.Screen.(*Chart)
	if b := c.Buttons[c.Action()]; c.Site().World != w.ID || !b.Disabled || b.Why != fmt.Sprintf(textNeedRank, w.Rank) {
		t.Errorf("%q: %v, %q", b.Label, b.Disabled, b.Why)
	}

	p.XP = p.NextRankXP() - 1
	p.Errands[0] = Errand{Key: "hat", Have: 10}
	g.showQuests(g.showTown)
	g.Screen.(*QuestBoard).answer(g.Screen.(*QuestBoard).Rows[0])
	if p.Rank != w.Rank || p.XP != questXP-1 {
		t.Fatalf("rank %d with %d XP after a quest", p.Rank, p.XP)
	}
	if note, _ := g.Note(); note != want {
		t.Errorf("the board says %q, want %q", note, want)
	}
	if !p.MayEnter(w.Areas[0]) || p.next(&Worlds[0]).Key != shipSpot {
		t.Error("it is still shut")
	}
}

// Whoever could fly before worlds needed a rank still can, and nobody is lifted twice.
func TestOldGamesKeepTheirWorlds(t *testing.T) {
	old := `{"rank":3,"xp":7,"challenges":["dawn/boss","hush/boss"],"seen":["dusk"]}`
	p := NewGame(Options{Store: &memStore{data: []byte(old)}}).Profile
	if p.Rank != Worlds[2].Rank || !p.MayFly(&Worlds[1]) || !p.MayFly(&Worlds[2]) {
		t.Errorf("rank %d", p.Rank)
	}
	now := `{"ranked":true,` + old[1:]
	if p := NewGame(Options{Store: &memStore{data: []byte(now)}}).Profile; p.Rank != 3 || p.MayFly(&Worlds[2]) || !p.MayFly(&Worlds[1]) {
		t.Errorf("a new game was lifted to rank %d", p.Rank)
	}
	if p := newProfile(); p.Rank != 1 || !p.Ranked {
		t.Errorf("a fresh game has rank %d", p.Rank)
	}
}

// Every world asks for a higher rank than the one before.
func TestRanksOfTheWorldsRise(t *testing.T) {
	for i := range Worlds[1:] {
		if Worlds[i+1].Rank <= Worlds[i].Rank {
			t.Errorf("%s needs rank %d", Worlds[i+1].Name, Worlds[i+1].Rank)
		}
	}
}

// Nobody should have to wait for a rank right after the finale of an act: the first victory
// makes up for the one that is missing, and only then.
func TestAFinaleMakesUpForTheMissingRank(t *testing.T) {
	win := func(rank int) *Run {
		g := NewGame(Options{})
		g.Profile.Rank = rank
		for _, a := range Areas[:6] {
			g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
		}
		g.startRun(firstLight)
		r := g.Screen.(*Run)
		r.cleared()
		return r
	}
	next := worldByID("dusk").Rank
	if r := win(next - 1); r.XP < finaleXP || r.game.Profile.Rank != next {
		t.Errorf("%d XP lead to rank %d, want %d", r.XP, r.game.Profile.Rank, next)
	}
	if r := win(next); r.XP >= finaleXP {
		t.Errorf("%d XP although the rank was high enough", r.XP)
	}
}
