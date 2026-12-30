package core

import (
	"fmt"
	"slices"
	"testing"
	"time"
)

// struck gives the first button a skill that costs energy, does 40 damage and more if given.
func struck(r *Run, more ...Effect) int {
	s := &Skill{ID: "chalked", Name: "Chalked", Stages: []Move{{Name: "Chalked", Time: time.Second, Energy: -10,
		Effects: append([]Effect{{Do: doDamage, Amount: 40}}, more...), Skill: r.Hero.Chains[1].Skill}}}
	s.link()
	r.Hero.Chains[1].Skill = s
	return 1
}

// swingAt lets the Gong stand so far in his swing.
func swingAt(r *Run, d time.Duration) {
	r.Enemy.Bar.start(&gongSkills[0].Stages[0], swingTakes)
	r.Enemy.Bar.Charged = d
}

// chalkHit lands skill i and returns what it did.
func chalkHit(r *Run, i int) int {
	r.Hero.Energy, r.Hero.Chains[i].Cooldown = MaxEnergy, 0
	hp := r.Enemy.HP
	press(r, i, false)
	return hp - r.Enemy.HP
}

func TestTheCrossMakesHitsWeakerOrStronger(t *testing.T) {
	r, c := ring[*Chalkmark](t, newChalkmark)
	i := struck(r)
	swingAt(r, 0)
	usual := chalkHit(r, i)
	if c.Cross != 1 || c.Change != 0 || r.Hero.Deeds.Counts[strongerKey] != 0 {
		t.Errorf("the first hit leaves %+v", *c)
	}
	if n := chalkHit(r, i); n != usual*(100-sameLess)/100 || c.Change != -sameLess {
		t.Errorf("the same part does %d of %d", n, usual)
	}
	swingAt(r, 2500*time.Millisecond)
	if n := chalkHit(r, i); n != usual*(100+otherMore)/100 || c.Cross != 3 || c.Change != otherMore {
		t.Errorf("another part does %d of %d, cross in %d", n, usual, c.Cross)
	}
	if n := r.Hero.Deeds.Counts[strongerKey]; n != 1 {
		t.Errorf("%d stronger hits are counted", n)
	}
}

func TestAHitOnTheLineCountsForTheLaterPart(t *testing.T) {
	for part, at := range []time.Duration{0, swingTakes / 3, 2 * swingTakes / 3} {
		r, c := ring[*Chalkmark](t, newChalkmark)
		i := struck(r)
		swingAt(r, at)
		if chalkHit(r, i); c.Cross != part+1 {
			t.Errorf("at %v the cross is in part %d", at, c.Cross)
		}
	}
}

func TestTheBasicAttackDrawsNoCross(t *testing.T) {
	r, c := ring[*Chalkmark](t, newChalkmark)
	swingAt(r, 0)
	chalkHit(r, 0)
	press(r, 0, true)
	if c.Cross != 0 || len(r.Enemy.said) != 0 {
		t.Errorf("the basic attack leaves %+v and %q", *c, r.Enemy.said)
	}
	c.Cross = 1
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	for _, early := range []bool{false, true} {
		if n := c.Weigh(b, Blow{Move: &Move{}, Early: early, Damage: 40}); n != 40 {
			t.Errorf("the basic attack does %d of 40", n)
		}
	}
}

func TestABrokenSwingGoesBackToTheFirstPart(t *testing.T) {
	r, c := ring[*Chalkmark](t, newChalkmark)
	plain := struck(r)
	swingAt(r, 0)
	usual := chalkHit(r, plain)
	swingAt(r, 2500*time.Millisecond)
	// The broken swing counts for the part in which it was, for the damage as for the cross.
	i := struck(r, Effect{Do: doInterrupt})
	if n := chalkHit(r, i); r.Enemy.Bar.Move != nil || n != usual*(100+otherMore)/100 || c.Cross != 3 {
		t.Errorf("the breaking hit does %d of %d, cross in %d", n, usual, c.Cross)
	}
	r.Enemy.wait, r.Enemy.Interrupted = time.Hour, 0
	if letPass(r, 2*frame); c.Part != 1 || c.Cross != 3 {
		t.Errorf("part %d with the cross in %d after the break", c.Part, c.Cross)
	}
}

func TestAHealingSkillDrawsACross(t *testing.T) {
	r, c := ring[*Chalkmark](t, newChalkmark)
	i := struck(r)
	r.Hero.Chains[i].Skill.Stages[0].Effects = []Effect{{Do: doHeal, Amount: 10}}
	swingAt(r, 1500*time.Millisecond)
	if n := chalkHit(r, i); n != 0 || c.Cross != 2 {
		t.Errorf("it does %d damage, cross in %d", n, c.Cross)
	}
	swingAt(r, 0)
	if chalkHit(r, i); c.Cross != 1 || r.Hero.Deeds.Counts[strongerKey] != 0 {
		t.Errorf("cross in %d with %d stronger hits", c.Cross, r.Hero.Deeds.Counts[strongerKey])
	}
}

func TestTwoMovesAtOnceSeeEachOther(t *testing.T) {
	r, c := ring[*Chalkmark](t, newChalkmark)
	i := struck(r)
	swingAt(r, 0)
	usual := chalkHit(r, i)
	c.Cross = 0
	hp := r.Enemy.HP
	strike(r, i, false)
	strike(r, i, false)
	r.Enemy.feel(&r.Hero)
	if n := hp - r.Enemy.HP; n != usual+usual*(100-sameLess)/100 {
		t.Errorf("two at once do %d of %d each", n, usual)
	}
}

func TestAPerfectFinishParriesTheSwing(t *testing.T) {
	r, c := ring[*Chalkmark](t, newChalkmark)
	i := struck(r)
	swingAt(r, 2*time.Second)
	coming := r.Enemy.foresee(&r.Hero)
	r.Hero.Energy = MaxEnergy
	press(r, i, true)
	if !r.Enemy.Parried || r.Enemy.foresee(&r.Hero) >= coming || c.Cross != 3 {
		t.Errorf("parried %v, %d of %d coming, cross in %d", r.Enemy.Parried, r.Enemy.foresee(&r.Hero), coming, c.Cross)
	}
}

func TestTheGongSaysWhichFightThisIs(t *testing.T) {
	r, _ := ring[*Chalkmark](t, newChalkmark)
	r.Enemy.Fought = 1234567
	i := struck(r)
	chalkHit(r, i)
	chalkHit(r, i)
	if want := fmt.Sprintf(textFightNumber, "1,234,567"); r.Twist.Text != want {
		t.Errorf("he says %q", r.Twist.Text)
	}
	r.Twist = Twist{}
	if again := (&Bout{Foe: &r.Enemy}).Once(fightNumberKey, "again"); again || r.Twist.Text != "" {
		t.Error("only his first fight is the first one that is his")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, 2*frame)
	letPass(r, 2*frame)
	if !slices.Equal(r.Enemy.said, []string{textStrikeThere}) {
		t.Errorf("he says %q at half of his HP", r.Enemy.said)
	}
	if withCommas(7) != "7" || withCommas(1000) != "1,000" || withCommas(123456) != "123,456" {
		t.Error("the commas are wrong")
	}
}

func TestTheGongHasHisRule(t *testing.T) {
	i := slices.IndexFunc(Areas, func(a Area) bool { return a.ID == "ringroom" })
	r := started(NewGame(Options{Store: &memStore{}}), Areas[i])
	if !slices.ContainsFunc(r.Enemy.Tricks, func(t Trick) bool { _, ok := t.(*Chalkmark); return ok }) ||
		r.Enemy.Chains[0].Skill != gongSkills[0] || r.Enemy.Fought == 0 {
		t.Errorf("%v with %s", r.Enemy.Tricks, r.Enemy.Chains[0].Skill.Name)
	}
}

func TestTheGongKeepsHisRuleInTheRush(t *testing.T) {
	i := slices.IndexFunc(Areas, func(a Area) bool { return a.ID == "ringroom" })
	r, _ := ring[*Chalkmark](t, newChalkmark)
	r.Area = Areas[i]
	_, e := new(Rush).foe(r)
	if !slices.ContainsFunc(e.Tricks, func(t Trick) bool { c, ok := t.(*Chalkmark); return ok && c.Cross == 0 }) {
		t.Errorf("only %v", e.Tricks)
	}
}

// Before that the two do not know that he can talk.
func TestNobodyQuotesTheGongBeforeHeHasSpoken(t *testing.T) {
	i := slices.IndexFunc(gongEvenings, func(l lineOfDay) bool { return l.Key == "act32_good_night" })
	p := &Profile{LostInARow: 1, Trips: map[string]int{"ringroom": 1}}
	if gongEvenings[i].When(p) {
		t.Error("Riva quotes him after a run that has ended before his fight")
	}
	at := slices.IndexFunc(Areas, func(a Area) bool { return a.ID == "ringroom" })
	if p.Seen = append(p.Seen, wordsKey(Areas[at])); !gongEvenings[i].When(p) {
		t.Error("the evening after a lost fight with him is missing")
	}
}
