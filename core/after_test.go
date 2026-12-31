package core

import (
	"os"
	"slices"
	"strings"
	"testing"
)

// Acts may end with a picture of something that the two do not see, once. Whoever skips
// the end sees it nevertheless, and one more press leaves it.
func TestThePictureAfterAnActComesOnce(t *testing.T) {
	ends := []Scene{ending, twoBowls, bathEnding, verdict, (&Profile{}).feast(), glassEnding, deliveries[0], deliveries[1],
		bayEnding, picnicHome, guffawEnding, houseEnd, postEnding, yesterdayEnding}
	for _, a := range acts { // the newer ones say themselves where they end
		if a.Last.In == "" {
			continue // a newer act may leave it out
		}
		i := slices.IndexFunc(everyScene(), func(s Scene) bool { return s.Key == a.Last.In })
		if i < 0 {
			t.Fatalf("no scene is called %q", a.Last.In)
		}
		ends = append(ends, everyScene()[i])
	}
	n := 0
	for _, a := range additions {
		if !a.Last {
			continue
		}
		if n == len(ends) || a.In != ends[n].Key {
			t.Fatalf("%s comes after %s", a.Key, a.In)
		}
		act := ends[n]
		n++
		if _, err := os.Stat("../assets/story_" + a.Slides[0].Key + ".png"); err != nil {
			t.Error(err)
		}
		if len(a.Slides) != 1 {
			t.Errorf("%s is too long", a.Key)
		}
		for _, line := range a.Slides[0].Lines {
			if h := line[:max(slices.Index([]byte(line), ':'), 0)]; h != "" && !strings.ContainsAny(h, ".,") && Speaker(line) != h {
				t.Errorf("nobody knows the voice of %q", line)
			}
		}

		g := NewGame(Options{})
		home := g.Screen
		tell := func() { g.tellOnce([]Scene{act}, func() { g.Screen = home }) }
		tell()
		for i := 0; seen(g) != a.Slides[0].Key; i++ { // some scenes wait for a deed
			if i > 20 {
				t.Fatalf("%s: %q after %s was skipped", a.Key, seen(g), act.Key)
			}
			wait(g, 4*lastAfter)
			g.Update(Input{Back: true}, 0)
			if seen(g) != a.Slides[0].Key {
				hearOut(g)
				g.Update(Input{Confirm: true}, 0)
			}
		}
		g.Update(Input{Confirm: true}, 0)
		if seen(g) == "" {
			t.Errorf("%s is gone at once", a.Key)
		}
		hearOut(g)
		g.Update(Input{Confirm: true}, 0)
		if g.Screen != home || !g.Profile.saw(a.Scene) {
			t.Errorf("one press does not leave %s", a.Key)
		}
		if tell(); g.Screen != home {
			t.Errorf("%s comes again", a.Key)
		}
	}
	if n != len(ends) {
		t.Errorf("only %d acts have one", n)
	}
}

// Whoever knows the act already gets the picture at the next start, and a line says when
// that was.
func TestTheLastPictureIsCaughtUp(t *testing.T) {
	for _, a := range additions {
		if !a.Last {
			continue
		}
		s := a.late()
		if first := s.Slides[0]; first.Lines[0] != a.Lead || first.Key != a.Slides[0].Key || first.Stands > 0 {
			t.Errorf("%s begins with %+v", a.Key, first)
		}
		if last := s.Slides[len(s.Slides)-1]; len(s.Slides) > 1 && !slices.Equal(last.Lines, a.Slides[0].Lines) {
			t.Errorf("%s ends with %q", a.Key, last.Lines)
		}
	}
}

// The two crates can be delivered in any order. Emil comes after the first, the echo is at
// home after the second, and never do both come together.
func TestTheCratesEndOnTwoEvenings(t *testing.T) {
	for _, order := range [][2]string{{"kitchen", "crystal"}, {"crystal", "kitchen"}} {
		p := Profile{Seen: []string{verdict.Key}}
		for i, want := range []Scene{afterCrate, afterEcho} {
			p.Challenges = append(p.Challenges, order[i]+"/"+bossKey)
			told := p.withLast(p.untold(p.visits()))
			keys := []string{}
			for _, s := range told {
				keys = append(keys, s.Key)
				p.Seen = append(p.Seen, s.Key)
			}
			if keys[len(keys)-1] != want.Key || slices.Contains(keys, afterCrate.Key) && slices.Contains(keys, afterEcho.Key) {
				t.Errorf("%v: %q", order, keys)
			}
		}
	}
}
