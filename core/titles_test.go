package core

import (
	"slices"
	"testing"
	"time"
)

// court is a run in one of the two areas of the act.
func court(t *testing.T, area int) (*Run, *Titles) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty = Normal
	r := longRun(g, titleAreas[area])
	return r, titlesOf(t, r)
}

// longRun is a run with all of its fights, unlike started.
func longRun(g *Game, a Area) *Run {
	a.Words, a.Hails, a.Opening, a.Forks = nil, nil, Scene{}, Forks{}
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	return r
}

func titlesOf(t *testing.T, r *Run) *Titles {
	t.Helper()
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*Titles); ok {
			return x
		}
	}
	t.Fatal("no titles here")
	return nil
}

// onward leads on to the next fight.
func onward(r *Run) {
	r.fallen()
	r.Hero.rest()
	r.nextStage()
}

func TestEveryTitleComesTwice(t *testing.T) {
	r, titles := court(t, 0)
	seen := map[Sash]int{}
	for r.Stage < r.Area.Stages {
		seen[titles.Foe]++
		last := titles.Foe
		onward(r)
		if titles.Worn != last {
			t.Fatalf("fight %d: the heroes wear %q, want %q", r.Stage, titles.Worn, last)
		}
	}
	for s := SashUnmoved; s <= SashWellFed; s++ {
		if seen[s] < 2 {
			t.Errorf("%s comes %d times", s, seen[s])
		}
	}
	if titles.Foe != NoSash || titles.Worn == NoSash {
		t.Errorf("at the boss: foe %q, heroes %q", titles.Foe, titles.Worn)
	}
	if _, fresh := court(t, 0); fresh.Worn != NoSash {
		t.Errorf("a new run begins with %q", fresh.Worn)
	}
}

// The champion of a night waits halfway, and its title is one like any other.
func TestTheTitleOfAChampion(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	r := longRun(g, titleAreas[0])
	r.Night = &titleNights["pins"][0]
	titles := titlesOf(t, r)
	for r.Stage < r.Area.Stages/2 {
		onward(r)
	}
	for r.Enemy.Name != r.Night.Champion.Name && r.Stage < r.Area.Stages-1 {
		onward(r)
	}
	if r.Enemy.Name != r.Night.Champion.Name {
		t.Fatal("the champion never came")
	}
	want := titles.Foe
	onward(r)
	if want == NoSash || titles.Worn != want {
		t.Errorf("the heroes wear %q, want %q", titles.Worn, want)
	}
}

func TestWhatTheTitlesDo(t *testing.T) {
	r, s := ring[*Titles](t, newTitles)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Rng: r.game.rng}
	s.prize, s.deck = SashUnmoved, []Sash{SashUnmoved}
	r.Enemy.Boss = false
	s.Begin(b)
	if r.Enemy.Has(Shield) != 10 || r.Hero.Has(Shield) != 6 {
		t.Errorf("shields %d and %d", r.Enemy.Has(Shield), r.Hero.Has(Shield))
	}
	costly := r.Hero.chain("basic_heavy")
	mine := Blow{Index: costly, Move: r.Hero.Chains[costly].Next(), Pressed: true, Damage: 100}
	theirs := mine
	theirs.Theirs = true
	for _, side := range []*Blow{&mine, &theirs} {
		s.Worn, s.Foe = SashServed, SashServed
		if s.Weigh(b, *side) != 125 {
			t.Error("the first helping is not larger")
		}
		if side.Theirs {
			s.Struck(b, *side)
		} else {
			s.Feel(b, *side)
		}
		if s.Weigh(b, *side) != 100 {
			t.Error("the second one is larger too")
		}
	}
	s.Worn, s.Foe = SashPunctual, NoSash
	if e := s.Edges(); e.HeroSpeed != 10 || e.FoeSpeed != 0 {
		t.Errorf("%+v", e)
	}
	s.Worn, s.Foe = SashWellFed, SashWellFed
	r.Hero.HP, r.Enemy.HP = 100, 100
	if s.Feel(b, mine); r.Hero.HP != 102 {
		t.Errorf("the heroes have %d HP", r.Hero.HP)
	}
	b.Dt = wellFedEvery - time.Millisecond
	if s.Pass(b); r.Enemy.HP != 100 {
		t.Error("it eats too early")
	}
	b.Dt = time.Millisecond
	if s.Pass(b); r.Enemy.HP != 102 {
		t.Errorf("the foe has %d HP", r.Enemy.HP)
	}
}

func TestTheBasicAttackTakesNoHelping(t *testing.T) {
	r, s := ring[*Titles](t, newTitles)
	s.Worn = SashWellFed
	r.Hero.HP = 100
	press(r, 0, false)
	if press(r, 0, true); r.Hero.HP != 100 || s.served {
		t.Errorf("%d HP, served %v", r.Hero.HP, s.served)
	}
	s.Won(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if r.Hero.Deeds.Counts[titleKey] != 1 || r.Hero.Deeds.Counts[costlyKey] != 0 {
		t.Errorf("%v", r.Hero.Deeds.Counts)
	}
	if press(r, r.Hero.chain("basic_heavy"), false); r.Hero.Deeds.Counts[costlyKey] != 1 {
		t.Error("a costly hit does not count")
	}
}

// duke is a fight with Duke Bodkin's rule and the titles.
func duke(t *testing.T) (*Run, *Bodkin, *Titles) {
	t.Helper()
	a := Areas[0]
	a.Trick, a.Also = newBodkin, []func() Trick{newTitles}
	g := NewGame(Options{Store: &memStore{}})
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	return r, r.Enemy.Tricks[0].(*Bodkin), titlesOf(t, r)
}

func TestTheDukeLosesHisTitles(t *testing.T) {
	r, d, s := duke(t)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	if r.Enemy.Has(Shield) != unmovedFoe {
		t.Error("he has no shield")
	}
	press(r, 0, false)
	if press(r, 0, true); len(d.Wears) != 3 || s.Worn != NoSash {
		t.Error("the basic attack takes a title")
	}
	r.Enemy.HP = r.Enemy.MaxHP * 3 / 4
	letPass(r, frame)
	if len(d.Wears) != 2 || s.Worn != SashUnmoved || !slices.Contains(r.Enemy.said, textItPinchedMe) {
		t.Errorf("he wears %v, the heroes %q", d.Wears, s.Worn)
	}
	// stolen and a threshold at once
	r.Enemy.HP = r.Enemy.MaxHP / 2
	d.robbed(b, nil)
	if len(d.Wears) != 0 || s.Worn != SashWellFed {
		t.Errorf("he wears %v, the heroes %q", d.Wears, s.Worn)
	}
	if e := d.Edges(); e.FoeSpeed != 33 || e.FoeForce != -33 {
		t.Errorf("without a title: %+v", e)
	}
	letPass(r, 2*TwistShown)
	if !slices.Contains(r.Enemy.said, textAllThereIs) {
		t.Error("he does not say that this is all")
	}
}

func TestAHugeHitTakesAllOfTheDuke(t *testing.T) {
	r, d, _ := duke(t)
	r.Enemy.HP = r.Enemy.MaxHP / 5
	if letPass(r, frame); len(d.Wears) != 0 {
		t.Errorf("he still wears %v", d.Wears)
	}
}

// snips is a fight with Madam Pinking's rule and two costly skills.
func snips(t *testing.T) (*Run, *Pinking, []int) {
	t.Helper()
	r, p := ring[*Pinking](t, newPinking)
	var costly []int
	for i := 1; i < len(r.Hero.Chains); i++ {
		if m := r.Hero.Chains[i].Next(); m.Energy < 0 && m.Time > 0 {
			costly = append(costly, i)
		}
	}
	if len(costly) == 0 {
		t.Fatal("no costly skill")
	}
	return r, p, costly
}

// alone makes i the one costly skill.
func alone(r *Run, i int) {
	for j := 1; j < len(r.Hero.Chains); j++ {
		if j != i && r.Hero.Chains[j].Next().Energy < 0 {
			r.Hero.Chains[j] = r.Hero.Chains[0]
		}
	}
}

// lapse lets the rule see time go by, and nothing else.
func lapse(r *Run, p *Pinking, d time.Duration) (idle bool) {
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Rng: r.game.rng}
	for ; d > 0; d -= 100 * time.Millisecond {
		b.Dt = min(d, 100*time.Millisecond)
		idle = p.Pass(b)
	}
	return idle
}

func TestPinkingCutsTheOnlyCostlySkill(t *testing.T) {
	r, p, costly := snips(t)
	i := costly[0]
	alone(r, i)
	if lapse(r, p, snipFirst-snipShows-100*time.Millisecond); p.Aim != 0 {
		t.Error("the scissors are early")
	}
	if lapse(r, p, 100*time.Millisecond); p.Aim != i || p.Cut[i] {
		t.Errorf("aim %d, cut %v", p.Aim, p.Cut)
	}
	if lapse(r, p, snipShows); !p.Cut[i] || p.Aim != 0 || !slices.Contains(r.Enemy.said, textCutItShort) {
		t.Errorf("aim %d, cut %v", p.Aim, p.Cut)
	}
	if lapse(r, p, snipEvery); p.Aim != 0 {
		t.Error("it is cut a second time")
	}
	usual := r.Hero.speed(r.Hero.Chains[i].Next())
	r.Hero.Bar.Move = r.Hero.Chains[i].Next()
	if fast := r.Hero.speed(r.Hero.Bar.Move); fast != 2*usual {
		t.Errorf("speed %d, was %d", fast, usual)
	}
	m := Blow{Index: i, Move: r.Hero.Bar.Move, Pressed: true, Damage: 100}
	r.Hero.Bar.Move = nil
	if p.Weigh(nil, m) != 75 {
		t.Error("it hits as hard as before")
	}
	p.Feel(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, m)
	if p.Cut[i] || r.Hero.Deeds.Counts[snipKey] != 1 || !lapse(r, p, 100*time.Millisecond) {
		t.Error("she does not snap at nothing")
	}
	if lapse(r, p, snipStops) {
		t.Error("she goes on snapping")
	}
}

func TestPinkingWaitsForASkillThatLoads(t *testing.T) {
	r, p, costly := snips(t)
	i := costly[0]
	alone(r, i)
	r.Hero.Bar.Move = r.Hero.Chains[i].Next()
	if lapse(r, p, snipFirst+time.Second); p.Cut[i] || p.Aim != i {
		t.Error("the one that loads is cut")
	}
	m := Blow{Index: i, Move: r.Hero.Bar.Move, Pressed: true, Damage: 100}
	if p.Weigh(nil, m) != 100 {
		t.Error("it is weaker already")
	}
	r.Hero.Bar.Move = nil
	if lapse(r, p, 100*time.Millisecond); !p.Cut[i] {
		t.Error("the next one is not cut")
	}
}

// A skill that is whole again only just before the cut shows the scissors as long as any.
func TestTheScissorsAlwaysShowFirst(t *testing.T) {
	r, p, costly := snips(t)
	i := costly[0]
	alone(r, i)
	lapse(r, p, snipFirst)
	lapse(r, p, snipEvery-100*time.Millisecond)
	p.Cut[i] = false
	if lapse(r, p, 100*time.Millisecond); p.Aim != i || p.Cut[i] {
		t.Fatalf("aim %d, cut %v", p.Aim, p.Cut)
	}
	if lapse(r, p, snipShows-100*time.Millisecond); p.Cut[i] {
		t.Error("it is cut too soon")
	}
	if lapse(r, p, 100*time.Millisecond); !p.Cut[i] {
		t.Error("it is not cut")
	}
}

func TestPinkingCutsOneAfterTheOther(t *testing.T) {
	r, p, costly := snips(t)
	other := costly[0]%4 + 1
	r.Hero.Chains[other] = r.Hero.Chains[costly[0]]
	lapse(r, p, snipFirst)
	lapse(r, p, snipEvery)
	n := 0
	for _, cut := range p.Cut {
		if cut {
			n++
		}
	}
	if n != 2 {
		t.Errorf("%v are cut", p.Cut)
	}
}

func TestTheBasicAttackIsNeverCut(t *testing.T) {
	r, p, _ := snips(t)
	lapse(r, p, snipFirst)
	cut := p.Cut
	press(r, 0, false)
	if press(r, 0, true); p.Cut != cut || p.Cut[0] || p.Snaps != 0 || r.Hero.Deeds.Counts[snipKey] != 0 {
		t.Error("the basic attack takes a cut")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if lapse(r, p, frame); !slices.Contains(r.Enemy.said, textMuchTooQui) {
		t.Error("she says nothing at half")
	}
}
