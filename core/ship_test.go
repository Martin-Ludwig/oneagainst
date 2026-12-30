package core

import (
	"slices"
	"strings"
	"testing"
)

func TestEveryAreaHasAPart(t *testing.T) {
	seen := map[string]bool{}
	for _, a := range Areas {
		part := PartOf(a.ID)
		if part == nil {
			t.Fatalf("%s has no part", a.Set.Place)
		}
		if seen[part.Key] || part.Place().ID != a.ID {
			t.Errorf("%s: wrong part %q", a.Set.Place, part.Key)
		}
		seen[part.Key] = true
		if a.Challenges[0].Key != bossKey {
			t.Errorf("%s: the first challenge is not the boss", a.Set.Place)
		}
		if !slices.ContainsFunc(part.Lines, func(l string) bool {
			who, _ := Said(l)
			return who != "" && (strings.Contains(a.Boss.Name, who) || who == textShip || neighbors[a.ID] == who || actOf(a) != nil && slices.Contains(actOf(a).Voices, who))
		}) {
			t.Errorf("%s: nobody who lives there says anything", a.Set.Place)
		}
	}
	if len(seen) != len(finds) {
		t.Errorf("%d areas have a part, but there are %d", len(seen), len(finds))
	}
}

// Every scene comes after the first victory and never again.
func TestAPartIsFoundOnce(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	for i, a := range Areas {
		part := PartOf(a.ID)
		if g.Profile.Has(part) {
			t.Fatalf("%s is there before the boss is beaten", part.Name)
		}
		beat(t, g, i)
		tap(t, g, textContinue)
		if _, ok := g.Screen.(*Story); ok && part.Before.Key != "" { // something happens first
			wait(g, slideAfter+frame)
			g.Update(Input{Back: true}, 0)
		}
		f, ok := g.Screen.(*Discovery)
		if !ok || f.Part != part {
			t.Fatalf("%s: no scene after the first victory, but %T", part.Name, g.Screen)
		}
		if want := min(i+1, len(Parts)); g.Profile.PartsFound() != want { // the ship needs no more
			t.Errorf("%d parts found, want %d", g.Profile.PartsFound(), want)
		}
		tap(t, g, textContinue) // too early, a stray tap must not skip it
		if g.Screen != Screen(f) {
			t.Fatal("a stray tap skips the scene")
		}
		wait(g, continueAfter+frame)
		g.Update(Input{Back: true}, 0)
		for range 12 { // some parts bring a visitor, and some of them wait for a deed or for silence
			if s, ok := g.Screen.(*Story); ok {
				wait(g, max(slideAfter, s.Slide().Stands)+frame)
				deed := s.Slide().Button != "" || len(s.Slide().Choices) > 0
				deed = deed && len(s.Slide().Looks) == 0 // A only looks at the first thing again, B goes on
				g.Update(Input{Back: !deed, Confirm: deed}, 0)
			}
		}
		if l, ok := g.Screen.(*Lesson); ok != (a.Teaches != noStatus) || ok && l.Status != a.Teaches {
			t.Errorf("%s: %T, the boss teaches %q", a.Place, g.Screen, a.Teaches.Name())
		} else if ok {
			wait(g, continueAfter+frame)
			tap(t, g, textContinue)
		}
		if _, ok := g.Screen.(*Pack); ok && a.FirstTin() {
			g.Profile.Pack, g.Profile.Loot = nil, ""
			continue
		}
		if _, ok := g.Screen.(*Map); !ok {
			t.Fatalf("%s: does not lead to the map, but to %T", part.Name, g.Screen)
		}

		g = NewGame(Options{Store: store}) // also not after a restart
		if !g.Profile.Has(part) {
			t.Errorf("%s got lost", part.Name)
		}
		beat(t, g, i)
		tap(t, g, textContinue)
		if _, ok := g.Screen.(*Discovery); ok {
			t.Errorf("%s is found twice", part.Name)
		}
		g.Profile.Pack, g.Profile.Loot = nil, ""
	}
}

// The scene comes before the pack of the scouts.
func TestAPartComesBeforeThePack(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Scouts = map[string]int{"basic": ScoutSteps - 1}
	beat(t, g, 0)
	tap(t, g, textContinue)
	wait(g, continueAfter+frame)
	tap(t, g, textContinue) // past the part
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0) // and what the boss says
	pastStory(t, g)
	wait(g, continueAfter+frame)
	tap(t, g, textContinue) // and what the boss teaches
	if _, ok := g.Screen.(*Pack); !ok {
		t.Errorf("after the scene comes %T, want the pack", g.Screen)
	}
}

func TestALostRunBringsNoPart(t *testing.T) {
	g := NewGame(Options{})
	g.startRun(Areas[0])
	r := g.Screen.(*Run)
	r.Hero.HP = 0
	wait(g, continueAfter+2*frame)
	tap(t, g, textContinue)
	if _, ok := g.Screen.(*Discovery); ok || g.Profile.PartsFound() != 0 {
		t.Error("a lost run brings a part")
	}
}

func TestAimFollowsTheParts(t *testing.T) {
	p := Profile{Rank: Worlds[1].Rank}
	for i := range firstLight.Parts {
		if want := "Find 6 parts to fly"; p.Aim() != want {
			t.Errorf("with %s the aim is %q", p.PartCount(), p.Aim())
		}
		p.Challenges = append(p.Challenges, Parts[i].Area+"/boss")
	}
	if p.Aim() != Worlds[0].Aims.Fight {
		t.Errorf("with all parts the aim is %q", p.Aim())
	}
	p.Challenges = append(p.Challenges, "dawn/"+bossKey)
	if p.Aim() != Worlds[1].Aims.Fly {
		t.Errorf("after the finale the aim is %q", p.Aim())
	}
}

func TestShipDescribesTheParts(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Challenges = []string{"basic/boss"}
	tap(t, g, textShip)
	s := g.Screen.(*Ship)
	g.Update(Input{Right: true}, 0)
	if s.Focus.Key != "hearth" {
		t.Errorf("the selection describes %s", s.Focus.Name)
	}
	g.Update(Input{Confirm: true}, 0)
	if note, _ := g.Note(); !strings.Contains(note, "Foundry Mother has it, Cinder Works") {
		t.Errorf("a missing part answers %q", note)
	}
	tap(t, g, "Hatch")
	if s.Focus.Key != "hatch" {
		t.Error("tapping does not choose")
	}
	tap(t, g, "Hatch")
	if note, _ := g.Note(); note != "Hatch is back in the ship" {
		t.Errorf("a part that is back answers %q", note)
	}
	g.Update(Input{Back: true}, 0)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Error("back does not lead to town")
	}
}
