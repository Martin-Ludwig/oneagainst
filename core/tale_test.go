package core

import (
	"testing"
	"time"
)

// tale is a small one: two foes in their order, then the boss.
func tale(t *testing.T) (*Game, Area) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	a := Areas[0]
	set := *a.Set
	set.Enemies = set.Enemies[:2:2] // the area stays that of its world, which the way home asks for
	a.Set, a.Stages, a.Words, a.Hails, a.Guests = &set, 3, nil, nil, nil
	a.InOrder, a.Told, a.Duel = true, true, true
	a.Challenges = a.Challenges[:1]
	return g, a
}

// hear plays a tale to its end and says who stepped up.
func hear(t *testing.T, g *Game, a Area) (r *Run, names []string) {
	t.Helper()
	g.startRun(a)
	r = g.Screen.(*Run)
	r.Shake.Lasts = 0
	for stage := 0; r.Outcome == Fighting; {
		if r.Stage != stage {
			stage = r.Stage
			names = append(names, r.Enemy.Name)
		}
		if !r.Between() {
			r.Enemy.floor, r.Enemy.HP = 0, 0
		}
		r.Update(Input{}, frame)
	}
	return r, names
}

func TestATaleComesInItsOrderAndPaysOnce(t *testing.T) {
	g, a := tale(t)
	p := &g.Profile
	was := *p
	r, names := hear(t, g, a)
	if want := []string{a.Enemies[0].Name, a.Enemies[1].Name, a.Boss.Name}; len(names) != 3 || names[0] != want[0] || names[1] != want[1] || names[2] != want[2] {
		t.Errorf("%v step up, want %v", names, want)
	}
	if !p.beaten(a.ID) || r.Gold == 0 || p.Gold <= was.Gold {
		t.Errorf("the first time brings %d gold", r.Gold)
	}
	gold, xp, rank, points, supplies := p.Gold, p.XP, p.Rank, p.Points, p.Supplies
	r, _ = hear(t, g, a)
	if p.Gold != gold || p.XP != xp || p.Rank != rank || p.Points != points || p.Supplies != supplies || r.Gold+r.XP+len(r.News) != 0 {
		t.Error("the second time brings something")
	}
	if p.Day.Trips != was.Day.Trips || p.Trips[a.ID] != 0 || len(p.Tallies) != 0 {
		t.Error("it counts")
	}
}

func TestNobodyFallsInATale(t *testing.T) {
	g, a := tale(t)
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	r.Hero.HP = 1
	r.Hero.give(Poison, 5, &r.Enemy.Fighter)
	r.Hero.lose(500, Poison)
	r.Hero.hurt(9999, 3)
	if letPass(r, 5*time.Second); r.Outcome != Fighting || r.Hero.HP < 1 {
		t.Fatalf("the heroes fall with %d HP", r.Hero.HP)
	}
	r.leave()
	if g.Screen == Screen(r) || g.Profile.Defeats != 0 {
		t.Error("giving up does not lead home, or counts")
	}
}

func TestAnOrderHasToBeComplete(t *testing.T) {
	_, a := tale(t)
	a.mustBeInOrder()
	defer func() {
		if recover() == nil {
			t.Error("nobody misses the third foe")
		}
	}()
	a.Stages++
	a.mustBeInOrder()
}
