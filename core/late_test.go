package core

import (
	"slices"
	"testing"
	"time"
)

// The game can be closed right after a victory. Its scene waits until the next start, or
// the story would go on without what happens there.
func TestNoSceneIsLostWhenTheGameIsClosed(t *testing.T) {
	for i := range Worlds {
		w := &Worlds[i]
		if w.Finale.Set == nil || w.Finale.ID == lowestDrawer.ID {
			continue
		}
		p := newProfile()
		p.Difficulty, p.Seen = Easy, []string{prologueKey}
		for _, before := range Worlds[:i] {
			p.Seen = append(p.Seen, before.Arrival.Key, before.Ending.Key)
			if before.Finale.Set == lowestDrawer.Set {
				p.Seen = append(p.Seen, owedKey)
			}
		}
		p.Seen = append(p.Seen, w.Arrival.Key)
		p.Challenges = append(p.Challenges, w.Finale.ID+"/"+bossKey)
		store := &memStore{}
		saveProfile(store, p)
		g := NewGame(Options{Store: store})
		s, ok := g.Screen.(*Story)
		if !ok || !slices.ContainsFunc(s.Slides, func(s Slide) bool { return s.Key == w.Ending.Slides[0].Key }) {
			t.Errorf("%s: %T instead of the end", w.Name, g.Screen)
			continue
		}
		for range 80 { // the longest end has about 60 lines
			if _, ok := g.Screen.(*Story); ok {
				wait(g, time.Second)
				g.Update(Input{Confirm: true}, 0)
			}
		}
		if !g.Profile.saw(w.Ending) {
			t.Errorf("%s: %T, the end is still to be told", w.Name, g.Screen)
		}
		if g = NewGame(Options{Store: store}); seen(g) == w.Ending.Slides[0].Key {
			t.Errorf("%s: the end is told again", w.Name)
		}
	}
}

func TestWhatWasDoneCountsAfterGivingUp(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	g.startRun(Areas[0])
	r := g.Screen.(*Run)
	w := WorldOf(r.Area)
	tally := g.Profile.Tallies[w.ID]
	tally.Perfects += 3
	g.Profile.Tallies[w.ID] = tally
	r.leave()
	p, _, err := loadProfile(store)
	if err != nil || p.Tallies[w.ID] != tally {
		t.Errorf("%+v is saved instead of %+v, %v", p.Tallies[w.ID], tally, err)
	}
}
