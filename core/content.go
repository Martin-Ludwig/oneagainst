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
	textConfirm  = "Give up?"

	HeroName = "Hero"

	TextVictory  = "Victory"
	TextDefeated = "Defeated"
	TextRunLost  = "Run lost"
	TextEarly    = "Perfect"
	TextTooEarly = "Too early"
)

const (
	SupplyPrice = 20

	heroHP             = 100
	heroHPPerLevel     = 10
	heroPowerPerLevel  = 15
	runXPPerLevel      = 70
	startEnergy        = 5
	MaxEnergy          = 15
	stagePause         = time.Second
	introShown         = 1600 * time.Millisecond
	levelUpShown       = 1400 * time.Millisecond
	continueAfter      = 800 * time.Millisecond // so that no stray tap skips the result
	fleeConfirm        = 3 * time.Second
	bossGoldFactor     = 5
	enemyHPPerStage    = 10
	enemyPowerPerStage = 1
	rankXPBase         = 150
	rankXPPerRank      = 125
	rankXPMax          = 1050
)

// The rules of the bar combat.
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
	// An interrupted enemy is dazed for as long as this is shown.
	interruptedShown = time.Second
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

// Kick is the instant skill of the hero.
var Kick = Instant{
	Move:     Move{Name: "Kick", Family: Steel, Damage: 3, Interrupt: true},
	Cooldown: 8 * time.Second,
}

// trainingBonuses are the early finish bonuses the training button cycles through.
var trainingBonuses = []int{0, 10, 30, 90}

// EnemyKind describes one sort of enemy at stage 1.
type EnemyKind struct {
	Name   string
	HP     int
	Power  int           // percent of the damage the same skills do for the hero
	Pause  time.Duration // between two moves
	Skills []*Skill      // the first is the basic attack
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

// What enemies fight with.
var (
	onlyAttack = []*Skill{&AttackSkill}
	withPoison = []*Skill{&AttackSkill, &PoisonSkill}
	withBlood  = []*Skill{&AttackSkill, &BloodSkill}
	withAll    = []*Skill{&AttackSkill, &PoisonSkill, &BloodSkill}
)

// Areas lists every area in the order they unlock.
var Areas = []Area{
	{
		Name: "Green Meadow", Supplies: 0, Rank: 1, Stages: 8, Gold: 5,
		Enemies: []EnemyKind{
			{"Hopper", 80, 25, 700 * time.Millisecond, onlyAttack},
			{"Blue Hopper", 100, 30, 600 * time.Millisecond, onlyAttack},
		},
		Boss: EnemyKind{"Locust", 150, 30, 400 * time.Millisecond, withPoison},
	},
	{
		Name: "Jungle", Supplies: 2, Rank: 2, Stages: 10, Gold: 8,
		Enemies: []EnemyKind{
			{"Ape", 100, 28, 550 * time.Millisecond, withBlood},
			{"Spider", 100, 28, 550 * time.Millisecond, withPoison},
			{"Troll", 130, 40, 900 * time.Millisecond, onlyAttack},
		},
		Boss: EnemyKind{"Mantis", 200, 34, 300 * time.Millisecond, withBlood},
	},
	{
		Name: "Graveyard", Supplies: 4, Rank: 3, Stages: 12, Gold: 12,
		Enemies: []EnemyKind{
			{"Zombie", 120, 31, 650 * time.Millisecond, withPoison},
			{"Ghoul", 120, 31, 550 * time.Millisecond, withBlood},
			{"Phantom", 130, 31, 550 * time.Millisecond, withAll},
		},
		Boss: EnemyKind{"Lich", 250, 38, 250 * time.Millisecond, withAll},
	},
}
