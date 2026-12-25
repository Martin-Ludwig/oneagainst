package core

import "time"

// The finale of a world is a single fight against a rival who has the same
// skills as the hero. Its area belongs to no set of the skill data: there is
// nothing to find in it, so scouts have no task there.

// firstLight is the roof above the city at dawn.
var firstLight = Area{
	Set: &Set{
		ID: "dawn", Name: "First Light", Place: "First Light", Color: "#FFC46B", Spark: "#FFF1CF",
		Boss: EnemyKind{ID: "another", Name: "Another", HP: rivalHP, Power: rivalPower, Pause: rivalPause},
	},
	Stages: 1, Gold: 8, Mirror: true,
	Challenges: []Challenge{
		{bossKey, Goal{"Face Another", (*Run).won}},
		{"perfects", perfectsInARow(10)},
		{"noheal", winWithoutHealing()},
		{"time", winWithin(20 * time.Second)},
		{"healthy", winHealthy(80)},
	},
}

const (
	rivalHP    = 110                    // a boss has bossHP percent of it
	rivalPower = 43                     // it reaches 50 only after 30 s; from there on even the smallest ticks hurt
	rivalPause = 500 * time.Millisecond // long enough for slow players to answer
)

// opponent is the kind of the foe that waits on the stage of the run.
func (r *Run) opponent() EnemyKind {
	if r.Stage < r.Area.Stages {
		return r.Area.Enemies[r.game.rng.IntN(len(r.Area.Enemies))]
	}
	boss := r.Area.Boss
	if r.Area.Mirror {
		// Only the skills: gems and the traits of the equipment are what the
		// hero has ahead of the rival.
		boss.Skills = nil
		for _, c := range r.Hero.Chains {
			boss.Skills = append(boss.Skills, c.Skill.ID)
		}
	}
	return boss
}
