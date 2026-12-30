package core

import "testing"

func TestWhatHurtsPassesOn(t *testing.T) {
	r := startMeadow(t, NewGame(Options{}))
	e := &r.Enemy
	e.give(Poison, 3, &r.Hero)
	e.give(Slow, 2, &r.Hero)
	r.nextStage()
	if r.Enemy.Has(Poison) != 0 {
		t.Error("poison left somebody who still stands")
	}

	r.Enemy.give(Poison, 3, &r.Hero)
	r.Enemy.give(Burn, 2, &r.Hero)
	r.Enemy.give(Slow, 2, &r.Hero)
	left := r.Enemy.states[Burn].left
	r.Enemy.HP = 0
	r.nextStage()
	if e := &r.Enemy; e.Has(Poison) != 3 || e.Has(Burn) != 2 || e.states[Burn].left != left || e.Has(Slow) != 0 {
		t.Errorf("%d poison, %d burn and %d slow", e.Has(Poison), e.Has(Burn), e.Has(Slow))
	}
	if !r.game.Profile.has(passesKey) {
		t.Error("nobody said so")
	}

	last := r.Enemy
	last.HP = 0
	r.Enemy = newEnemy(r.Area.Foes()[0], 1, false)
	r.Enemy.Peaceful = true
	if r.passOn(&last); r.Enemy.Has(Poison) != 0 {
		t.Error("the heroes began with somebody peaceful")
	}
}
