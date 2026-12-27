package core

import (
	"math/rand/v2"
	"slices"
	"testing"
	"time"
)

// fightBack lets e act against a hero who stands still and returns the names
// of its moves in the order they took effect.
func fightBack(e *Enemy, hero *Fighter, d time.Duration) []string {
	rng := rand.New(rand.NewPCG(1, 2))
	var names []string
	for ; d > 0; d -= frame {
		before := e.Bar.Counter
		e.act(frame, hero, rng)
		e.advance(frame, hero)
		if e.Bar.Counter > before {
			names = append(names, e.Last.Move.Name)
		}
	}
	return names
}

var spitter = EnemyKind{Name: "Spider", HP: 100, Power: 40, Pause: 200 * time.Millisecond, Skills: []string{"basic_blade", "basic_poison"}}

func TestEnemySavesUpForASkill(t *testing.T) {
	hero := newHero(defaultLoadout)
	e := newEnemy(spitter, 1, false)
	e.Energy = 0
	got := fightBack(&e, &hero, 6*time.Second)
	want := []string{"Strike", "Snap", "Final Blow", "Poison", "Strike"}
	if len(got) < len(want) || !slices.Equal(got[:len(want)], want) {
		t.Errorf("moves = %v, want %v first", got, want)
	}
}

func TestInterruptedEnemyGivesUpTheSkill(t *testing.T) {
	hero := newHero(defaultLoadout)
	e := newEnemy(spitter, 1, false)
	e.Energy = 10
	for e.Bar.Move != &poisonSkill.Stages[0] {
		fightBack(&e, &hero, frame)
	}
	hero.press(hero.chain("basic_kick"), &e.Fighter)
	if got := fightBack(&e, &hero, interruptedShown); len(got) > 0 {
		t.Errorf("moves while dazed = %v, want none", got)
	}
	if got := fightBack(&e, &hero, 2*time.Second); len(got) == 0 || got[0] != "Strike" {
		t.Errorf("moves after the daze = %v, want the attack first", got)
	}
	if e.Energy < 5 {
		t.Errorf("energy = %d, the interrupted poison should not be paid", e.Energy)
	}
}

func TestEnemyGrowsStrongerInOvertime(t *testing.T) {
	hero := newHero(defaultLoadout)
	hero.HP, hero.MaxHP = 10000, 10000
	e := newEnemy(spitter, 1, false)
	fightBack(&e, &hero, overtimeAfter-time.Second)
	if e.Power != spitter.Power*enemyPower/100 || e.Overtime != 0 {
		t.Errorf("power = %d before the overtime", e.Power)
	}
	fightBack(&e, &hero, overtimeEvery+2*time.Second)
	if e.Power != 52 || e.Overtime != 2 { // 40, 46, 52
		t.Errorf("power %d, overtime %d; want 52 and 2", e.Power, e.Overtime)
	}
}
