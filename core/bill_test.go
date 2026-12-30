package core

import (
	"testing"
	"time"
)

// wear gives the heroes four skills, one move each, with these energies.
func wear(r *Run, energy ...int) {
	for i, e := range energy {
		s := &Skill{ID: "test", Slot: Free}
		s.Stages = []Move{{Name: "Test", Time: time.Second, Energy: e, Effects: []Effect{{Do: doDamage, Amount: 4}}, Skill: s}}
		r.Hero.Chains[i+1] = Chain{Skill: s}
	}
	r.Hero.Energy = MaxEnergy
}

// with adds a rule to the fight.
func with(r *Run, t Trick) {
	r.Enemy.Tricks = append(r.Enemy.Tricks, t)
	r.Hero.against = r.Enemy.Tricks
}

// billBasics lands the basic attack, plain and perfect.
func billBasics(r *Run) {
	for range 6 {
		press(r, 0, false)
		press(r, 0, true)
	}
}

func TestNestboroughHasItsRules(t *testing.T) {
	has := map[string]func(Trick) bool{
		"drop":      func(x Trick) bool { _, ok := x.(*Repossessor); return ok },
		"ledger":    func(x Trick) bool { _, ok := x.(*UncleCarat); return ok },
		"appraisal": func(x Trick) bool { _, ok := x.(*LongArm); return ok },
	}
	for _, a := range append([]Area{billFinale}, billAreas...) {
		r := started(NewGame(Options{Store: &memStore{}}), a)
		found, tags := false, false
		for _, x := range r.Enemy.Tricks {
			found = found || has[a.ID](x)
			_, ok := x.(*PriceTags)
			tags = tags || ok
		}
		if !found || tags != (a.ID != "drop") {
			t.Errorf("%s: boss %v, tags %v", a.ID, found, tags)
		}
	}
}

func TestSeveralHitsTakeOnce(t *testing.T) {
	r, p := thief(t, 80)
	wear(r, -2)
	r.Hero.Chains[1].Skill.Stages[0].Effects = []Effect{{Do: doDamage, Amount: 4, Hits: 3}}
	press(r, 1, false)
	if p.Card == nil || r.Hero.Deeds.Counts[stolenKey] != 1 {
		t.Errorf("card %v, %d taken", p.Card, r.Hero.Deeds.Counts[stolenKey])
	}
}

func TestInterruptingBeforeTheGoldTakesIt(t *testing.T) {
	r, p := thief(t, 20)
	m := r.Enemy.Bar.Move
	wear(r, -2)
	r.Hero.Chains[1].Skill.Stages[0].Effects = []Effect{{Do: doInterrupt}}
	press(r, 1, false)
	if p.Card != m {
		t.Errorf("card %v", p.Card)
	}
}

func TestTheCardGoesWithTheRun(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Seen = append(g.Profile.Seen, billDropOpening.Key)
	card := func(r *Run) *Pinch { return pinchOf(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}) }
	a := Areas[0]
	a.Words, a.Hails = nil, nil
	g.startRun(a)
	r := g.Screen.(*Run)
	card(r).Card = &Move{}
	r.next()
	if card(r).Card == nil {
		t.Error("the next foe takes it away")
	}
	g.startRun(a) // after a defeat
	if card(g.Screen.(*Run)).Card != nil {
		t.Error("it stays after the run")
	}
}

func TestTheRepossessorTakes(t *testing.T) {
	for _, c := range []struct {
		name           string
		card           bool
		energy, shield int
		want           Takes
	}{
		{"the card", true, 5, 5, TakesCard},
		{"energy", false, 5, 5, TakesEnergy},
		{"the shield", false, 0, 5, TakesShield},
		{"a spoon", false, 0, 0, TakesSpoon},
	} {
		r, x := ring[*Repossessor](t, newRepossessor)
		p := newPinch().(*Pinch)
		with(r, p)
		r.Enemy.Halt = time.Minute // his hits would break the shield before he takes it
		letPass(r, bowsEvery-time.Second)
		if x.Bow != 0 {
			t.Fatal("he bows too early")
		}
		if c.card {
			p.Card = &Move{}
		}
		r.Hero.Energy = c.energy
		if c.shield > 0 {
			r.Hero.give(Shield, c.shield, &r.Hero)
		}
		letPass(r, time.Second+frame)
		if x.Wants != c.want || x.Bow == 0 {
			t.Fatalf("%s: he bows to %v", c.name, x.Wants)
		}
		letPass(r, BowsFor-4*frame)
		energy, shield := r.Hero.Energy, r.Hero.Has(Shield)
		letPass(r, 6*frame)
		lost := map[Takes]bool{
			TakesCard:   p.Card == nil && r.Hero.Energy >= energy,
			TakesEnergy: r.Hero.Energy == energy-takesMost && r.Hero.Has(Shield) > 0,
			TakesShield: shield > 0 && r.Hero.Has(Shield) == 0,
			TakesSpoon:  x.Spoons == 1,
		}
		if !lost[c.want] {
			t.Errorf("%s: energy %d, shield %d, spoons %d", c.name, r.Hero.Energy, r.Hero.Has(Shield), x.Spoons)
		}
	}
}

func TestACostlyHitMakesHimLetGo(t *testing.T) {
	r, x := ring[*Repossessor](t, newRepossessor)
	letPass(r, bowsEvery+frame)
	wear(r, -2, 1)
	billBasics(r)
	press(r, 2, false)
	if x.Bow == 0 {
		t.Fatal("something cheap makes him let go")
	}
	press(r, 1, false)
	energy := r.Hero.Energy
	if letPass(r, BowsFor+frame); x.Wants != TakesNothing || r.Hero.Energy < energy {
		t.Errorf("he takes it anyway: %v", x.Wants)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if letPass(r, frame); !x.Hat {
		t.Error("no hat")
	}
}

func TestUncleCaratShines(t *testing.T) {
	r, x := ring[*UncleCarat](t, newUncleCarat)
	wear(r, -2, 1)
	billBasics(r)
	if x.Points != 0 || !x.Shines() {
		t.Fatal("the basic attack counts")
	}
	hit := func(i int) int {
		hp := r.Enemy.HP
		r.Hero.Energy = MaxEnergy
		press(r, i, false)
		return hp - r.Enemy.HP
	}
	shiny := hit(1) // two points
	hit(2)
	if x.Points != 3 || x.Dull != 0 {
		t.Fatalf("%d points", x.Points)
	}
	hit(2)
	if x.Dull != Pause(DullFor) || r.Hero.edge(foeForce, heroForce) != dullMore {
		t.Fatalf("he is not dull: %v", x.Dull)
	}
	if dull := hit(1); dull <= shiny*3/2 {
		t.Errorf("%d damage dull, %d shining", dull, shiny)
	}
	if letPass(r, DullFor+frame); x.Dull != 0 || x.Polish == 0 {
		t.Fatal("he does not polish")
	}
	billBasics(r)
	if x.Dull != 0 {
		t.Error("the basic attack stops the polishing")
	}
	if hit(2); x.Dull != Pause(DullFor) {
		t.Error("a hit does not make him dull again")
	}
	letPass(r, DullFor+PolishFor+2*frame)
	if !x.Shines() {
		t.Error("he does not shine again")
	}
}

func TestPriceTags(t *testing.T) {
	r, x := ring[*PriceTags](t, newPriceTags)
	wear(r, 1, -2, 1, 1)
	if letPass(r, tagFirst-2*frame); x.Tag != 0 {
		t.Fatal("too early")
	}
	r.Hero.Energy = MaxEnergy
	if letPass(r, 4*frame); x.Tag != 2 {
		t.Fatalf("the tag is on %d, only 2 costs energy", x.Tag)
	}
	if n := r.Hero.Price(r.Hero.Chains[2].Next()); n != -3 {
		t.Errorf("it costs %d", -n)
	}
	billBasics(r)
	press(r, 1, false)
	if x.Tag != 2 {
		t.Fatal("something else takes the tag off")
	}
	r.Hero.Energy = 5
	press(r, 2, false)
	if x.Tag != 0 || r.Hero.Energy != 5-3+tagGives || r.Hero.Chains[2].Extra != 0 || r.Hero.Deeds.Counts[taggedKey] != 1 {
		t.Errorf("tag %d, energy %d", x.Tag, r.Hero.Energy)
	}
	letPass(r, tagEvery)
	if x.Tag != 2 {
		t.Fatal("no next one")
	}
	if letPass(r, TagStays+frame); x.Tag != 0 || r.Hero.Chains[2].Extra != 0 {
		t.Error("it stays too long")
	}
}

func TestATagWaitsForTheLoadingSkill(t *testing.T) {
	r, x := ring[*PriceTags](t, newPriceTags)
	wear(r, -2, 1, 1, 1)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Rng: r.game.rng}
	m := r.Hero.Chains[1].Next()
	r.Hero.Bar.Move = m
	b.Dt = tagFirst
	if x.Pass(b); x.Tag != 0 {
		t.Fatal("it hangs on a loading skill")
	}
	r.Hero.Bar.Move = nil
	b.Dt = tagEvery
	x.Pass(b)
	r.Hero.Bar.Move = m
	b.Dt = TagStays + time.Second
	if x.Pass(b); x.Tag != 1 {
		t.Error("it falls off a loading skill")
	}
	r.Hero.Bar.Move, b.Dt = nil, frame
	if x.Pass(b); x.Tag != 0 {
		t.Error("it stays")
	}
}

func TestNoTagWithoutACostlySkill(t *testing.T) {
	r, x := ring[*PriceTags](t, newPriceTags)
	wear(r, 1, 1, 1, 1)
	if letPass(r, tagFirst+tagEvery+frame); x.Tag != 0 {
		t.Errorf("a tag on %d", x.Tag)
	}
}

func TestTheNextFoeHasNoTagYet(t *testing.T) {
	r, x := ring[*PriceTags](t, newPriceTags)
	wear(r, -2, 1, 1, 1)
	letPass(r, tagFirst+frame)
	x.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if x.Tag != 0 || r.Hero.Chains[1].Extra != 0 {
		t.Error("the tag stays")
	}
}

func TestTheLongArm(t *testing.T) {
	r, x := ring[*LongArm](t, newLongArm)
	tags, p := newPriceTags().(*PriceTags), newPinch().(*Pinch)
	with(r, tags)
	with(r, p)
	wear(r, -2)
	x.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}) // it has 9999 HP here
	full := r.Enemy.MaxHP
	huge := func() {
		r.Hero.Chains[1].Skill.Stages[0].Effects[0].Amount = 99999
		r.Hero.Energy = MaxEnergy
		press(r, 1, false)
		r.Hero.Chains[1].Skill.Stages[0].Effects[0].Amount = 4
	}
	billBasics(r)
	if x.Part != 1 || x.Jolts != 0 || tags.Off {
		t.Fatal("the basic attack does something")
	}
	huge()
	if x.Part != 2 || r.Enemy.HP != full*armSecondPart/100 || !tags.Off {
		t.Fatalf("part %d with %d HP", x.Part, r.Enemy.HP)
	}
	r.Enemy.HP = full/2 + 100
	hit := func() {
		r.Hero.Energy = MaxEnergy
		press(r, 1, false)
	}
	billBasics(r)
	if hit(); x.Jolts != 0 {
		t.Error("one hit is enough")
	}
	if hit(); x.Jolts != 1 || x.Still != Pause(JoltStops) {
		t.Errorf("%d jolts", x.Jolts)
	}
	letPass(r, JoltStops+frame)
	loading(r, 80)
	if hit(); x.Jolts != 2 || p.Card == nil {
		t.Errorf("%d jolts after a stolen move", x.Jolts)
	}
	if !x.Still.Pass(0) || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("it should stand and not be faster yet")
	}
	huge()
	if x.Part != 3 || r.Enemy.HP != full*armLastPart/100 || r.Enemy.edge(foeSpeed, heroSpeed) != armFaster {
		t.Fatalf("part %d with %d HP", x.Part, r.Enemy.HP)
	}
	huge()
	if r.Enemy.HP != 0 {
		t.Errorf("%d HP are left", r.Enemy.HP)
	}
}
