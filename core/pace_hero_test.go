package core

import (
	"testing"
	"time"
)

func TestTheTextsSayWhatThePlayerDoes(t *testing.T) {
	for text, want := range map[string]string{
		"Heal 14, then 2 HP each second for 6 seconds.":       "Heal 28, then 2 HP each second for 12 seconds.",
		"Shield 16, or 26 with 2 energy against a big move.":  "Shield 32, or 52 with 2 energy against a big move.",
		"Grows 1 second of Thorns every 4 seconds.":           "Grows 2 seconds of Thorns every 8 seconds.",
		"Hit for 14 and add 3 Burn.":                          "Hit for 28 and add 3 Burn.",
		"A hit adds 2 more Burn.":                             "A hit adds 2 more Burn.",
		"Hit for 20, or for 44 if the foe is below 35% HP.":   "Hit for 40, or for 88 if the foe is below 35% HP.",
		"Hit for 16 and 1 more for each point of Shield.":     "Hit for 32 and 1 more for each point of Shield.",
		"A basic attack gives 2 more energy.":                 "A basic attack gives 2 more energy.",
		"Hit for 15 and 14 more for each Helper, who leaves.": "Hit for 30 and 28 more for each Helper, who leaves.",
	} {
		if got := heroic(text); got != want {
			t.Errorf("%q becomes %q", text, got)
		}
	}
}

func TestTheHeroIsSlowAndStrong(t *testing.T) {
	hero, foe := newHero(defaultLoadout), newHero(defaultLoadout)
	foe.Pace, foe.Might = 0, 0
	foe.HP, foe.MaxHP = 1000, 1000
	m := hero.Chains[0].Next()
	if hero.press(1, &foe); hero.Bar.Time != 2*hero.Chains[1].Next().Time {
		t.Errorf("a skill loads %v", hero.Bar.Time)
	}
	if hero.land(0, &foe, false); hero.Last.Damage != 2*m.Effects[0].Amount {
		t.Errorf("the first strike does %d", hero.Last.Damage)
	}
	if hero.land(3, &foe, false); hero.Chains[3].Cooldown != 2*hero.Chains[3].Skill.Cooldown || hero.Has(Shield) != 32 {
		t.Errorf("Guard rests %v and gives %d", hero.Chains[3].Cooldown, hero.Has(Shield))
	}
	if foe.give(Slow, 2, &hero); foe.states[Slow].left != 4*time.Second {
		t.Errorf("slow for %v", foe.states[Slow].left)
	}
	if hero.give(Slow, 2, &foe); hero.states[Slow].left != 2*time.Second {
		t.Errorf("the foe slows for %v", hero.states[Slow].left)
	}
}
