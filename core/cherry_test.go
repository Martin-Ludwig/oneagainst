package core

import (
	"testing"
	"time"
)

// twoCostly is the first button with a skill that costs energy, other the next one.
func twoCostly(t *testing.T, r *Run) (first, other int) {
	t.Helper()
	for i := 1; i < len(r.Hero.Chains); i++ {
		if r.Hero.Chains[i].Next().Energy < 0 {
			if first != 0 {
				return first, i
			}
			first = i
		}
	}
	t.Fatal("there are not two costly skills")
	return
}

// gives hands button i a skill of one move.
func gives(r *Run, i int, m Move) {
	s := &Skill{ID: r.Hero.Chains[i].Skill.ID, Name: "Own", Stages: []Move{m}}
	s.link()
	r.Hero.Chains[i] = Chain{Skill: s}
}

func both(t *testing.T, r *Run, i int) {
	t.Helper()
	press(r, i, false)
	r.Hero.Energy = MaxEnergy
}

func TestTheBasicAttackSetsNothingOff(t *testing.T) {
	r, f := ring[*FirstTime](t, newFirstTime)
	i, _ := twoCostly(t, r)
	if f.Stars[0] || !f.Stars[i] {
		t.Fatalf("stars %v", f.Stars)
	}
	press(r, 0, false)
	press(r, 0, true)
	if !f.Stars[i] || r.Hero.Deeds.Counts[starKey] != 0 {
		t.Error("it takes a star")
	}

	r, rule := ring[*FirstRule](t, newFirstRule)
	rule.Wet = Pause(lineWet)
	press(r, 0, false)
	press(r, 0, true)
	if rule.Smears != 0 || rule.Wet == 0 {
		t.Error("it smudges")
	}

	r, c := ring[*TheCrowd](t, newTheCrowd)
	press(r, 0, false)
	if press(r, 0, true); c.Last != CheersNobody {
		t.Error("it is cheered")
	}

	r, a := ring[*AuntieAgain](t, newAuntieAgain)
	r.Enemy.HP = r.Enemy.MaxHP / 2
	press(r, 0, false)
	if press(r, 0, true); a.last != 0 {
		t.Error("it is a change of skill")
	}
}

func TestAStarDoublesTheFirstUse(t *testing.T) {
	r, f := ring[*FirstTime](t, newFirstTime)
	i, _ := twoCostly(t, r)
	gives(r, i, Move{Time: time.Second, Energy: -1, Effects: []Effect{{Do: doDamage, Amount: 20, Hits: 3}}})
	does := func() int {
		hp := r.Enemy.HP
		both(t, r, i)
		return hp - r.Enemy.HP
	}
	first, second := does(), does()
	if second == 0 || first < 2*second-2 || first > 2*second+2 {
		t.Errorf("%d and then %d", first, second)
	}
	if f.Stars[i] || r.Hero.Deeds.Counts[starKey] != 1 {
		t.Errorf("stars %v, counted %d", f.Stars, r.Hero.Deeds.Counts[starKey])
	}
	f.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if !f.Stars[i] {
		t.Error("the next fight has none")
	}
}

func TestAHealAtFullHPTakesTheStar(t *testing.T) {
	r, f := ring[*FirstTime](t, newFirstTime)
	i, _ := twoCostly(t, r)
	gives(r, i, Move{Time: time.Second, Energy: -1, Effects: []Effect{{Do: doHeal, Amount: 10}}})
	r.Hero.HP = r.Hero.MaxHP
	if both(t, r, i); f.Stars[i] {
		t.Error("the star is still there")
	}
}

// Nothing that borrows time is in these places, so a star and a borrowed move never meet.
func TestNoStarMeetsABorrowedMove(t *testing.T) {
	for _, a := range append([]Area{cherryFinale}, cherryAreas...) {
		stars := 0
		for _, x := range a.tricks() {
			switch x.(type) {
			case *Borrow:
				t.Errorf("%s borrows", a.ID)
			case *FirstTime:
				stars++
			}
		}
		if stars != 1 {
			t.Errorf("%s has %d rules of stars", a.ID, stars)
		}
	}
}

func TestTheFirstMoveOfTheFoeHitsHarder(t *testing.T) {
	r, _ := ring[*FirstTime](t, newFirstTime)
	for i := range min(2, len(r.Enemy.Chains)) {
		m := Blow{Index: i, Move: r.Enemy.Chains[i].Next(), Theirs: true, Damage: 100}
		if got := r.Enemy.weighed(m, &r.Hero); got != 150 {
			t.Errorf("move %d does %d", i, got)
		}
		r.Enemy.land(i, &r.Hero, false)
		r.Enemy.feel(&r.Hero)
		if got := r.Enemy.weighed(m, &r.Hero); got != 100 {
			t.Errorf("move %d does %d afterwards", i, got)
		}
	}
}

func TestTheRuleWritesAndDries(t *testing.T) {
	r, rule := ring[*FirstRule](t, newFirstRule)
	free := Blow{Move: &Move{Energy: 1}, Damage: 100}
	dear := Blow{Move: &Move{Energy: -1}, Damage: 100, Theirs: true}
	if letPass(r, lineFirst-2*frame); rule.Wet != 0 {
		t.Error("it writes too early")
	}
	if letPass(r, 3*frame); rule.Wet == 0 || rule.Dry != 0 || r.Enemy.weighed(free, &r.Hero) != 100 {
		t.Errorf("%+v, want one wet line", rule)
	}
	if letPass(r, lineWet); rule.Dry != 1 || r.Enemy.weighed(free, &r.Hero) != 125 || r.Enemy.weighed(dear, &r.Hero) != 100 {
		t.Errorf("%+v after it dried", rule)
	}
	if letPass(r, lineEvery); rule.Dry != 2 || r.Enemy.weighed(dear, &r.Hero) != 125 {
		t.Errorf("%+v, want two lines", rule)
	}
	letPass(r, lineEvery)
	if rule.Dry != RuleLines {
		t.Fatalf("%+v, want three lines", rule)
	}
	r.Hero.HP, r.Enemy.HP = 100, 100
	r.Hero.rest()
	rule.heal.Clock = lineHealsEvery - time.Millisecond
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: frame}
	if rule.Pass(b); r.Hero.HP != 101 || r.Enemy.HP != 101 {
		t.Errorf("%d and %d HP after a heal", r.Hero.HP, r.Enemy.HP)
	}
	if letPass(r, 2*lineEvery); rule.Wet != 0 || rule.Dry != RuleLines {
		t.Errorf("%+v: it writes on", rule)
	}
}

func TestAWetLineIsSmudged(t *testing.T) {
	r, rule := ring[*FirstRule](t, newFirstRule)
	i, _ := twoCostly(t, r)
	letPass(r, lineFirst+frame)
	if both(t, r, i); rule.Wet == 0 {
		t.Fatal("one skill is enough")
	}
	if both(t, r, i); rule.Wet != 0 || rule.Dry != 0 || r.Hero.Deeds.Counts[wetKey] != 1 {
		t.Errorf("%+v after two", rule)
	}
	if letPass(r, lineEvery); rule.Wet == 0 || rule.Dry != 0 || rule.Smears != 0 {
		t.Errorf("%+v: it does not try the same again", rule)
	}
}

func TestTheSecondSkillLandsAsTheLineDries(t *testing.T) {
	r, rule := ring[*FirstRule](t, newFirstRule)
	i, _ := twoCostly(t, r)
	gives(r, i, Move{Time: time.Second, Energy: -1, Effects: []Effect{{Do: doDamage, Amount: 5}}})
	r.Intro = 0
	r.Hero.press(i, &r.Enemy.Fighter)
	if r.Hero.Bar.Move == nil {
		t.Fatal("nothing loads")
	}
	r.Hero.Bar.Charged = r.Hero.Bar.Time - time.Microsecond
	rule.Wet, rule.Smears = Pause(time.Microsecond), 1
	if r.Update(Input{}, frame); rule.Dry != 0 || rule.Wet != 0 || r.Hero.Deeds.Counts[wetKey] != 1 {
		t.Errorf("%+v, want it smudged", rule)
	}
}

func TestTheCrowdCheersAndGetsHoarse(t *testing.T) {
	r, c := ring[*TheCrowd](t, newTheCrowd)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	hit := Blow{Move: &Move{Energy: -1}, Damage: 5, Pressed: true}
	if c.Feel(b, hit); r.Hero.edge(foeSpeed, heroSpeed) != cheerFast || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("we are not cheered")
	}
	if c.Struck(b, hit); r.Enemy.edge(foeSpeed, heroSpeed) != cheerFast || r.Hero.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("they are not cheered")
	}
	c.Feel(b, hit)
	if c.Feel(b, hit); c.Hoarse != 0 {
		t.Error("hoarse before the third change")
	}
	if c.Struck(b, hit); c.Cheers() != CheersNobody || r.Hero.Deeds.Counts[hoarseKey] != 1 || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Fatalf("%+v at the third change", c)
	}
	if !c.Pass(&Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: hoarseFor - frame}) {
		t.Error("it does not stand still")
	}
	if c.Pass(&Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: frame}) || c.Cheers() != CheersFoe {
		t.Errorf("%+v after the water", c)
	}
}

// auntie is the fight with her and the stars.
func auntie(t *testing.T) (r *Run, a *AuntieAgain, f *FirstTime) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r = started(g, cherryFinale)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy, r.Intro = MaxEnergy, 0
	for _, x := range r.Enemy.Tricks {
		switch x := x.(type) {
		case *AuntieAgain:
			a = x
		case *FirstTime:
			f = x
		}
	}
	if a == nil || f == nil {
		t.Fatal("the fight does not have the rules")
	}
	return r, a, f
}

func TestAuntieOnceForgetsWhatSheSaw(t *testing.T) {
	r, a, f := auntie(t)
	i, j := twoCostly(t, r)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	both(t, r, i)
	both(t, r, j)
	if f.Stars[i] || f.Stars[j] {
		t.Fatal("a change brings a star back too early")
	}
	b.Dt = forgetEvery
	if a.Pass(b); !f.Stars[i] || !f.Stars[j] {
		t.Error("she does not forget")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	both(t, r, i)
	if both(t, r, i); f.Stars[i] {
		t.Error("the same skill again is a change")
	}
	if both(t, r, j); !f.Stars[i] || f.Stars[j] {
		t.Errorf("stars %v after a change", f.Stars)
	}
}

func TestAuntieOnlyStandsInTheWay(t *testing.T) {
	r, a, _ := auntie(t)
	r.Enemy.HP = r.Enemy.MaxHP / 4
	hp := r.Hero.HP
	letPass(r, 20*time.Second)
	if !a.Stopped || r.Enemy.Bar.Move != nil || r.Hero.HP < hp {
		t.Errorf("stopped %v, she does %v", a.Stopped, r.Enemy.Bar.Move)
	}
}
