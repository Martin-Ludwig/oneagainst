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

func TestEnemySavesUpForAChain(t *testing.T) {
	hero := newHero()
	e := newEnemy(EnemyKind{"Spider", 100, 40, 200 * time.Millisecond, withPoison}, 1)
	got := fightBack(&e, &hero, 6*time.Second)
	want := []string{"Strike", "Stab", "Final Blow", "Poison", "Poison Cloud", "Plague"}
	if len(got) < len(want) || !slices.Equal(got[:len(want)], want) {
		t.Errorf("moves = %v, want %v first", got, want)
	}
}

func TestInterruptedEnemyGivesUpTheChain(t *testing.T) {
	hero := newHero()
	e := newEnemy(EnemyKind{"Spider", 100, 40, 200 * time.Millisecond, withPoison}, 1)
	e.Energy = 10
	for e.Bar.Move != &Plague {
		fightBack(&e, &hero, frame)
	}
	hero.useInstant(&e.Fighter)
	if got := fightBack(&e, &hero, interruptedShown); len(got) > 0 {
		t.Errorf("moves while dazed = %v, want none", got)
	}
	if got := fightBack(&e, &hero, 2*time.Second); len(got) == 0 || got[0] != "Strike" {
		t.Errorf("moves after the daze = %v, want the attack first", got)
	}
	if e.Energy < 5 {
		t.Errorf("energy = %d, the interrupted finisher should not be paid", e.Energy)
	}
}

// player is a simulated player to check the balance with.
type player struct {
	name     string
	reaction time.Duration // before pressing the next skill
	kicks    bool          // breaks the finishers of the enemy
	attacks  bool          // only ever uses the basic attack
}

// choose picks the next skill: heal when low, finish open chains, save up for
// poison against enemies that live long enough.
func (p player) choose(hero, enemy *Fighter) int {
	if p.attacks {
		return attack
	}
	for _, i := range []int{poison, blood} {
		if hero.Chains[i].Stage > 0 && hero.CanPress(i) {
			return i
		}
	}
	switch {
	case hero.HP*10 < hero.MaxHP*7 && hero.Energy >= BloodSkill.cost():
		return blood
	case enemy.HP > 60 && hero.Energy >= PoisonSkill.cost():
		return poison
	}
	return attack
}

// play lets p explore a and returns the run and how long its fights took.
func (p player) play(g *Game, a Area) (*Run, time.Duration) {
	g.startRun(a)
	r := g.Screen.(*Run)
	var idle, reading, fighting time.Duration
	for range 60 * 1200 {
		if r.Outcome != Fighting {
			break
		}
		var in Input
		if r.pause <= 0 {
			fighting += frame
		}
		if r.Hero.Bar.Move == nil {
			idle += frame
		}
		if idle >= p.reaction {
			idle = 0
			in.Skill = p.choose(&r.Hero, &r.Enemy.Fighter) + 1
		}
		if r.Enemy.Bar.Move != nil && r.Enemy.Current().FinisherReady() {
			reading += frame
		} else {
			reading = 0
		}
		if p.kicks && reading >= 400*time.Millisecond && r.Hero.Cooldown == 0 {
			in.Skill = 4
		}
		g.Update(in, frame)
	}
	return r, fighting
}

// The numbers in content.go must keep the first area winnable for everyone
// and make skill matter in the later ones.
func TestBalance(t *testing.T) {
	players := []player{
		{name: "attack only", reaction: 250 * time.Millisecond, attacks: true},
		{name: "slow", reaction: 400 * time.Millisecond},
		{name: "average", reaction: 200 * time.Millisecond},
		{name: "good", reaction: 100 * time.Millisecond, kicks: true},
	}
	for ai, a := range Areas {
		for _, p := range players {
			const runs = 100
			wins, stages := 0, 0
			var fighting time.Duration
			for range runs {
				g := NewGame(Options{})
				g.Profile.Supplies = a.Supplies
				r, d := p.play(g, a)
				if r.Outcome == Won {
					wins++
				}
				stages += r.Stage
				fighting += d
			}
			t.Logf("%-12s %-11s won %3d of %d, %4.1f stages, %4.1f s per fight",
				a.Name, p.name, wins, runs, float64(stages)/runs, fighting.Seconds()/float64(stages))
			if ai == 0 && p.name == "slow" && wins < runs*3/4 {
				t.Errorf("%s: the slow player won only %d of %d", a.Name, wins, runs)
			}
		}
	}
}
