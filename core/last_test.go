package core

import (
	"testing"
	"time"
)

// hits puts a skill with one move of that much damage on a button.
func hits(r *Run, i, damage, energy int) {
	s := &Skill{ID: "test", Name: "Test", Slot: Free}
	s.Stages = []Move{{Name: "Test", Time: time.Second, Energy: energy, Skill: s}}
	if damage > 0 {
		s.Stages[0].Effects = []Effect{{Do: doDamage, Amount: damage}}
	}
	r.Hero.Chains[i] = Chain{Skill: s}
}

// onlyBasics lands the basic attack a few times, perfectly finished as well.
func onlyBasics(r *Run) {
	for i := range 6 {
		press(r, 0, i%2 == 1)
	}
}

func TestTheCorrectionCutsTheRestInHalf(t *testing.T) {
	r, c := ring[*Correction](t, newCorrection)
	for damage, want := range map[int]int{40: 40, 41: 41, 60: 50, 100: 70} {
		if n := c.Weigh(nil, Blow{Damage: damage}); n != want {
			t.Errorf("%d becomes %d, want %d", damage, n, want)
		}
		if n := c.Weigh(nil, Blow{Damage: damage, Theirs: true}); n != damage {
			t.Errorf("a move of the foe becomes %d of %d", n, damage)
		}
	}
	onlyBasics(r)
	if c.Old != 0 || c.Marked {
		t.Errorf("the basic attack is corrected: %+v", c)
	}
	hits(r, 1, 200, 0)
	hp := r.Enemy.HP
	press(r, 1, false)
	if lost := hp - r.Enemy.HP; c.Old <= correctsAbove || c.New != lost || lost != correctsAbove+(c.Old-correctsAbove+1)/2 || !c.Marked {
		t.Errorf("the foe lost %d, shown %d and %d", lost, c.Old, c.New)
	}
	if !r.game.Profile.has(correctedKey) || r.Twist.Text != textCorrected {
		t.Errorf("%q is said", r.Twist.Text)
	}
	letPass(r, TwistShown+2*frame)
	if r.Twist.Text != textManySmall {
		t.Errorf("then %q", r.Twist.Text)
	}
}

func TestFightsWithoutACorrectionCount(t *testing.T) {
	r, c := ring[*Correction](t, newCorrection)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	onlyBasics(r)
	c.Won(b)
	if r.Hero.Deeds.Counts[smallKey] != 1 {
		t.Error("a small fight does not count")
	}
	hits(r, 1, 200, 0)
	press(r, 1, false)
	c.Won(b)
	if r.Hero.Deeds.Counts[smallKey] != 1 {
		t.Error("a corrected fight counts")
	}
	c.Begin(b)
	if c.Marked || c.Old != 0 {
		t.Error("the next foe inherits the mark")
	}
}

func TestOnlyTheThirdShipCorrects(t *testing.T) {
	want := map[string]int{"deck": correctsAbove, "lecture": correctsAbove, "lastword": correctsLast}
	found := 0
	for _, a := range Places() {
		var above int
		for _, x := range a.tricks() {
			if c, ok := x.(*Correction); ok {
				above = c.Above
			}
		}
		if above != want[a.ID] {
			t.Errorf("%s corrects above %d", a.ID, above)
		}
		if above > 0 {
			found++
			if a.Boss.trick == nil {
				t.Errorf("the boss of %s has no rule", a.ID)
			}
		}
	}
	if found != len(want) {
		t.Errorf("%d places correct", found)
	}
}

func TestTheDictionaryOffersAWord(t *testing.T) {
	r, d := ring[*Dictionary](t, newDictionary)
	for i := 1; i < len(r.Hero.Chains); i++ {
		hits(r, i, 1, 0)
	}
	hits(r, 2, 1, -3)
	onlyBasics(r)
	letPass(r, wordEvery+2*frame)
	if d.Skill != 2 || d.Letter != "T" || !r.Hero.Chains[2].Free {
		t.Fatalf("%+v", d)
	}
	r.Hero.Energy = 0
	if !r.Hero.CanPress(2) {
		t.Error("it costs energy")
	}
	press(r, 2, false)
	if letPass(r, frame); d.Skill != 0 || r.Hero.Chains[2].Free {
		t.Error("it is offered twice")
	}
	r.Hero.Chains[2].Cooldown = time.Minute
	if letPass(r, wordEvery); d.Skill != 0 || d.Turned > time.Second {
		t.Errorf("a skill that rests is chosen: %+v", d)
	}
	r.Hero.Chains[2].Cooldown = wordEvery + WordFree - time.Second
	if letPass(r, wordEvery); d.Skill != 2 {
		t.Errorf("a skill that is ready soon is not: %+v", d)
	}
	if letPass(r, WordFree+frame); d.Skill != 0 || r.Hero.Chains[2].Free {
		t.Error("the offer stays")
	}
	r.Hero.Chains[2].Cooldown = 0
	letPass(r, WordFree)
	d.Won(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if d.Skill != 0 || r.Hero.Chains[2].Free {
		t.Error("it is free after the boss has fallen")
	}
}

func TestThePointerLosesHisGlasses(t *testing.T) {
	r, p := ring[*Pointer](t, newPointer)
	for i := 1; i < len(r.Hero.Chains); i++ {
		hits(r, i, 0, 0)
	}
	point := func() (other int) {
		for p.At == 0 {
			letPass(r, frame)
		}
		return p.At%4 + 1
	}
	point()
	onlyBasics(r)
	if p.Off > 0 || p.Others != 0 || p.At == 0 {
		t.Fatalf("the basic attack counts: %+v", p)
	}
	press(r, p.At, false) // without damage
	if p.Off != Pause(GlassesOff) || p.At != 0 || r.Hero.Deeds.Counts[glassesKey] != 1 {
		t.Fatalf("%+v", p)
	}
	press(r, 1, false)
	press(r, 2, false)
	if r.Hero.Deeds.Counts[glassesKey] != 1 {
		t.Error("they fall twice")
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), 10*time.Second)
	letPass(r, GlassesOff-2*frame)
	if r.Enemy.Bar.Charged > 2*frame {
		t.Errorf("his bar went on to %v", r.Enemy.Bar.Charged)
	}
	if letPass(r, time.Second); r.Enemy.Bar.Charged == 0 {
		t.Error("his bar does not go on")
	}
	other := point()
	if press(r, other, false); p.Off > 0 {
		t.Error("one other skill is enough")
	}
	if press(r, other, false); p.Off == 0 {
		t.Error("two other skills do nothing")
	}
	point()
	if letPass(r, PointsStays+frame); p.At != 0 {
		t.Error("he points too long")
	}
}

// argue is a fight that has just stopped at a third of her HP.
func argue(t *testing.T) (*Run, *Figurehead) {
	t.Helper()
	r, f := ring[*Figurehead](t, newFigurehead)
	r.Enemy.HP, r.Enemy.MaxHP = 380, 380
	f.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	onlyBasics(r)
	if letPass(r, frame); f.Arguing {
		t.Fatal("the basic attack ends it early")
	}
	r.Enemy.HP = 380
	hits(r, 1, 9999, 0)
	press(r, 1, false)
	if !r.Enemy.Alive() || r.Enemy.HP != 126 {
		t.Fatalf("she has %d HP", r.Enemy.HP)
	}
	r.Hero.give(Poison, 20, &r.Enemy.Fighter)
	letPass(r, frame)
	r.layout()
	if !f.Arguing || r.Offered() != 2 || r.Buttons[0].Label != textYouAreRight || r.Buttons[1].Label != textYouAreWrong {
		t.Fatalf("%+v with %v", f, r.Buttons)
	}
	if r.Twist.Text != textNeverLost {
		t.Errorf("the player answers to %q", r.Twist.Text)
	}
	return r, f
}

func TestSheWinsNoArgumentWithSilence(t *testing.T) {
	r, _ := argue(t)
	hero, foe := r.Hero.HP, r.Enemy.HP
	letPass(r, LastWordWaits-4*frame)
	if r.Outcome != Fighting {
		t.Fatal("it ends too early")
	}
	letPass(r, TwistShown+8*frame) // her last sentence is read
	if r.Outcome != Won || r.Hero.HP < hero || r.Enemy.HP != foe {
		t.Errorf("outcome %v, %d and %d HP", r.Outcome, r.Hero.HP, r.Enemy.HP)
	}
}

func TestTwoAnswersAreEnough(t *testing.T) {
	r, f := argue(t)
	hero := r.Hero.HP
	r.Buttons[0].Do()
	if letPass(r, 2*frame); r.Twist.Text != textCorrect {
		t.Errorf("she answers %q", r.Twist.Text)
	}
	if letPass(r, LastWordWaits-time.Second); r.Outcome != Fighting || f.Answers != 1 {
		t.Fatalf("after one answer: %+v", f)
	}
	r.Buttons[1].Do()
	r.Buttons[1].Do()
	if letPass(r, frame); r.Offered() != 1 || !r.Buttons[0].Disabled {
		t.Error("her last sentence can be answered")
	}
	if letPass(r, 2*TwistShown+time.Second); r.Outcome != Won || f.Answers != 2 || r.Hero.HP < hero {
		t.Errorf("outcome %v, %+v, %d HP", r.Outcome, f, r.Hero.HP)
	}
}
