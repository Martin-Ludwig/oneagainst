package core

import "time"

// The finale of a world is a single fight that the story leads to. Its area belongs
// to no set of the skill data: there is nothing to find in it, so scouts have no
// task there. Its foe is not beaten for good but gets away.

// firstLight is the roof above the city at dawn.
var firstLight = Area{
	Set: &Set{
		ID: "dawn", Name: "First Light", Place: "First Light", Color: "#FFC46B", Spark: "#FFF1CF",
		Boss: magpie,
	},
	Parts: 6, Stages: 1, Gold: 8, Duel: true, Teaches: Burn,
	Challenges: []Challenge{
		{bossKey, Goal{"Beat " + magpie.Name, (*Run).won, noStatus}},
		{"perfects", perfectsInARow(10)},
		{"noheal", winWithoutHealing()},
		{"time", winWithin(20 * time.Second)},
		{"healthy", winHealthy(60)},
	},
}

// enter starts a run. Before the first fight of the finale the story goes on, and
// whoever found the parts before there were visits sees those as well.
func (g *Game) enter(a Area) {
	start := func() { g.startRun(a) }
	scenes := g.Profile.introductions()
	if !a.Duel {
		g.tellOnce(scenes, start)
		return
	}
	if !g.Profile.beaten(a.ID) {
		scenes = append(scenes, g.Profile.visits()...)
	}
	g.tellOnce(append(scenes, WorldOf(a).Meeting), start)
}

// opponent is the kind of the foe that waits on the stage of the run.
func (r *Run) opponent() EnemyKind {
	if r.roam != nil {
		return r.roam.foes[r.Stage-1]
	}
	switch n := r.Night; {
	case r.Stage == r.Area.Stages:
	case n == nil:
	case r.Stage == r.Area.Stages/2:
		return n.Champion
	default:
		return n.Foes[r.game.rng.IntN(len(n.Foes))]
	}
	if r.Stage < r.Area.Stages {
		return r.Area.Enemies[r.game.rng.IntN(len(r.Area.Enemies))]
	}
	return r.Area.Boss
}
