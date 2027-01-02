package core

import (
	"testing"
	"time"
)

// One case for every status: hero gives it, time passes, the numbers tell.
func TestStatusesThatTick(t *testing.T) {
	for _, tt := range []struct {
		status  Status
		amount  int
		after   time.Duration
		foeLost int
		left    int
	}{
		{Poison, 2, 2 * time.Second, 8, 2},
		{Poison, 2, 6 * time.Second, 20, 0},
		{Burn, 3, 2 * time.Second, 6, 3},
		{Burn, 3, 5 * time.Second, 12, 0},
		{Bleed, 3, 2 * time.Second, 4, 1},
		{Bleed, 3, 5 * time.Second, 6, 0},
		{Ally, 2, 4 * time.Second, 16, 2},
		{Ally, 2, 11 * time.Second, 40, 0},
	} {
		hero, foe := duel(0)
		hero.land(hero.with(moves(give(tt.status, tt.amount))), foe, false)
		pass(hero, foe, tt.after)
		who := foe
		if tt.status.Buff() {
			who = hero
		}
		if lost, left := 1000-foe.HP, who.Has(tt.status); lost != tt.foeLost || left != tt.left {
			t.Errorf("%v %d after %v: %d HP lost, %d left; want %d, %d", tt.status, tt.amount, tt.after, lost, left, tt.foeLost, tt.left)
		}
	}
}

func TestRegenHeals(t *testing.T) {
	hero, foe := duel(0)
	hero.land(hero.with(moves(give(Regen, 3))), foe, false)
	pass(hero, foe, 5*time.Second)
	if hero.HP != 56 {
		t.Errorf("HP = %d, want 56", hero.HP)
	}
}

func TestStatusesStackUpToTheirLimit(t *testing.T) {
	for s := noStatus + 1; s < statusCount; s++ {
		f := &Fighter{Power: 100}
		for range 50 {
			f.give(s, 1, f)
		}
		want := statusRules[s].most
		if statusRules[s].clock == timed {
			want = 1 // the longer time counts, it does not add up
		}
		if got := f.Has(s); got != want {
			t.Errorf("%v after 50 times 1 = %d, want %d", s, got, want)
		}
		f.drop(s)
		f.give(s, 99, f)
		if got := f.Has(s); got != statusRules[s].most {
			t.Errorf("%v after 99 at once = %d, want %d", s, got, statusRules[s].most)
		}
	}
}

func TestSharedStacksStartOver(t *testing.T) {
	f, foe := duel(0)
	f.give(Burn, 1, f)
	pass(f, foe, 3*time.Second)
	f.give(Burn, 1, f)
	pass(f, foe, 3*time.Second)
	if f.Has(Burn) != 2 {
		t.Errorf("burn = %d, new fire should keep the old one alive", f.Has(Burn))
	}
}

func TestSlowAndHasteChangeTheBar(t *testing.T) {
	for _, tt := range []struct {
		name string
		give []Status
		want time.Duration
	}{
		{"slow", []Status{Slow}, 240 * time.Millisecond},
		{"haste", []Status{Haste}, 390 * time.Millisecond},
		{"both", []Status{Slow, Haste}, 312 * time.Millisecond},
	} {
		hero, foe := duel(0)
		for _, s := range tt.give {
			hero.give(s, 2, foe)
		}
		hero.press(attack, foe)
		pass(hero, foe, 300*time.Millisecond)
		if hero.Bar.Charged != tt.want {
			t.Errorf("%s: charged %v in 300ms, want %v", tt.name, hero.Bar.Charged, tt.want)
		}
	}
}

func TestStatusesThatChangeDamage(t *testing.T) {
	for _, tt := range []struct {
		name string
		hero map[Status]int
		foe  map[Status]int
		want int
	}{
		{"plain", nil, nil, 20},
		{"weak", map[Status]int{Weak: 3}, nil, 14},
		{"rage", map[Status]int{Rage: 5}, nil, 26},
		{"veil", map[Status]int{Veil: 1}, nil, 30},
		{"cracked", nil, map[Status]int{Cracked: 4}, 24},
		{"rage and cracked add up", map[Status]int{Rage: 5}, map[Status]int{Cracked: 4}, 30},
		{"shield", nil, map[Status]int{Shield: 15}, 5},
		{"decoy", nil, map[Status]int{Decoy: 1}, 0},
		{"blind", map[Status]int{Blind: 1}, nil, 0},
	} {
		hero, foe := duel(0)
		for s, n := range tt.hero {
			hero.give(s, n, foe)
		}
		for s, n := range tt.foe {
			foe.give(s, n, hero)
		}
		i := hero.with(moves(hit(20)))
		hero.land(i, foe, false)
		if got := 1000 - foe.HP; got != tt.want {
			t.Errorf("%s: %d damage, want %d", tt.name, got, tt.want)
		}
		if hero.Last.Missed != (tt.name == "blind" || tt.name == "decoy") {
			t.Errorf("%s: missed = %v", tt.name, hero.Last.Missed)
		}
		if tt.name == "shield" && hero.Last.Blocked != 15 {
			t.Errorf("blocked = %d, want 15", hero.Last.Blocked)
		}
		if hero.Has(Veil)+hero.Has(Blind)+foe.Has(Decoy)+foe.Has(Shield) > 0 {
			t.Errorf("%s was not used up", tt.name)
		}
	}
}

func TestExtraDamageHasALimit(t *testing.T) {
	hero, foe := duel(0)
	hero.give(Rage, 5, hero)
	s := moves(hit(10))
	s.Passive = &Passive{Trigger: onAlways, Effects: []Effect{{Do: doModify, Stat: statDamage, Amount: 500}}}
	hero.land(hero.with(s), foe, false)
	if got := 1000 - foe.HP; got != 20 {
		t.Errorf("damage = %d, want twice as much and no more", got)
	}
}

func TestMissedMoveStillHelpsItsUser(t *testing.T) {
	hero, foe := duel(3)
	hero.give(Blind, 1, foe)
	s := moves(hit(10))
	s.Stages[0].Energy = -2
	s.Stages[0].Effects = append(s.Stages[0].Effects, Effect{Do: doHeal, Amount: 5}, give(Burn, 2), give(Rage, 1))
	hero.land(hero.with(s), foe, false)
	if foe.HP != 1000 || foe.Has(Burn) != 0 {
		t.Error("a missed move reached the foe")
	}
	if hero.HP != 55 || hero.Has(Rage) != 1 || hero.Energy != 1 {
		t.Errorf("HP %d, rage %d, energy %d; want 55, 1, 1", hero.HP, hero.Has(Rage), hero.Energy)
	}
}

func TestBlindWaitsForAMoveThatAims(t *testing.T) {
	hero, foe := duel(0)
	hero.give(Blind, 1, foe)
	hero.land(hero.with(moves(give(Rage, 1))), foe, false)
	if hero.Has(Blind) == 0 || hero.Last.Missed {
		t.Error("shouting cannot miss")
	}
}

func TestShieldLetsTicksThrough(t *testing.T) {
	hero, foe := duel(0)
	foe.give(Shield, 20, foe)
	foe.give(Bleed, 2, hero)
	pass(hero, foe, time.Second)
	if foe.HP != 998 || foe.Has(Shield) != 20 {
		t.Errorf("HP %d, shield %d; want 998 and 20", foe.HP, foe.Has(Shield))
	}
	pass(hero, foe, 4*time.Second)
	if foe.Has(Shield) != 0 {
		t.Error("the shield did not run out")
	}
}

func TestThornsAndHexHurtTheAttacker(t *testing.T) {
	hero, foe := duel(0)
	foe.give(Thorns, 5, foe)
	hero.give(Hex, 2, foe)
	i := hero.with(moves(hit(1)))
	hero.land(i, foe, false)
	if hero.HP != 50-3-6 || hero.Has(Hex) != 1 {
		t.Errorf("HP %d, hex %d; want 41 and 1", hero.HP, hero.Has(Hex))
	}
	hero.land(hero.with(moves(give(Rage, 1))), foe, false) // hits nobody, but is a move
	if hero.HP != 41-6 || hero.Has(Hex) != 0 {
		t.Errorf("HP %d, hex %d; want 35 and 0", hero.HP, hero.Has(Hex))
	}
}

func TestStatusesEndOnlyWithTheLastFight(t *testing.T) {
	f := &Fighter{HP: 10, MaxHP: 10, Power: 100}
	for s := noStatus + 1; s < statusCount; s++ {
		f.give(s, 1, f)
	}
	f.rest()
	for s := noStatus + 1; s < statusCount; s++ {
		if f.Has(s) == 0 {
			t.Errorf("%v ends with one foe", s)
		}
	}
	f.calm()
	for s := noStatus + 1; s < statusCount; s++ {
		if f.Has(s) != 0 {
			t.Errorf("%v goes on after the fight", s)
		}
	}
}

// The burn of a weak enemy adds up instead of being rounded away.
func TestBurnOfTheWeakAddsUp(t *testing.T) {
	hero, foe := newHero(defaultLoadout), newHero(defaultLoadout)
	foe.Power = 30
	hero.give(Burn, 1, &foe)
	for range 605 { // a little more than ten seconds
		hero.states[Burn].left = time.Second
		hero.suffer(frame, &foe)
	}
	if lost := hero.MaxHP - hero.HP; lost != 3 {
		t.Errorf("ten ticks of 0.3 took %d HP, want 3", lost)
	}
}
