package core

import (
	"slices"
	"testing"
)

// linkedPair is a hero with the move of the skill and a foe that can take it.
func linkedPair(id string) (hero, foe Fighter) {
	hero = newHero(Loadout{"basic_blade", "basic_breather", "basic_heavy", "basic_kick"})
	hero.Chains, hero.Energy, hero.HP = equip([]string{id}), MaxEnergy, 50
	return hero, Fighter{HP: 500, MaxHP: 500, Power: 100}
}

func TestLinkNeedsItsStatus(t *testing.T) {
	hero, foe := linkedPair("wild_croc")
	hero.Chains[0].Skill = hero.Chains[0].Skill.under(someday())
	if hero.Linked(0, &foe) != noStatus {
		t.Error("the link works without Rage")
	}
	hero.land(0, &foe, false)
	plain := hero.Last.Damage
	if hero.Last.Linked != noStatus {
		t.Error("it says that the link helped")
	}

	hero, foe = linkedPair("wild_croc")
	hero.give(Rage, 1, &hero)
	if hero.Linked(0, &foe) != Rage {
		t.Error("the button does not show that Rage helps")
	}
	hero.land(0, &foe, false)
	if hero.Last.Linked != Rage || hero.Last.Damage < plain+10 {
		t.Errorf("with Rage it did %d, without %d", hero.Last.Damage, plain)
	}
}

func TestLinkThatInterruptsIsAnAnswer(t *testing.T) {
	hero, foe := linkedPair("mesmer_fright")
	big := &SkillByID("fire_sunfall").Stages[0]
	foe.Bar.start(big, big.Time)
	if hero.Answers(0, &foe) {
		t.Error("it stops nothing while the foe does not burn")
	}
	foe.give(Burn, 1, &hero)
	if !hero.Answers(0, &foe) {
		t.Error("it stops the move of a burning foe")
	}
	hero.land(0, &foe, false)
	if foe.Bar.Move != nil {
		t.Error("the big move goes on")
	}
}

// An effect that the player has not learned leaves only the link away, and says nothing.
func TestLinkWaitsForItsEffect(t *testing.T) {
	before := knowing(func(string) bool { return false })
	for _, s := range Skills {
		for i := range s.Stages {
			if k := s.Stages[i].Link; k != nil && !before.may(&k.If) && s.under(before).Stages[i].Link != nil {
				t.Errorf("%s shows a link with %s too early", s.ID, k.If.Status)
			}
		}
	}
}

// A link is there to bring two pieces of equipment together, so another piece has to
// have a skill that the player can find for it.
func TestEveryLinkHasAPartner(t *testing.T) {
	l := someday()
	for _, s := range Skills {
		for i := range s.Stages {
			k := s.Stages[i].Link
			if k == nil || !s.ready(l) || !l.may(&k.If) {
				continue
			}
			if !slices.ContainsFunc(Skills, func(o *Skill) bool {
				return o.ready(l) && PieceFor(o) != PieceFor(s) && o.under(l).gives(k.If.Status)
			}) {
				t.Errorf("no other piece brings %s for %s", k.If.Status, s.ID)
			}
		}
	}
}
