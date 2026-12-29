package core

import "testing"

// nibsHit lets Nibs land one of her moves and lets her see it. It says how much the heroes have
// lost or got back.
func nibsHit(r *Run, i int) int {
	hp := r.Hero.HP
	r.Enemy.land(i, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
	return hp - r.Hero.HP
}

func nibsRing(t *testing.T) (*Run, *Nibs) {
	t.Helper()
	r, n := ring[*Nibs](t, newNibs)
	r.Enemy.Chains = []Chain{{Skill: nibsSkills[0]}, {Skill: nibsSkills[1]}}
	r.Hero.HP = 5000
	return r, n
}

func TestNibsGivesBackAThird(t *testing.T) {
	r, n := nibsRing(t)
	hp := r.Hero.HP
	r.Enemy.land(1, &r.Hero, false)
	lost := hp - r.Hero.HP
	r.Enemy.feel(&r.Hero)
	if back := r.Hero.HP - (hp - lost); lost < 3 || back != lost/sorryGives || n.Gave != back || n.Since != 0 {
		t.Errorf("lost %d and got %d back", lost, back)
	}
}

func TestNibsGivesNothingForAParriedHit(t *testing.T) {
	r, n := nibsRing(t)
	r.Enemy.Weight, r.Enemy.Parried = 20, true
	hp := r.Hero.HP
	r.Enemy.land(1, &r.Hero, false)
	lost := hp - r.Hero.HP
	r.Enemy.feel(&r.Hero)
	if r.Hero.HP != hp-lost || n.Gave != 0 {
		t.Errorf("lost %d, got %d back", lost, n.Gave)
	}
}

func TestNibsCountsOnlyLostHP(t *testing.T) {
	r, n := nibsRing(t)
	r.Hero.give(Shield, 9999, &r.Hero)
	if lost := nibsHit(r, 1); lost != 0 || n.Gave != 0 {
		t.Errorf("a shield holds all, lost %d and got %d back", lost, n.Gave)
	}
	r, n = nibsRing(t)
	r.Hero.give(Shield, 6, &r.Hero)
	hp := r.Hero.HP
	r.Enemy.land(1, &r.Hero, false)
	lost := hp - r.Hero.HP
	r.Enemy.feel(&r.Hero)
	if n.Gave != lost/sorryGives || r.Enemy.Last.Blocked == 0 {
		t.Errorf("lost %d past the shield, got %d back", lost, n.Gave)
	}
}

func TestNibsApologisesTooLate(t *testing.T) {
	r, n := nibsRing(t)
	r.Hero.HP = 1
	if nibsHit(r, 1); r.Hero.HP != 0 || n.Gave != 0 {
		t.Errorf("%d HP, %d given back", r.Hero.HP, n.Gave)
	}
	if letPass(r, 2*frame); r.Outcome != Lost {
		t.Error("it is not lost")
	}
}

func TestNibsIsStartledAndCalmed(t *testing.T) {
	r, n := nibsRing(t)
	costly, free := r.Hero.chain("basic_heavy"), -1
	for i, c := range r.Hero.Chains {
		if i > 0 && c.Next().Energy >= 0 {
			free = i
		}
	}
	usual := r.Enemy.edge(foeSpeed, heroSpeed)
	if press(r, costly, false); n.Startled != 0 {
		t.Error("an imperfect move startles her")
	}
	press(r, costly, true)
	if r.Enemy.edge(foeSpeed, heroSpeed) != usual+startledSpeed {
		t.Error("she does not load faster")
	}
	letPass(r, StartledFor/2)
	r.Hero.Energy = MaxEnergy
	if press(r, costly, true); n.Startled != Pause(StartledFor) {
		t.Errorf("another one leaves %v", n.Startled)
	}
	if letPass(r, StartledFor-2*frame); n.Startled == 0 {
		t.Error("she is calm too early")
	}
	if letPass(r, 3*frame); r.Enemy.edge(foeSpeed, heroSpeed) != usual {
		t.Error("she stays startled")
	}
	if free < 0 {
		t.Fatal("no free skill")
	}
	press(r, costly, true)
	if press(r, free, false); n.Startled != 0 {
		t.Error("a free skill does not calm her")
	}
}

func TestNibsDoesNotMindTheBasicAttack(t *testing.T) {
	r, n := nibsRing(t)
	press(r, 0, false)
	if press(r, 0, true); n.Startled != 0 || n.Perfects != 0 {
		t.Errorf("startled %v, %d perfects", n.Startled, n.Perfects)
	}
	n.Startled = Pause(StartledFor)
	if press(r, 0, true); n.Startled == 0 {
		t.Error("it calms her")
	}
}

func TestNibsSaysSorryForTheTowel(t *testing.T) {
	r, _ := nibsRing(t)
	if letPass(r, 2*frame); len(r.Enemy.said) != 0 {
		t.Error("too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if letPass(r, 2*frame); len(r.Enemy.said) != 1 || r.Enemy.said[0] != textSorryTowel {
		t.Errorf("she says %v", r.Enemy.said)
	}
}

func TestNibsKeptCalm(t *testing.T) {
	for perfects := range CalmMost + 2 {
		r, _ := nibsRing(t)
		for range perfects {
			r.Hero.Energy = MaxEnergy
			press(r, r.Hero.chain("basic_heavy"), true)
		}
		r.fallen()
		if got := r.Hero.Deeds.Counts[calmKey]; (got == 1) != (perfects <= CalmMost) {
			t.Errorf("%d perfects count %d", perfects, got)
		}
	}
}
