package core

import "testing"

// starRing is a fight with the Critic, with stars and his rule.
func starRing(t *testing.T) (*Run, *Stars, *Critic) {
	r, s := ring[*Stars](t, newStars)
	c := &Critic{}
	r.Enemy.Tricks = append(r.Enemy.Tricks, c)
	r.Hero.against = r.Enemy.Tricks
	return r, s, c
}

// earn lets two different skills take turns until there are so many stars.
func earn(r *Run, s *Stars, n int) {
	skills := []int{r.Hero.chain("basic_heavy"), r.Hero.chain("basic_kick")}
	for i := 0; s.N < n && i < 20; i++ {
		r.Hero.Energy = MaxEnergy
		press(r, skills[i%2], false)
	}
}

// dealt is the damage of one use of a button.
func dealt(r *Run, i int) int {
	r.Hero.Energy, r.Enemy.HP = MaxEnergy, r.Enemy.MaxHP
	press(r, i, false)
	return r.Enemy.MaxHP - r.Enemy.HP
}

func TestTheBasicAttackEarnsNoStar(t *testing.T) {
	r, s, c := starRing(t)
	press(r, 0, false)
	press(r, 0, true)
	if s.N != 0 || c.Notes != 0 {
		t.Errorf("%d stars for the basic attack", s.N)
	}
	earn(r, s, 3)
	press(r, 0, false)
	press(r, 0, true)
	if s.N != 3 {
		t.Errorf("%d stars, want 3", s.N)
	}
}

func TestOtherSkillsEarnStars(t *testing.T) {
	r, s, _ := starRing(t)
	costly := r.Hero.chain("basic_heavy")
	earn(r, s, 3)
	if r.Hero.edge(foeForce, heroForce) != 3*starMore {
		t.Errorf("the heroes hit %d%% harder", r.Hero.edge(foeForce, heroForce))
	}
	s.last = costly
	if press(r, costly, false); s.N != 2 {
		t.Errorf("%d stars after the same skill again", s.N)
	}
}

func TestFiveStarsHitHarderOnce(t *testing.T) {
	r, s, c := starRing(t)
	costly := r.Hero.chain("basic_heavy")
	earn(r, s, 5)
	if c.Notes != Pause(NoteLies) || r.Hero.edge(foeForce, heroForce) != StarsMost*starMore+noteTaken {
		t.Errorf("the notebook lies for %v", c.Notes)
	}
	if r.Hero.Deeds.Counts[starsKey] != 1 {
		t.Error("five stars are not counted")
	}
	s.N = 4
	c.Notes = 0
	r.Hero.against = []Trick{s}
	r.Enemy.Tricks = r.Hero.against
	usual := dealt(r, costly)
	s.N, s.last = 5, 0
	burst := dealt(r, costly)
	if burst < usual*14/10 || s.N != starsAfter {
		t.Errorf("%d instead of %d, then %d stars", burst, usual, s.N)
	}
}

func TestTheNotebookLiesForAWhile(t *testing.T) {
	r, s, c := starRing(t)
	earn(r, s, 5)
	if letPass(r, frame); c.Notes == 0 {
		t.Fatal("it is up at once")
	}
	if letPass(r, NoteLies); c.Notes != 0 {
		t.Error("he never finds it")
	}
}

func TestAReviewTakesAStar(t *testing.T) {
	r, s, c := starRing(t)
	earn(r, s, 3)
	if letPass(r, CriticEvery-2*frame); s.N != 3 {
		t.Fatalf("%d stars before the review", s.N)
	}
	if letPass(r, 3*frame); s.N != 2 {
		t.Errorf("%d stars after the review", s.N)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, frame)
	if c.looked != true || len(r.Enemy.said) == 0 || r.Enemy.said[len(r.Enemy.said)-1] != textOneDrop {
		t.Errorf("said %v", r.Enemy.said)
	}
}

func TestTheFifthStarCountsBeforeTheReview(t *testing.T) {
	r, s, c := starRing(t)
	earn(r, s, 4)
	c.Review = CriticEvery - frame
	r.Hero.Energy = MaxEnergy
	next := r.Hero.chain("basic_heavy")
	if s.last == next {
		next = r.Hero.chain("basic_kick")
	}
	strike(r, next, false)
	letPass(r, frame)
	if s.N != 4 || c.Notes == 0 || r.Hero.Deeds.Counts[starsKey] != 1 {
		t.Errorf("%d stars, notebook %v", s.N, c.Notes)
	}
}

func TestOneSkillKeepsOneStarAndWins(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Seen = append(g.Profile.Seen, parryKey)
	r := started(g, areaByID("queueup"))
	r.Hero.HP, r.Hero.MaxHP = 9999, 9999
	var s *Stars
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*Stars); ok {
			s = x
		}
	}
	if s == nil || !r.Enemy.Boss {
		t.Fatal("no boss with stars")
	}
	guard := r.Hero.chain("basic_guard") // no damage
	if press(r, guard, false); s.N != 1 {
		t.Fatalf("%d stars for the first skill", s.N)
	}
	heavy := r.Hero.chain("basic_heavy")
	s.N, s.last = 0, 0
	for i := 0; r.Enemy.Alive() && i < 200; i++ {
		r.Hero.Energy = MaxEnergy
		if press(r, heavy, false); s.N != 1 {
			t.Fatalf("%d stars with one skill", s.N)
		}
	}
	if r.Enemy.Alive() {
		t.Error("he cannot be beaten")
	}
}

// Pictures of a place are found by its name, so two areas must not share one.
func TestPlacesHaveTheirOwnNames(t *testing.T) {
	ids := map[string]string{}
	for _, a := range Places() {
		if id, ok := ids[a.Place]; ok && id != a.ID {
			t.Errorf("%s and %s are both called %s", id, a.ID, a.Place)
		}
		ids[a.Place] = a.ID
	}
}

func TestALostStarIsToldOnce(t *testing.T) {
	r, s, _ := starRing(t)
	var told []string
	r.Enemy.tells = func(key, _ string) bool { told = append(told, key); return true }
	earn(r, s, 3)
	told = nil
	r.Hero.Energy = MaxEnergy
	press(r, s.last, false)
	if s.N != 2 || len(told) != 1 || told[0] != starsLost {
		t.Errorf("%d stars, told %v", s.N, told)
	}
}
