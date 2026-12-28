package core

import (
	"testing"
	"time"
)

// The basic attack goes on by itself. So whatever a rule wants or forbids, it must not do it
// for the player.

// untouched returns a fight of an area in which nobody falls.
func untouched(g *Game, a Area) *Run {
	r := started(g, a)
	r.Hero.MaxHP, r.Hero.HP, r.Enemy.MaxHP, r.Enemy.HP = 9999, 9999, 9999, 9999
	return r
}

func TestTheBasicAttackIsNoDeed(t *testing.T) {
	r := untouched(atMarrowBay(), bayAreas[1])
	hero, foe := &r.Hero, &r.Enemy.Fighter
	big := *SkillByID("basic_blade")
	hero.Chains[0] = Chain{Skill: &big, Stage: len(big.Stages) - 1}
	if !hero.Chains[0].Next().Big {
		t.Fatal("the last stage is small")
	}
	if hero.land(0, foe, false); hero.Deeds.Landed+hero.Deeds.Big+hero.Deeds.Loud != 0 || hero.Last.Damage == 0 {
		t.Errorf("%+v", hero.Deeds)
	}
	hero.Chains[0].Stage = len(big.Stages) - 1
	if hero.land(0, foe, true); hero.Deeds.Landed != 1 || hero.Deeds.Big != 1 || hero.Deeds.Loud != 2 {
		t.Errorf("finished perfectly: %+v", hero.Deeds)
	}
}

func TestTheFloorLeavesTheBasicAttackAlone(t *testing.T) {
	r := untouched(atMarrowBay(), bayAreas[1])
	hero, foe := &r.Hero, &r.Enemy.Fighter
	hero.Stamps = &Stamps{Active: []Stamp{{Rule: NoRepeats, Left: time.Hour, lasts: time.Hour}, {Rule: SmallSteps, Left: time.Hour, lasts: time.Hour}}}
	for range 4 {
		if hero.land(0, foe, false); hero.Last.Share != 100 {
			t.Errorf("%s hits for %d%%", hero.Last.Move.Name, hero.Last.Share)
		}
	}
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 10}}})
	for n, want := range []int{100, 50} {
		hero.land(0, foe, false)
		if repeats := hero.wouldRepeat(shoes); repeats != (n == 1) {
			t.Errorf("use %d of a skill repeats: %v", n+1, repeats)
		}
		if strike(r, shoes, false); hero.Last.Share != want {
			t.Errorf("use %d hits for %d%%, want %d%%", n+1, hero.Last.Share, want)
		}
	}
}

// Whoever holds back can leave the seventh move to the foe.
func TestTheHerdCanBeAvoided(t *testing.T) {
	r := untouched(inTheDepot(), depotAreas[1])
	r.Enemy.house(frame, &r.Hero, r.game.rng)
	for range HerdRuns - 1 {
		strike(r, shoes, false)
	}
	for range 3 {
		strike(r, 0, false)
	}
	r.Enemy.house(frame, &r.Hero, r.game.rng)
	if h := r.Enemy.Herd; h.Count != HerdRuns-1 || h.Runs != 0 {
		t.Errorf("%+v", *h)
	}
}

func TestTheTowerCatchesOnlySkills(t *testing.T) {
	_, r := inYesterday(t, "noon")
	r.Hero.Tireless = true
	s := r.Enemy.Sand
	if s == nil {
		t.Fatal("no sand")
	}
	s.HP, s.Whole = 50, 50
	hp := r.Enemy.HP
	if strike(r, 0, false); s.HP != 50 || r.Enemy.HP == hp {
		t.Errorf("tower at %d, he lost %d", s.HP, hp-r.Enemy.HP)
	}
	if strike(r, shoes, false); s.HP == 50 {
		t.Error("a skill goes past the tower")
	}
}

func TestTheEchoHearsOnlySkills(t *testing.T) {
	r := listening(t)
	strike(r, 0, false)
	if n := len(r.Enemy.Ears.Held); n != 0 {
		t.Errorf("%d answers", n)
	}
	if strike(r, 0, true); len(r.Enemy.Ears.Held) != 1 {
		t.Error("a perfect is not heard")
	}
}

// Which skill comes next is a decision, so what waits for one is still there after the basic
// attack, also when the player finishes it.
func TestTheBasicAttackWastesNoFollowUp(t *testing.T) {
	for _, c := range []struct {
		on    string
		early bool
		kept  bool
	}{{byHeal, false, true}, {byHit, false, true}, {byHit, true, true}, {byAny, true, true}, {byAuto, false, false}} {
		r := untouched(atMarrowBay(), bayAreas[1])
		hero, foe := &r.Hero, &r.Enemy.Fighter
		striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 1}}, Follow: &Follow{On: c.on, Effects: []Effect{{Do: doHeal, Amount: 5}}}})
		strike(r, shoes, false)
		hero.goOn(foe)
		hero.Bar.Charged = hero.Bar.Time
		slot := 2 // hits
		if c.on == byHeal {
			slot = 1
		}
		if waits := hero.Follows(slot, foe) != nil; waits != c.kept {
			t.Errorf("%s: the next skill would get it: %v", c.on, waits)
		}
		if hero.land(0, foe, c.early); hero.Waiting != nil != c.kept {
			t.Errorf("%s: still there: %v", c.on, hero.Waiting != nil)
		}
	}
}
