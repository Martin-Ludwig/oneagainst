package core

import "testing"

func TestDebuffsLieOnTheGround(t *testing.T) {
	r := startMeadow(t, NewGame(Options{}))
	r.Enemy.give(Poison, 3, &r.Hero)
	r.Enemy.give(Burn, 2, &r.Hero)
	r.Enemy.give(Slow, 2, &r.Hero)
	r.Enemy.give(Shield, 5, &r.Enemy.Fighter)
	left := r.Enemy.states[Burn].left
	r.Enemy.HP = 0
	r.nextStage()
	if e := &r.Enemy; e.Has(Poison) != 3 || e.Has(Burn) != 2 || e.states[Burn].left != left || e.Has(Slow) == 0 || e.Has(Shield) != 0 {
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

// What the heroes have brought about runs for its time, however many foes fall meanwhile.
func TestEffectsGoOnFromFoeToFoe(t *testing.T) {
	r := startMeadow(t, NewGame(Options{}))
	h := &r.Hero
	h.give(Ally, 2, h)
	h.give(Haste, 3, h)
	h.give(Poison, 1, &r.Enemy.Fighter)
	left := h.states[Haste].left
	r.Enemy.HP = 0
	h.rest()
	r.nextStage()
	if h.Has(Ally) != 2 || h.states[Haste].left != left || h.Has(Poison) != 1 {
		t.Errorf("%d helpers, %v of haste, %d poison", h.Has(Ally), h.states[Haste].left, h.Has(Poison))
	}
}
