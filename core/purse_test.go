package core

import (
	"slices"
	"testing"
)

func TestPurseExplainsWhatThePlayerKnows(t *testing.T) {
	g := NewGame(Options{})
	favours := func() bool {
		return slices.ContainsFunc(g.Profile.holdings(), func(h Holding) bool { return h.Key == HoldsFavours })
	}
	if favours() {
		t.Error("favours are explained before a quest pays any")
	}
	for _, a := range greenAreas {
		g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/boss")
	}
	g.Profile.Challenges = append(g.Profile.Challenges, firstLight.ID+"/boss")
	g.Profile.Rank = 9
	g.Profile.Seen = append(g.Profile.Seen, duskArrival.Key)
	if g.Profile.Favoured() != favours() {
		t.Error("favours are not explained although quests pay them")
	}

	back := false
	g.showQuests(func() { back = true })
	board := g.Screen
	tap(t, g, textInfo)
	if _, ok := g.Screen.(*Purse); !ok {
		t.Fatalf("the button leads to %T", g.Screen)
	}
	tap(t, g, textBack)
	if g.Screen != board || back {
		t.Error("the way back does not lead to the quests")
	}
}
