package core

import (
	"errors"
	"testing"
	"time"
)

func TestRisenTellsWhatOpens(t *testing.T) {
	for _, test := range []struct {
		from, to int
		want     string
	}{
		{1, 1, ""},
		{1, 2, "Rank 2 opens Cinder Works and Jungle"},
		{2, 3, "Rank 3 opens Graveyard"},
		{5, 6, "You are rank 6 now"},
	} {
		p := Profile{Rank: test.to}
		if got := p.risen(test.from); got != test.want {
			t.Errorf("from %d to %d: %q, want %q", test.from, test.to, got, test.want)
		}
	}
}

// Whoever has beaten every open boss has to learn why the road ends.
func TestWaitsForTheNextRank(t *testing.T) {
	p := Profile{Rank: 1}
	if got := p.Waits(&Worlds[0]); got != "" {
		t.Errorf("a new game says %q", got)
	}
	p.Challenges = []string{"basic/" + bossKey}
	if got, want := p.Waits(&Worlds[0]), "Rank 2 opens more"; got != want {
		t.Errorf("after the first boss: %q, want %q", got, want)
	}
	p.Rank = 2
	if got := p.Waits(&Worlds[0]); got != "" {
		t.Errorf("with open bosses left: %q", got)
	}
	p.Rank = 5
	for _, a := range Areas {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	if got := p.Waits(&Worlds[0]); got != "" {
		t.Errorf("with everything open: %q", got)
	}
}

// Ranks became cheaper once. Whoever had enough by then gets the rank at once.
func TestOldExperienceIsEnough(t *testing.T) {
	p := NewGame(Options{Store: &memStore{data: []byte(`{"rank":1,"xp":140}`)}}).Profile
	if p.Rank != 2 || p.XP != 140-rankXPBase {
		t.Errorf("rank %d with %d XP", p.Rank, p.XP)
	}
}

func TestQuietCounters(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	g.Profile.AutoAttack = true
	g.showTraining()
	wait(g, 1200*time.Millisecond)
	hits := g.Screen.(*Training).Hero.Bar.Counter
	g.Update(Input{Back: true}, frame)
	if p := NewGame(Options{Store: store}).Profile; p.DummyHits != hits || hits == 0 || p.Boosters != 0 {
		t.Errorf("%d hits and %d boosters are saved, want %d and 0", p.DummyHits, p.Boosters, hits)
	}
}

// brokenStore has a saved game that cannot be read just now.
type brokenStore struct{ memStore }

func (*brokenStore) Load() ([]byte, error) { return nil, errors.New("the card does not answer") }

func TestNothingIsSavedOverWhatCannotBeRead(t *testing.T) {
	store := &brokenStore{memStore{data: []byte(`{"rank":7}`)}}
	g := NewGame(Options{Store: store})
	if text, _ := g.Note(); text != textCannotLoad {
		t.Errorf("the player reads %q", text)
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, frame) // past the story
	g.save()
	if string(store.data) != `{"rank":7}` {
		t.Errorf("the saved game became %s", store.data)
	}
}

func TestAnUnreadableGameIsPutAside(t *testing.T) {
	store := &memStore{data: []byte(`{"rank":`)}
	g := NewGame(Options{Store: store})
	g.save()
	if string(store.aside) != `{"rank":` || len(store.data) < 9 {
		t.Errorf("aside %q, saved %q", store.aside, store.data)
	}
}
