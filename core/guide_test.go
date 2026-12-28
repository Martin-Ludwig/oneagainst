package core

import (
	"slices"
	"strings"
	"testing"
)

func entriesOf(g *Game, key string) []Entry {
	all := g.guide()
	return all[slices.IndexFunc(all, func(c Chapter) bool { return c.Key == key })].Entries
}

const (
	effectChapter = "venom"
	foeChapter    = "dummy"
)

// Nothing in the guide names what a new player has not come across.
func TestGuideKeepsSecrets(t *testing.T) {
	g := NewGame(Options{})
	var secrets []string
	for _, w := range Worlds {
		if w.Finale.Set != nil {
			secrets = append(secrets, w.Finale.Place)
		}
		for _, a := range w.places() {
			secrets = append(secrets, a.Boss.Name)
			for _, k := range a.Enemies {
				secrets = append(secrets, k.Name)
			}
			if a.Teaches != noStatus {
				secrets = append(secrets, a.Teaches.Name())
			}
		}
	}
	for _, gem := range Gems {
		secrets = append(secrets, gem.Stone)
	}
	for _, s := range Skills {
		if !g.Profile.Owns(s.ID) {
			secrets = append(secrets, s.Name)
		}
	}
	for _, c := range g.guide() {
		for _, e := range c.Entries {
			if slices.Contains(secrets, e.Name) {
				t.Errorf("%s: %q is no secret", c.Name, e.Name)
			}
			if !e.Known && (e.Skill != nil || e.Status != noStatus || len(e.Skills) > 0) {
				t.Errorf("%s: a hidden entry says what it is", c.Name)
			}
			for _, s := range secrets {
				if c.Name != textGuideFights && strings.Contains(e.Text, s) {
					t.Errorf("%s: %q tells about %s", c.Name, e.Text, s)
				}
			}
		}
	}
}

// A foe is uncovered when it steps up, and the next start of the game still knows it.
func TestGuideKnowsWhomThePlayerMet(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	g.showTown()
	g.startRun(Areas[0])
	name := g.Screen.(*Run).Enemy.Name
	g = NewGame(Options{Store: store})
	for _, e := range entriesOf(g, foeChapter) {
		if e.Known != (e.Name == name) {
			t.Errorf("%q known: %v after meeting %s", e.Name, e.Known, name)
		}
	}
}

// Once everything is done, nothing is hidden but skills to be found.
// Whoever lost to a boss reads about it before it is beaten.
func TestGuideKnowsWhoWon(t *testing.T) {
	g := NewGame(Options{})
	for _, w := range Worlds {
		for _, a := range w.places() {
			for _, beaten := range []bool{false, true} {
				g.Profile.Challenges = nil
				if beaten {
					g.Profile.Challenges = []string{a.ID + "/" + bossKey}
				}
				g.Profile.Met = []string{a.Boss.ID}
				if e := g.Profile.guideFoe(a.Boss, a, true); !e.Known {
					t.Errorf("%s, beaten %v: %+v", a.Boss.Name, beaten, e)
				}
			}
		}
	}
}

func TestGuideOpensUp(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.graduate()
	g.Profile.Rank = 9
	for _, c := range g.guide() {
		if c.Name != textGuideSkills && c.Known() != len(c.Entries) {
			t.Errorf("%s: %d of %d entries are known", c.Name, c.Known(), len(c.Entries))
		}
	}
	for _, e := range entriesOf(g, effectChapter) {
		if e.Text == "" {
			t.Errorf("%s has no text", e.Name)
		}
	}
}

// The way back leads from the info about a skill to its entry, to the chapters and
// to town.
func TestGuideLeadsBack(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textGuide)
	m := g.Screen.(*Guide)
	tap(t, g, textGuideSkills)
	i := slices.IndexFunc(m.Cells, func(e Entry) bool { return e.Known })
	if i < 0 {
		t.Fatal("no known skill on the first page")
	}
	m.focus(i)
	name := m.Focus.Name
	tap(t, g, textInfo)
	g.Update(Input{Back: true}, frame)
	if g.Screen != Screen(m) || m.Focus.Name != name {
		t.Fatal("the info does not lead back to the skill")
	}
	g.Update(Input{Back: true}, frame)
	if m.Open != nil || m.Buttons[m.Selected].Label != textGuideSkills {
		t.Error("the chapter is not selected after leaving it")
	}
	g.Update(Input{Back: true}, frame)
	if town, ok := g.Screen.(*Menu); !ok || town.Kind != Town {
		t.Error("the guide does not lead back to town")
	}
}
