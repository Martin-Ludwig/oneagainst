package core

import (
	"slices"
	"testing"
	"time"
)

// wordless is the tale without what is said before the uncle, which would wait for a press.
func wordless() Area {
	a := toldFinale
	a.Words = nil
	return a
}

// planned is the tale itself, right before the first move.
func planned(t *testing.T) (*Run, *Telling) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	g.startRun(wordless())
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*Telling); ok {
			return r, x
		}
	}
	t.Fatal("the plan is not told")
	return nil, nil
}

// onTo lets the fights go by until the one with this number.
func onTo(r *Run, x *Telling, fight int) {
	for x.Fight < fight {
		if !r.Between() {
			r.Enemy.floor, r.Enemy.HP = 0, 0
		}
		r.Update(Input{}, frame)
	}
}

func TestThePlanIsFastAndHard(t *testing.T) {
	r, _ := planned(t)
	if r.Hero.edge(foeSpeed, heroSpeed) != 100 || r.Enemy.edge(foeSpeed, heroSpeed) != 100 {
		t.Error("the bars do not load twice as fast")
	}
	if r.Hero.edge(foeForce, heroForce) != 100 || r.Enemy.edge(foeForce, heroForce) != 0 {
		t.Error("only the heroes hit twice as hard")
	}
}

func TestEveryFightOfThePlanHasItsLines(t *testing.T) {
	r, x := planned(t)
	for fight, lines := range toldAsides {
		onTo(r, x, fight)
		for _, line := range lines {
			if !slices.Contains(r.Enemy.said, line) {
				t.Errorf("fight %d does not say %q", fight, line)
			}
		}
		for range int(2 * TwistShown / frame) {
			if r.Twist.Text == lines[1] {
				break
			}
			r.Hero.Bar.Move = nil
			r.Update(Input{}, frame)
		}
		if r.Twist.Text != lines[1] {
			t.Errorf("fight %d never shows %q", fight, lines[1])
		}
	}
	onTo(r, x, 3)
	if !r.Enemy.Boss || len(r.Enemy.said) != 0 {
		t.Errorf("the uncle comes fourth, and nobody talks over him: %v", r.Enemy.said)
	}
}

func TestTheUncleTripsOverHisRing(t *testing.T) {
	r, x := planned(t)
	onTo(r, x, 3)
	r.Hero.HP = r.Hero.MaxHP
	if letPass(r, frame); x.Fell {
		t.Fatal("he trips too early")
	}
	r.Enemy.hurt(9999, 1)
	if r.Enemy.HP < 1 || !r.Enemy.halved() {
		t.Fatalf("one hit leaves %d of %d HP", r.Enemy.HP, r.Enemy.MaxHP)
	}
	letPass(r, frame)
	if x.Stumble == 0 || !slices.Contains(r.Enemy.said, textThereHeGoes) {
		t.Fatal("he does not trip")
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), 3*time.Second)
	at := r.Enemy.Bar.Charged
	if letPass(r, ToldStumbles-4*frame); r.Enemy.Bar.Charged != at {
		t.Errorf("his bar goes on from %v to %v", at, r.Enemy.Bar.Charged)
	}
	if letPass(r, 8*frame); x.Stumble != 0 || r.Enemy.Bar.Move != nil && r.Enemy.Bar.Charged == at {
		t.Error("he stays down")
	}
	r.Enemy.hurt(9999, 1)
	if letPass(r, 2*frame); r.Enemy.HP > 0 || x.Stumble != 0 {
		t.Error("he cannot be beaten afterwards, or trips twice")
	}
}

func TestTheUncleFallsOnlyOnceHeHasTripped(t *testing.T) {
	r, x := planned(t)
	if r.Enemy.hurt(9999, 1); r.Enemy.HP > 0 || x.Fell {
		t.Error("somebody else trips as well")
	}
}

func TestTheHeroesAreWinningInThePlan(t *testing.T) {
	r, x := planned(t)
	r.Hero.HP = 1
	r.Hero.give(Poison, 5, &r.Enemy.Fighter)
	r.Hero.lose(500, Poison)
	r.Hero.hurt(9999, 3)
	if letPass(r, 5*time.Second); r.Outcome != Fighting || r.Hero.HP < 1 {
		t.Fatalf("the heroes fall with %d HP", r.Hero.HP)
	}
	if !x.Winning || !slices.Contains(r.Enemy.said, TextPlanWinning) {
		t.Error("the Baron does not object")
	}
	onTo(r, x, 1)
	r.Hero.HP = 1
	if letPass(r, frame); slices.Contains(r.Enemy.said, TextPlanWinning) {
		t.Error("he objects twice")
	}
	g := r.game
	r.leave()
	if g.Screen == Screen(r) || g.Profile.Defeats != 0 {
		t.Error("giving up does not lead home, or counts")
	}
}

func TestThePlanCountsForNothing(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	p := &g.Profile
	p.LostInARow, p.Supplies = 2, 3
	was := *p
	g.startRun(wordless())
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	for r.Outcome == Fighting {
		if !r.Between() {
			r.Enemy.floor, r.Enemy.HP = 0, 0
		}
		r.Update(Input{}, frame)
	}
	earned := AchievementReward * len(p.Achievements) // the only thing it may bring
	if p.LostInARow != was.LostInARow || p.Day.Trips != was.Day.Trips || p.Day.Spent != was.Day.Spent || p.Supplies != was.Supplies+earned || p.Trips[toldFinale.ID] != 0 {
		t.Errorf("it counts: %+v", p.Day)
	}
}

func TestTheBasicAttackAloneMovesNothingInThePlan(t *testing.T) {
	r, x := ring[*Telling](t, newTelling)
	was := *x
	for _, early := range []bool{false, true, true} {
		press(r, 0, early)
		r.Enemy.Bar.Move = nil
		letPass(r, frame)
	}
	if *x != was {
		t.Errorf("%+v, then %+v", was, *x)
	}
}

func TestTheUncleInThePlanDoesNotGetAway(t *testing.T) {
	if toldFinale.Won != TextVictory {
		t.Errorf("the result says %q", toldFinale.Won)
	}
}
