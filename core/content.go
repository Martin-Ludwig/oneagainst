package core

import "time"

// All display names and tuning numbers live here. Rename freely: the code
// only refers to the fields, never to the texts.

const (
	Title = "ONE AGAINST"

	textExplore  = "Explore"
	textTraining = "Training"
	textBonus    = "Bonus"
	DummyName    = "Dummy"
	textSupplies = "Supplies"
	textOptions  = "Options"
	textQuit     = "Quit"
	textBack     = "Back"
	textContinue = "Continue"
	textFlee     = "Flee"
	textConfirm  = "Really?"

	HeroName = "Hero"
)

const (
	supplyPrice = 20

	heroHP           = 100
	heroDamageMin    = 8
	heroDamageMax    = 11
	heroHPPerLevel   = 10
	heroDamagePerLvl = 2
	heroHealShare    = 48 // percent of max HP
	runXPPerLevel    = 70
	startEnergy      = 5
	MaxEnergy        = 15
	abilityCost      = 3
	poisonTicks      = 2
	poisonInterval   = 833 * time.Millisecond
	stagePause       = time.Second
	bossGoldFactor   = 5
	enemyHPPerStage  = 10
	rankXPBase       = 150
	rankXPPerRank    = 125
	rankXPMax        = 1050
)

// Bar combat, tried out in training.
const (
	earlyFinishAt = 90 // percent of the bar, lowered by bonuses
	chainWindow   = 2500 * time.Millisecond

	dotInterval   = time.Second
	poisonDamage  = 2 // per stack and second
	poisonSeconds = 5
	bleedDamage   = 2 // per second
	slowPercent   = 20

	dummyHP      = 200
	refusedShown = 300 * time.Millisecond
	HitShown     = 800 * time.Millisecond
)

// The skills, each with the finisher it starts out with.
var (
	AttackSkill = Skill{
		Stages: [2]Move{
			{Name: "Strike", Family: Steel, Time: 500 * time.Millisecond, Energy: 1, Damage: 5},
			{Name: "Stab", Family: Steel, Time: 500 * time.Millisecond, Energy: 1, Damage: 5},
		},
		Finisher: &FinalBlow,
	}
	PoisonSkill = Skill{
		Stages: [2]Move{
			{Name: "Poison", Family: Venom, Time: 625 * time.Millisecond, Energy: -2, Poison: 1},
			{Name: "Poison Cloud", Family: Venom, Time: 625 * time.Millisecond, Energy: -3, Poison: 2, Slow: 3 * time.Second},
		},
		Finisher: &Plague,
	}
	BloodSkill = Skill{
		Stages: [2]Move{
			{Name: "Cut", Family: Blood, Time: 500 * time.Millisecond, Energy: -1, Damage: 6, Bleed: 3},
			{Name: "Bloodletting", Family: Blood, Time: 625 * time.Millisecond, Energy: -2, Damage: 10, VsPoisoned: 50},
		},
		Finisher: &LifeDrain,
	}
)

// The finishers. Any of them can end any skill.
var (
	FinalBlow = Move{Name: "Final Blow", Family: Steel, Time: 875 * time.Millisecond, Energy: 3, Damage: 12}
	Plague    = Move{Name: "Plague", Family: Venom, Time: time.Second, Energy: -5, PerPoison: 12}
	LifeDrain = Move{Name: "Life Drain", Family: Blood, Time: time.Second, Energy: -3, Damage: 12, Heal: 12}
)

// trainingBonuses are the early finish bonuses the training button cycles through.
var trainingBonuses = []int{0, 10, 30, 90}

// Action is something a fighter can charge up and do.
type Action int

const (
	Idle Action = iota
	Attack
	Heal
	Drain
	Poison
)

var actionNames = [...]string{Idle: "", Attack: "Attack", Heal: "Heal", Drain: "Drain", Poison: "Poison"}

func (a Action) String() string { return actionNames[a] }

// Times is how long each action takes to charge.
type Times [Poison + 1]time.Duration

var heroTimes = Times{
	Attack: 500 * time.Millisecond,
	Heal:   time.Second,
	Drain:  833 * time.Millisecond,
	Poison: 833 * time.Millisecond,
}

// EnemyKind describes one sort of enemy at stage 1.
type EnemyKind struct {
	Name           string
	HP             int
	DamageMin      int
	DamageMax      int
	DamagePerStage int
	Times          Times
}

func enemy(name string, hp, dmgMin, dmgMax, perStage, attackMS int) EnemyKind {
	attack := time.Duration(attackMS) * time.Millisecond
	special := attack + 333*time.Millisecond
	return EnemyKind{name, hp, dmgMin, dmgMax, perStage, Times{Attack: attack, Drain: special, Poison: special}}
}

// Area is a place to explore: a row of stages with a boss at the end.
type Area struct {
	Name     string
	Supplies int // cost to enter
	Rank     int // rank needed to enter
	Stages   int
	Gold     int // per enemy
	Enemies  []EnemyKind
	Boss     EnemyKind
}

// Areas lists every area in the order they unlock.
var Areas = []Area{
	{
		Name: "Green Meadow", Supplies: 0, Rank: 1, Stages: 8, Gold: 5,
		Enemies: []EnemyKind{
			enemy("Hopper", 50, 1, 4, 1, 750),
			enemy("Blue Hopper", 60, 2, 5, 1, 700),
		},
		Boss: enemy("Locust", 80, 4, 7, 1, 600),
	},
	{
		Name: "Jungle", Supplies: 2, Rank: 2, Stages: 10, Gold: 8,
		Enemies: []EnemyKind{
			enemy("Ape", 50, 1, 4, 1, 600),
			enemy("Spider", 70, 1, 5, 1, 700),
			enemy("Troll", 80, 2, 10, 1, 800),
		},
		Boss: enemy("Mantis", 90, 4, 7, 1, 600),
	},
	{
		Name: "Graveyard", Supplies: 4, Rank: 3, Stages: 12, Gold: 12,
		Enemies: []EnemyKind{
			enemy("Zombie", 60, 2, 6, 1, 550),
			enemy("Ghoul", 70, 3, 7, 1, 650),
			enemy("Phantom", 90, 1, 5, 1, 600),
		},
		Boss: enemy("Lich", 100, 6, 8, 1, 600),
	},
}
