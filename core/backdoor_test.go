package core

import (
	"testing"
	"time"
)

// behind is a game in which the back doors are open, before the briefing of an area.
func behind(t *testing.T, a Area) *Game {
	t.Helper()
	g := NewGame(Options{})
	g.Profile = upTo("goodevening")
	g.Profile.Supplies = 99
	g.showBriefing(a)
	return g
}

// win lets the foe of the moment fall and goes on to the next one.
func (r *Run) win(g *Game) {
	r.Enemy.HP = 0
	for range 60 * 20 {
		if g.Update(Input{}, frame); r.Outcome != Fighting || !r.Between() && r.Enemy.Alive() && r.Enemy.HP == r.Enemy.MaxHP {
			return
		}
	}
}

func TestABackDoorLeadsThroughEveryFinishedArea(t *testing.T) {
	doors := 0
	for _, a := range Places() {
		g := behind(t, a)
		m := g.Screen.(*Menu)
		if open := g.Profile.BackDoor(a); open != (m.Behind > 0) {
			t.Fatalf("%s: door %v, button %d", a.ID, open, m.Behind)
		} else if !open {
			if !a.Duel && !a.Told && a.Stages > 1 && g.Profile.beaten(a.ID) && g.Profile.MayEnter(a) {
				t.Errorf("%s has no back door", a.ID)
			}
			continue
		}
		doors++
		done := g.Profile.ChallengesDone(a)
		m.Buttons[m.Behind].Do()
		r := g.Screen.(*Run)
		if !r.Enemy.Boss || r.Enemy.Name != a.Boss.Name || r.Level != a.Stages {
			t.Errorf("%s begins with %s at level %d", a.ID, r.Enemy.Name, r.Level)
		}
		for i := 0; i < 80 && r.Outcome == Fighting; i++ {
			r.win(g)
		}
		if r.Outcome != Won || r.Stage != a.Stages || r.Enemy.Boss || r.Level != 1 {
			t.Errorf("%s ends with %s on stage %d at level %d, outcome %v", a.ID, r.Enemy.Name, r.Stage, r.Level, r.Outcome)
		}
		if g.Profile.Counts[backKey] != 1 || g.Profile.ChallengesDone(a) != done || r.Gold == 0 {
			t.Errorf("%s: counted %d, %d gold", a.ID, g.Profile.Counts[backKey], r.Gold)
		}
	}
	if doors < 60 {
		t.Errorf("only %d doors", doors)
	}
}

func TestNobodyIsBehindWhileRivaIsAway(t *testing.T) {
	p := upTo("goodevening")
	if !p.BackDoor(Areas[0]) {
		t.Fatal("the meadow is shut")
	}
	p.Seen = nil
	if p.BackDoor(Areas[0]) {
		t.Error("open before anybody has seen a place from behind")
	}
}

func TestWhatLiesBehindIsFoundOnce(t *testing.T) {
	for _, h := range behinds {
		a := areaByID(h.Area)
		g := behind(t, a)
		m := g.Screen.(*Menu)
		m.Buttons[m.Behind].Do()
		r := g.Screen.(*Run)
		for r.Outcome == Fighting {
			r.win(g)
		}
		if g.Profile.saw(h.Scene) {
			t.Errorf("%s was seen already", h.Key)
		}
		r.leave()
		for range 50 { // others may be due as well
			if _, ok := g.Screen.(*Story); !ok {
				break
			}
			hearOut(g)
			g.Update(Input{Confirm: true}, time.Second)
		}
		if !g.Profile.saw(h.Scene) {
			t.Errorf("%s was not told, %T", h.Key, g.Screen)
		}
	}
}

// From behind an area should be about as hard as from the front. Shown with -search for all.
func TestFromBehindIsFair(t *testing.T) {
	for i, a := range Places() {
		if a.Duel || a.Told || !*search && i%12 != 5 {
			continue
		}
		t.Run(a.ID, func(t *testing.T) {
			t.Parallel()
			const runs = 40
			var won [2]int
			for way := range won {
				b := casual
				b.level, b.knows, b.behind = Normal, true, way == 1
				for seed := range uint64(runs) {
					won[way] += one(b.explore(a, defaultLoadout, seed).won)
				}
			}
			t.Logf("%d of %d from the front, %d from behind", won[0], runs, won[1])
			if won[1] < won[0]-runs/4 {
				t.Error("too hard from behind")
			}
		})
	}
}
