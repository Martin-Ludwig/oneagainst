package core

import (
	"testing"
	"time"
)

// The order of the skills in the default loadout.
const (
	attack = iota
	blood
	poison
	kick
)

// blade and the others are the skills of the default loadout.
var blade, bloodSkill, poisonSkill = SkillByID("basic_blade"), SkillByID("basic_blood"), SkillByID("basic_poison")

// duel returns a hero with the default loadout and a foe who does nothing.
func duel(energy int) (hero, foe *Fighter) {
	hero = &Fighter{HP: 50, MaxHP: 100, Power: 100, Energy: energy, Chains: equip(defaultLoadout[:])}
	return hero, &Fighter{HP: 1000, MaxHP: 1000, Power: 100, Chains: equip([]string{"basic_blade"})}
}

// pass lets time go by for both.
func pass(hero, foe *Fighter, d time.Duration) {
	const step = time.Millisecond
	for ; d > 0; d -= step {
		hero.advance(step, foe)
		foe.advance(step, hero)
	}
}

// use presses skill i and waits until the bar is full.
func use(hero, foe *Fighter, i int) {
	hero.press(i, foe)
	pass(hero, foe, hero.Chains[i].Next().Time)
}

func TestChainRunsToTheFinisherAndStartsOver(t *testing.T) {
	hero, foe := duel(0)
	for _, want := range []string{"Strike", "Stab", "Final Blow", "Strike"} {
		if got := hero.Chains[attack].Next().Name; got != want {
			t.Fatalf("next move = %q, want %q", got, want)
		}
		use(hero, foe, attack)
	}
	if hero.Energy != 6 || foe.HP != 1000-27 || hero.Bar.Counter != 4 {
		t.Errorf("energy %d, foe HP %d, counter %d; want 6, 973, 4", hero.Energy, foe.HP, hero.Bar.Counter)
	}
}

func TestChainRunsOut(t *testing.T) {
	hero, foe := duel(0)
	use(hero, foe, attack)
	pass(hero, foe, chainWindow-time.Millisecond)
	if hero.Chains[attack].Stage != 1 {
		t.Fatal("the chain closed too early")
	}

	// Charging the next move stops the clock, throwing it away does not reset it.
	hero.press(attack, foe)
	pass(hero, foe, 400*time.Millisecond)
	if hero.Chains[attack].Stage != 1 {
		t.Fatal("the chain closed while its next move was charging")
	}
	hero.press(poison, foe) // costs too much, ignored
	hero.Energy = 5
	hero.press(poison, foe)
	pass(hero, foe, time.Millisecond)
	if hero.Chains[attack].Stage != 0 {
		t.Error("the chain should have run out")
	}
}

func TestEnergyIsPaidOnEffect(t *testing.T) {
	hero, foe := duel(5)
	hero.press(poison, foe)
	pass(hero, foe, 100*time.Millisecond)
	if hero.Energy != 5 {
		t.Errorf("energy = %d while charging, want 5", hero.Energy)
	}
	hero.press(attack, foe) // too early, throws the poison away
	if hero.Energy != 5 || foe.Has(Poison) != 0 || hero.Chains[poison].Stage != 0 {
		t.Errorf("energy %d, poison %d, stage %d after an abort; want 5, 0, 0",
			hero.Energy, foe.Has(Poison), hero.Chains[poison].Stage)
	}
}

func TestMissingEnergyIgnoresThePress(t *testing.T) {
	hero, foe := duel(1)
	hero.Bar.Counter = 3
	hero.press(attack, foe)
	pass(hero, foe, 100*time.Millisecond)
	hero.press(poison, foe)
	if hero.Bar.Move != &blade.Stages[0] || hero.Bar.Charged != 100*time.Millisecond || hero.Bar.Counter != 3 {
		t.Error("the running move should go on untouched")
	}
	if hero.Chains[poison].Refused == 0 {
		t.Error("the button should show the missing energy")
	}
}

func TestEarlyFinishCountsTheRunningMove(t *testing.T) {
	t.Run("gain", func(t *testing.T) {
		hero, foe := duel(1)
		hero.press(attack, foe)
		pass(hero, foe, 450*time.Millisecond)
		hero.press(poison, foe) // needs 2, the strike brings the second
		if hero.Bar.Move != &poisonSkill.Stages[0] || hero.Energy != 2 {
			t.Errorf("move %v, energy %d; want poison and 2", hero.Bar.Move, hero.Energy)
		}
	})
	t.Run("cost", func(t *testing.T) {
		hero, foe := duel(4)
		hero.press(poison, foe)
		pass(hero, foe, 600*time.Millisecond)
		hero.press(poison, foe) // the cloud needs 3, only 2 are left
		if hero.Bar.Move != &poisonSkill.Stages[0] || foe.Has(Poison) != 0 {
			t.Error("the press should be ignored")
		}
	})
}

func TestPoisonAndBleeding(t *testing.T) {
	hero, foe := duel(15)
	use(hero, foe, poison)
	pass(hero, foe, 6*time.Second)
	if want := 1000 - 10; foe.HP != want || foe.Has(Poison) != 0 {
		t.Errorf("after poison: HP %d, stacks %d; want %d, 0", foe.HP, foe.Has(Poison), want)
	}

	foe.HP = 1000
	use(hero, foe, blood)
	pass(hero, foe, 4*time.Second)
	if want := 1000 - 6 - 6; foe.HP != want || foe.Has(Bleed) > 0 {
		t.Errorf("after bleeding: HP %d, bleeding %v; want %d, false", foe.HP, foe.Has(Bleed) > 0, want)
	}
}

func TestBloodlettingHitsPoisonedHarder(t *testing.T) {
	for _, tt := range []struct{ stacks, want int }{{0, 10}, {1, 15}} {
		hero, foe := duel(5)
		foe.give(Poison, tt.stacks, hero)
		hero.Chains[blood].Stage = 1
		hero.land(blood, foe, false)
		if got := 1000 - foe.HP; got != tt.want {
			t.Errorf("%d stacks: damage = %d, want %d", tt.stacks, got, tt.want)
		}
	}
}

func TestLifeDrainHeals(t *testing.T) {
	hero, foe := duel(5)
	hero.Chains[blood].Stage = 2
	hero.land(blood, foe, false)
	if hero.HP != 64 || foe.HP != 986 {
		t.Errorf("HP %d and %d, want 64 and 986", hero.HP, foe.HP)
	}
}

// The first combo of the manual must stay possible: open the poison chain,
// earn the energy back with a full attack chain, then burst the poison.
func TestFirstCombo(t *testing.T) {
	plague := &poisonSkill.Stages[2]
	hero, foe := duel(startEnergy)
	const reaction = 150 * time.Millisecond
	for _, i := range []int{poison, poison, attack, attack, attack} {
		use(hero, foe, i)
		pass(hero, foe, reaction)
	}
	if hero.Energy != 5 || hero.Chains[poison].Next() != plague {
		t.Fatalf("energy %d, next %q; want 5 and Plague", hero.Energy, hero.Chains[poison].Next().Name)
	}
	use(hero, foe, poison)
	if h := foe.Hits[len(foe.Hits)-1]; h.HP != -3*14 {
		t.Errorf("last hit = %d, want %d", h.HP, -3*14)
	}
}

func TestPowerScalesAllDamage(t *testing.T) {
	hero, foe := duel(5)
	hero.Power = 40
	hero.Chains[attack].Stage = 2
	hero.land(attack, foe, false) // 12 * 0.4 = 4.8
	hero.land(poison, foe, false)
	pass(hero, foe, time.Second) // 2 * 0.4 = 0.8
	if got := 1000 - foe.HP; got != 6 {
		t.Errorf("damage = %d, want 5 and 1", got)
	}
}

func TestKickInterrupts(t *testing.T) {
	hero, foe := duel(5)
	hero.press(attack, foe)
	foe.press(attack, hero)
	foe.Bar.Counter = 4
	pass(hero, foe, 100*time.Millisecond)
	hero.press(kick, foe)
	if foe.Bar.Move != nil || foe.Bar.Counter != 0 || foe.Interrupted == 0 {
		t.Errorf("move %v, counter %d; want the foe interrupted", foe.Bar.Move, foe.Bar.Counter)
	}
	if hero.Bar.Charged != 100*time.Millisecond || hero.Bar.Counter != 0 {
		t.Error("the own bar should not notice the kick")
	}

	foe.press(attack, hero)
	hero.press(kick, foe) // on cooldown
	if foe.Bar.Move == nil || foe.HP != 1000-3 {
		t.Error("the kick worked again during its cooldown")
	}
}

func TestNormalHitsDoNotInterrupt(t *testing.T) {
	hero, foe := duel(5)
	foe.press(attack, hero)
	hero.Chains[attack].Stage = 2
	hero.land(attack, foe, false)
	if foe.Bar.Move == nil {
		t.Error("a normal hit broke the move of the foe")
	}
}

func TestTrainingAutoRepeats(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.AutoAttack = true
	tap(t, g, textTraining)
	wait(g, 1200*time.Millisecond)
	tr := g.Screen.(*Training)
	if tr.Hero.Bar.Counter != 2 || tr.Dummy.HP != dummyHP-10 {
		t.Errorf("counter %d, dummy HP %d; want 2 and %d", tr.Hero.Bar.Counter, tr.Dummy.HP, dummyHP-10)
	}
}

func TestTrainingByTapAndBySkillKey(t *testing.T) {
	g := NewGame(Options{})
	tap(t, g, textTraining)
	tr := g.Screen.(*Training)
	tap(t, g, "Poison")
	wait(g, time.Second)
	if tr.Dummy.Has(Poison) != 1 || tr.Hero.Energy != startEnergy-2 {
		t.Fatalf("poison %d, energy %d; want 1, %d", tr.Dummy.Has(Poison), tr.Hero.Energy, startEnergy-2)
	}
	g.Update(Input{Skill: poison + 1}, frame)
	if m := tr.Hero.Bar.Move; m == nil || m.Name != "Poison Cloud" {
		t.Errorf("move = %v, want the poison cloud", m)
	}
}

func TestLostMovesAreRemembered(t *testing.T) {
	hero, foe := newHero(defaultLoadout), newHero(defaultLoadout)
	hero.press(0, &foe)
	hero.advance(250*time.Millisecond, &foe)
	hero.press(poison, &foe) // much too early
	if l := hero.Lost; l.Move != &blade.Stages[0] || l.Progress != 0.5 {
		t.Errorf("lost = %+v, want half a strike", l)
	}

	foe.press(kick, &hero)
	if l := hero.Lost; l.Move != &poisonSkill.Stages[0] || !l.Broken {
		t.Errorf("lost = %+v, want the interrupted poison", l)
	}
	foe.press(kick, &hero)
	if foe.Chains[kick].Refused == 0 {
		t.Error("the instant skill was not refused on cooldown")
	}
}
