package core

import (
	"slices"
	"strings"
	"testing"
	"time"
)

// Every boss that has something of the hero says why. A line fits on two rows, and
// somebody says it.
func TestWordsAreWellFormed(t *testing.T) {
	for _, a := range Places() {
		lines := slices.DeleteFunc(slices.Clone(a.Words), func(l string) bool { return Words{Lines: []string{l}}.Button() != "" })
		if len(lines) > 12 {
			t.Errorf("%s: %d lines keep the player waiting", a.Place, len(lines))
		}
		for _, line := range lines {
			who, said, ok := strings.Cut(line, ": ")
			helps := WorldOf(a).Helped && slices.ContainsFunc(Helpers[:], func(h Helper) bool { return h.Name == who })
			if !ok || said == "" || who != HeroName && who != PartnerName && who != textShip && who != "Emil" && !strings.HasPrefix(strings.TrimPrefix(a.Boss.Name, "The "), who) && !strings.HasPrefix(a.Boss.Name, who) && !helps {
				t.Errorf("%s: %q, but who says it?", a.Place, line)
			}
		}
	}
}

func TestBossSpeaksOnce(t *testing.T) {
	area := Areas[0]
	area.Words = []string{"Locust: One.", "Tau: Two."}
	area.Stages = 1
	store := &memStore{}
	g := NewGame(Options{Store: store})
	g.startRun(area)
	r := g.Screen.(*Run)
	for _, want := range []string{"One.", "Two."} {
		g.Update(Input{Key: 1}, 0) // too early
		if _, line := Said(r.Words.Lines[0]); line != want {
			t.Fatalf("%q, want %q", line, want)
		}
		wait(g, time.Second)
		if r.Time != 0 || r.Hero.Bar.Move != nil {
			t.Fatal("the fight goes on")
		}
		g.Update(Input{Key: 1}, 0)
	}
	wait(g, time.Second)
	if r.Speaking() || r.Time == 0 {
		t.Fatal("the fight does not start")
	}
	for range 2 { // again, and after a restart
		g.startRun(area)
		if g.Screen.(*Run).Speaking() {
			t.Error("the boss says it again")
		}
		g = NewGame(Options{Store: store})
	}
}

func TestWordsCanBeSkipped(t *testing.T) {
	area := Areas[0]
	area.Words, area.Stages = []string{"Locust: One.", "Tau: Two."}, 1
	g := NewGame(Options{Store: &memStore{}})
	g.startRun(area)
	g.Update(Input{Back: true}, 0)
	if !g.Screen.(*Run).Speaking() {
		t.Error("a stray press takes the words away")
	}
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
	if r := g.Screen.(*Run); r.Speaking() || r.Fleeing() {
		t.Errorf("speaking %v, fleeing %v", r.Speaking(), r.Fleeing())
	}
}
