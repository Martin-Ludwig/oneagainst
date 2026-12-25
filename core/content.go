package core

import "time"

// All display names and tuning numbers live here. Rename freely: the code
// only refers to the fields, never to the texts.

const (
	Title = "ONE AGAINST"

	textExplore   = "Explore"
	textTraining  = "Training"
	textBonus     = "Bonus"
	DummyName     = "Dummy"
	textEquipment = "Equipment"
	textSkill     = "Change skill"
	textGem       = "Change gem"
	textAddGem    = "Add gem"
	textEquip     = "Equip"
	textTakeOut   = "Take out"
	textOptions   = "Options"
	textQuit      = "Quit"
	textBack      = "Back"
	textPrevious  = "Previous"
	textNext      = "Next"
	textOpen      = "Open"
	textHire      = "Hire scout"
	textBuy       = "Buy supply"
	textContinue  = "Continue"
	textFlee      = "Flee"
	textStart     = "Start"
	textTrophies  = "Achievements"
	textConfirm   = "Give up?"
	textShip      = "Ship"
	textSkip      = "Skip"
	textGo        = "Go"
	textVisit     = "Visit"
	textView      = "View"
	textLook      = "Look"

	TextQuiet = "Safe place"

	// The village.
	textVillage   = "Village"
	TextTrader    = "Trader"
	TextQuests    = "Quests"
	TextSmith     = "Smith"
	TextQuestDone = "Quest done"
	TextReward    = "Take the reward"
	TextSupply    = "Supply"
	TextScrap     = "Scrap"
	TextImprove   = "Improve"
	TextNextLevel = "Next: %s"
	TextBest      = "As good as it gets"
	TextHave      = "You have %d"
	TextNotYet    = "Comes when %s is open"
	textBuyThis   = "Buy"
	textSupplyFor = "Takes you into the areas."
	textScrapFor  = "For new skills, for sockets and for the smith."
	textShardFor  = "A shard. %d of them make a gem."
	textBoughtOne = "%s bought, you have %d"
	textNotDone   = "%d of %d done. Fight on, it counts by itself"
	textThanks    = "%s says thanks: %s"
	textBest      = "%s is as good as it gets"
	textNeedScrap = "You need %d scrap. The trader sells it"

	// What a press did, or why it did nothing.
	textEquipped      = "%s equipped"
	textTakenOut      = "%s taken out, you keep it"
	textTooLittle     = "Not enough material. Packs and the trader have it"
	textFoundGold     = "You found %d gold"
	textFoundSupplies = "You found %d supplies"
	textLooked        = "You took everything"
	textBought        = "1 supply bought"
	textScoutBack     = "Scout is back: %d of %d for a pack"
	textNeedGold      = "You need %d gold. Win runs to earn it"
	textNeedRank      = "Opens at rank %d. Win runs to rank up"
	textNeedSupply    = "Buy supplies first"

	// The ship and what is missing in it.
	textFindParts = "Find %d parts to fly"
	textRoof      = "Someone waits on the roof"
	textFlies     = "It flies. More to come"
	textPartCount = "%d of %d parts"
	textHasPart   = "%s has it, %s"
	textPartBack  = "%s is back in the ship"
	textNeedParts = "Needs %d ship parts. The bosses have them"

	HeroName = "Hero"

	TextVictory  = "Victory"
	TextDefeated = "Defeated"
	TextRunLost  = "Run lost"
	TextGotAway  = "%s got away"
	TextEarly    = "Perfect"
	TextTooEarly = "Too early"

	TextMissed      = "Miss"
	TextBlocked     = "Blocked"
	TextInterrupted = "Interrupted"
	TextResisted    = "Immune"
	TextPack        = "Booster pack"
	TextNewSkills   = "New skills"
	TextMaterial    = "Material"
	TextMaterialFor = "Use it at the ship or at the smith"
	TextInSkill     = "When you use %s:"
	TextInUse       = "In use"
	TextReady       = "Ready"
	TextNew         = "New"
	TextUnfound     = "Not found"
	TextCanMake     = "Can be made"
	TextPayOnce     = "Pay once, then switch for free"
	TextReplaces    = "Replaces %s"
	TextInPiece     = "In your %s now"
	TextNoGem       = "No gem yet. A gem adds an effect"
	TextFrom        = "Booster packs from %s bring it"
	TextShardsFrom  = "Shards: booster packs from %s"

	TextChallenge   = "Challenge"
	TextAchievement = "Achievement"
)

const (
	SupplyPrice = 20
	ScrapPrice  = 20

	shardPriceFactor = 10 // times the gold per enemy
	improveStep      = 2  // percent for each level of a piece
	questsShown      = 3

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
	slideAfter         = 400 * time.Millisecond // the same for the slides of the story
	fleeConfirm        = 3 * time.Second
	bossGoldFactor     = 5
	fullRun            = 8  // so many fights pay all the rank XP, a shorter run less
	ScoutSteps         = 3  // runs won or scouts hired until a task is done
	scoutPriceFactor   = 10 // times the gold per enemy, a little less than a run brings
	skillsPerPack      = 3
	scrapPerPack       = 3
	rawPerPack         = 1 // of the area's own stone
	SocketPrice        = 3 // scrap
	CutPrice           = 2 // raw stones
	imprintScrap       = 2
	imprintRaw         = 1 // for a great skill
	commonWeight       = 5 // so many times more often than a rare skill is a common one drawn
	noteShown          = 2200 * time.Millisecond
	packShown          = 900 * time.Millisecond // until everything has come out
	enemyHPPerStage    = 10
	enemyPowerPerStage = 1
	bossHP             = 320 // percent of what its kind has, because the hero has grown on the way
	challengeGold      = 4   // times the gold per enemy
	AchievementReward  = 3   // supplies
	narrowHP           = 10  // or less left makes a fight a close one
	NewsShown          = 2400 * time.Millisecond
	rankXPBase         = 150
	rankXPPerRank      = 125
	rankXPMax          = 1050
)

// How long a gem rests after it worked.
const (
	gemRestWeapon = 4 * time.Second
	gemRestOther  = 8 * time.Second
)

// Gems are the stones to be found, one for each area that can be explored.
var Gems = []Gem{
	{Set: setByID("basic"), Stone: "Amber", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
	{Set: setByID("fire"), Stone: "Ruby", Text: "%d burn", Effect: Effect{Do: doApply, Status: Burn, Amount: 1, To: byFoe}},
	{Set: setByID("wild"), Stone: "Tiger's Eye", Text: "Bleed for %d seconds", Effect: Effect{Do: doApply, Status: Bleed, Amount: 3, To: byFoe}},
	{Set: setByID("ritual"), Stone: "Moonstone", Text: "%d shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 1, To: bySelf}},
	{Set: setByID("clockwork"), Stone: "Sapphire", Text: "Haste for %d seconds", Effect: Effect{Do: doApply, Status: Haste, Amount: 2, To: bySelf}},
	{Set: setByID("neon"), Stone: "Opal", Text: "%d Cracked", Effect: Effect{Do: doApply, Status: Cracked, Amount: 1, To: byFoe}},
}

// The rules of the bar combat.
const (
	earlyFinishAt = 90 // percent of the bar, lowered by bonuses
	chainWindow   = 2500 * time.Millisecond

	steadyTime    = 4 * time.Second        // nobody is interrupted twice within it
	instantCharge = 600 * time.Millisecond // enemies show their instant skills first
	lowHP         = 30                     // percent, for passives that wait for it
	maxMore       = 100                    // percent of extra damage at most
	overtimeAfter = 25 * time.Second       // then the enemy grows stronger, to end every fight
	overtimeEvery = 5 * time.Second
	overtimePower = 15 // percent each time

	dummyHP      = 200
	refusedShown = 300 * time.Millisecond
	firedShown   = 400 * time.Millisecond
	HitShown     = 800 * time.Millisecond
	hitsApart    = 90 * time.Millisecond // the numbers of one moment
	// An interrupted enemy is dazed for as long as this is shown.
	interruptedShown = time.Second
)

// statusRules is what every status does.
var statusRules = [statusCount]statusRule{
	Poison:  {key: "poison", clock: own, lasts: 5 * time.Second, most: 10, tick: 2, every: time.Second},
	Burn:    {key: "burn", clock: shared, lasts: 4 * time.Second, most: 6, tick: 1, every: time.Second},
	Bleed:   {key: "bleed", clock: timed, most: 8, tick: 2, every: time.Second},
	Slow:    {key: "slow", clock: timed, most: 6, amount: 20},                            // percent off the bar
	Weak:    {key: "weak", clock: timed, most: 6, amount: 30},                            // percent off own hits
	Cracked: {key: "cracked", clock: shared, lasts: 8 * time.Second, most: 5, amount: 5}, // percent on hits taken
	Blind:   {key: "blind", clock: shared, lasts: 5 * time.Second, most: 1},              // the next move misses
	Hex:     {key: "hex", clock: shared, lasts: 10 * time.Second, most: 5, amount: 6},    // HP for every own move

	Shield: {key: "shield", buff: true, clock: shared, lasts: 4 * time.Second, most: 40},          // takes hits
	Regen:  {key: "regen", buff: true, clock: timed, most: 8, tick: 2, every: time.Second},        // heals
	Haste:  {key: "haste", buff: true, clock: timed, most: 6, amount: 20},                         // percent on the bar
	Rage:   {key: "rage", buff: true, clock: shared, lasts: 8 * time.Second, most: 5, amount: 6},  // percent on own hits
	Veil:   {key: "veil", buff: true, clock: shared, lasts: 6 * time.Second, most: 1, amount: 50}, // percent on the next hit
	Decoy:  {key: "decoy", buff: true, clock: forever, most: 3},                                   // each takes one move
	Thorns: {key: "thorns", buff: true, clock: timed, most: 8, amount: 3},                         // HP for who hits it
	Ally:   {key: "ally", buff: true, clock: own, lasts: 10 * time.Second, most: 3, tick: 3, every: 2 * time.Second},
}

// What goes first when only some can be removed.
var (
	cleanseOrder = []Status{Burn, Poison, Bleed, Hex, Cracked, Weak, Slow, Blind}
	stripOrder   = []Status{Rage, Haste, Shield, Veil, Decoy, Thorns, Regen, Ally}
)

// What the hero starts out with, and what a new player owns besides.
var (
	defaultLoadout = Loadout{"basic_blade", "basic_blood", "basic_poison", "basic_kick"}
	starterSkills  = []string{"basic_jab", "basic_breather", "basic_heavy"}
)

// rareSkills seldom come out of a pack while common ones are left: one
// great move for each area but the first.
var rareSkills = []string{
	"fire_sunfall", "wild_croc", "ritual_howl", "clock_spring", "neon_rail",
}

// Pieces is what the hero wears, one piece for each skill of a loadout.
var Pieces = [...]Piece{
	{ID: "old_sword", Kind: Auto, Name: "Old Sword", Text: "Early finish %d%% longer", Trait: Effect{Do: doModify, Stat: statGate, Amount: 5}},
	{ID: "work_gloves", Kind: Heal, Name: "Work Gloves", Text: "Heals %d%% more", Trait: Effect{Do: doModify, Stat: statHealing, Amount: 5}},
	{ID: "plain_amulet", Kind: Elite, Name: "Plain Amulet", Text: "%d%% more damage", Trait: Effect{Do: doModify, Stat: statDamage, Amount: 5}},
	{ID: "dented_armor", Kind: Support, Name: "Dented Armor", Text: "%d%% less damage taken", Trait: Effect{Do: doModify, Stat: statDamageTaken, Amount: -5}},
}

// Improvements are the levels the smith can add to every piece.
var Improvements = []Improvement{{Gold: 60, Scrap: 3}, {Gold: 120, Scrap: 5}, {Gold: 200, Scrap: 8}}

// Quests are what the people of the village ask for, one after the other. Those of
// a shut area are left out until the next round.
var Quests = []Quest{
	{"hat", "Miller", "They ate my hat.", beatFoes(10, "basic"), Reward{Gold: 30, Scrap: 1}},
	{"clean", "Lookout", "I like to watch clean work.", finishPerfect(25), Reward{Scrap: 3}},
	{"loud", "Smith", "Big moves wake the baby.", stopMoves(5), Reward{Gold: 40}},
	{"evening", "Miller", "One quiet evening. That is all I want.", winRuns(1, "basic"), Reward{Shards: 1, Gold: 20}},
	{"road", "Trader", "Make the road safe and I will share.", beatFoes(20, ""), Reward{Supplies: 3}},
	{"coal", "Smith", "Good coal burns there. So does everything else.", winRuns(1, "fire"), Reward{Shards: 1, Scrap: 2}},
	{"fruit", "Trader", "My fruit grows there. So do teeth.", beatFoes(15, "wild"), Reward{Supplies: 4}},
	{"rhythm", "Smith", "Iron wants rhythm. Show me yours.", finishPerfect(80), Reward{Scrap: 6}},
	{"bell", "Lookout", "Someone rings a bell at night. We have no bell.", winRuns(1, "ritual"), Reward{Shards: 1, Gold: 60}},
	{"late", "Miller", "My clock is wrong. Ask them why.", beatFoes(20, "clockwork"), Reward{Gold: 120}},
	{"shadow", "Lookout", "I saw something big. Twice.", stopMoves(15), Reward{Gold: 70, Supplies: 2}},
	{"light", "Lookout", "It never gets dark there. Turn it off.", winRuns(1, "neon"), Reward{Shards: 2}},
}

// trainingBonuses are the early finish bonuses the training button cycles through.
var trainingBonuses = []int{0, 10, 30, 90}

// dummySwing is the only move of the training dummy: a slow one to interrupt or
// to guard against, with a debuff to shake off and a buff to remove.
var dummySwing = Skill{
	ID: "dummy", Name: "Slow Swing", Color: "#E9D3A3", Spark: "#F5EBD0",
	Stages: []Move{{
		Name: "Slow Swing", Time: 1800 * time.Millisecond, Big: true,
		Effects: []Effect{
			{Do: doDamage, Amount: 10},
			{Do: doApply, Status: Bleed, Amount: 3, To: byFoe},
			{Do: doApply, Status: Rage, Amount: 1, To: bySelf},
		},
	}},
}

const dummyPause = 5 * time.Second

func init() { dummySwing.link() }

// Area is a place to explore: a row of stages with a boss at the end. Its
// name, its enemies and the skills to find there come from its set.
type Area struct {
	*Set
	Supplies int // cost to enter
	Rank     int // rank needed to enter
	Parts    int // of the ship needed to enter
	Stages   int
	Gold     int  // per enemy
	Mirror   bool // the boss fights with the skills of the hero

	Challenges []Challenge
}

// Reward is the gold for each challenge.
func (a Area) Reward() int { return a.Gold * challengeGold }

// allAreas lists every area in the order they unlock.
var allAreas = []Area{
	{Set: setByID("basic"), Supplies: 0, Rank: 1, Stages: 8, Gold: 5, Challenges: []Challenge{
		{"boss", beatBoss("Locust")},
		{"perfects", perfectsInARow(5)},
		{"poison", foeHas(4, Poison, "Poison")},
		{"stops", stopBigMoves(5)},
		{"healthy", winHealthy(80)},
	}},
	{Set: setByID("fire"), Supplies: 2, Rank: 2, Stages: 10, Gold: 8, Challenges: []Challenge{
		{"boss", beatBoss("Foundry Mother")},
		{"burn", foeHas(5, Burn, "Burn")},
		{"hit", hitFor(120)},
		{"stops", stopBigMoves(7)},
		{"time", winWithin(90 * time.Second)},
	}},
	{Set: setByID("wild"), Supplies: 2, Rank: 2, Stages: 10, Gold: 8, Challenges: []Challenge{
		{"boss", beatBoss("Mantis")},
		{"wolves", heroHas(2, Ally, "Helpers")},
		{"counter", movesInARow(80)},
		{"unhurt", unhurtFight()},
		{"noheal", winWithoutHealing()},
	}},
	{Set: setByID("ritual"), Supplies: 4, Rank: 3, Stages: 12, Gold: 12, Challenges: []Challenge{
		{"boss", beatBoss("Lich")},
		{"perfects", perfectsInARow(15)},
		{"helpers", heroHas(3, Ally, "Helpers")},
		{"time", winWithin(100 * time.Second)},
		{"set", winWithSet("ritual")},
	}},
	{Set: setByID("clockwork"), Supplies: 5, Rank: 4, Stages: 12, Gold: 14, Challenges: []Challenge{
		{"boss", beatBoss("The Timekeeper")},
		{"perfects", perfectsInARow(20)},
		{"stops", stopBigMoves(5)},
		{"time", winWithin(110 * time.Second)},
		{"set", winWithSet("clockwork")},
	}},
	{Set: setByID("neon"), Supplies: 6, Rank: 5, Stages: 12, Gold: 16, Challenges: []Challenge{
		{"boss", beatBoss("Mainframe")},
		{"counter", movesInARow(150)},
		{"time", winWithin(100 * time.Second)},
		{"cracked", foeHas(5, Cracked, "Cracked")},
		{"set", winWithSet("neon")},
	}},
	// From here on they wait for their scenery.
	{Set: setByID("earth"), Supplies: 3, Rank: 3, Stages: 10, Gold: 12},
	{Set: setByID("forest"), Supplies: 3, Rank: 3, Stages: 10, Gold: 12},
	{Set: setByID("frost"), Supplies: 4, Rank: 4, Stages: 10, Gold: 14},
	{Set: setByID("shadow"), Supplies: 4, Rank: 4, Stages: 10, Gold: 14},
	{Set: setByID("illusion"), Supplies: 5, Rank: 5, Stages: 10, Gold: 16},
	{Set: setByID("storm"), Supplies: 5, Rank: 5, Stages: 10, Gold: 16},
	{Set: setByID("mesmer"), Supplies: 6, Rank: 6, Stages: 10, Gold: 18},
}

// Areas are the ones that can be explored.
var Areas = allAreas[:6]

// Parts are what the ship needs to fly, in the order of the areas. The areas open
// by rank, so every clue has to make sense on its own.
var Parts = [...]Part{
	{Key: "hatch", Area: "basic", Name: "Hatch", Clue: "Unlocked from the inside.",
		Speaker: "Locust", Line: "My door. My meadow. My other meadow."},
	{Key: "hearth", Area: "fire", Name: "Hearth", Clue: "Two bowls. Both used.",
		Speaker: "Foundry Mother", Line: "Mind the little ones. They burn easily."},
	{Key: "scanner", Area: "wild", Name: "Scanner", Clue: "A second trail. It smells like you.",
		Speaker: "Mantis", Line: "Something is coming. It smells of paper."},
	{Key: "bunks", Area: "ritual", Name: "Bunks", Clue: "Two bunks. One sign says ONE, one is scratched.",
		Speaker: "Ship", Line: "Who slept there? That part of me is missing.",
		Log: "Log: King, name to follow."},
	{Key: "engine", Area: "clockwork", Name: "Engine", Clue: "The parts fell one by one. Nobody shot us down.",
		Speaker: "The Timekeeper", Line: "I heard thirteen strokes. And a quiet one."},
	{Key: "core", Area: "neon", Name: "Core", Clue: "Someone in a mask carried it here, gently.",
		Speaker: "Mainframe", Line: "I see everything. Look up, to the roof."},
}

// prologue is what a new player sees first.
var prologue = []Slide{
	{Key: "case", Lines: []string{"Case 400. One against one, as always."}},
	{Key: "gong", Lines: []string{"The gong strikes. Then thirteen more times."}},
	{Key: "landing", Lines: []string{"Ship: Good morning. Thirteen parts are missing.", "Six of them would make me fly."}},
}

// meeting comes before the first fight on the roof, epilogue after it is won.
// What is written there is part of its pictures.
var (
	meeting = []Slide{
		{Key: "roof", Lines: []string{"Another: Put them back. All six. Please.", "Hero: Who are you?"}},
	}
	epilogue = []Slide{{Key: "note", Lines: []string{"Another: You really never asked."}}, {Key: "takeoff"}, {Key: "notice"}}
)

// greenSpots are the spots of Green World in the order of the road. An area is
// open by its rank, not by the road.
var greenSpots = []Spot{
	{Key: shipSpot, Name: "Tiebreaker", At: Point{60, 326}},
	{Key: "basic", At: Point{168, 338}},
	{Key: "millstead", Name: "Millstead", At: Point{284, 322}, Lines: []string{"Miller: No wind today. It turns anyway."}},
	{Key: "bottle", Name: "Bottle", At: Point{348, 328}, Stop: &Stop{
		Before: "fire", At: Point{374, 342}, Touch: Point{358, 332}, Supplies: 2,
		Hint: "Something glitters by the road",
		Text: "A letter: To the one with the red scarf. Not yet.",
	}},
	{Key: "fire", At: Point{440, 334}},
	{Key: "mould", Name: "Old mould", At: Point{374, 254}, Stop: &Stop{
		Before: "wild", At: Point{398, 244}, Touch: Point{382, 258}, Gold: 20,
		Hint: "Somebody stands by the road",
		Text: "Only a mould, as tall as you. It wears a scarf.",
	}},
	{Key: "wild", At: Point{306, 222}, Way: []Point{{408, 276}}},
	{Key: "hopper", Name: "Tiny hopper", At: Point{232, 211}, Stop: &Stop{
		Before: "wild", At: Point{208, 222}, Touch: Point{232, 226}, Supplies: 1,
		Hint: "Something small sits there",
		Text: "It was here before you. It always is.",
	}},
	{Key: "highbough", Name: "Highbough", At: Point{180, 152}, Way: []Point{{224, 208}}, Market: true,
		Lines: []string{"Lookout: At night you can see the lights of Midnight."},
		Later: []string{"Lookout: Something big flew past. It was humming."}},
	{Key: "stone", Name: "Old stone", At: Point{251, 125}, Stop: &Stop{
		Before: "ritual", At: Point{266, 102}, Touch: Point{258, 125}, Gold: 40,
		Hint: "There is a picture on the stone",
		Text: "Two moons. You look up and count one.",
	}},
	{Key: "ritual", At: Point{336, 108}},
	{Key: "wall", Name: "Painted wall", At: Point{412, 140}, Stop: &Stop{
		Before: "clockwork", At: Point{434, 128}, Touch: Point{442, 116}, Supplies: 3,
		Hint: "The paint is still wet",
		Text: "Missing: a bridge, a song, Tuesdays.",
	}},
	{Key: "neon", At: Point{466, 190}, Way: []Point{{412, 140}}},
	{Key: "clockwork", At: Point{556, 200}},
	{Key: "dawn", At: Point{556, 106}},
}

// greenPaths lead around the areas that may be shut: to the village from the start,
// and to Midnight Tower, which opens before Neon Alley. art/map.py paints them.
var greenPaths = []Path{
	{From: "basic", To: "highbough", Way: []Point{{144, 280}, {132, 220}, {152, 184}}},
	{From: "fire", To: "clockwork", Way: []Point{{500, 292}, {552, 252}}},
}

// Worlds group the areas. The names are preliminary, like all others.
var Worlds = []World{
	{ID: "green", Name: "Green World", Areas: Areas, Finale: firstLight, Spots: greenSpots, Paths: greenPaths, Achievements: []Achievement{
		{Key: "foes", Name: "Pest Control", Text: "Defeat 250 foes", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Metronome", Text: "Finish 500 moves perfectly", Need: 500, count: perfectsDone},
		{Key: "narrow", Name: "Close Call", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
		{Key: "master", Name: "Local Hero", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Collector", Text: "Find every skill of this world", count: skillsFound},
		{Key: "challenges", Name: "Nothing Left", Text: "Finish every challenge of this world", count: challengesDone},
	}},
}
