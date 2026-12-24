package core

import (
	"math/rand/v2"
	"time"
)

// Enemy is a fighter that acts on its own.
type Enemy struct {
	Fighter
	pause time.Duration // between two moves
	wait  time.Duration // until the next one
	shy   int           // the chain that was interrupted, -1 for none
}

// newEnemy returns an enemy of the given kind as it appears on a stage.
func newEnemy(k EnemyKind, stage int) Enemy {
	up := stage - 1
	hp := k.HP + up*enemyHPPerStage
	e := Enemy{
		Fighter: Fighter{
			Name: k.Name, HP: hp, MaxHP: hp,
			Power: k.Power + up*enemyPowerPerStage, Energy: startEnergy,
		},
		pause: k.Pause, wait: k.Pause, shy: -1,
	}
	for _, s := range k.Skills {
		e.Chains = append(e.Chains, Chain{Skill: s})
	}
	return e
}

// act starts the next move after a pause. An interrupted enemy is dazed for a
// moment and leaves that chain alone until it has closed.
func (e *Enemy) act(dt time.Duration, hero *Fighter, rng *rand.Rand) {
	if e.Interrupted > 0 {
		e.shy, e.wait = e.charging, e.pause
		return
	}
	if e.Bar.Move != nil {
		return
	}
	e.wait -= dt
	if e.wait > 0 {
		return
	}
	e.press(e.choose(rng), hero)
	e.wait = e.pause
}

// choose picks the next skill. An enemy goes on with an open chain and starts
// one only with the energy for all of it, so that the hero can see the
// finisher coming.
func (e *Enemy) choose(rng *rand.Rand) int {
	if e.shy >= 0 && e.Chains[e.shy].Stage == 0 {
		e.shy = -1
	}
	var ready []int
	for i, c := range e.Chains {
		if i == e.shy {
			continue
		}
		if c.Stage > 0 && e.CanPress(i) {
			return i
		}
		if i > 0 && c.Stage == 0 && e.Energy >= c.Skill.cost() {
			ready = append(ready, i)
		}
	}
	if len(ready) == 0 {
		return 0
	}
	return ready[rng.IntN(len(ready))]
}
