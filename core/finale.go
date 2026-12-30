package core

import (
	"fmt"
	"slices"
	"strings"
	"time"
)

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
		{"perfects", perfectsInARow(7)},
		{"noheal", winWithHeals(1)},
		{"time", winWithin(20 * time.Second)},
		{"healthy", winHealthy(70)},
	},
}

// enter starts a run. The first one into an area may begin with its opening. Before the first fight of the finale the story goes on, and
// whoever found the parts before there were visits sees those as well.
func (g *Game) enter(a Area) {
	start := func() { g.startRun(a) }
	scenes := g.Profile.introductions()
	if a.Opening.Key != "" {
		scenes = append(scenes, a.Opening)
	}
	if !a.Duel {
		g.tellOnce(scenes, func() {
			if a.Search && !g.Profile.has(searchKey) {
				g.showSearch(start)
				return
			}
			start()
		})
		return
	}
	if !g.Profile.beaten(a.ID) {
		scenes = append(scenes, g.Profile.visits()...)
	}
	if w := WorldOf(a); w.ends(a.ID) { // that of an act that leads back has only its opening
		scenes = append(scenes, w.Meeting)
	}
	g.tellOnce(scenes, start)
}

// Foes are all who may wait before the boss.
func (a Area) Foes() []EnemyKind { return slices.Concat(a.Enemies, a.Guests) }

// FoesOf are all who live in the area of a set, those from elsewhere as well.
func FoesOf(s *Set) []EnemyKind {
	for _, a := range allAreas {
		if a.Set == s {
			return a.Foes()
		}
	}
	return s.Enemies
}

// another picks one of the foes, but nobody twice in a row and none of those who are taken.
func (r *Run) another(foes []EnemyKind, taken ...string) EnemyKind {
	foes = r.noisy(foes)
	others := slices.DeleteFunc(slices.Clone(foes), func(k EnemyKind) bool { return k.Name == r.Enemy.Name || slices.Contains(taken, k.Name) })
	if len(others) == 0 {
		others = foes
	}
	return others[r.game.rng.IntN(len(others))]
}

// opponent is the kind of the foe that waits on the stage of the run.
func (r *Run) opponent() EnemyKind {
	if r.Guard {
		return r.watchman()
	}
	if r.Road != nil {
		return r.Road.Foe
	}
	switch n := r.Night; {
	case r.Stage == r.Area.Stages:
	case r.Area.InOrder:
		return r.Area.Enemies[r.Stage-1]
	case r.hails():
		who, _, _ := strings.Cut(r.Area.Hails[0], ": ")
		return r.Area.Enemies[slices.IndexFunc(r.Area.Enemies, func(k EnemyKind) bool { return k.Name == who })]
	case n == nil:
	case r.Stage == r.Area.Stages/2:
		return n.Champion
	default:
		return r.another(n.Foes)
	}
	if r.Stage < r.Area.Stages {
		return r.another(r.Area.Foes())
	}
	return r.Area.Boss
}

// goodNight is the opera when the whole town sleeps in it.
var goodNight = Area{
	Set: &Set{
		ID: "hush", Name: "The Long Good Night", Place: "The Long Good Night", Color: "#8CA8FF", Spark: "#FFFFFF",
		Boss: hush,
	},
	Parts: 9, Quest: "slippers", Stages: 1, Gold: 8, Duel: true, Hall: true,
	Challenges: []Challenge{
		{bossKey, Goal{"Put " + hush.Name + " to sleep", (*Run).won, noStatus}},
		{"hall", wakeAll()},
		{"almost", Goal{"Win without an Almost", func(r *Run) bool { return r.won() && r.Hall != nil && r.Hall.Almost == 0 }, noStatus}},
		{"noheal", winWithHeals(1)},
		{"time", winWithin(20 * time.Second)},
	},
}

// wakeAll asks for a hall in which nobody sleeps, by the noise of the hero alone.
func wakeAll() Goal {
	return Goal{"Wake all in 5 seconds", func(r *Run) bool { return r.Hall != nil && r.Hall.Awake() == HallSeats && r.Time <= 5*time.Second }, noStatus}
}

// bathTime is the lowest place of the sea that is gone, and the tub that stands there.
var bathTime = Area{
	Set: &Set{
		ID: "bath", Name: "Bath Time", Place: "Bath Time", Color: "#4AB8E8", Spark: "#D8F8FF",
		Boss: puddle,
	},
	Parts: 13, Quest: "lamp", Stages: 1, Gold: 8, Duel: true,
	Challenges: []Challenge{
		{bossKey, Goal{"Beat " + puddle.Name, (*Run).won, noStatus}},
		{"buckets", Goal{fmt.Sprintf("Fill all %d buckets in 12 seconds", TubBuckets), func(r *Run) bool { return r.Buckets() == TubBuckets && r.Time <= 12*time.Second }, noStatus}},
		{"water", stopBoss(2, "Interrupt High Water twice")},
		{"noheal", winWithHeals(1)},
		{"time", winWithin(20 * time.Second)},
	},
}

// nowServing is the clearing where the story began, with everybody in a queue around it.
var nowServing = Area{
	Set: &Set{
		ID: "ring", Name: "Now Serving 400", Place: "Now Serving 400", Color: "#E0484C", Spark: "#FFE8B0",
		Boss: inspector,
	},
	After: "office", Quest: "numbers", Stages: 1, Gold: 9, Duel: true, Alone: true,
	Won: "Case 400 is won", Lost: "Your number will be called again.",
	Words: []string{
		"Inspector Stamp: The other side has no champion.",
		"Inspector Stamp: So I will take that place.",
		"Inspector Stamp: If I win, I pack this world tonight.",
		"Tau: And if I win, you unpack it.",
		"Riva: Win it, please.",
	},
	Challenges: []Challenge{
		{bossKey, Goal{"Beat " + inspector.Name, (*Run).won, noStatus}},
		{"lawful", Goal{"Win without an objection", func(r *Run) bool { return r.won() && r.Hero.Deeds.Objections == 0 }, noStatus}},
		{"approved", stopBoss(2, "Interrupt Approved twice")},
		{"time", winWithin(25 * time.Second)},
		{"healthy", winHealthy(60)},
	},
}

// Buckets are how many the town has filled from the tub: one for every big move that
// hits. They change nothing in the fight.
func (r *Run) Buckets() int { return min(moveCounts*r.Hero.Deeds.Big, TubBuckets) }
