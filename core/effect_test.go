package core

import (
	"testing"
	"time"
)

// doing lands a move with the given effects and bonuses.
func doing(hero, foe *Fighter, early bool, bonus []Bonus, effects ...Effect) {
	s := moves(effects[0])
	s.Stages[0].Effects, s.Stages[0].Bonus = effects, bonus
	hero.land(hero.with(s), foe, early)
}

func TestEffects(t *testing.T) {
	t.Run("damage in several hits", func(t *testing.T) {
		hero, foe := duel(0)
		doing(hero, foe, false, nil, Effect{Do: doDamage, Amount: 7, Hits: 3})
		if len(foe.Hits) != 3 || foe.HP != 1000-21 {
			t.Errorf("%d numbers, HP %d; want 3 and 979", len(foe.Hits), foe.HP)
		}
	})
	t.Run("per stack, then consume", func(t *testing.T) {
		hero, foe := duel(0)
		foe.give(Burn, 4, hero)
		doing(hero, foe, false, nil, // consuming first must not matter
			Effect{Do: doConsume, Status: Burn, Who: byFoe},
			Effect{Do: doDamage, Amount: 4, Per: &Per{Who: byFoe, Status: Burn, Amount: 6}})
		if foe.HP != 1000-28 || foe.Has(Burn) != 0 {
			t.Errorf("HP %d, burn %d; want 972 and 0", foe.HP, foe.Has(Burn))
		}
	})
	t.Run("heal per own stack", func(t *testing.T) {
		hero, foe := duel(0)
		hero.give(Ally, 2, hero)
		doing(hero, foe, false, nil, Effect{Do: doHeal, Amount: 18, Per: &Per{Who: bySelf, Status: Ally, Amount: 7}},
			Effect{Do: doConsume, Status: Ally, Who: bySelf})
		if hero.HP != 82 || hero.Has(Ally) != 0 {
			t.Errorf("HP %d, helpers %d; want 82 and 0", hero.HP, hero.Has(Ally))
		}
	})
	t.Run("cleanse in order", func(t *testing.T) {
		hero, foe := duel(0)
		for _, s := range []Status{Slow, Bleed, Burn} {
			hero.give(s, 2, foe)
		}
		doing(hero, foe, false, nil, Effect{Do: doCleanse, Amount: 2})
		if hero.Has(Burn)+hero.Has(Bleed) != 0 || hero.Has(Slow) == 0 {
			t.Error("burn and bleed should go, slow should stay")
		}
	})
	t.Run("strip", func(t *testing.T) {
		hero, foe := duel(0)
		foe.give(Shield, 9, foe)
		foe.give(Rage, 2, foe)
		doing(hero, foe, false, nil, Effect{Do: doStrip, Amount: 1})
		if foe.Has(Rage) != 0 || foe.Has(Shield) != 9 {
			t.Error("only the rage should go")
		}
	})
	t.Run("energy", func(t *testing.T) {
		hero, foe := duel(1)
		foe.Energy = 2
		doing(hero, foe, false, nil, Effect{Do: doDrainEnergy, Amount: 3}, Effect{Do: doGainEnergy, Amount: 4})
		if hero.Energy != 7 || foe.Energy != 0 {
			t.Errorf("energy %d and %d, want 7 and 0", hero.Energy, foe.Energy)
		}
	})
	t.Run("lose HP but never the last one", func(t *testing.T) {
		hero, foe := duel(0)
		doing(hero, foe, false, nil, Effect{Do: doLoseHP, Amount: 8})
		if hero.HP != 42 {
			t.Errorf("HP = %d, want 42", hero.HP)
		}
		doing(hero, foe, false, nil, Effect{Do: doLoseHP, Amount: 99})
		if hero.HP != 1 {
			t.Errorf("HP = %d, want 1", hero.HP)
		}
	})
	t.Run("speed up other cooldowns", func(t *testing.T) {
		hero, foe := duel(5)
		hero.Chains[kick].Cooldown = 3 * time.Second
		s := moves(Effect{Do: doSpeedCooldowns, Seconds: 2})
		s.Cooldown = 9 * time.Second
		i := hero.with(s)
		hero.land(i, foe, false)
		if hero.Chains[kick].Cooldown != time.Second || hero.Chains[i].Cooldown != 9*time.Second {
			t.Errorf("cooldowns %v and %v, want 1s and 9s", hero.Chains[kick].Cooldown, hero.Chains[i].Cooldown)
		}
	})
}

func TestConditions(t *testing.T) {
	for _, tt := range []struct {
		name  string
		is    Condition
		setup func(hero, foe *Fighter)
	}{
		{"foe has", Condition{Is: isHas, Who: byFoe, Status: Bleed, Min: 2}, func(hero, foe *Fighter) { foe.give(Bleed, 2, hero) }},
		{"self has", Condition{Is: isHas, Who: bySelf, Status: Haste, Min: 1}, func(hero, foe *Fighter) { hero.give(Haste, 1, hero) }},
		{"foe is low", Condition{Is: isHPBelow, Who: byFoe, Percent: 35}, func(hero, foe *Fighter) { foe.HP = 349 }},
		{"foe loads a big move", Condition{Is: isFoeBigMove}, func(hero, foe *Fighter) {
			foe.Chains[attack].Stage = 2
			foe.press(attack, hero)
		}},
		{"energy", Condition{Is: isEnergy, Min: 10}, func(hero, foe *Fighter) { hero.Energy = 10 }},
	} {
		hero, foe := duel(0)
		bonus := []Bonus{{If: tt.is, Effects: []Effect{hit(7)}}}
		doing(hero, foe, false, bonus, hit(10))
		if hero.Last.Damage != 10 {
			t.Errorf("%s: damage %d without it, want 10", tt.name, hero.Last.Damage)
		}
		tt.setup(hero, foe)
		doing(hero, foe, false, bonus, hit(10))
		if hero.Last.Damage != 17 {
			t.Errorf("%s: damage %d, want 17", tt.name, hero.Last.Damage)
		}
	}
	hero, foe := duel(0)
	doing(hero, foe, true, []Bonus{{If: Condition{Is: isEarly}, Effects: []Effect{hit(7)}}}, hit(10))
	if hero.Last.Damage != 17 {
		t.Errorf("early: damage %d, want 17", hero.Last.Damage)
	}
}

// reacting returns a fight in which the hero has a passive that deals 4.
func reacting(trigger string, seconds time.Duration) (hero, foe *Fighter) {
	hero, foe = duel(15)
	s := moves(hit(1))
	s.Passive = &Passive{Trigger: trigger, Seconds: seconds, Effects: []Effect{hit(4)}}
	hero.with(s)
	return hero, foe
}

func TestTriggers(t *testing.T) {
	for _, tt := range []struct {
		trigger string
		cause   func(hero, foe *Fighter)
		want    int // damage in all
	}{
		{onFightStart, func(hero, foe *Fighter) { hero.begin(foe) }, 4},
		{onAutoHit, func(hero, foe *Fighter) { hero.land(attack, foe, false) }, 5 + 4},
		{onAutoHit, func(hero, foe *Fighter) { hero.land(kick, foe, false) }, 3},
		{onEarlyFinish, func(hero, foe *Fighter) { hero.land(kick, foe, true) }, 3 + 4},
		{onHitTaken, func(hero, foe *Fighter) { foe.land(attack, hero, false) }, 4},
		{onInterrupt, func(hero, foe *Fighter) { foe.press(attack, hero); hero.land(kick, foe, false) }, 3 + 4},
		{onInterrupt, func(hero, foe *Fighter) { hero.land(kick, foe, false) }, 3},
		{onLowHP, func(hero, foe *Fighter) { hero.HP = 29; pass(hero, foe, 100*time.Millisecond) }, 4},
	} {
		hero, foe := reacting(tt.trigger, 0)
		tt.cause(hero, foe)
		if got := 1000 - foe.HP; got != tt.want {
			t.Errorf("%s: damage %d, want %d", tt.trigger, got, tt.want)
		}
	}
}

func TestPassivesWaitTheirTime(t *testing.T) {
	hero, foe := reacting(onInterval, 2*time.Second)
	hero.begin(foe)
	pass(hero, foe, 1900*time.Millisecond)
	if foe.HP != 1000 {
		t.Error("the first time should come after the interval")
	}
	pass(hero, foe, 2200*time.Millisecond)
	if foe.HP != 1000-8 {
		t.Errorf("HP = %d after two intervals, want 992", foe.HP)
	}

	hero, foe = reacting(onAutoHit, 2*time.Second)
	hero.land(attack, foe, false)
	hero.land(attack, foe, false)
	if foe.HP != 1000-10-4 {
		t.Errorf("HP = %d, the second hit came too soon for the passive", foe.HP)
	}
}

func TestPassivesThatAlwaysWork(t *testing.T) {
	always := func(stat string, amount int, is *Condition) *Skill {
		s := moves(hit(1))
		s.Passive = &Passive{Trigger: onAlways, If: is, Effects: []Effect{{Do: doModify, Stat: stat, Amount: amount}}}
		return s
	}
	hero, foe := duel(0)
	hero.with(always(statDamage, 10, &Condition{Is: isHas, Who: byFoe, Status: Burn, Min: 1}))
	doing(hero, foe, false, nil, hit(20))
	foe.give(Burn, 1, hero)
	doing(hero, foe, false, nil, hit(20))
	if foe.HP != 1000-20-22 {
		t.Errorf("HP = %d, want 958: 10%% more only against burning foes", foe.HP)
	}

	hero, foe = duel(0)
	hero.with(always(statDamageTaken, -10, nil))
	hero.with(always(statHealing, 15, nil))
	hero.with(always(statGate, 5, nil))
	doing(foe, hero, false, nil, hit(20))
	if hero.HP != 32 {
		t.Errorf("HP = %d, want 32", hero.HP)
	}
	doing(hero, foe, false, nil, Effect{Do: doHeal, Amount: 20})
	if hero.HP != 55 {
		t.Errorf("HP = %d, want 55", hero.HP)
	}
	pass(hero, foe, time.Millisecond)
	if hero.Bar.Threshold() != earlyFinishAt-5 {
		t.Errorf("gate at %d, want %d", hero.Bar.Threshold(), earlyFinishAt-5)
	}
}

// What a passive does must not set off others, or two fighters could go on
// hitting each other for ever.
func TestPassivesDoNotAnswerEachOther(t *testing.T) {
	hero, foe := reacting(onHitTaken, 0)
	s := moves(hit(1))
	s.Passive = &Passive{Trigger: onHitTaken, Effects: []Effect{hit(4)}}
	foe.with(s)
	foe.land(attack, hero, false)
	if foe.HP != 1000-4 || hero.HP != 50-5 {
		t.Errorf("HP %d and %d, want 996 and 45", foe.HP, hero.HP)
	}
}

func TestInterruptedFighterIsSteadyForAWhile(t *testing.T) {
	hero, foe := duel(0)
	foe.press(attack, hero)
	hero.land(kick, foe, false)
	if foe.Bar.Move != nil || hero.Last.Resisted {
		t.Fatal("the first kick should interrupt")
	}
	foe.press(attack, hero)
	hero.land(kick, foe, false)
	if foe.Bar.Move == nil || !hero.Last.Resisted {
		t.Error("the second kick came too soon and should be resisted")
	}
	pass(hero, foe, steadyTime)
	foe.press(attack, hero)
	hero.land(kick, foe, false)
	if foe.Bar.Move != nil {
		t.Error("after a while it should work again")
	}
}

func TestAnswersToABigMove(t *testing.T) {
	hero, foe := duel(9)
	guard := hero.with(SkillByID("basic_guard"))
	smoke := hero.with(SkillByID("shadow_smoke")) // takes half a second
	if hero.Answers(kick, foe) {
		t.Error("nothing to answer yet")
	}
	foe.Chains[attack].Stage = 2
	foe.press(attack, hero)
	for _, i := range []int{kick, guard, smoke} {
		if !hero.Answers(i, foe) {
			t.Errorf("%s should help", hero.Chains[i].Skill.Name)
		}
	}
	if hero.Answers(attack, foe) {
		t.Error("the blade does not help")
	}
	foe.advance(500*time.Millisecond, hero)
	if hero.Answers(smoke, foe) || !hero.Answers(kick, foe) {
		t.Error("only what is fast enough helps")
	}
	foe.steady = time.Second
	if hero.Answers(kick, foe) {
		t.Error("a steady foe cannot be kicked out of its move")
	}
}

func TestNumbersOfOneMomentComeOneByOne(t *testing.T) {
	hero, foe := duel(0)
	doing(hero, foe, false, nil, hit(3), hit(4))
	if len(foe.Hits) != 2 || foe.Hits[1].Nth != 1 || foe.Hits[1].Age != -hitsApart {
		t.Errorf("hits = %+v, want the second a little later", foe.Hits)
	}
}
