package core

import (
	"slices"
	"testing"
)

// shown skips whatever scenes are on the screen and returns the pictures of them.
func shown(t *testing.T, g *Game) (keys []string) {
	t.Helper()
	s, ok := g.Screen.(*Story)
	if !ok {
		return nil
	}
	for _, slide := range s.Slides {
		keys = append(keys, slide.Key)
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
	return keys
}

// Until the first finale he fights alone, then the piece decides who makes the move.
func TestThePieceDecidesWhoseMoveItIs(t *testing.T) {
	g := complete(firstLight.Parts)
	if hero := g.Profile.hero(g.Profile.Loadout); hero.Duo || hero.Hers(hero.Chains[1].Next()) {
		t.Error("she fights before anybody knows her")
	}
	g.Profile.Seen = []string{"ending"}
	hero := g.Profile.hero(g.Profile.Loadout)
	for i, want := range []bool{false, true, false, true} {
		if hero.Hers(hero.Chains[i].Next()) != want {
			t.Errorf("%s: hers is %v", Pieces[i].Name, !want)
		}
	}
	if hero.Hers(nil) {
		t.Error("no move belongs to her")
	}
}

// Whoever saw the ending before she had a face gets to know her once, before the
// first fight or the first flight.
func TestSheIsIntroducedOnce(t *testing.T) {
	for name, c := range map[string]struct {
		seen []string
		fly  bool
		want []string
	}{
		"act 1":               {nil, false, nil},
		"old, next trip":      {[]string{"ending"}, false, []string{"mask", "mask", "duo"}},
		"new, next trip":      {[]string{"ending", "mask"}, false, []string{"duo"}},
		"known":               {[]string{"ending", "mask", "duo"}, false, nil},
		"old, flight":         {[]string{"ending"}, true, []string{"mask", "mask", "evening"}},
		"closed at the end":   {nil, true, []string{"escape", "mask", "mask", "bowl"}},
		"new, flight at once": {[]string{"ending", "mask"}, true, []string{"evening"}},
	} {
		g := complete(firstLight.Parts)
		g.Profile.Seen = append([]string{"visit", "shadow"}, c.seen...)
		if c.fly {
			g.fly(&Worlds[1])
		} else {
			g.enter(Areas[0])
		}
		got := shown(t, g)
		if len(got) < len(c.want) || !slices.Equal(got[:len(c.want)], c.want) || c.want == nil && got != nil {
			t.Errorf("%s: %v, want %v", name, got, c.want)
		}
		if n := len(g.Profile.Seen); n != len(slices.Compact(slices.Sorted(slices.Values(g.Profile.Seen)))) {
			t.Errorf("%s: %v has something twice", name, g.Profile.Seen)
		}
	}
}
