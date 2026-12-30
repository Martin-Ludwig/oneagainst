package core

import (
	"slices"
	"testing"
)

// saleFight is the fight with a boss of the act, with all its rules. Nobody can lose it by
// accident.
func saleFight[T Trick](t *testing.T, a Area) (*Run, T) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(T); ok {
			x.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
			return r, x
		}
	}
	t.Fatal("the fight does not have the rule")
	return nil, *new(T)
}

// basicAlone lands the basic attack, also with a perfect finish.
func basicAlone(r *Run) {
	press(r, 0, false)
	press(r, 0, true)
}

func TestRealCaratShinesUntilTwoTagsAreUsed(t *testing.T) {
	r, c := saleFight[*RealCarat](t, saleAreas[0])
	var p *PriceTags
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*PriceTags); ok {
			p = x
		}
	}
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	costly := r.Hero.chain("basic_heavy")
	for range 6 {
		basicAlone(r)
	}
	if !c.Shines() || c.Tags != 0 {
		t.Error("the basic attack dulls him")
	}
	for range 4 {
		press(r, costly, true)
	}
	if !c.Shines() || c.Tags != 0 {
		t.Error("pressed hits alone dull him")
	}
	m := Blow{Move: r.Hero.Chains[costly].Next(), Pressed: true, Damage: 100}
	if d := c.Weigh(b, m); d != 67 {
		t.Errorf("a costly skill does %d", d)
	}
	letPass(r, caratTags-2*frame)
	if p.Tag != 0 {
		t.Error("the first tag comes too early")
	}
	if letPass(r, 4*frame); p.Tag == 0 {
		t.Fatal("no tag after 5 seconds")
	}
	for n := range 2 {
		p.Tag = costly
		press(r, costly, false)
		if n == 0 && (c.Tags != 1 || !c.Shines()) {
			t.Error("one tag")
		}
	}
	if c.Shines() || c.Edges().Taken != 25 || c.Weigh(b, m) != 100 {
		t.Errorf("he is not dull: %+v", c)
	}
	if letPass(r, CaratDull+frame); !c.Shines() {
		t.Error("he stays dull")
	}
}

func TestRealCaratStumblesOnce(t *testing.T) {
	r, c := saleFight[*RealCarat](t, saleAreas[0])
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, frame)
	if c.Stumble == 0 || r.Twist.Text != textDanceStep {
		t.Fatalf("no dance step: %q", r.Twist.Text)
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), r.Enemy.Chains[0].Next().Time)
	if letPass(r, CaratStumble/2); r.Enemy.Bar.Charged != 0 {
		t.Error("his bar goes on")
	}
	if letPass(r, CaratStumble); c.Stumble != 0 || r.Enemy.Bar.Charged == 0 && r.Enemy.Bar.Counter == 0 {
		t.Error("he does not get up")
	}
}

func TestExactChangeGivesBack(t *testing.T) {
	r, x := saleFight[*ExactChange](t, saleAreas[1])
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	r.Enemy.HP = 5000
	x.Feel(b, Blow{Move: r.Hero.Chains[0].Next(), Damage: 120})
	if r.Enemy.HP != 5010 {
		t.Errorf("120 give back %d", r.Enemy.HP-5000)
	}
	press(r, r.Hero.chain("basic_heavy"), false)
	hp := r.Enemy.HP
	x.Feel(b, Blow{Move: r.Hero.Chains[0].Next(), Damage: 120})
	if r.Enemy.HP != hp {
		t.Error("it heals right after a costly hit")
	}
	letPass(r, ChangeDry+frame)
	hp = r.Enemy.HP
	x.Feel(b, Blow{Move: r.Hero.Chains[0].Next(), Damage: 120})
	if r.Enemy.HP != hp+10 {
		t.Error("it stays dry")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if letPass(r, frame); !slices.Contains(r.Enemy.said, textTwoBack) {
		t.Error("nothing about the two back")
	}
}

func TestExactChangeHasTwoBars(t *testing.T) {
	r, x := saleFight[*ExactChange](t, saleAreas[1])
	if r.Enemy.edge(foeSpeed, heroSpeed) != -changeSlower || r.Hero.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("the left one is not slower")
	}
	hp := r.Hero.HP
	if letPass(r, changeOffset-2*frame); x.Charged != 0 {
		t.Error("the right one is not behind")
	}
	bigs := []bool{}
	for range 3 {
		bigs = append(bigs, x.BigNext())
		smalls := x.Smalls
		for x.Smalls == smalls {
			letPass(r, frame)
		}
	}
	if bigs[0] || bigs[1] || !bigs[2] || r.Hero.HP >= hp {
		t.Errorf("%v, %d HP lost", bigs, hp-r.Hero.HP)
	}
}

// A big move of both at once hits twice. Interrupting and stealing reach only the left one.
func TestOnlyTheLeftTowerIsStopped(t *testing.T) {
	r, x := saleFight[*ExactChange](t, saleAreas[1])
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	big := r.Enemy.Chains[1].Next()
	x.rest, x.Smalls = 0, changeSmalls
	x.Charged = big.Time - 1
	r.Enemy.Bar.start(big, big.Time)
	r.Enemy.Bar.Charged = big.Time - 1
	r.Enemy.charging = 1
	hp := r.Hero.HP
	letPass(r, frame)
	if x.Smalls != 0 || r.Enemy.Bar.Move != nil || hp-r.Hero.HP < 2*int(22*r.Enemy.factor(&r.Hero)) {
		t.Errorf("lost %d HP", hp-r.Hero.HP)
	}
	x.rest, x.Charged = 0, big.Time/4
	r.Enemy.Bar.start(big, big.Time)
	if !r.Enemy.interrupted() || r.Enemy.Bar.Move != nil || x.Charged != big.Time/4 {
		t.Error("an interrupt reaches the right one")
	}
	b.Empty()
	if x.Charged != big.Time/4 {
		t.Error("stealing reaches the right one")
	}
	x.pulled(b)
	r.Enemy.Bar.start(big, big.Time)
	if letPass(r, ChangeFalls-frame); x.Charged != big.Time/4 || r.Enemy.Bar.Charged != 0 {
		t.Errorf("a bar goes on: %v, %v", x.Charged, r.Enemy.Bar.Charged)
	}
	if letPass(r, 4*frame); x.Charged == big.Time/4 {
		t.Error("they stay down")
	}
}

func TestGrandmotherTakesAndGivesBack(t *testing.T) {
	r, g := saleFight[*Grandmother](t, saleFinale)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	big := Blow{Move: r.Enemy.Chains[1].Next(), Theirs: true}
	costly := r.Hero.chain("basic_heavy")
	g.Struck(b, big)
	if len(g.Held) != 0 {
		t.Error("she takes what is not there")
	}
	r.Hero.give(Haste, 20, &r.Hero)
	letPass(r, frame)
	r.Hero.give(Rage, 20, &r.Hero)
	letPass(r, frame)
	g.Struck(b, Blow{Move: r.Enemy.Chains[0].Next(), Theirs: true})
	if len(g.Held) != 0 {
		t.Error("a small move takes")
	}
	parried := big
	parried.Parried = true
	if g.Struck(b, parried); len(g.Held) != 0 {
		t.Error("a parried move takes")
	}
	g.Struck(b, big)
	if r.Hero.Has(Rage) != 0 || r.Hero.Has(Haste) == 0 || r.Enemy.Has(Rage) == 0 {
		t.Fatal("she does not take the youngest")
	}
	basicAlone(r)
	if len(g.Held) != 1 {
		t.Error("the basic attack gets it back")
	}
	press(r, costly, false)
	if r.Hero.Has(Rage) == 0 || r.Enemy.Has(Rage) != 0 || len(g.Held) != 0 {
		t.Error("a costly hit does not get it back")
	}
}

func TestWhatRunsOutWithHerIsGone(t *testing.T) {
	r, g := saleFight[*Grandmother](t, saleFinale)
	r.Hero.give(Haste, 2, &r.Hero)
	g.Struck(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, Blow{Move: r.Enemy.Chains[1].Next(), Theirs: true})
	letPass(r, 10*r.Hero.takes(2e9)/2)
	press(r, r.Hero.chain("basic_heavy"), false)
	if len(g.Held) != 0 || r.Hero.Has(Haste) != 0 || r.Enemy.Has(Haste) != 0 {
		t.Errorf("it is not gone: %v", g.Held)
	}
}

func TestGiftsForGrandmother(t *testing.T) {
	r, g := saleFight[*Grandmother](t, saleFinale)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	costly := r.Hero.chain("basic_heavy")
	basicAlone(r)
	if g.Gifts != 0 {
		t.Fatal("a gift too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP * 7 / 10
	b.Harm(9999)
	letPass(r, frame)
	if g.Part != 2 || g.Gifts != 1 || g.Writing == 0 || g.Edges().Taken != 25 || r.Enemy.HP != r.Enemy.MaxHP*magpieSecond/100 {
		t.Fatalf("no first gift: %+v at %d", g, r.Enemy.HP)
	}
	g.pulled(b)
	g.pulled(b)
	if !g.Waiting {
		t.Error("no gift waits")
	}
	letPass(r, MagpieWrites)
	if g.Waiting || g.Writing == 0 {
		t.Error("the waiting one is not written")
	}
	if letPass(r, MagpieWrites+frame); g.Writing != 0 {
		t.Error("more than one has waited")
	}
	n := g.Gifts
	basicAlone(r)
	press(r, costly, false)
	if g.Gifts != n {
		t.Error("one hit brings a gift")
	}
	if press(r, costly, false); g.Gifts != n+1 {
		t.Error("two hits bring none")
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), r.Enemy.Chains[0].Next().Time)
	if letPass(r, MagpieWrites/2); r.Enemy.Bar.Charged != 0 {
		t.Error("her bar goes on while she writes")
	}
	// The last third begins while she writes.
	r.Enemy.says("Fenna: One more line.")
	r.Enemy.says("Fenna: And another one.")
	b.Harm(9999)
	letPass(r, frame)
	if len(r.Enemy.saying) != 0 {
		t.Error("they go on talking in the last third")
	}
	e := g.Edges()
	if g.Part != 3 || g.Writing == 0 || e.Taken != 25 || e.FoeSpeed != 20 || e.FoeForce != -20 || !r.Enemy.Alive() {
		t.Fatalf("%+v %+v", g, e)
	}
	if letPass(r, MagpieWrites); g.Writing != 0 || g.Edges().Taken != 0 {
		t.Error("she goes on writing")
	}
	b.Harm(9999)
	if r.Enemy.Alive() {
		t.Error("she cannot be beaten")
	}
}
