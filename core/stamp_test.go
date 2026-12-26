package core

import (
	"slices"
	"testing"
	"time"
)

// ruling gives both fighters a floor on which the rules hold for a long time.
func ruling(hero, foe *Fighter, rules ...Rule) *Stamps {
	s := &Stamps{plan: stampPlan{rules: rules, lasts: time.Hour, rest: stampRest}}
	for _, r := range rules {
		s.Active = append(s.Active, Stamp{Rule: r, Left: time.Hour, lasts: time.Hour})
	}
	hero.Stamps, foe.Stamps = s, s
	return s
}

// costly is a skill of one strong move.
func costly(id string, energy int, effects ...Effect) *Skill {
	s := &Skill{ID: id, Slot: Free, Stages: []Move{{Time: time.Second, Energy: -energy, Big: true, Effects: effects}}}
	s.Stages[0].Skill = s
	return s
}

func TestStampsComeAndGo(t *testing.T) {
	hero, _ := duel(0)
	s := newStamps(stampPlan{rules: []Rule{SmallSteps, PleaseWait}, lasts: stampLasts, rest: stampRest})
	if s.pass(stampFirst-frame, hero) || len(s.Active) != 0 {
		t.Error("the first one falls too early")
	}
	if !s.pass(2*frame, hero) || s.Active[0].Rule != SmallSteps {
		t.Fatalf("%+v after the first pause", s)
	}
	if s.pass(stampLasts/2, hero); s.Active[0].Share() != 0.5 {
		t.Errorf("%.2f of the ink is wet, want half", s.Active[0].Share())
	}
	if s.pass(stampLasts/2, hero); len(s.Active) != 0 {
		t.Error("the ink does not dry")
	}
	if s.pass(stampRest, hero); len(s.Active) != 1 || s.Active[0].Rule != PleaseWait {
		t.Errorf("%+v, want the next rule", s)
	}
}

// The rules start again with every foe and wait while nobody fights.
func TestStampsWaitBetweenFights(t *testing.T) {
	g := NewGame(Options{})
	a := caseAreas[0]
	g.Profile.Supplies = a.Supplies
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Hero.HP, r.Hero.MaxHP = 9999, 9999
	wait(g, stagePause+stampFirst+time.Second)
	first := r.Stamps
	if len(first.Active) != 1 || r.Hero.Stamps != first || r.Enemy.Stamps != first {
		t.Fatalf("%+v, want one rule for both", first)
	}
	r.togglePause()
	left := first.Active[0].Left
	if wait(g, time.Second); first.Active[0].Left != left {
		t.Error("the ink dries in the pause")
	}
	r.togglePause()
	r.Enemy.HP = 0
	for wait(g, 2*frame); r.Between(); wait(g, frame) {
		if len(r.Stamps.Active) > 0 && r.Stamps != first {
			t.Fatal("a rule falls before the fight")
		}
	}
	if r.Stamps == first {
		t.Error("the next foe has the old floor")
	}
}

func TestOnlyTheFourthActHasRules(t *testing.T) {
	for _, a := range Areas {
		g := NewGame(Options{})
		g.startRun(a)
		if r := g.Screen.(*Run); (r.Stamps != nil) != (len(a.Rules) > 0) || len(a.Rules) > 0 && WorldOf(a).ID != "case" {
			t.Errorf("%s: stamps %v", a.Place, r.Stamps)
		}
	}
}

func TestSmallStepsHalveBigMoves(t *testing.T) {
	hero, foe := duel(10)
	i := hero.with(costly("test", 3, hit(20)))
	ruling(hero, foe, SmallSteps)
	hero.land(i, foe, false)
	if got := 1000 - foe.HP; got != 10 {
		t.Errorf("damage %d, want 10", got)
	}
	if got := hero.Rules(i); !slices.Equal(got, []Rule{SmallSteps}) {
		t.Errorf("the button shows %v", got)
	}
}

func TestNoRepeatsHalvesTheSecondTime(t *testing.T) {
	hero, foe := duel(10)
	i, j := hero.with(costly("one", 1, hit(20))), hero.with(costly("two", 1, hit(20)))
	ruling(hero, foe, NoRepeats)
	for n, c := range []struct{ skill, want int }{{i, 20}, {i, 10}, {j, 20}, {i, 20}} {
		before := foe.HP
		hero.land(c.skill, foe, false)
		if got := before - foe.HP; got != c.want {
			t.Errorf("move %d: damage %d, want %d", n, got, c.want)
		}
	}
}

// A combo is one skill: none of its later stages is a repetition.
func TestAComboDoesNotRepeatItself(t *testing.T) {
	hero, foe := duel(0)
	ruling(hero, foe, NoRepeats)
	for n, want := range []int{100, 100, 100, 50, 50, 50} {
		if use(hero, foe, 0); hero.Last.Share != want {
			t.Errorf("move %d keeps %d percent, want %d", n, hero.Last.Share, want)
		}
	}
}

func TestPleaseWaitCostsOneMore(t *testing.T) {
	hero, foe := duel(3)
	i := hero.with(costly("test", 3, hit(20)))
	s := ruling(hero, foe, PleaseWait)
	if hero.CanPress(i) {
		t.Error("3 energy are enough under the rule")
	}
	hero.Energy = 5
	if hero.land(i, foe, false); hero.Energy != 1 {
		t.Errorf("%d energy left, want 1", hero.Energy)
	}
	s.Active, hero.Energy = nil, 3
	if !hero.CanPress(i) {
		t.Error("3 energy are not enough without the rule")
	}
}

// Only a move that costs energy and was finished early lifts a rule, the oldest first.
func TestObjection(t *testing.T) {
	hero, foe := duel(10)
	i := hero.with(costly("test", 2, hit(20)))
	s := ruling(hero, foe, SmallSteps, PleaseWait)
	hero.land(0, foe, true)
	hero.land(i, foe, false)
	if len(s.Active) != 2 {
		t.Fatal("a rule is gone without a reason")
	}
	hero.land(i, foe, true)
	if len(s.Active) != 1 || s.Lifted != SmallSteps || s.Objected == 0 || hero.Deeds.Objections != 1 {
		t.Errorf("%+v after an objection", s)
	}
}

func TestDryInkChangesNothing(t *testing.T) {
	hero, foe := duel(10)
	i := hero.with(costly("test", 2, hit(20)))
	s := ruling(hero, foe, SmallSteps)
	s.Active[0].Empty = true
	hero.land(i, foe, true)
	if foe.HP != 980 || hero.Deeds.Objections != 0 {
		t.Errorf("%d damage and %d objections", 1000-foe.HP, hero.Deeds.Objections)
	}
}

func TestTheSurveyorStretches(t *testing.T) {
	_, r := atBoss(t, "square")
	e := &r.Enemy
	if e.Form != 1 {
		t.Fatalf("starts with form %d", e.Form)
	}
	if e.stretch(stretchLasts); e.Form != -1 || e.formLeft != stretchLasts {
		t.Errorf("form %d for %v", e.Form, e.formLeft)
	}
	e.HP = e.MaxHP/2 - 1
	if e.stretch(stretchLasts); e.Form != 1 || e.formLeft != stretchLasts/2 {
		t.Errorf("form %d for %v, want it to hurry when it is weak", e.Form, e.formLeft)
	}
}

func TestASkillBouncesOffWhoeverKnowsIt(t *testing.T) {
	_, r := atBoss(t, "alley")
	hero, foe := &r.Hero, &r.Enemy.Fighter
	hero.Energy = 10
	i := hero.with(costly("test", 2, hit(20)))
	hero.Chains[i].Skill.Color = "#123456"
	ruling(hero, foe, NoRepeats)
	hero.land(i, foe, false)
	if foe.HP == foe.MaxHP || foe.Coat != "#123456" {
		t.Fatalf("no damage or no color: %q", foe.Coat)
	}
	before := foe.HP
	hero.land(i, foe, false)
	if foe.HP != before || hero.Deeds.Bounced != 1 || !hero.Last.Bounced {
		t.Errorf("%d damage the second time", before-foe.HP)
	}
}

func TestTheCabinetTakesDebuffsAndFallsOver(t *testing.T) {
	_, r := atBoss(t, "office")
	e, hero := &r.Enemy, &r.Hero
	e.give(Burn, 3, hero)
	e.file(cabinetLeast+frame, hero)
	c := e.Cabinet
	if e.Has(Burn) > 0 || c.Open != cabinetOpen {
		t.Fatalf("%d burn left, open for %v", e.Has(Burn), c.Open)
	}
	e.file(cabinetOpen, hero)
	if c.Open != 0 || c.shut != cabinetShut {
		t.Errorf("%+v, want it shut", c)
	}
	e.HP = e.MaxHP/2 - 1
	if e.file(frame, hero); !c.Fell || e.Has(Burn) != 3 {
		t.Errorf("fell %v with %d burn", c.Fell, e.Has(Burn))
	}
}

func TestTheBoardCountsUp(t *testing.T) {
	g := NewGame(Options{})
	p, w := &g.Profile, WorldOf(caseAreas[0])
	if n := p.Serving(w); n != 397 {
		t.Fatalf("starts at %d", n)
	}
	p.Challenges = append(p.Challenges, "square/"+bossKey)
	if n := p.Serving(w); n != 397 {
		t.Errorf("%d without the quest", n)
	}
	p.Told = append(p.Told, w.Host[0].Key)
	if n := p.Serving(w); n != 398 {
		t.Errorf("%d, want 398", n)
	}
}

func TestTheFourthActOpensStepByStep(t *testing.T) {
	g := NewGame(Options{})
	p := &g.Profile
	p.Rank = Worlds[3].Rank
	for i, a := range caseAreas {
		if p.MayEnter(a) {
			t.Errorf("%s is open too early", a.Place)
		}
		p.Challenges = append(p.Challenges, a.After+"/"+bossKey)
		if a.Quest != "" {
			if p.MayEnter(a) {
				t.Errorf("%s does not wait for the quest", a.Place)
			}
			p.Told = append(p.Told, WorldOf(a).Host[i-1].Key)
		}
		if !p.MayEnter(a) {
			t.Errorf("%s stays shut", a.Place)
		}
	}
}
