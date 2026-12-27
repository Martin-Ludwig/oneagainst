package core

import "testing"

// leaving returns a skill that hits for 1 and leaves the follow-up.
func leaving(on string, is *Condition, effects ...Effect) *Skill {
	s := moves(hit(1))
	s.Stages[0].Follow = &Follow{On: on, If: is, Effects: effects, Text: "Test"}
	return s
}

// healing returns a skill for the heal slot that heals 1.
func healing() *Skill {
	s := moves(Effect{Do: doHeal, Amount: 1})
	s.Slot = Heal
	return s
}

func TestFollowUpsWaitForTheirMove(t *testing.T) {
	bleeds := &Condition{Is: isHas, Who: byFoe, Status: Bleed, Min: 1}
	for _, tt := range []struct {
		name  string
		on    string
		is    *Condition
		bleed int
		next  *Skill // the basic attack if nil
		want  bool
	}{
		{"the basic attack is no skill to press", byHit, nil, 0, nil, false},
		{"a hit of a skill", byHit, nil, 0, moves(hit(3)), true},
		{"healing is no hit", byHit, nil, 0, healing(), false},
		{"the basic attack", byAuto, nil, 0, nil, true},
		{"a skill is no basic attack", byAuto, nil, 0, moves(hit(3)), false},
		{"healing", byHeal, nil, 0, healing(), true},
		{"a hit does not heal", byHeal, nil, 0, moves(hit(3)), false},
		{"anything", byAny, nil, 0, healing(), true},
		{"the condition holds", byHit, bleeds, 2, moves(hit(3)), true},
		{"the condition fails", byHit, bleeds, 0, moves(hit(3)), false},
	} {
		t.Run(tt.name, func(t *testing.T) {
			hero, foe := duel(0)
			first, next := hero.with(leaving(tt.on, tt.is, give(Shield, 7))), attack
			if tt.next != nil {
				next = hero.with(tt.next)
			}
			hero.land(first, foe, false)
			if tt.bleed > 0 {
				foe.give(Bleed, tt.bleed, hero)
			}
			if got := hero.Follows(next, foe) != nil; got != tt.want {
				t.Errorf("the button shows %v, want %v", got, tt.want)
			}
			hero.land(next, foe, false)
			if got := hero.Has(Shield) == 7; got != tt.want || (hero.Last.Followed != nil) != tt.want {
				t.Errorf("shield %d, followed %v; want %v", hero.Has(Shield), hero.Last.Followed, tt.want)
			}
			if kept := next == attack && tt.on != byAuto; (hero.Waiting != nil) != kept {
				t.Errorf("still there: %v, want %v", hero.Waiting != nil, kept)
			}
		})
	}
}

// Repeating a skill must not be the best way to use it.
func TestASkillDoesNotFollowItself(t *testing.T) {
	hero, foe := duel(0)
	i, next := hero.with(leaving(byHit, nil, hit(10))), hero.with(moves(hit(5)))
	for range 3 {
		hero.land(i, foe, false)
		if hero.Follows(i, foe) != nil {
			t.Error("the button promises something")
		}
	}
	if got := 1000 - foe.HP; got != 3 {
		t.Errorf("damage %d, want 3", got)
	}
	hero.land(next, foe, false)
	if got := 1000 - foe.HP; got != 3+5+10 {
		t.Errorf("damage %d, want 18: the follow-up is still there, once", got)
	}
}

func TestFollowUpsOutlastAMissButNotTheFight(t *testing.T) {
	hero, foe := duel(0)
	i, next := hero.with(leaving(byHit, nil, hit(10))), hero.with(moves(hit(5)))
	hero.land(i, foe, false)
	hero.give(Blind, 1, foe)
	hero.land(next, foe, false)
	if hero.Waiting == nil || hero.Last.Followed != nil {
		t.Error("a miss should not use it up")
	}
	hero.land(next, foe, false)
	if got := 1000 - foe.HP; got != 1+5+10 {
		t.Errorf("damage %d, want 16", got)
	}

	hero.land(i, foe, false)
	hero.rest()
	if hero.Waiting != nil {
		t.Error("it should end with the fight")
	}
}

// The button already counts the move that the press would finish early.
func TestFollowUpOfTheRunningMove(t *testing.T) {
	hero, foe := duel(0)
	i, next := hero.with(leaving(byHit, nil, hit(10))), hero.with(moves(hit(5)))
	hero.press(i, foe)
	hero.Bar.Charged = hero.Bar.Time / 2
	if hero.Follows(next, foe) != nil {
		t.Error("too early, the running move would be thrown away")
	}
	hero.Bar.Charged = hero.Bar.Time * 95 / 100
	if hero.Follows(next, foe) == nil {
		t.Error("pressing now should show the follow-up")
	}
	hero.press(next, foe)
	pass(hero, foe, blade.Stages[0].Time)
	if hero.Last.Damage != 15 {
		t.Errorf("damage %d, want 15", hero.Last.Damage)
	}
}

func TestFollowUpNeedsAnEarlyFinish(t *testing.T) {
	for _, early := range []bool{false, true} {
		hero, foe := duel(0)
		hero.land(hero.with(leaving(byHit, &Condition{Is: isEarly}, hit(10))), foe, false)
		hero.land(hero.with(moves(hit(5))), foe, early)
		if got := hero.Last.Damage == 15; got != early {
			t.Errorf("early %v: damage %d", early, hero.Last.Damage)
		}
	}
}

// Only the basic attack has a combo. Whoever pays gets one strong move that
// leaves something behind.
func TestPaidSkillsAreSingleMoves(t *testing.T) {
	for _, s := range Skills {
		if s.cost() == 0 {
			continue
		}
		m := &s.Stages[0]
		if len(s.Stages) > 1 {
			t.Errorf("%s costs energy and has a combo", s.ID)
		}
		lasts := m.does(func(e Effect) bool { return e.Do == doApply || e.Do == doInterrupt || e.Do == doSpeedCooldowns })
		if m.Follow == nil && s.Passive == nil && s.Lasting == nil && !lasts {
			t.Errorf("%s leaves nothing behind", s.ID)
		}
	}
}

// A miss leaves nothing and takes nothing away.
func TestAMissKeepsWhatWaits(t *testing.T) {
	first, second := &Move{Follow: &Follow{}}, &Move{Follow: &Follow{}}
	f := Fighter{Waiting: first}
	if f.leave(second, true); f.Waiting != first {
		t.Error("a miss left its follow-up")
	}
	if f.leave(second, false); f.Waiting != second {
		t.Error("a hit did not")
	}
}
