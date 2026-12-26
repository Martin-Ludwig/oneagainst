package core

import (
	"slices"
	"strings"
	"testing"
)

// Every status and every other word that a skill of the player uses is explained.
// Whoever adds a new one sees here what is missing.
func TestEverySkillIsExplained(t *testing.T) {
	for s := noStatus + 1; s < statusCount; s++ {
		if e := s.explain(); e.Text == "" || strings.ContainsAny(e.Text, "{}") {
			t.Errorf("%s has no good entry in statusTexts: %q", s.Name(), e.Text)
		}
	}
	known := func(id, what string, terms map[string]string) {
		key, ok := terms[what]
		if !ok || key != "" && termTexts[key].text == "" {
			t.Errorf("%s: %q is missing in the terms of info.go or in termTexts", id, what)
		}
	}
	for _, s := range Skills {
		condition := func(c *Condition) {
			if c != nil {
				known(s.ID, c.Is, conditionTerms)
			}
		}
		effects := func(all []Effect) {
			for _, e := range all {
				known(s.ID, e.Do, effectTerms)
			}
		}
		for _, m := range s.Stages {
			effects(m.Effects)
			for _, b := range m.Bonus {
				condition(&b.If)
				effects(b.Effects)
			}
			if m.Follow != nil {
				condition(m.Follow.If)
				effects(m.Follow.Effects)
			}
		}
		if p := s.Passive; p != nil {
			known(s.ID, p.Trigger, triggerTerms)
			condition(p.If)
			effects(p.Effects)
		}
	}
}

func termNames(terms []Term) (names []string) {
	for _, t := range terms {
		names = append(names, t.Name)
	}
	return names
}

// The info says only what the player knows by now.
func TestInfoFollowsWhatIsKnown(t *testing.T) {
	g := NewGame(Options{})
	names := func(id string) []string {
		return termNames(g.Profile.View(SkillByID(id)).terms(g.Profile.lore()))
	}
	if got := names("basic_heavy"); !slices.Equal(got, []string{"This fight"}) {
		t.Errorf("a new player reads about %v", got)
	}
	g.Profile.Challenges = append(g.Profile.Challenges, "basic/"+bossKey)
	got := names("basic_poison")
	if !slices.Contains(got, "Poison") || slices.Contains(got, "Slow") {
		t.Errorf("Poison is explained with %v", got)
	}
	if text := Poison.explain().Text; text != "Each Poison takes 2 HP every second for 5 seconds." {
		t.Errorf("Poison: %q", text)
	}
}

func TestInfoComesBack(t *testing.T) {
	g := NewGame(Options{})
	g.showSkills(false, SkillByID("basic_kick"), g.showTown)
	list := g.Screen
	for _, close := range []Input{{Back: true}, {Key: KeyY}, {Confirm: true}} {
		g.Update(Input{Key: KeyY}, frame)
		m, ok := g.Screen.(*Info)
		if !ok {
			t.Fatal("Y does not open the info")
		}
		if !slices.Contains(termNames(m.Terms), "Interrupt") {
			t.Errorf("Kick is explained with %v", termNames(m.Terms))
		}
		g.Update(close, frame)
		if g.Screen != list {
			t.Errorf("%+v does not lead back to the list", close)
		}
	}
}

// Turning the pages shows every word once.
func TestInfoPages(t *testing.T) {
	for _, s := range Skills {
		m := &Info{terms: AllTerms(s)}
		m.layout()
		seen := 0
		for range m.Pages() {
			seen += len(m.Terms)
			m.turn(1)
		}
		if seen != len(m.terms) || m.Page != 0 {
			t.Errorf("%s: %d of %d words on the pages", s.ID, seen, len(m.terms))
		}
	}
}
