package core

import (
	"fmt"
	"maps"
	"slices"
	"time"
)

// All display names and tuning numbers live here. Rename freely: the code
// only refers to the fields, never to the texts.

const (
	TitleLead = "The Adventures of"
	TitleName = "Tau & Riva"
	Title     = TitleLead + " " + TitleName
	TextStart = "Start"

	textExplore     = "Explore"
	textEquipment   = "Equipment"
	textSkill       = "Change skill"
	textGem         = "Change gem"
	textAddGem      = "Add gem"
	textEquip       = "Equip"
	textTakeOut     = "Take out"
	textOptions     = "Options"
	textReset       = "Reset progress"
	TextDifficulty  = "Difficulty"
	textEasy        = "Easy"
	textNormal      = "Normal"
	TextEasyIs      = "Relaxed fights that forgive mistakes."
	TextNormalIs    = "Big moves of the foe hit hard until you parry them."
	TextChangeLater = "You can change it in the options."
	textParry       = "Press any skill at the golden end to parry"
	textErase       = "Delete saved game"
	textCancel      = "Cancel"
	textQuit        = "Quit"
	textUpdate      = "Update"
	textBack        = "Back"
	textPrevious    = "Previous"
	textNext        = "Next"
	textOpen        = "Open"
	textHire        = "Hire scout"
	textBuy         = "Buy supply"
	textBuyMore     = "Buy %d supplies"
	textContinue    = "Continue"
	textFlee        = "Flee"
	textStart       = "Start"
	textTrophies    = "Achievements"
	TextComplete    = "%d%% done"
	textConfirm     = "Give up?"
	textPause       = "Pause"
	textGiveUp      = "Give up"
	textShip        = "Ship"
	TextSkip        = "Skip"
	textGo          = "Go"
	textVisit       = "Visit"
	textView        = "View"
	textLook        = "Look"

	TextQuiet = "Safe place"

	// The guide.
	textGuide        = "Guide"
	textGuideFights  = "Fights"
	textGuideEffects = "Effects"
	textGuideSkills  = "Skills"
	textGuideFoes    = "Foes"
	textGuideAreas   = "Areas"
	textGuideTravel  = "Travel"
	textUnknown      = "???"
	textHiddenEffect = "A boss teaches it"
	textHiddenAsleep = "Comes with a new effect"
	textHiddenRare   = "The boss of %s drops it"
	textHiddenFoe    = "Lives in %s"
	textFoe          = "Lives in %s, %d HP or more"
	textBoss         = "Boss of %s, %d HP"
	textTaught       = "The boss taught you %s"
	textAreaBeaten   = "You beat the boss"
	textAreaOpen     = "The boss still waits for you"
	TextHaveIt       = "Your skills with it"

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
	textBuyThis   = "Buy"
	TextSell      = "Sell"
	textSupplyFor = "Takes you into the areas."
	textScrapFor  = "For new skills, for sockets and for the smith."
	textShardFor  = "%d of them make a gem."
	textScrapOnly = "For new skills and for the smith."
	textBoughtOne = "%s bought"
	textSoldOne   = "%s sold"
	textNoneLeft  = "You have no scrap"
	textNotDone   = "%d of %d done"
	textThanks    = "%s says thanks: %s"
	textBest      = "%s is as good as it gets"
	textNeedScrap = "You need %d scrap"

	// What a press did, or why it did nothing.
	textEquipped = "%s equipped"

	TextLoadouts      = "Loadouts"
	TextEmptyHook     = "Empty hook"
	TextIsOn          = "Equipped"
	TextNoNames       = "No free name"
	TextNowNamed      = "Now: %s"
	textKeep          = "Save"
	textLoadIt        = "Load"
	textRename        = "Rename"
	textDelete        = "Delete"
	textReallyDelete  = "Really delete?"
	textKept          = "%s saved"
	textDeleted       = "%s deleted"
	textRenamed       = "Its name is %s now"
	textIsOn          = "This loadout is equipped"
	textHooks         = "Save your skills under one name"
	textTakenOut      = "%s taken out"
	textTooLittle     = "Not enough material"
	textFoundGold     = "You found %d gold"
	textFoundSupplies = "You found %d supplies"
	textFoundSupply   = "You found a supply"
	textLooked        = "You took everything"
	textBought        = "1 supply bought"
	textBoughtMore    = "%d supplies bought"
	textScoutBack     = "Scout is back: %d of %d for a lunch tin"
	textNeedGold      = "You need %d gold"
	textNeedRank      = "Opens at rank %d"
	textNeedBoss      = "Beat the boss of %s first"
	textTownOpen      = "%s is open now"
	textTownsOpen     = "%s are open now"
	textNeedSupply    = "Buy supplies first"
	textNoSupply      = "Only %s is free"

	// The info about a skill.
	textInfo     = "Info"
	textAtOnce   = "Works at once"
	textLoads    = "Loads %v s"
	textCosts    = "costs %d energy"
	textGives    = "gives %d energy"
	textRests    = "cooldown %v s"
	textMost     = "up to %d"
	textMostTime = "up to %d s"
	textDebuffs  = "Harmful effects: %s."

	// Effects come one after the other.
	textNeedEffect   = "Needs %s"
	textEffectSkills = "Your skills can do more now"
	textEffectPacks  = "Lunch tins bring skills with it"
	textFirstGem     = "A gem adds a small effect to a piece of your equipment."
	textGemHint      = "Two shards make one"
	textStoneHint    = "Set it into a piece under Equipment"
	textStoneForSale = "Trader: Stones are in, I only take favours."
	textStoneSold    = "Trader: I can invent a price but not a favour."
	textNeedFavours  = "You need %d favours from quests"

	// The ship and what is missing in it.
	textPartCount = "%d of %d parts"
	textServing   = "Now serving %d"
	textHasPart   = "%s has it, %s"
	textPartBack  = "%s is back in the ship"
	textNeedParts = "Needs %d ship parts"

	// Other worlds and the hosts there.
	textNeedFinale  = "Not before %s"
	textNeedQuest   = "%s needs a favour"
	textHostWaits   = "%s has something for you"
	textHostWants   = "%s: %d of %d %s"
	TextFork        = "The road splits"
	TextEasier      = "Easier foe"
	TextStronger    = "Stronger foe, more loot"
	textPickRoad    = "Left or right"
	TextHealth      = "Health %d of %d"
	textLunch       = "Lunch, a level"
	textScrapParcel = "%d scrap if you win"
	textTip         = "Scout's tip if you win"
	TextMoreToCome  = "The way goes on in the next update"
	textFly         = "Fly"
	textOtherWorld  = "Other world"
	TextFavours     = "Favours"
	TextStoneWaits  = "The trader in Highbough has a stone"
	textNap         = "Night Mayor: Five more minutes, please."
	textNote        = "The Diva: Darling, I can hold this note all night."
	textBeLoud      = "Riva: Perfects and big moves are loud."
	textRivaAsleep  = "Riva is asleep"
	textRivaAwake   = "Riva: Just resting my good arm."
	textYawn        = "Madame Hush: I am not tired at all, dear."
	TextLetSleep    = "Let her sleep"
	TextGoodNight   = "Good night"
	textAlmost      = "Madame Hush: Almost."
	textMirrored    = "Ringmaster: Behold! Your left is my right!"
	textTides       = "High tide is fast and low tide hits harder."
	textWaits       = "Old Stag: This tree waits for low tide."
	textDrifts      = "Quarry King: My blocks drift at high tide."
	textKiteSwings  = "Old Captain: Swing big, lad, and my kite swings back."
	textKiteRests   = "Old Captain: My kite rests while my beard glows."
	textObject      = "Riva: To object, land a costly move perfectly."
	textShorter     = "The Surveyor: You are 9 cm shorter than I wrote down."
	textLookAway    = "Miss Beige: Do look somewhere else, please."
	textCabinet     = "The Archivist: That cabinet was holding me up."
	textHouseRules  = "Inspector Stamp: House rules apply to both parties."
	textTwoRules    = "Inspector Stamp: Rule two is on page two."
	textDry         = "An empty stamp makes no rule."
	textGone        = "There is a clean square where your friend sat."
	TextObjection   = "Objection"
	TextHighTide    = "High tide"
	TextLowTide     = "Low tide"
	TextAsleep      = "Hit for %d to wake him"

	HeroName    = "Tau"
	PartnerName = "Riva" // only after the first finale, see Profile.Duo

	TextQuest     = "Quest"
	textRankUp    = "You are rank %d now"
	textRankOpens = "Rank %d opens %s"
	textWinOn     = "Rank %d opens more"

	TextResetWarning = "This cannot be undone"
	textCannotLoad   = "The saved game cannot be read"

	TextPaused     = "Paused"
	TextVictory    = "Victory"
	TextDefeated   = "Defeated"
	TextRunLost    = "Run lost"
	TextGotAway    = "%s got away"
	TextMoreLots   = "Come back when you have more to sell."
	TextOnce       = "Going once"
	TextTwice      = "Going twice"
	TextNoSale     = "No sale"
	TextMorning    = "Lot 14: this morning"
	textLittleOnes = "She sends the little ones"
	textMidnight   = "Time goes back 8 seconds"
	TextLot        = "Lot %d"
	TextEarly      = "Perfect"
	TextTooEarly   = "Too early"
	TextParried    = "Parried"

	TextFollow      = "Next: %s"
	TextLink        = "Link: %s"
	TextLasting     = "This fight: %s"
	TextTurnedOn    = "For this fight"
	TextFollowed    = "+ %s"
	TextMissed      = "Miss"
	TextBlocked     = "Blocked"
	TextInterrupted = "Interrupted"
	TextAuto        = "Auto" // the attack that goes on by itself
	TextResisted    = "Immune"
	TextBounced     = "Bounced off"
	TextHidden      = "?"
	TextPack        = "Lunch tin"
	TextDouble      = "+%d scrap parts"
	TextKnown       = "Your gear knows this one already."
	TextTenParts    = "Ten parts make one scrap."
	textRattle      = "Two rivets rattle inside."
	textFirstTin    = "A move done a thousand times stays in the metal."
	textScout       = "Scout"
	TextRareSkill   = "Rare skill"
	TextRareChance  = "Rare skill %d%%"
	TextMaterialFor = "Use it at the ship or at the smith"
	TextUnlockAt    = "Unlock and equip it at your ship"
	TextInSkill     = "When you use %s:"
	TextInUse       = "In use"
	TextReady       = "Ready"
	TextNew         = "New"
	TextUnfound     = "Not found"
	TextCanMake     = "Can be made"
	TextPayOnce     = "Pay once"
	TextReplaces    = "Replaces %s"
	TextInPiece     = "In your %s now"
	TextNoGem       = "No gem yet"
	TextNotReady    = "Not yet"
	TextLater       = "Later"
	TextNewEffect   = "New effect"
	TextNewGems     = "Gems"
	TextFrom        = "Lunch tins from %s bring it"
	TextFromBoss    = "%s drops it"
	TextShardsFrom  = "Shards: lunch tins from %s"

	TextChallenge   = "Challenge"
	TextAchievement = "Achievement"
)

const (
	SupplyPrice = 20
	ScrapPrice  = 20
	ScrapSale   = 10 // what the trader pays, so little that scrap is never bought or scouted for to sell it

	shardPriceFactor = 10 // times the gold per enemy
	improveStep      = 2  // percent for each level of a piece
	questsShown      = 3
	shipParts        = 13 // of which the first world has enough to fly

	heroHP             = 100
	heroHPPerLevel     = 10
	heroPowerPerLevel  = 15
	runXPPerLevel      = 70
	startEnergy        = 5
	MaxEnergy          = 15
	stagePause         = time.Second
	littlePause        = 700 * time.Millisecond // until the next of the little ones
	introShown         = 1600 * time.Millisecond
	levelUpShown       = 1400 * time.Millisecond
	continueAfter      = 800 * time.Millisecond // so that no stray tap skips the result
	lastAfter          = time.Second            // the picture after the end of an act stays so long
	perLetter          = 34 * time.Millisecond  // how fast somebody speaks, slow enough to read along
	breath             = 130 * time.Millisecond // after a comma, twice as long after a sentence
	slideAfter         = 400 * time.Millisecond // the same for the slides of the story
	fleeConfirm        = 3 * time.Second
	shakeLasts         = 800 * time.Millisecond
	shakeTwice         = 960 * time.Millisecond // where the fists meet twice
	gestureShown       = time.Second
	lostInARow         = 3 // brings the rare evening
	TripsPerDay        = 3 // then the heroes sleep
	bossGoldFactor     = 5
	fullRun            = 8  // so many fights pay all the rank XP, a shorter run less
	ScoutSteps         = 3  // runs won or scouts hired until a task is done
	scoutPriceFactor   = 10 // times the gold per enemy, a little less than a run brings
	skillsPerPack      = 2
	newFactor          = 3 // so many times more often than a double comes a skill that the player has not found
	doubleParts        = 4 // scrap parts for a double, at least
	doublePartsMost    = 7
	driftedHP          = 160 // percent of what the foe has on a cleared road
	driftedPower       = 140 // the same
	driftedPoints      = 2   // for those who ask for forks, a cleared road counts one
	parcelScrap        = 2
	PartsPerScrap      = 10
	bossLootStep       = 10 // percent that every victory adds to the chance of the rare skill
	scrapPerPack       = 3
	rawPerPack         = 1 // of the area's own stone
	SocketPrice        = 3 // scrap
	CutPrice           = 2 // raw stones
	imprintScrap       = 2
	imprintRaw         = 1 // for a great skill
	noteShown          = 2200 * time.Millisecond
	enemyHP            = 110 // percent of what its kind has, because the basic attack never rests
	enemyHPPerStage    = 10
	enemyPowerPerStage = 1
	bossHP             = 320 // percent of what its kind has, because the hero has grown on the way
	challengeGold      = 4   // times the gold per enemy
	AchievementReward  = 3   // supplies
	narrowHP           = 10  // or less left makes a fight a close one
	NewsShown          = 2400 * time.Millisecond
	rankXPBase         = 65 // one good run
	rankXPPerRank      = 125
	rankXPLater        = 300 // from the last rank of the first world on, about four runs
	lastGreenRank      = 5
	questXP            = 30  // rank experience for a quest on the board
	hostXP             = 60  // for one that opens an area
	chestXP            = 250 // for the chest of the free roam
)

// How long a gem rests after it worked.
const (
	gemRestWeapon = 4 * time.Second
	gemRestOther  = 8 * time.Second
)

// Gems are the stones, one for each area that can be explored. Their shards are
// there from the start, but a gem can only be made once the boss of the area in After
// is beaten. Those without one wait for a later act, and the first act has none.
var Gems = []Gem{
	{Set: setByID("basic"), Stone: "Amber", Talk: "The fly comes free.", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
	{Set: setByID("fire"), Stone: "Ruby", Talk: "Still warm from the shelf.", Text: "%d burn", Effect: Effect{Do: doApply, Status: Burn, Amount: 1, To: byFoe}},
	{Set: setByID("wild"), Stone: "Tiger's Eye", Talk: "It blinked.", Text: "Bleed for %d seconds", Effect: Effect{Do: doApply, Status: Bleed, Amount: 3, To: byFoe}},
	{Set: setByID("ritual"), Quest: "thieves", Price: 3, Stone: "Moonstone", Talk: "The dead pay with these.", Text: "%d shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 1, To: bySelf}},
	{Set: setByID("clockwork"), Stone: "Sapphire", Talk: "Hold it close, it ticks.", Text: "Haste for %d seconds", Effect: Effect{Do: doApply, Status: Haste, Amount: 2, To: bySelf}},
	{Set: setByID("neon"), Stone: "Opal", Talk: "Every colour except the one you came for.", Text: "%d Cracked", Effect: Effect{Do: doApply, Status: Cracked, Amount: 1, To: byFoe}},
	{Set: setByID("shadow"), Stone: "Onyx", Talk: "Drop it at night and you'll never find it.", Text: "Veil for your next hit", Effect: Effect{Do: doApply, Status: Veil, Amount: 1, To: bySelf}},
	{Set: setByID("illusion"), Stone: "Desert Glass", Talk: "Cheap sand, melted at great expense.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
	{Set: setByID("mesmer"), Stone: "Amethyst", Talk: "Loudest colour the opera allows.", Text: "Steal %d energy", Effect: Effect{Do: doDrainEnergy, Amount: 1}},
	{Set: setByID("forest"), Stone: "Moss Agate", Talk: "One pebble, garden included.", Text: "%d poison", Effect: Effect{Do: doApply, Status: Poison, Amount: 1, To: byFoe}},
	{Set: setByID("earth"), Stone: "Flint", Talk: "It sparks when you are late.", Text: "Weak for %d seconds", Effect: Effect{Do: doApply, Status: Weak, Amount: 2, To: byFoe}},
	{Set: setByID("frost"), Stone: "Aquamarine", Talk: "Hide it from the Admiral.", Text: "Slow for %d seconds", Effect: Effect{Do: doApply, Status: Slow, Amount: 2, To: byFoe}},
	{Set: setByID("storm"), Stone: "Topaz", Talk: "Hums before rain, sold with an umbrella.", Text: "%d rage", Effect: Effect{Do: doApply, Status: Rage, Amount: 1, To: bySelf}},
	{Set: setByID("square"), Stone: "Chalk", Talk: "Draws one line, so make it count.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	{Set: setByID("alley"), Stone: "Carnelian", Talk: "Last red one in stock.", Text: "%d Rage", Effect: Effect{Do: doApply, Status: Rage, Amount: 1, To: bySelf}},
	{Set: setByID("office"), Stone: "Slate", Talk: "Every mistake wipes off.", Text: "Shake off %d debuffs", Effect: Effect{Do: doCleanse, Amount: 1}},
	{Set: setByID("parcel"), Stone: "Selenite", Talk: "The moon tipped me with it.", Text: "%d shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("mail"), Stone: "Lapis", Talk: "Looks twice the price at night.", Text: "%d Cracked", Effect: Effect{Do: doApply, Status: Cracked, Amount: 1, To: byFoe}},
	{Set: setByID("freight"), Stone: "Pearl", Talk: "The oyster drove a hard bargain.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("doors"), Stone: "Rock Crystal", Talk: "Like ice, but it keeps in stock.", Text: "Slow for %d seconds", Effect: Effect{Do: doApply, Status: Slow, Amount: 2, To: byFoe}},
	{Set: setByID("noses"), Stone: "Coral", Talk: "Same colour as a very good nose.", Text: "%d rage", Effect: Effect{Do: doApply, Status: Rage, Amount: 1, To: bySelf}},
	{Set: setByID("july"), Stone: "Citrine", Talk: "There's a bit of July in this one.", Text: "%d burn", Effect: Effect{Do: doApply, Status: Burn, Amount: 1, To: byFoe}},
	{Set: setByID("kitchen"), Stone: "Sunstone", Talk: "Stored next to an oven for years.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("crystal"), Stone: "Agate", Talk: "Hold it to your ear, no hurry, I'm open.", Text: "Haste for %d seconds", Effect: Effect{Do: doApply, Status: Haste, Amount: 2, To: bySelf}},
	{Set: setByID("shore"), Stone: "Milk Quartz", Talk: "Milk white, please don't put it in tea.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
	{Set: setByID("paint"), Stone: "Tanzanite", Talk: "Blue today, ask again tomorrow.", Text: "%d shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("picnic"), Stone: "Garnet", Talk: "Not jam, I lost a tooth on it.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("fair"), Stone: "Rose Quartz", Talk: "Praise it and it blushes.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("jokes"), Stone: "Jasper", Talk: "Look long enough, it's got a face.", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
	{Set: setByID("house"), Stone: "Fluorite", Talk: "Hold it up and you'll see further.", Text: "%d shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("post"), Stone: "Malachite", Talk: "Count the rings, that's how long I had it.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("waiting"), Stone: "Jade", Talk: "Everybody touches it, nobody buys it.", Text: "%d shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("lane"), Stone: "Turquoise", Talk: "I sell it tomorrow, so today it's cheap.", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
	{Set: setByID("noon"), Stone: "Larimar", Talk: "Blue as noon was.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
	{Set: setByID("supper"), Stone: "Spinel", Talk: "Last drop of a very good evening.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("shelf"), Stone: "Linarite", Talk: "Copper blue, from a very old family.", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
	{Set: setByID("plot"), Stone: "Peridot", Talk: "Grown on the side nobody mows.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("hedge"), Stone: "Ametrine", Talk: "Two colours for the price of one.", Text: "%d shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("hall"), Stone: "Howlite", Talk: "Goes with everything, that one.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
}

// strengths are what the difficulties give the foes.
var strengths = map[string]strength{
	Easy:   {heavy: 30, heavyAtFirst: 30, power: 5, step: 1},
	Normal: {heavy: 400, heavyAtFirst: 240, power: 30, step: 20},
}

// The rules of the bar combat.
const (
	earlyFinishAt = 90 // percent of the bar, lowered by bonuses
	chainWindow   = 2500 * time.Millisecond

	parriedShare  = 50                     // percent of a parried move
	steadyTime    = 4 * time.Second        // nobody is interrupted twice within it
	instantCharge = 600 * time.Millisecond // enemies show their instant skills first
	lowHP         = 30                     // percent, for passives that wait for it
	maxMore       = 100                    // percent of extra damage at most
	overtimeAfter = 25 * time.Second       // then the enemy grows stronger, to end every fight
	overtimeEvery = 5 * time.Second
	overtimePower = 15 // percent each time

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
	Haste:  {key: "haste", buff: true, clock: timed, most: 6, amount: 30},                         // percent on the bar
	Rage:   {key: "rage", buff: true, clock: shared, lasts: 8 * time.Second, most: 5, amount: 6},  // percent on own hits
	Veil:   {key: "veil", buff: true, clock: shared, lasts: 6 * time.Second, most: 1, amount: 50}, // percent on the next hit
	Decoy:  {key: "decoy", buff: true, clock: forever, most: 3},                                   // each takes one move
	Thorns: {key: "thorns", buff: true, clock: timed, most: 8, amount: 3},                         // HP for who hits it
	Ally:   {key: "ally", buff: true, clock: own, lasts: 10 * time.Second, most: 3, tick: 3, every: 2 * time.Second, amount: 7},
}

// firstEffects are known from the start. The others are taught by the bosses, see
// Area.Teaches. Whatever nobody teaches waits for later acts: Bleed, Weak,
// Blind, Hex, Regen, Haste, Veil, Decoy and Thorns.
var firstEffects = []Status{Shield}

var effectNames = [statusCount]string{
	Poison: "Poison", Burn: "Burn", Bleed: "Bleed", Slow: "Slow", Weak: "Weak", Cracked: "Cracked", Blind: "Blind", Hex: "Hex",
	Shield: "Shield", Regen: "Regen", Haste: "Haste", Rage: "Rage", Veil: "Veil", Decoy: "Decoy", Thorns: "Thorns", Ally: "Helpers",
}

// effectTexts explain the effects that are taught.
var effectTexts = map[Status]string{
	Poison:  "Each Poison hurts every second.",
	Rage:    "Each Rage makes your hits harder for a while.",
	Ally:    "They stay for a while and strike on their own.",
	Cracked: "Every hit hurts the foe more.",
	Burn:    "Hurts every second, and new Burn makes it last.",
	Slow:    "Everything the foe does takes longer.",
	Regen:   "You heal a little every second.",
	Haste:   "Your bars fill faster.",
}

// statusTexts say exactly what a status does, for the info about a skill. The
// words in brackets are numbers of its rule.
var statusTexts = [statusCount]string{
	Poison:  "Each Poison takes {hp} HP every second for {time} seconds.",
	Burn:    "Each Burn takes {hp} HP every second, until {time} seconds after the last one.",
	Bleed:   "Takes {hp} HP every second.",
	Slow:    "Moves load {n}% slower.",
	Weak:    "Hits do {n}% less damage.",
	Cracked: "Each Cracked adds {n}% to the damage of every hit taken, for {time} seconds.",
	Blind:   "The next attack within {time} seconds misses.",
	Hex:     "Each move of the foe uses up one Hex and costs it {n} HP.",
	Shield:  "Takes the damage of hits instead of your HP, for {time} seconds.",
	Regen:   "Heals {hp} HP every second.",
	Haste:   "Your moves load {n}% faster.",
	Rage:    "Each Rage adds {n}% to your damage for {time} seconds.",
	Veil:    "Your next hit within {time} seconds does {n}% more damage.",
	Decoy:   "Each Decoy makes one attack of the foe miss.",
	Thorns:  "Whoever hits you loses {n} HP.",
	Ally:    "Each strikes for {hp} every {every} seconds, stays for {time} and takes {n}% off the hits of the foe.",
}

// termTexts explain the other words that skills use.
var termTexts = map[string]struct{ name, text string }{
	termCombo:     {"Combo", fmt.Sprintf("Use the skill again within %v seconds for its next move.", chainWindow.Seconds())},
	termFollow:    {"Next", "Helps your next move with another skill and is used up by it."},
	termLink:      {"Link", "Works as long as the effect that it names is active."},
	termPassive:   {"Passive", "Works on its own while the skill is equipped."},
	termLasting:   {"This fight", "Starts when you use the skill and works until the fight ends."},
	termInterrupt: {"Interrupt", fmt.Sprintf("Stops what the foe is loading and dazes it, at most every %v seconds.", steadyTime.Seconds())},
	termEarly:     {"Early finish", "Press any skill just before the ring is full, and your move lands at once."},
	termBig:       {"Big move", "A heavy move that takes long to load."},
	termDebuff:    {"Debuff", "A harmful effect that stays for a while."},
	termBuff:      {"Buff", "A helpful effect that stays for a while."},
	termEnergy:    {"Energy", fmt.Sprintf("Pays for skills, and you can hold up to %d.", MaxEnergy)},
	termCooldown:  {"Cooldown", "The time until you can use a skill again."},
}

// guideText is an entry of the guide that everybody can read: the key of its sign and
// what it says. The words of termTexts need only their key.
type guideText struct{ Key, Name, Text string }

// guideFights explain a fight, in the order in which one gets to know it.
var guideFights = []guideText{
	{"ring", "Ring", "It fills while your move loads, and the move lands when it is full."},
	{Key: termEarly},
	{"parry", "Parry", "A perfect finish while the foe loads a big move takes most of its damage away."},
	{"tooearly", "Too early", "If you load another skill before the marked end of the ring, the skill that loads is lost."},
	{"health", "Health", "Each of the ten flowers is a tenth of your HP."},
	{"basic", "Basic attack", "It goes on by itself, gives energy with every hit and waits while a skill loads."},
	{Key: termEnergy},
	{Key: termCooldown},
	{Key: termCombo},
	{Key: termBig},
	{Key: termInterrupt},
	{Key: termFollow},
	{Key: termLink},
	{Key: termPassive},
	{Key: termLasting},
	{Key: termBuff},
	{Key: termDebuff},
	{"counter", "Counter", "It counts your moves in a row, and an early finish counts twice."},
	{"level", "Level", "You grow stronger with every level until the trip ends."},
	{"overtime", "Long fights", fmt.Sprintf("After %v seconds the foe hits harder and harder.", overtimeAfter.Seconds())},
}

// guideTravel explain everything around the fights.
var guideTravel = []guideText{
	{"trip", "Trip", "You keep the gold and the experience of a trip only if you beat the boss."},
	{"rank", "Rank", "Trips you win and quests bring experience, and new ranks open new places."},
	{"gold", "Gold", "It pays for supplies, for scouts and for better equipment."},
	{"supplies", "Supplies", "A trip into any area but the first one costs some."},
	{"day", "Day and night", fmt.Sprintf("A day ends after %d trips or a lost one, and in the morning you find some supplies.", TripsPerDay)},
	{"gear", "Equipment", "Each of the five pieces holds one skill and helps you a little."},
	{"scouts", "Scouts", fmt.Sprintf("%d boss fights or hired scouts in an area bring a lunch tin.", ScoutSteps)},
	{"tins", "Lunch tins", fmt.Sprintf("Each one holds %d skills, %d scrap and a shard.", skillsPerPack, scrapPerPack)},
	{"scrap", "Scrap", fmt.Sprintf("It puts new skills into your equipment, and %d scrap parts make one.", PartsPerScrap)},
	{"shards", "Shards", "You need one to equip a great skill."},
	{"trader", "Trader", "Sells supplies and scrap, and buys the scrap you can spare."},
	{"quests", "Quests", "The people of the village ask for help and pay for it."},
	{"smith", "Smith", "Makes your equipment better for gold and scrap."},
	{"challenges", "Challenges", "Each one that you finish pays gold."},
	{"achievements", "Achievements", "They count over all trips and pay supplies."},
	{"parts", "Ship parts", "The bosses have what the ship needs to fly."},
}

// These come only when they matter.
var (
	guideDuo     = guideText{"duo", "Duo", "Weapon and jewelry are his, gloves and armor are hers."}
	guideNights  = guideText{"nights", "Special trips", "Some areas change from trip to trip once their boss is beaten."}
	guideFavours = guideText{"favours", "Favours", "Every quest pays one, and the trader in Highbough takes them instead of gold."}
	guideLoud    = guideText{"loud", "Loud moves", "A perfect, an interruption, a big move that hits and a follow-up that is used."}
	guideTides   = guideText{"tides", "Tides", "At high tide all bars load faster, and at low tide big moves hit harder."}
	guideStamps  = guideText{"stamps", "Stamped rules", "A rule on the floor holds for both until you finish a costly move early."}
	guideRing    = guideText{"helpers", "Helpers at the ring", "Moves that land fill the sign beside you, perfect ones twice, and a full sign calls your helper."}
	guideHooks   = guideText{"hooks", "Loadouts", "A hook in the ship holds the skills of all pieces under one name."}
	guideForks   = guideText{"forks", "Forks", "A drifted road has a stronger foe and more loot."}
	guideGems    = guideText{"gems", "Gems", fmt.Sprintf("%d shards of a kind make a gem, which adds a small effect to a piece of equipment.", CutPrice)}
)

// NameTabs are where the names for loadouts come from.
var NameTabs = [...]string{"In this loadout", "Skills", "Effects"}

// hooksAfter is the area whose boss has to be beaten before loadouts can be saved.
const hooksAfter = "earth"

// sleeper is a skill that is of use before the player knows all of its effects.
type sleeper struct {
	Without []Status
	Text    string // as long as one of them is missing, empty if nothing changes
}

// sleepers are those skills. All others wait until everything is known.
var sleepers = map[string]sleeper{
	"basic_poison": {[]Status{Slow}, "Give the foe 3 Poison."},
	"basic_heavy":  {[]Status{Cracked}, "One huge blow for 30."},
	"fire_sear":    {[]Status{Burn}, "Heal 18."},
	"fire_sunfall": {[]Status{Burn}, "Call down a small sun for 42 damage."},
	"fire_ash":     {[]Status{Thorns}, "Shield 16."},
	"wild_claw":    {[]Status{Bleed}, "Three claws, each stronger than the last."},
	"wild_wolves":  {[]Status{Bleed}, ""},
	"wild_croc":    {[]Status{Bleed}, "Bite for 26."},
	"wild_shell":   {[]Status{Thorns}, "Shield 16."},
	"ritual_bell":  {[]Status{Ally}, "One slow toll."},
	"ritual_meal":  {[]Status{Ally}, "Heal 20."},
	"ritual_ward":  {[]Status{Weak}, "Hit for 10 and Shield 16."},
	"clock_rewind": {[]Status{Haste}, "Heal 14 and cut cooldowns by 4 seconds."},
	"clock_shell":  {[]Status{Thorns}, "Shield 16."},
	"neon_rail":    {[]Status{Cracked}, "Hit for 28, or for 38 if you hold 10 energy."},
	"neon_glitch":  {[]Status{Decoy}, "Hit for 21."},

	"shadow_dagger": {[]Status{Blind}, "Two quick cuts."},
	"shadow_sip":    {[]Status{Veil}, "Hit for 10 and heal 12."},

	"illusion_shard":  {[]Status{Decoy}, "One quick throw."},
	"illusion_tea":    {[]Status{Decoy}, "Heal 19."},
	"illusion_door":   {[]Status{Blind}, "Hit for 18 and crack the armour."},
	"illusion_mirage": {[]Status{Decoy}, "Hit for 24."},

	"mesmer_whip":   {[]Status{Hex}, "Three lashes."},
	"mesmer_fright": {[]Status{Weak}, "Hit for 19, or for 43 during a big move."},
	"mesmer_calm":   {[]Status{Slow}, "Hit for 17 and remove a buff."},

	"forest_sap":   {[]Status{Regen}, "Heal 20."},
	"forest_bloom": {[]Status{Regen}, "Heal 22."},
	"forest_roots": {[]Status{Slow}, "Interrupts and hits for 14."},
	"forest_oak":   {[]Status{Regen}, "A tree falls for 28."},

	"earth_slide": {[]Status{Slow}, "Three rocks hit for 9 each."},

	"frost_breath": {[]Status{Weak}, "Hit for 17 and slow for 4 seconds."},

	"storm_rain": {[]Status{Regen}, "Heal 18, or 24 if finished early."},
	"storm_eye":  {[]Status{Haste}, "Hit for 20."},

	"shore_tea":       {[]Status{Regen}, "Heal 16."},
	"shore_driftwood": {[]Status{Regen}, "Shield 8."},
	"picnic_sandwich": {[]Status{Regen}, "Heal 22."},
	"fair_popcorn":    {[]Status{Regen}, "Heal 17."},
}

// What goes first when only some can be removed.
var (
	cleanseOrder = []Status{Burn, Poison, Bleed, Hex, Cracked, Weak, Slow, Blind}
	stripOrder   = []Status{Rage, Haste, Shield, Veil, Decoy, Thorns, Regen, Ally}
)

// What the hero starts out with, and what every player owns besides, as soon as its
// effects are known.
var (
	defaultLoadout = Loadout{"basic_blade", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}
	starterSkills  = []string{"basic_jab", "basic_blood", "basic_poison"}
)

// How a lunch tin is opened. Players see it often, so it is short.
const (
	TinLift     = 450 * time.Millisecond // the strap and the lid
	TinTurns    = 950 * time.Millisecond // a rivet rolls out and turns on its edge
	TinShake    = 550 * time.Millisecond // a double before it breaks
	TinHop      = 320 * time.Millisecond // a part on its way into its notch
	tinApart    = 450 * time.Millisecond // from one rivet to the next
	tinHopApart = 80 * time.Millisecond
	tinPress    = 550 * time.Millisecond // a full row becomes scrap
	tinRest     = 250 * time.Millisecond
)

// scoutLines are what a scout says about the first lunch tin from an area.
var scoutLines = map[string]string{
	"basic":     "It smells of grass and a little of cheese.",
	"fire":      "The lid was still warm.",
	"wild":      "An ape wanted to trade for it.",
	"ritual":    "Somebody down there said thank you.",
	"clockwork": "The lid clicks thirteen times.",
	"neon":      "I only had to say please to the door.",
	"shadow":    "Somebody had tucked the tin in.",
	"illusion":  "I saw three of me carry this tin.",
	"mesmer":    "I put it down as quietly as I could.",
	"forest":    "A tree handed me the tin and shook my hand.",
	"earth":     "The tin was filed under medium pebbles.",
	"frost":     "I had to skate back twice for the lid.",
	"storm":     "The tin tickles when you hold both rivets.",
	"square":    "They wanted to stamp the tin, so I ran.",
	"alley":     "The tin is red under the paint.",
	"office":    "I had to sign for my own tin.",
	"parcel":    "It was the only box with a dent.",
	"mail":      "I dreamed of a tin and woke up with one.",
	"freight":   "It floated up to me and burped.",
	"doors":     "It was behind the ninth door I knocked on.",
	"noses":     "I paid two buttons and sneezed once.",
	"july":      "A seal watched me the whole time.",
	"kitchen":   "Both bakers say the tin was theirs.",
	"crystal":   "I called for a tin, and one rolled out.",
	"shore":     "I found the tin because it was not white.",
	"paint":     "I have no word for the colour of this tin.",
	"picnic":    "Six hundred ants carried the tin to me.",
	"fair":      "Nobody clapped when I won the tin.",
	"jokes":     "The tin giggled until I opened it.",
	"house":     "The tin lay under the bed, with slippers on.",
	"post":      "They wanted to post me together with the tin.",
	"waiting":   "I had to take a number for this tin.",
	"lane":      "The tin was bigger than me this time.",
	"noon":      "I find this tin every noon.",
	"supper":    "It was under the table, next to a snail.",
	"shelf":     "There was cheese under the lid.",
	"plot":      "Both neighbours insisted that I take it.",
	"hedge":     "I rang, and the tin was put outside.",
	"hall":      "They voted that I had found it already.",
}

// packLots is the loot table of the booster packs: how many lots a skill of each kind
// has. Skills that everybody owns anyway have starterLot.
var packLots = map[string]int{Auto: 4, Heal: 4, Attack: 4, Support: 4, Elite: 2}

const starterLot = 1

// rareSkills are in no pack. The boss of their area drops them: one great move for
// each area but the first.
var rareSkills = []string{
	"fire_sunfall", "wild_croc", "ritual_howl", "clock_spring", "neon_rail", "shadow_end",
	"illusion_mirage",
	"mesmer_fright",
	"forest_oak", "earth_crash", "frost_icicle", "storm_bolt",
	"square_blow", "alley_print", "office_stamp",
	"parcel_heavy", "mail_return", "freight_express",
	"doors_load", "noses_drop", "july_flop",
	"kitchen_iron", "crystal_geode",
	"shore_wave", "paint_tins", "picnic_crown",
	"fair_shoes", "jokes_cushion", "house_slam", "post_cart", "waiting_knot",
	"lane_kart", "noon_castle", "supper_ten",
	"shelf_anchor",
	"plot_turnip", "hedge_sweater", "hall_counter",
}

// given are those that are in no pack either: a scene hands them out, see Scene.Gives.
var given = map[string]string{"shelf_plate": "Breakfast on the shore"}

// GivenAt names the scene that hands the skill out, or is empty for all others.
func (s *Skill) GivenAt() string { return given[s.ID] }

// Pieces is what the heroes wear, one piece for each skill of a loadout.
var Pieces = [...]Piece{
	{ID: "old_sword", Kind: Auto, Name: "Old Dagger", Text: "Early finish %d%% longer", Trait: Effect{Do: doModify, Stat: statGate, Amount: 5}},
	{ID: "work_gloves", Kind: Heal, Hers: true, Name: "Work Gloves", Text: "Heals %d%% more", Trait: Effect{Do: doModify, Stat: statHealing, Amount: 5}},
	{ID: "plain_amulet", Kind: Elite, Name: "Plain Amulet", Text: "%d%% more damage", Trait: Effect{Do: doModify, Stat: statDamage, Amount: 5}},
	{ID: "dented_armor", Kind: Support, Hers: true, Name: "Dented Armor", Text: "%d%% less damage taken", Trait: Effect{Do: doModify, Stat: statDamageTaken, Amount: -5}},
	{ID: "old_shoes", Kind: Attack, Name: "Old Shoes", Text: "Skills ready %d%% sooner", Trait: Effect{Do: doModify, Stat: statCooldown, Amount: 5}},
}

// Improvements are the levels the smith can add to every piece.
var Improvements = []Improvement{
	{Gold: 60, Scrap: 3, Talk: "Listens now."},
	{Gold: 120, Scrap: 5, Talk: "Knows your hand."},
	{Gold: 200, Scrap: 8, Talk: "Can't teach it more."},
}

// Quests are what the people of the village ask for, one after the other. Those of
// a shut area are left out until the next round.
var Quests = []Quest{
	{"hat", "Miller", "They ate my Sunday hat.", beatFoes(10, "basic"), Reward{Gold: 30, Scrap: 1}, nil, nil},
	{"clean", "Lookout", "Clean work, please, I'm watching.", finishPerfect(25), Reward{Scrap: 3}, nil, nil},
	{"loud", "Smith", "Big moves wake baby.", stopMoves(5), Reward{Gold: 40}, nil, nil},
	{"evening", "Miller", "One quiet evening, then I'll sleep.", winRuns(1, "basic"), Reward{Shards: 1, Gold: 20}, nil, nil},
	{"road", "Trader", "Make the road safe, I'll pay a share.", beatFoes(20, ""), Reward{Supplies: 3}, nil, nil},
	{"coal", "Smith", "Good coal over there.", winRuns(1, "fire"), Reward{Shards: 1, Scrap: 2}, nil, nil},
	{"fruit", "Trader", "That's where my best fruit grows.", beatFoes(15, "wild"), Reward{Supplies: 4}, nil, nil},
	{"rhythm", "Smith", "Iron wants rhythm.", finishPerfect(80), Reward{Scrap: 6}, nil, nil},
	{"bell", "Lookout", "Bell ringing at night, owner unknown.", winRuns(1, "ritual"), Reward{Shards: 1, Gold: 60}, nil, nil},
	{"late", "Miller", "Ask them why my clock keeps nodding off.", beatFoes(20, "clockwork"), Reward{Gold: 120}, nil, nil},
	{"shadow", "Lookout", "Big bird, overhead, second time.", stopMoves(15), Reward{Gold: 70, Supplies: 2}, nil, nil},
	{"light", "Lookout", "Lights over there, all night long.", winRuns(1, "neon"), Reward{Shards: 2}, nil, nil},
	{"pillows", "Trader", "Nobody who's awake buys a pillow.", winRuns(1, "shadow"), Reward{Gold: 90}, nil, nil},
	{"sand", "Smith", "Find out how they melt sand.", beatFoes(20, "illusion"), Reward{Scrap: 4}, nil, nil},
	{"quiet", "Miller", "My clock ticks softer since you went there.", winRuns(1, "mesmer"), Reward{Shards: 1}, nil, nil},
	{"umbrellas", "Trader", "Forty umbrellas in stock, bring me rain.", winRuns(1, "storm"), Reward{Gold: 100}, nil, nil},
	{"waves", "Smith", "Need iron from the sea.", beatFoes(20, "earth"), Reward{Scrap: 5}, nil, nil},
	{"tide", "Miller", "Does the tide move mills as well?", winRuns(1, "forest"), Reward{Shards: 1}, nil, nil},
	{"receipts", "Trader", "They want receipts for all the jokes I sold.", beatFoes(20, "alley"), Reward{Scrap: 5}, nil, nil},
	{"stand", "Miller", "Go and stand on the meadow, I'd only lie down.", winRuns(1, "square"), Reward{Gold: 110}, nil, nil},
	{"ticks", "Inspector Stamp", "Everything that goes home gets a tick.", beatFoes(20, "parcel"), Reward{Scrap: 6}, nil, nil},
	{"look", "Trader", "I won't sell it, just let me look.", winRuns(1, "mail"), Reward{Gold: 120}, nil, nil},
	{"lamplight", "Keeper", "Two buckets for the lighthouse, please.", winRuns(1, "freight"), Reward{Shards: 1}, nil, nil},
	{"floor", "Lookout", "Light on floor thirteen, which does not exist.", winRuns(1, "office"), Reward{Shards: 1}, nil, nil},
}

// halfway is what somebody says in the fight once half of a quest is done.
var halfway = map[string]string{
	"shade":   "Hopper: I packed the grass, but not the smell.",
	"blanket": "Patchwork: Is this a heart or a potato?",
	"numbers": "The clock still says five to five.",
	"refund":  "Crate: Something in me is still ticking.",
	"awake":   "Soot Owl: Somebody here dreams of me.",
	"boxes":   "The crates have started to slosh in time.",

	"nose":       "One of the doors has been opened from inside.",
	"footprints": "Pepper Mill: I am sorry about your cousin.",
	"towel":      "The ball has moved by the width of a thumb.",

	"halfhill": "Sugar Porter: I will not put this down for anybody.",
}

// Tales are the stories the people of the village tell in their quests. The keys are
// saved.
var Tales = []Tale{
	{
		{"flour", "Miller", "My mill makes flour without any grain.", beatFoes(15, "basic"), Reward{Gold: 30, Shards: 1}, nil, []string{"Miller: This flour is so good it keeps me awake."}},
		{"soup", "Miller", "The mill turns faster when you fight.", stopMoves(8), Reward{Gold: 60}, nil, []string{"Miller: My soup stayed in the bowl, thank you."}},
		{"minute", "Miller", "Ask why the mill stops a minute each night.", beatFoes(25, "clockwork"), Reward{Gold: 100, Shards: 1}, nil, []string{"Miller: They don't know what drives my mill either."}},
		{"chair", "Miller", "There's a hum under my floor when you come.", winRuns(3, ""), Reward{Gold: 120, Supplies: 4}, nil, []string{"Miller: I've put a chair down there, in case it's tired."}},
	},
	{
		{"stars", "Lookout", "I've got the sky, you take the ground.", beatFoes(25, ""), Reward{Gold: 50}, nil, []string{"Lookout: All stars present, moons, one."}},
		{"moon", "Lookout", "Ask the dead what they know about the moon.", winRuns(1, "ritual"), Reward{Gold: 60, Shards: 1}, nil, []string{"Lookout: They asked which moon, noted."}},
		{"dial", "Lookout", "Old dial, painted moons, count them.", winRuns(1, "clockwork"), Reward{Gold: 80, Shards: 1}, nil, []string{"Lookout: Two moons on the dial, one painted over."}},
		{"ladder", "Lookout", "Ladder up, hold it steady.", finishPerfect(100), Reward{Gold: 150, Scrap: 4}, nil, []string{"Lookout: Second moon, sold by a bird, page left empty."}},
	},
	{
		{"stayed", "Smith", "I left the works, she stayed.", winRuns(1, "fire"), Reward{Gold: 40, Shards: 1}, nil, []string{"Smith: Still warm, is she, good."}},
		{"noise", "Smith", "Her little ones follow noise, same as mine.", beatFoes(20, "fire"), Reward{Scrap: 3, Shards: 1}, nil, []string{"Smith: Told baby about them, got a laugh."}},
		{"lid", "Smith", "Making her a lid, need a clean edge.", finishPerfect(60), Reward{Scrap: 6}, nil, []string{"Smith: Hands still know her size."}},
		{"hum", "Smith", "Can't hear her hum over the loud ones.", stopMoves(10), Reward{Gold: 120, Scrap: 4}, nil, []string{"Smith: Same tune I hum to baby."}},
	},
	{
		{"candles", "Trader", "Are my castle candles really from a castle?", beatFoes(15, "ritual"), Reward{Gold: 60, Shards: 1}, nil, []string{"Trader: A chapel with no roof, I'll call it a castle."}},
		{"green", "Trader", "I sell it as very green, go and check.", winRuns(1, "wild"), Reward{Supplies: 4, Shards: 1}, nil, []string{"Trader: Greener than I said, so I'll raise the price."}},
		{"button", "Trader", "I was paid with a button, find me its coat.", beatFoes(20, "neon"), Reward{Gold: 100, Shards: 1}, nil, []string{"Trader: The teal coat paid twice and ate once."}},
		{"enormous", "Trader", "Make it safe, I want to go there myself.", beatFoes(40, ""), Reward{Gold: 100, Supplies: 5}, nil, []string{"Trader: One whole ladder down I went, it was enormous."}},
	},
}

func init() {
	for _, s := range slices.Concat(magpieSkills, keeperSkills, divaSkills, hushSkills, puddleSkills, stampSkills, gavelSkills, claimantSkills, dealerSkills, nanaSkills, []*Skill{captainKite, shovelPile}) {
		s.link()
	}
	setByID("clockwork").Boss.own = keeperSkills
	setByID("mesmer").Boss.own = divaSkills
	setByID("shadow").Boss.naps = true
	setByID("forest").Boss.waits = "forest_oak"
	setByID("earth").Boss.drifts = true
	setByID("storm").Boss.answer = captainKite
	setByID("illusion").Boss.mirrors = true
	setByID("square").Boss.stretches = true
	setByID("square").Boss.stamps = stampPlan{rules: []Rule{SmallSteps}, lasts: stampLasts, rest: stampRest, big: true}
	setByID("alley").Boss.mimics = true
	setByID("office").Boss.files = true
	setByID("fire").Boss.little = []EnemyKind{littleWick, littleWick}
}

// Area is a place to explore: a row of stages with a boss at the end. Its
// name, its enemies and the skills to find there come from its set.
type Area struct {
	*Set
	Supplies  int    // cost to enter
	Rank      int    // rank needed to enter
	Parts     int    // of the ship needed to enter
	After     string // the area whose boss has to be beaten before, maybe none
	Quest     string // the quest of the host that has to be done before, maybe none
	Stages    int
	Gold      int         // per enemy
	Cold      int         // so much percent harder the foes strike until the player knows Burn
	Teaches   Status      // the effect the player learns from the first victory, maybe none
	Unspoiled bool        // and its foes do without it until then
	Instead   string      // the key of a challenge that opens what comes next as well as the boss does, maybe none
	Won       string      // what is written over a victory instead of the usual words
	Lost      string      // the same for a defeat
	Alone     bool        // one champion for each side: his partner only watches
	Duel      bool        // only one fight, against somebody who gets away
	Hall      bool        // it is fought before an audience, see Hall
	Rescue    bool        // the finale of the first saga, see rescue
	Lid       bool        // the finale on the market, see Lid
	Moody     bool        // its foes have moods, see Temper
	Crooked   bool        // the upper floors lean, see House
	Search    bool        // one box has to be found before the first trip
	Guests    []EnemyKind // old friends from other areas who fight here as well
	Rules     []Rule      // that are stamped on the floor there, see Stamps
	Forks     Forks       // where the road splits, see Fork
	Opening   Scene       // before the first trip: who waits there and what the fight is about, maybe none
	Midway    Midway      // a scene in the middle of a run, maybe none
	Pulls     bool        // a current goes through the ring instead of the tides, see Pull
	FirstTin  bool        // the first victory brings a tin at once, because there is only one run
	Hails     []string    // what is said before the very first fight, by the foe who begins
	Words     []string    // what is said before the first fight with the boss, one line for every press

	Challenges []Challenge
}

// Reward is the gold for each challenge.
func (a Area) Reward() int { return a.Gold * challengeGold }

// allAreas lists every area in the order they unlock.
var allAreas = slices.Concat(homeAreas, depotAreas, augustAreas, roundsAreas, bayAreas, picnicAreas, guffawAreas, houseAreas, postAreas, yesterdayAreas, shelfAreas, evenAreas)

// homeAreas are those of the first four worlds.
var homeAreas = []Area{
	{Set: setByID("basic"), Teaches: Poison, Supplies: 0, Rank: 1, Stages: 8, Gold: 5, Words: []string{
		"Ship: That door is my hatch, it fell on her meadow.",
		"Locust: Finders keepers, it's my door now.",
		"Locust: And guess what's behind it, a bigger meadow.",
		"Tau: My ship's behind it, and it needs that door.",
		"Locust: Then try and take it off me.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Locust")},
		{"perfects", perfectsInARow(5)},
		{"poison", foeHas(9, Poison, "Poison")},
		{"stops", stopBigMoves(5)},
		{"healthy", winHealthy(80)},
	}},
	{Set: setByID("fire"), Cold: 30, Supplies: 2, Rank: 2, Stages: 10, Gold: 8, Words: []string{
		"Ship: The fire inside her is my hearth.",
		"Foundry Mother: Down my chimney it came, little one.",
		"Foundry Mother: Now it keeps my little ones warm.",
		"Tau: I'm sorry, my ship can't fly without it.",
		"Foundry Mother: Past me first, and eat something.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Foundry Mother")},
		{"burn", foeHas(5, Burn, "Burn")},
		{"hit", hitFor(120)},
		{"stops", stopBigMoves(7)},
		{"time", winWithin(65 * time.Second)},
	}},
	{Set: setByID("wild"), Teaches: Rage, Supplies: 2, Rank: 2, Stages: 10, Gold: 8, Words: []string{
		"Ship: She has swallowed my scanner.",
		"Mantis: With it I smell the whole jungle at night.",
		"Mantis: Nobody sneaks up on me with it.",
		"Tau: My ship can't see a thing without it.",
		"Mantis: A big bird asked too, he stank of coins.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Mantis")},
		{"wolves", heroHas(2, Ally, "Helpers")},
		{"counter", movesInARow(80)},
		{"unhurt", unhurtFight()},
		{"noheal", winWithoutHealing()},
	}},
	{Set: setByID("ritual"), Teaches: Ally, Supplies: 4, Rank: 3, Stages: 12, Gold: 12, Guests: []EnemyKind{kindOf("wild", "spider").strong(18)}, Words: []string{
		"Ship: Those are the bunks from my cabin.",
		"Lich: My dead had no bed for a hundred years.",
		"Lich: Now they queue to lie down, just once.",
		"Tau: I'd like to lie down too, please.",
		"Lich: Then defeat me, sir, and skip the queue.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Lich")},
		{"perfects", perfectsInARow(12)},
		{"helpers", heroHas(3, Ally, "Helpers")},
		{"time", winWithin(75 * time.Second)},
		{"set", winWithSet("ritual")},
	}},
	{Set: setByID("clockwork"), Supplies: 5, Rank: 4, Stages: 12, Gold: 14, Guests: []EnemyKind{kindOf("fire", "bellows").strong(27)}, Words: []string{
		"Ship: My engine is stuck in his big clock.",
		"The Timekeeper: It struck twelve, and things fell.",
		"The Timekeeper: So I stopped it with your engine.",
		"Tau: Those things were bits of my ship.",
		"The Timekeeper: It is 11:59 now, and nothing falls.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("The Timekeeper")},
		{"perfects", perfectsInARow(14)},
		{"stops", stopBigMoves(6)},
		{"time", winWithin(75 * time.Second)},
		{"set", winWithSet("clockwork")},
	}},
	{Set: setByID("neon"), Teaches: Cracked, Supplies: 6, Rank: 5, Stages: 12, Gold: 16, Guests: []EnemyKind{kindOf("clockwork", "windup").strong(20)}, Words: []string{
		"Ship: My core lights every sign in this street.",
		"Mainframe: Item found at our door, in the rain.",
		"Mainframe: Without it, all signs go dark.",
		"Tau: And without it my ship can't take off.",
		"Mainframe: Then one of us goes dark tonight.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Mainframe")},
		{"counter", movesInARow(150)},
		{"time", winWithin(75 * time.Second)},
		{"cracked", winHealthy(75)}, // the key is older than the goal
		{"set", winWithSet("neon")},
	}},
	{Set: setByID("shadow"), Opening: mayorOpening, After: "dawn", Supplies: 6, Stages: 12, Gold: 17, Guests: []EnemyKind{kindOf("neon", "scrapcat").strong(30)}, Words: []string{
		"Night Mayor: You ring very late... or very early.",
		"Riva: You cut up our cloak and rent it out.",
		"Night Mayor: One night each, for all who lie awake...",
		"Tau: I'm sorry, the Baron finds our ship without it.",
		"Night Mayor: Then he finds it... my town needs rest.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Night Mayor")},
		{"unhurt", unhurtFight()},
		{"perfects", perfectsInARow(15)},
		{"time", winWithin(75 * time.Second)},
		{"set", winWithSet("shadow")},
	}},
	{Set: setByID("illusion"), Opening: sixOpening, Parts: 7, Quest: "thieves", Supplies: 7, Stages: 12, Gold: 18, Guests: []EnemyKind{kindOf("clockwork", "windup").strong(21)}, Words: []string{
		"Ringmaster: Behold! Five of us, and one is real!",
		"Tau: Our projector made the other four.",
		"Ringmaster: It's the only one who knows which I am!",
		"Riva: Look it up, then give it back.",
		"Ringmaster: I'm afraid it isn't me.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Ringmaster")},
		{"hit", hitFor(130)},
		{"interrupt", stopBigMoves(6)},
		{"counter", movesInARow(150)},
		{"set", winWithSet("illusion")},
	}},
	{Set: setByID("mesmer"), Opening: ariaOpening, Parts: 8, Quest: "laughter", Supplies: 7, Stages: 12, Gold: 19, Guests: []EnemyKind{kindOf("ritual", "phantom").strong(24)}, Words: []string{
		"The Diva: Tonight I sing until you stop me, darling.",
		"Tau: You sing with the voice of our ship.",
		"The Diva: Mine is forbidden, so what else is left?",
		"Riva: Yours, it was never gone.",
		"The Diva: Then win, and I will have to use it.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("The Diva")},
		{"noheal", winWithoutHealing()},
		{"healthy", winHealthy(60)},
		{"burn", foeHas(6, Burn, "Burn")},
		{"time", winWithin(80 * time.Second)},
	}},
	{Set: setByID("forest"), After: "hush", Supplies: 7, Stages: 10, Gold: 20, Guests: []EnemyKind{kindOf("wild", "spider").strong(27)}, Hails: []string{
		"Sporecap: Wipe your feet, this forest is new.",
		"Riva: It's new because it grew out of our ship.",
		"Sporecap: Then you should know where the mat is.",
	}, Words: []string{
		"Ship: My garden fell here and became a forest.",
		"Old Stag: I lay down here alone, for so many years.",
		"Old Stag: Now I have roots, leaves and company.",
		"Riva: We only need the garden, your trees can stay.",
		"Old Stag: That is what they say, before they dig.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Old Stag")},
		{"light", perfectsAtHighTide(20)},
		{"stops", stopBigMoves(4)},
		{"time", winWithin(60 * time.Second)},
		{"set", winWithSet("forest")},
	}},
	{Set: setByID("earth"), Parts: 10, Quest: "nets", Supplies: 7, Stages: 10, Gold: 21, Guests: []EnemyKind{kindOf("wild", "troll").strong(30)}, Hails: []string{
		"Pebbler: Halt, you are standing in my collection.",
		"Tau: Sorry, aren't these all the same stone?",
		"Pebbler: A thief would say exactly that.",
	}, Words: []string{
		"Ship: My keel is the arm of that crane.",
		"Quarry King: I dig harbours, then the sea comes back.",
		"Quarry King: With this arm I dig twice as fast.",
		"Tau: But you've got forty-one harbours.",
		"Quarry King: Then the forty-second will be right.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Quarry King")},
		{"heavy", bigHitsAtLowTide(12)},
		{"healthy", winHealthy(75)},
		{"unhurt", unhurtFight()},
		{"set", winWithSet("earth")},
	}},
	{Set: setByID("frost"), Teaches: Slow, Parts: 11, Quest: "dinner", Supplies: 8, Stages: 12, Gold: 22, Hails: []string{
		"Ice Fisher: Not so loud, something is biting.",
		"Tau: What do you catch here, if anything?",
		"Ice Fisher: Boots, but only left ones.",
	}, Words: []string{
		"Ship: My cooling froze the last water of this sea.",
		"Lake Queen: This is our last water, my ice guards it.",
		"Riva: Our ship's been boiling without that.",
		"Tau: We fried an egg on the stairs.",
		"Lake Queen: Then I must ask you to leave, politely.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Lake Queen")},
		{"cold", beatSlowed()},
		{"perfects", perfectsInARow(14)},
		{"noheal", winWithoutHealing()},
		{"set", winWithSet("frost")},
	}},
	{Set: setByID("storm"), Parts: 12, Quest: "ferry", Supplies: 8, Stages: 12, Gold: 23, Guests: []EnemyKind{kindOf("basic", "blue_hopper").strong(rainPower)}, Hails: []string{
		"Deckhand: All aboard, we sail when the sea is back.",
		"Riva: And if it never comes back?",
		"Deckhand: Then we're just very early.",
	}, Words: []string{
		"Ship: My antenna sits on top of his mast.",
		"Old Captain: Nights, I hear the lost sea in it.",
		"Old Captain: Take it, and I'd never hear her again.",
		"Tau: But our ship can't hear anybody.",
		"> Take it off",
		"Old Captain: Show me what my scarf has learned.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Old Captain")},
		{"three", stopBoss(3, "Interrupt 3 lightnings")},
		{"counter", movesInARow(150)},
		{"time", winWithin(75 * time.Second)},
		{"set", winWithSet("storm")},
	}},
	{Set: setByID("square"), After: "bath", Supplies: 8, Stages: 10, Gold: 24, Rules: []Rule{SmallSteps}, Opening: squareOpening, Guests: []EnemyKind{
		kindOf("basic", "hopper").strong(33), kindOf("basic", "blue_hopper").strong(33), kindOf("basic", "gnome").strong(30),
	}, Words: []string{
		"Riva: He cut out the meadow and rolled it up.",
		"Tau: You sound almost impressed.",
		"Riva: It's a very tidy roll.",
		"The Surveyor: The Claimant wants it to 3 decimals.",
		"The Surveyor: Hands off until I am done, in 9 years.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Surveyor")},
		{"objection", liftRules(8)},
		{"time", winWithin(65 * time.Second)},
		{"healthy", winHealthy(75)},
		{"unhurt", unhurtFight()},
	}},
	{Set: setByID("alley"), After: "square", Quest: "shade", Supplies: 8, Stages: 10, Gold: 25, Rules: []Rule{NoRepeats}, Opening: alleyOpening, Guests: []EnemyKind{
		kindOf("neon", "scrapcat").strong(30), kindOf("neon", "patchwork").strong(30), kindOf("neon", "doorman").strong(21),
	}, Words: []string{
		"Riva: She's taken all the red out of the city.",
		"Miss Beige: People laughed at my colours, you know.",
		"Miss Beige: Beige is so restful, nobody laughs at it.",
		"Tau: Nobody laughs at anything any more.",
		"Miss Beige: The last red, how brave. Hand it over.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Miss Beige")},
		{"twice", withoutBounce("Miss Beige")},
		{"stops", stopBigMoves(5)},
		{"perfects", perfectsInARow(14)},
		{"noheal", winWithoutHealing()},
	}},
	{Set: setByID("office"), After: "alley", Quest: "blanket", Supplies: 8, Stages: 10, Gold: 26, Rules: []Rule{PleaseWait}, Opening: officeOpening, Guests: []EnemyKind{
		kindOf("square", "clip"), kindOf("alley", "paper_stack"), kindOf("clockwork", "polisher").strong(30), kindOf("illusion", "ticket_man").strong(22),
	}, Hails: []string{
		"Water Cooler: Have you heard about the Archivist?",
		"Riva: No, and we're in a hurry.",
		"Water Cooler: He eats lunch with the cabinets.",
	}, Words: []string{
		"Riva: No file, and they can't call our number.",
		"Tau: You've gone very quiet.",
		"Riva: Let's just get the file.",
		"The Archivist: Awful business, a file went missing.",
		"The Archivist: Since then no paper leaves this room.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Archivist")},
		{"overtime", winUnder(PleaseWait)},
		{"time", winWithin(70 * time.Second)},
		{"set", winWithSet("office")},
		{"counter", movesInARow(150)},
	}},
}

// Areas are the ones that can be explored, world after world.
var (
	greenAreas = allAreas[:6:6]
	duskAreas  = allAreas[6:9:9]
	lowAreas   = allAreas[9:13:13]
	caseAreas  = allAreas[13:16:16]
	Areas      = allAreas[:39:39]
)

// finds are what the bosses give back, in the order of the areas. Those of the first world
// open by rank, so every clue has to make sense on its own.
var finds = slices.Concat([]Part{
	{Key: "hatch", Area: "basic", Name: "Hatch", Clue: "Somebody else unlocked this hatch from inside.",
		Lines: []string{"Locust: Fine, but I get to look out of my door."}},
	{Key: "hearth", Area: "fire", Name: "Hearth", Clue: "You live alone, but two bowls were used.",
		Lines: []string{"Foundry Mother: Take it, little one, but leave us a flame."}},
	{Key: "scanner", Area: "wild", Name: "Scanner", Clue: "A second trail leads away from your ship.",
		Lines: []string{"Mantis: Quiet at last, now my nose can sleep."}},
	{Key: "bunks", Area: "ritual", Name: "Bunks", Clue: "Somebody has been sleeping in the second bunk.",
		Lines: []string{"Ship: I would rather not say who sleeps there."},
		Log:   "Log: Case 400 ended without a winner."},
	{Key: "engine", Area: "clockwork", Name: "Engine", Clue: "Somebody had loosened every single part.",
		Lines: []string{"The Timekeeper: It is 12:01, and nothing fell."}},
	{Key: "core", Area: "neon", Name: "Core", Clue: "The other champion carried it here very gently.",
		Lines: []string{"Mainframe: We saw the masked one on the tower roof."}},
	{Key: "cloak", Area: "shadow", Name: "Cloak", Clue: "One guest rented a night after most cases.",
		Lines: []string{"Night Mayor: I gave everyone eight hours... except me."},
	},
	{Key: "projector", Area: "illusion", Name: "Projector", Clue: "One person wore the costumes of all 399 foes.",
		Lines: []string{"Ringmaster: Ouch! Then I must be the real one!"},
		Log:   "Log: One ticket without a destination."},
	{Key: "voice", Area: "mesmer", Name: "Voice", Clue: "The voice of your ship sings: I knew them both.",
		Lines: []string{"Ship: I told each of you that you were alone."}},
	{Key: "garden", Area: "forest", Name: "Garden", Clue: "Cut into the garden bench: For the next one in red.",
		Lines: []string{"Old Stag: All my trees, still here, as you said."}},
	{Key: "keel", Area: "earth", Name: "Keel", Clue: "Cut into the keel: Hung up the scarf and went to sea.",
		Lines: []string{"Quarry King: Forty-one harbours, and nobody told me to stop."}},
	{Key: "cooling", Area: "frost", Name: "Cooling", Clue: "On her side: The captain waits on the highest mast.",
		Lines: []string{"Lake Queen: May I rock a little when the ice melts?"}},
	{Key: "antenna", Area: "storm", Name: "Antenna", Clue: "The antenna picks up waves from very far away.",
		Lines: []string{"Old Captain: You were very good that day."}},
	{Key: "meadow", Area: "square", Name: "Meadow", Clue: "On the plan: Champion of the Claimant is Another.",
		Lines: []string{"The Surveyor: 11 years and 4 months I have been measuring."}},
	{Key: "red", Area: "alley", Name: "Red", Clue: "On the bucket: A champion who will not fight pays.",
		Lines: []string{"Miss Beige: Nobody laughs at beige, dear."}},
	{Key: "file", Area: "office", Name: "File", Clue: "Page 13, the fee: This page has been removed.",
		Lines: []string{"The Archivist: So sorry, it was in my left cheek, it's damp."}},
}, depotFinds, augustFinds, roundsFinds, bayFinds, picnicFinds, guffawFinds, houseFinds, postFinds, yesterdayFinds, shelfFinds, evenFinds)

// Parts are those of them that the ship needs.
var Parts = finds[:shipParts:shipParts]

// voices are all who speak and are neither a foe nor somebody with a quest. Their names
// have a color in front of what they say, see Speaker.
var voices = []string{HeroName, PartnerName, textShip, TextTrader, TextSmith, textScout, "Another", "Baron Magpie", "Children", "Harbour Master", "Lookout", "Madame Hush", "Miller",
	"Admiral Puddle", "Choir Leader", "Keeper", "Swimmer", "Inspector Stamp",
	"Emil", "Old man", "Sign", "Board", "The Old Gavel", "Grandpa Hopper", "Full Bellows", "Oldest Zombie",
	"Little one", "Postmaster Snail", "Visitor",
	"Baker", "Other baker", "Old Oven", "Echo", "Old woman",
	"Mayor", "Painter", "Flag Bearer",
	"Old king", "King Ant", "King Tofollow",
	"Clown", "Straight Man", "Old Laugh", "Giggles",
	"Lodger", "Number 44",
	"Everybody", "Night Mail", "String", "Quarry King", "Scrapcat", "Miss Beige",
	"Emil, back then", "Night Mayor", "Quarry Prince", "Tablecloth", "Agreeable",
	"Undertow", "Note", TextOldCobalt,
	"Neighbour", "Other neighbour", "Topiary", "Twins",
	"Polite voice"}

// prologueKey is how it is saved that the prologue was seen. When the prologue has
// changed so much that old players should see it once more, it gets another number.
const prologueKey = "prologue/2"

// prologue is what a new player sees first.
var prologue = []Slide{
	{Key: "case", Lines: []string{"When two sides quarrel, each sends a champion.", "Whoever wins the fight is in the right."}},
	{Key: "tiebreaker", Lines: []string{"You are Tau, a champion for hire.", "Today is your 400th fight, known as Case 400."}},
	{Key: "gong", Lines: []string{"This time the other champion refuses to fight.", "A gong sounds, and your ship comes apart around you."}},
	{Key: "landing", Lines: []string{"Ship: Good morning Tau, thirteen parts are missing.", "Ship: Six fell down here, with those I can fly."}},
	{Key: "carried", Lines: []string{"Ship: People found them and use them already.", "Ship: A fight decides who keeps a part."}},
}

// visits are how the hero gets to know the foe of the finale, long before it.
var visits = []Scene{
	{Key: "visit", Parts: 3, Slides: []Slide{{Key: "visit", Lines: []string{"Baron Magpie: Lovely wreck, shall we start at ten?", "Ship: We are broken, not for sale."}}}},
	{Key: "shadow", Parts: 5, Slides: []Slide{{Key: "shadow", Lines: []string{"Baron Magpie: One more part and it flies, then I sell."}}}},
	{Key: "parked", Parts: 7, Slides: []Slide{{Key: "parked", Lines: []string{"Ship: I will park here, my shadow is dark enough.", "Night Mayor: Oh good, then even I might sleep."}}}},
	{Key: "tucked", Parts: 7, Slides: []Slide{
		{Key: "tucked", Lines: []string{"Somebody in slippers tucks the Mayor in.", "She takes his snoring home in a jar."}},
		{Key: "coat", Lines: []string{"Riva: My old coat was always too long for me.", "Riva: And don't ask about the shoulder."}},
		{Key: "breakfast", Lines: []string{"Riva: You start things, I finish them."}},
	}},
	{Key: "steps", Parts: 8, Slides: []Slide{
		{Key: "daybreak", Lines: []string{"Ringmaster: This dagger never had a reflection!", "Ringmaster: Come back, and I teach you my mirrors!"}},
		{Key: "wheel", Lines: []string{"Tau: All my 399 opponents were you.", "Riva: Always me, even with the horns."}},
		{Key: "wheel", Lines: []string{"Tau: Did the ship know?", "Riva: Its voice is at the opera, let's ask it."}},
		{Key: "steps", Lines: []string{"Madame Hush: Such loud steps, dear, may I have them?", "Riva: So she's the one taking the sounds."}},
	}},
	{Key: "bunks", Parts: 9, Slides: []Slide{
		{Key: "encore", Lines: []string{"The Diva: Let the ship have days, I sing at night.", "The Diva: Come back, darling, and learn silence."}},
		{Key: "costume", Lines: []string{"The Diva: Riva beat you in this one, in Case 212.", "Ship: I am sorry that I made you strangers."}},
		{Key: "jars", Lines: []string{"Behind the stage every stolen sound sits in a jar.", "On each label: Property of Madame Hush."}},
	}},
	{Key: "bench", Parts: 10, Slides: []Slide{
		{Key: "bench", Lines: []string{"Old Stag: I was a ship before I was a wood.", "Ship: Good evening, colleague."}},
		{Key: "bench", Lines: []string{"Riva: Did you ever read what you won?", "Tau: It said: water, assorted."}},
	}},
	{Key: "deep", Parts: 11, Tells: quarrel.Key, Slides: slices.Concat([]Slide{
		{Key: "deep", Lines: []string{"Quarry King: Is it deep enough?", "Tau: It's deep enough."}},
		{Key: "deep", Lines: []string{"Quarry King: Is this how you sit down?", "Ship: I lie still now, so your loadouts stay sorted."}},
		{Key: "gulls", Lines: []string{"Admiral Puddle: Crew, I smell tea, search the place."}},
	}, quarrel.Slides)},
	oneEvening,
	{Key: chairs, Parts: 13, Tells: promise.Key, Slides: slices.Concat([]Slide{
		{Key: "nest", Lines: []string{"Old Captain: Case 288, you bowed just like that."}, Button: "Say it"},
		{Key: "nest", Lines: []string{"Tau: I won your sea for somebody else.", "Old Captain: You were very good that day."}},
		{Key: "nest", Lines: []string{"Tau: I never asked what the case was about.", "Old Captain: I never asked either, so I stopped."}},
		{Key: "halves", Lines: []string{"Two halves of red cloth fit together at the cut.", "Old Captain: It was one scarf when I wore it."}},
		{Key: "choir", Lines: []string{"The ship sends the sound of the sea to the town.", "The choir leaves a gap, and a wave fills it."}},
		{Key: "choir", Lines: []string{"Old Captain: My opponent always hummed too.", "Old Captain: The Admiral used to live in my bucket."}},
	}, promise.Slides)},
}

// chairs is the key of the scene after the last boss of Low Tide.
const chairs = "chairs"

// What brings the two closer. Each is a scene of its own, so that a player who was past
// its place already sees it once, see late.go.
var (
	// firstFist comes after the first run of all, when he is still alone.
	firstFist = Scene{Key: "fist", Slides: []Slide{
		{Key: "fist", Lines: []string{"Ship: Did I mention that the door sticks?"}},
	}}
	firstShake = Scene{Key: "nudge", Slides: []Slide{
		{Key: "nudge", Lines: []string{"Tau: Who taught you that?", "Riva: There is a hole in the wall."}},
	}}
	whomToShow = Scene{Key: "whom", Slides: []Slide{
		{Key: "whom", Lines: []string{"Tau: Whom would it show you?", "Riva: Somebody who lives quite close."}},
	}}
	nextDoor = Scene{Key: "room", Slides: []Slide{
		{Key: "room", Lines: []string{"Riva: I slept next door and never dared to knock.", "Tau: I would have opened."}},
	}}
	// oneEvening says what became of the lake, and whom to look for after its last guard.
	oneEvening = Scene{Key: "evening_lake", Parts: 12, Slides: []Slide{
		{Key: "thaw", Lines: []string{"The ice melts, and for one evening there is a lake."}},
		{Key: "mud", Lines: []string{"Keeper: The Admiral took it all with a teaspoon.", "Lake Queen: It was an evening worth the mud."}},
	}}
	// In the quarrel both are right, so it does not end on the same evening.
	quarrel = Scene{Key: "quarrel", Slides: []Slide{
		{Key: "quarrel", Lines: []string{"Tau: You knew what I won here, all this time.", "Riva: You were so proud of that day."}},
	}}
	promise = Scene{Key: "promise", Slides: []Slide{
		{Key: "promise", Lines: []string{"Tau: Next time tell me, even at breakfast.", "Riva: I promise, even before the soup."}},
	}}
)

// additions are in the order of the story.
var additions = []addition{
	{Scene: firstFist, In: ending.Key, Lead: "This was after your first trip."},
	{Scene: afterRoof, In: ending.Key, Lead: "This was on the roof, after everybody had left.", Last: true},
	{Scene: firstShake, In: partners.Key, Lead: "This was before your first trip with Riva."},
	{Scene: whomToShow, In: sixOpening.Key, Lead: "Ship: My projector can show any person you miss."},
	{Scene: nextDoor, In: twoBowls.Key, Lead: "This was the room that Riva had rented."},
	{Scene: afterDusk, In: twoBowls.Key, Lead: "This was far away, when Madame Hush fell asleep.", Last: true},
	{Scene: quarrel, In: "deep", Lead: "This was the evening after the quarry."},
	{Scene: oneEvening, In: chairs, Lead: "This was on the evening after you beat the Lake Queen."},
	{Scene: afterLow, In: bathEnding.Key, Lead: "This was at home, while you were on Low Tide.", Last: true},
	{Scene: afterCase, In: verdict.Key, Lead: "This was somewhere dark, after Case 400.", Last: true},
	{Scene: afterDepot, In: feastKey, Lead: "This was at the Depot, after you had left.", Last: true},
	{Scene: afterAugust, In: glassEnding.Key, Lead: "This was the night after August moved in.", Last: true},
	{Scene: afterCrate, In: deliveries[0].Key, Lead: "This was the night after your first crate.", Last: true},
	{Scene: afterEcho, In: deliveries[1].Key, Lead: "This was at the cave, a few nights later.", Last: true},
	{Scene: afterBay, In: bayEnding.Key, Lead: "This was in the graveyard, after you left the bay.", Last: true},
	{Scene: afterPicnic, In: picnicHome.Key, Lead: "This was on board, the night after the picnic.", Last: true},
	{Scene: afterGuffaw, In: guffawEnding.Key, Lead: "This was outside the ship, after you left Guffaw.", Last: true},
	{Scene: afterHouse, In: houseEnd.Key, Lead: "This was on the hill, after you had left.", Last: true},
	{Scene: afterPost, In: postEnding.Key, Lead: "This was in Whitecap, after you opened the parcel.", Last: true},
	{Scene: afterLetter, In: yesterdayEnding.Key, Lead: "This was on deck, after the last letter.", Last: true},
	{Scene: afterEven, In: evenEnding.Key, Lead: "This was at Cinder Works, after you left Evenfield.", Last: true},
}

// lateMakeUp waits for a run after a late quarrel, see afterwards.
var lateMakeUp = addition{Scene: promise, In: chairs, Lead: "This was a few evenings later."}

// evenings are what is said on board before the night, in the order in which it comes: those
// of the world first, then those that fit anywhere. See day.go.
var evenings = append([]lineOfDay{
	{Key: "act1_spoons", World: "green", Lines: []string{"Tau: I washed one spoon and dried two.", "Ship: Then you were very thorough."}, When: (*Profile).alone},
	{Key: "act1_chair", World: "green", Lines: []string{"Tau: The other chair is still warm.", "Ship: The kitchen is a warm room."}, When: (*Profile).alone},
	{Key: "stove", World: "green", Lines: []string{"Tau: Who put soup on the stove?", "Ship: It looked like a soup evening."}, When: (*Profile).alone},
	{Key: "act1_fire", World: "green", Lines: []string{"Tau: The fire was lit before I came in.", "Ship: Yes, that is right."}, When: func(p *Profile) bool { return p.alone() && p.beaten("fire") }},
	{Key: "act1_song", World: "green", Lines: []string{"Tau: You hum the same song every night.", "Ship: Somebody taught it to me long ago."}, When: (*Profile).alone},
	{Key: "act1_table", World: "green", Lines: []string{"Tau: It is a big table for one person.", "Ship: It was not built for one."}, When: (*Profile).alone},
	{Key: "act1_yes", World: "green", Lines: []string{"Ship: What did the hopper ask you today?", "Tau: I said yes before it got that far."}, When: (*Profile).alone},
	{Key: "act1_book", World: "green", Lines: []string{"Tau: Somebody put a bookmark in my book.", "Ship: It is a very good book."}, When: (*Profile).alone},
	{Key: "act1_bow", World: "green", Lines: []string{"Tau: I like it when people bring me quarrels.", "Ship: They like it too, you bow so nicely."}, When: (*Profile).alone},
	{Key: "light", World: "green", Lines: []string{"Ship: I left the light on for you."}, When: (*Profile).alone},
	{Key: "act1_door", World: "green", Lines: []string{"Tau: There is a meadow where my door was.", "Ship: I find it quite airy."}, When: until("basic")},
	{Key: "act1_salt", World: "green", Lines: []string{"Tau: Why is the salt always on the left?", "Ship: Somebody once found it handy there."}, When: (*Profile).alone},
	{Key: "act1_floor", World: "green", Lines: []string{"Tau: Does the floor always creak at three?", "Ship: Only when somebody walks on it."}, When: (*Profile).alone},
	{Key: "act1_fly", World: "green", Lines: []string{"Tau: Where would you like to fly first?", "Ship: Anywhere, as long as we all fit in."}, When: (*Profile).alone},
	{Key: "act2_clock", World: "dusk", Lines: []string{"Ship: My clock says that it is night now.", "Tau: The window says that it is still seven."}},
	{Key: "act2_pot", World: "dusk", Lines: []string{"Tau: Why do you sleep with a pot?", "Riva: It's a very loud pot."}},
	{Key: "pancakes", World: "dusk", Lines: []string{"Riva: Pancakes from the harbour, one's been bitten."}, Picture: "pancakes"},
	{Key: "act2_curtains", World: "dusk", Lines: []string{"Tau: Since when do we have curtains?", "Riva: Since I moved in, so for ages."}},
	{Key: "act2_voice", World: "dusk", Lines: []string{"Ship: I can say good night out loud again.", "Riva: You may also whisper it."}, When: since("mesmer")},
	{Key: "act2_patches", World: "dusk", Lines: []string{"Tau: This coat has eleven patches.", "Riva: Your opponents had a very good aim."}, When: told("tucked")},
	{Key: "act2_bread", World: "dusk", Lines: []string{"Riva: The bread is the loudest thing in town.", "Tau: Then I'll chew politely."}},
	{Key: "act2_ghost", World: "dusk", Lines: []string{"Tau: Which costume was the worst one?", "Riva: The ghost, I kept sneezing in the sheet."}, When: told("steps")},
	{Key: "act2_yawn", World: "dusk", Lines: []string{"Riva: You yawned at me once, in Case 90.", "Tau: I'm sorry, was it a good case?"}, When: told("steps")},
	{Key: "act2_snore", World: "dusk", Lines: []string{"Riva: You snore in three voices.", "Tau: Which one is the best?"}},
	{Key: "act2_tap", World: "dusk", Lines: []string{"Tau: The tap wasn't broken.", "Riva: Now it's even less broken."}},
	{Key: "act2_harbour", World: "dusk", Lines: []string{"Tau: I said yes to the whole harbour today.", "Riva: Then tomorrow will be a long day."}},
	{Key: "act2_sewing", World: "dusk", Lines: []string{"Tau: Who taught you to sew?", "Riva: You did, you kept tearing my coats."}},
	{Key: "act3_receipt", World: "low", Lines: []string{"Riva: He gave me a receipt for the soup.", "Tau: Is it at least a tidy one?"}},
	{Key: "act3_middle", World: "low", Lines: []string{"Tau: The pot is exactly in the middle now.", "Riva: I measured it twice."}, When: told(promise.Key), Picture: "promise"},
	{Key: "lawn", World: "low", Lines: []string{"Riva: Pia swam three lengths of the lawn today."}},
	{Key: "act3_caseone", World: "low", Lines: []string{"Tau: Did the captain have a Case 1 as well?", "Ship: Every champion starts again at Case 1."}, When: since("storm")},
	{Key: "act3_bow", World: "low", Lines: []string{"Tau: I always bow before a fight.", "Riva: That was always my favourite bit."}},
	{Key: "act3_tree", World: "low", Lines: []string{"Tau: It followed me home.", "Riva: Trees don't follow people, Tau."}, When: since("forest")},
	{Key: "act3_float", World: "low", Lines: []string{"Tau: My soup is floating above the bowl.", "Riva: Then hold the bowl higher."}},
	{Key: "fish", World: "low", Lines: []string{"Riva: The Keeper lent us a blanket, it smells of fish."}},
	{Key: "act3_ladder", World: "low", Lines: []string{"Riva: Fixed the ladder of the lighthouse.", "Tau: Was it broken?"}},
	{Key: "act3_hat", World: "low", Lines: []string{"Tau: How long do I have to keep this on?", "Riva: Hats are polite, so for a while."}, When: until("storm")},
	{Key: "act3_jersey", World: "low", Lines: []string{"Riva: Your jersey crackles when you laugh.", "Tau: Then we save on candles."}},
	{Key: "act3_gull", World: "low", Lines: []string{"Riva: A gull's been counting our cups.", "Tau: Is it any good at it?"}},
	{Key: "act3_boot", World: "low", Lines: []string{"Tau: The tide took my left boot again.", "Riva: It always brings it back by noon."}},
	{Key: "act3_eggs", World: "low", Lines: []string{"Ship: I am so warm that the stairs fry eggs.", "Riva: Two for me, please."}, When: until("frost")},
	{Key: "act3_pebbles", World: "low", Lines: []string{"Riva: There are pebbles in my shoe.", "Tau: I sorted them by size."}},
	{Key: "quarrel_soup", Lines: []string{"Riva: The soup is over there.", "Tau: Thank you, I can see it."}, Averse: true},
	{Key: "quarrel_cup", Lines: []string{"Riva: I put your blanket on your side.", "Tau: I put your cup on yours."}, Averse: true},
	{Key: "quarrel_door", Lines: []string{"Tau: Did you oil the door?", "Riva: It was very loud while nobody talked."}, Averse: true},
	{Key: "quarrel_weather", Lines: []string{"Ship: Shall I say something about the weather?", "Riva: No, thank you."}, Averse: true},
	{Key: "act4_cake", World: "case", Lines: []string{"Riva: The queue saved us two pieces of cake."}, When: (*Profile).settled},
	{Key: "act4_fridge", World: "case", Lines: []string{"Tau: Who put a form in the fridge?", "Riva: It asked to stay cool."}, When: (*Profile).settled},
	{Key: "act4_nothing", World: "case", Lines: []string{"Riva: Move over, I also want to look at nothing."}, When: (*Profile).settled},
	{Key: "act4_days", World: "case", Lines: []string{"Tau: You made enough soup for a week.", "Riva: Then nobody has to cook tomorrow."}, When: (*Profile).secretive},
	{Key: "act4_key", World: "case", Lines: []string{"Riva: Where do we keep the spare key?", "Tau: In the pot, as always."}, When: (*Profile).secretive},
	{Key: "act4_quiet", World: "case", Lines: []string{"Ship: You are both very quiet tonight.", "Riva: I am counting the spoons."}, When: (*Profile).secretive},
	{Key: "soup", Lines: []string{"Riva: Made soup, it's mostly a success."}, When: (*Profile).settled, Picture: "breakfast"},
	{Key: "any_bowl", Lines: []string{"Riva: There is a crack in your bowl.", "Tau: That is how I know it is mine."}, When: (*Profile).settled},
	{Key: "any_scarf", Lines: []string{"Riva: Your scarf is fraying at one end.", "Tau: So is yours, at the same end."}, When: (*Profile).settled},
	{Key: "any_wall", Lines: []string{"Riva: I used to have dinner with the wall.", "Tau: Was it a good listener?"}, When: (*Profile).settled},
	{Key: "any_crew", Lines: []string{"Ship: Good night, crew.", "Riva: Say that again, please."}, When: (*Profile).settled},
	{Key: "any_side", Lines: []string{"Ship: You two are sitting on the same side.", "Tau: The soup is on this side."}, When: (*Profile).settled},
	{Key: "any_loaf", Lines: []string{"Riva: You gave our bread away again.", "Tau: They asked so nicely."}, When: (*Profile).settled},
	{Key: "any_promise", Lines: []string{"Riva: What did you promise them this time?", "Tau: I wrote it down somewhere."}, When: (*Profile).settled},
	{Key: "any_looking", Lines: []string{"Tau: What are you repairing?", "Riva: Nothing yet, just looking."}, When: (*Profile).settled},
	{Key: "any_first", Lines: []string{"Riva: Tell me about your very first case.", "Tau: I won it, and I forgot to ask why."}, When: (*Profile).settled},
	{Key: "any_light", Lines: []string{"Ship: Somebody left the light on in the hall.", "Riva: It's for whoever gets up first."}, When: (*Profile).settled},
	{Key: "any_quiet", Lines: []string{"Tau: It's quiet tonight.", "Riva: It's a better quiet than before."}, When: (*Profile).settled},
	{Key: "any_dumpling", Lines: []string{"Tau: Do you want the last dumpling?", "Riva: Already cut it in half."}, When: (*Profile).settled},
	{Key: "any_jar", Lines: []string{"Tau: Can your arm open this jar?", "Riva: It can, but the jar has to ask."}, When: (*Profile).settled},
	{Key: "any_socks", Lines: []string{"Tau: My socks were not broken.", "Riva: One of them looked a bit thoughtful."}, When: (*Profile).settled},
	{Key: "any_dishes", Lines: []string{"Tau: I'll do the dishes today.", "Riva: You said that on Tuesday."}, When: (*Profile).settled},
}, slices.Concat(evenEvenings, shelfEvenings, yesterdayEvenings, postEvenings, houseEvenings, guffawEvenings, picnicEvenings, augustEvenings, roundsEvenings, bayEvenings)...)

// mornings say where the supplies come from.
var mornings = append([]lineOfDay{
	{Key: "morning_step", World: "green", Lines: []string{"Ship: Somebody put a basket on the step."}, When: (*Profile).alone},
	{Key: "morning_hopper", World: "green", Lines: []string{"Ship: The hoppers left something by the hatch."}},
	{Key: "morning_miller", World: "green", Lines: []string{"Ship: The Miller sent bread up with the wind."}},
	{Key: "morning_pancakes", World: "dusk", Lines: []string{"Harbour Master: Room service, too many pancakes."}},
	{Key: "morning_thieves", World: "dusk", Lines: []string{"Ship: The thieves put something in our pockets."}, When: since("shadow")},
	{Key: "morning_tide", World: "low", Lines: []string{"Keeper: The tide lifted this onto your deck."}},
	{Key: "morning_lawn", World: "low", Lines: []string{"Swimmer: Found this on the lawn! It's for you!"}},
	{Key: "morning_packed", Lines: []string{"Riva: Was up early, breakfast's packed."}, When: (*Profile).settled},
	{Key: "morning_clock", Lines: []string{"Riva: Mended a clock, they paid in food."}, When: (*Profile).settled},
	{Key: "morning_thanks", Lines: []string{"Tau: A person I said yes to says thank you."}},
	{Key: "morning_cold", Lines: []string{"Ship: This stood in front of both of your doors."}, Averse: true},
}, slices.Concat(evenMornings, shelfMornings, yesterdayMornings, postMornings, houseMornings, guffawMornings, picnicMornings, augustMornings, roundsMornings, bayMornings)...)

// halfABlanket is what the two of them look like after lostInARow lost runs.
var halfABlanket = Slide{Key: "doze"}

// lightLeftOn are the evenings after she has left.
var lightLeftOn = Slide{Key: "homely", Lines: []string{"Ship: I left the light on for both of you."}}

// settled is when any of the usual evenings fits: she is on board, and nothing is on her mind.
func (p *Profile) settled() bool { return p.Duo() && (!p.has("sandwich") || p.Returned()) }

// secretive is when she keeps something from him.
func (p *Profile) secretive() bool { return p.has("sandwich") && !p.Returned() }

// told, since and until say when a line fits.
func told(scene string) func(*Profile) bool { return func(p *Profile) bool { return p.has(scene) } }
func since(area string) func(*Profile) bool { return func(p *Profile) bool { return p.beaten(area) } }
func until(area string) func(*Profile) bool {
	return func(p *Profile) bool { return !p.beaten(area) }
}

// caseVisits come after the finds of the fourth act and of those after it, each after the boss of its area.
var caseVisits = slices.Concat([]Scene{
	{Key: "rollout", After: "square", Slides: []Slide{
		{Key: "rollout", Lines: []string{"The meadow does not quite fit and lies askew.", "Tau: It looks right to me."}},
		{Key: "plan", Lines: []string{"Riva: I had to win this world for the Claimant.", "Riva: So I lowered my sword instead."}},
		{Key: "footprint", Lines: []string{"Inspector Stamp: This foot is not registered."}},
		{Key: "bunk", Lines: []string{"Riva: Why's there a hopper in my bunk?", "Tau: It asked, and I said yes."}},
		{Key: "bunk", Lines: []string{"Tau: I like it when somebody asks me."}},
		{Key: "bunk", Lines: []string{"Who sleeps at the window?"}, Button: HeroName, Other: PartnerName, Asks: "window"},
	}},
	{Key: "tipped", After: "alley", Slides: []Slide{
		{Key: "bucket", Lines: []string{"All the red of Midnight is in the last bucket."}, Button: "Tip it over"},
		{Key: "red", Lines: []string{"The red runs into the lights and over her toes.", "Miss Beige: Oh my, I had forgotten how warm it is."}},
		{Key: "red", Lines: []string{"Riva pulls the note off the bucket.", "Riva: It's a fee I can pay."}},
		{Key: "owners", Lines: []string{"Inspector Stamp: Owners of this scarf, one or two?", "Tau: Two."}},
		{Key: "owners", Lines: []string{"Inspector Stamp: No form exists for two."}},
		{Key: "mended", Lines: []string{"Tau: You mended the good chair.", "Riva: It looked like it might break one day."}},
	}},
	{Key: "sandwich", After: "office", Slides: []Slide{
		{Key: "sandwich", Lines: []string{"What went missing back then was his sandwich.", "The Archivist: All right, paper may leave again."}},
		{Key: "page", Lines: []string{"Somebody cut page 13 out very neatly.", "A turquoise thread hangs from the edge."}},
		{Key: "stove", Lines: []string{"Tau: What was on page 13?", "Riva: Soup recipes, mostly."}},
		{Key: "stove", Lines: []string{"Tau: Can we cook one of them?", "Riva: I would like that very much."}},
	}},
}, depotVisits, augustVisits, roundsVisits, picnicVisits, guffawVisits, yesterdayVisits, evenVisits)

// The openings of the areas say who waits there, what they want and why there is a fight.
var (
	mayorOpening = Scene{Key: "mayor", Slides: []Slide{
		{Key: "mayor", Lines: []string{"Ship: My cloak can make a whole ship vanish.", "Ship: The Night Mayor cuts it into nights for rent."}},
		{Key: "mayor", Lines: []string{"Night Mayor: Without it we all lie awake, me first.", "Tau: But without it the Baron finds our ship."}},
	}}
	sixOpening = Scene{Key: "six", Tells: whomToShow.Key, Slides: slices.Concat([]Slide{
		{Key: "six", Lines: []string{"Ship: My projector can show any person you miss.", "Ship: The Ringmaster has five copies of himself now."}},
		{Key: "six", Lines: []string{"Ringmaster: It stays until we know which me is real!"}},
	}, whomToShow.Slides)}
	ariaOpening = Scene{Key: "aria", Slides: []Slide{
		{Key: "aria", Lines: []string{"Ship: My real voice fell into the opera.", "Ship: The Diva sings with it every evening."}},
		{Key: "aria", Lines: []string{"The Diva: A neighbour wanted quiet after ten.", "The Diva: You fought for us in Case 212 and lost."}},
		{Key: "aria", Lines: []string{"The Diva: My own voice has been forbidden since.", "The Diva: This voice is borrowed, so it may sing."}},
	}}
)

var (
	squareOpening = Scene{Key: "suitcases", Slides: []Slide{
		{Key: "suitcases", Lines: []string{"Riva: They cut a square out of Green Meadow.", "Hopper: We're all packed, we just need the grass."}},
	}}
	alleyOpening = Scene{Key: "grey", Slides: []Slide{
		{Key: "grey", Lines: []string{"Riva: They took the red out of Midnight.", "Patchwork: Now my hearts look like potatoes."}},
	}}
	officeOpening = Scene{Key: "thirteen", Slides: []Slide{
		{Key: "thirteen", Lines: []string{"The Timekeeper: My tower has no floor thirteen.", "Riva: They have rented it anyway."}},
	}}
)

// caseArrival is the flight home.
var caseArrival = Scene{Key: "case", Slides: []Slide{
	{Key: "home", Lines: []string{"Ship: Case 400 decides who owns the Green World.", "Ship: The Claimant wants it and sent his bailiffs."}},
	{Key: "home", Lines: []string{"Ship: This meadow was bigger when we left."}},
	{Key: "inspector", Lines: []string{"Inspector Stamp: The winner owns the Green World.", "Inspector Stamp: Packing starts early to save time."}},
	{Key: "number", Lines: []string{"Inspector Stamp: You are number 400.", "The board says that number 397 is next."}},
	{Key: "number", Lines: []string{"Tau: How do I get to the front?", "Riva: Get back what they took."}},
	{Key: "suit", Lines: []string{"Riva: You wear a suit in court.", "Riva: The doorman in Midnight has better shoulders."}},
}}

// lullaby comes before the first fight in the sleeping opera, twoBowls after it is won.
var (
	lullaby = Scene{Key: "lullaby", Slides: []Slide{
		{Key: "asleep", Lines: []string{"Madame Hush has not slept for years.", "Taking every sound in town did not help her."}},
		{Key: "asleep", Lines: []string{"Now she sings the whole town to sleep.", "Riva: If she goes on, they'll never wake up."}},
		{Key: "moth", Lines: []string{"Madame Hush: After ten, dear, every sound is mine.", "Tau: That law's my fault, I lost Case 212."}},
		{Key: "moth", Lines: []string{"Tau: I lost it, so I'll fix it.", "Riva: Be loud, Tau, and wake them all."}},
	}}
	twoBowls = Scene{Key: "bowls", Tells: nextDoor.Key, Slides: slices.Concat([]Slide{
		{Key: "snore", Lines: []string{"Riva: She's asleep, and the sounds are out.", "Harbour Master: She snores louder than my bell."}},
		{Key: "snore", Lines: []string{"Tau: Nobody's going to ask for quiet again.", "The Diva: Then I sing, darling, in my own voice."}},
		{Key: "receipt", Lines: []string{"She had sold her sleep at an auction.", "On the receipt: Buyer: Bidder 1."}},
		{Key: "receipt", Lines: []string{"Riva: Bidder 1 is called the Claimant.", "Riva: The Claimant started most of our cases."}},
		{Key: "notes", Lines: []string{"Riva: This is the room I rented after each case.", "Riva: I kept a note for every case we fought."}},
	}, nextDoor.Slides, []Slide{
		{Key: "hull", Lines: []string{"Riva: This sign gave me the name for my mask.", "Tau: It belongs on our ship."}},
		{Key: "second", Lines: []string{"Ship: Case 400 is still open, and it needs you both.", "Ship: The last four parts are on Low Tide."}},
		{Key: "second", Lines: []string{"Riva: You won Case 288 there.", "Tau: Then why do you look like that?"}},
	})}
)

// lowArrival is the first flight to Low Tide.
var lowArrival = Scene{Key: "low", Slides: []Slide{
	{Key: "seabed", Lines: []string{"Ship: My last four parts fell on Low Tide.", "Ship: There was a sea on this map."}},
	{Key: "lighthouse", Lines: []string{"Keeper: One sea we had, and one case took it.", "Keeper: Two tides a day are left, they lift boats."}},
	{Key: "helmet", Lines: []string{"Keeper: Our champion wore this helmet in Case 288.", "Riva: No idea whose helmet that is."}},
	{Key: "headscarf", Lines: []string{"Riva: Hold still, hats are polite here.", "Keeper: And one jersey, it knows the wind."}},
	{Key: "soup", Lines: []string{"Keeper: The Admiral takes anything wet.", "Admiral Puddle: Crew, secure that soup."}},
}}

// bathMeeting comes before the first fight in the tub, bathEnding after it is won.
var (
	bathMeeting = Scene{Key: "bath", Slides: []Slide{
		{Key: "tub", Lines: []string{"Everybody has brought a bucket.", "Keeper: One tub of sea is left, and it's his."}},
		{Key: "tub", Lines: []string{"Admiral Puddle: You won our sea in Case 288.", "Admiral Puddle: Crew, nobody takes this last drop."}},
		{Key: "tub", Lines: []string{"Riva: It's drying up in there, day by day.", "Tau: I took your sea, so I'll bring it back."}},
	}}
	bathEnding = Scene{Key: "basin", Slides: []Slide{
		{Key: "plug", Lines: []string{"Admiral Puddle: Crew, it is smaller whenever I look.", "Swimmer: Basin 41's deep! We'd all guard it!"}},
		{Key: "plug", Lines: []string{"Admiral Puddle: Who takes the night watch, crew?"}, Button: "Hold out a cup"},
		{Key: "swim", Lines: []string{"The plug goes pop.", "Swimmer: It's so much wetter than the lawn!"}},
		{Key: "swim", Lines: []string{"Everybody takes off their hats.", "Choir Leader: I am still cross, and I am allowed to be."}},
		{Key: "jetty", Lines: []string{"Keeper: We knew on day one who you were.", "Tau: Why didn't you say so?"}},
		{Key: "jetty", Lines: []string{"Keeper: You looked like you wanted to do it yourself."}},
		{Key: "lamp", Lines: []string{"Old Captain: Hummed before every gong, you did.", "Keeper: And you bowed before every fight."}},
		{Key: "turtle", Lines: []string{"The hill in basin 7 is a turtle, and she is awake."}},
		{Key: "whole", Lines: []string{"Ship: All thirteen parts are back.", "Ship: The ring has switched itself on."}},
		{Key: "notice3"},
		{Key: "whole", Lines: []string{"Riva: Case 400 is about the Green World.", "Riva: If nobody turns up, the Claimant gets it."}},
		{Key: "swimmer", Lines: []string{"Swimmer: I can do your handshake! My knuckles hurt!"}},
		{Key: "whole", Lines: []string{"Tau: Then we go home."}},
	}}
)

// caseMeeting is the evening and the morning before the fight for the Green World, verdict
// what comes after it.
var (
	caseMeeting = Scene{Key: "sewing", Slides: []Slide{
		{Key: "sewing", Lines: []string{"Tau: You could sew that tomorrow.", "Riva: I would like to finish it tonight."}},
		{Key: "gloves", Lines: []string{"Riva: Take my gloves, this one is a case."}},
		{Key: "fists"},
		{Key: "gong400", Lines: []string{"Ship: Case 400, two sides and one champion each."}},
	}}
	verdict = Scene{Key: "verdict", Slides: []Slide{
		{Key: "won400", Lines: []string{"Inspector Stamp: The Green World owns itself again."}},
		{Key: "sign", Lines: []string{"Inspector Stamp: Please sign here, here and here."}, Button: "Sign", Other: "Read it first",
			Reply: []string{"The last line is tiny and mentions a fee.", "Riva: Just sign, the soup's getting cold."}},
		{Key: "fee", Lines: []string{"Inspector Stamp: The fee is whoever did not fight.", "Inspector Stamp: It should have been read aloud."}},
		{Key: "torn", Lines: []string{"Tau: You knew.", "Riva: The soup is on the stove."}},
		{Key: "gap", Stands: 2 * time.Second},
		{Key: "served", Stands: 2 * time.Second},
		{Key: "notice4"},
		{Key: "button", Lines: []string{"Baron Magpie: I know where Bidder 1 keeps his things.", "Tau: What does it cost?"}},
		{Key: "button", Lines: []string{"Baron Magpie: Nothing, I am as shocked as you are."}},
		{Key: "light", After: "window", Stands: 2 * time.Second},
	}}
)

// firstAnswers are what counts for those who never saw a question, by its key.
var firstAnswers = map[string]string{"window": "riva", senderKey: "somebody"}

// outfits are what the two wear once a scene was told, the last one counts. Each has
// a figure of its own.
var outfits = []outfit{
	{scene: "tucked", figure: "hero_dusk"},
	{scene: "steps", figure: "hero_daybreak"},
	{scene: "low", figure: "hero_low"},
	{scene: "bench", figure: "hero_splinter"},
	{scene: chairs, figure: "hero_salt"},
	{scene: "case", figure: "partner_court", hers: true},
	{scene: "tipped", figure: "hero_brush"},
	{scene: "sewing", figure: "hero_double"}, // her half of the red cloth is sewn to his
	{scene: "sewing", figure: "partner_plain", hers: true},
	{scene: "verdict", figure: "hero_brush"},
	{scene: "depot", figure: "hero_patch"},
	{scene: "depot", figure: "partner_court", hers: true},
	{scene: feastKey, figure: "hero_sewn"},
	{scene: "august", figure: "hero_spade"},
	{scene: "august", figure: "partner_vest", hers: true},
	{scene: "glass", figure: "hero_knit"},
	{scene: ovenHome.Key, figure: "hero_holder"},
	{scene: echoHome.Key, figure: "partner_cave", hers: true},
	{scene: bayEnding.Key, figure: "hero_skies"},
	{scene: picnicHome.Key, figure: "hero_picnic"},
	{scene: guffawEnding.Key, figure: "hero_tent"},
	{scene: houseEnd.Key, figure: "partner_hills", hers: true},
	{scene: postEnding.Key, figure: "partner_parcel", hers: true},
	{scene: yesterdayEnding.Key, figure: "hero_stamp"},
	{scene: shelfHome.Key, figure: "hero_sail"},
	{scene: shelfHome.Key, figure: "partner_molted", hers: true},
	{scene: evenArrival.Key, figure: "hero_fork"},
	{scene: evenArrival.Key, figure: "partner_robe", hers: true},
	{scene: evenEnding.Key, figure: "hero_glove"},
}

// duskArrival is the first flight to Long Dusk.
var duskArrival = Scene{Key: "dusk", Slides: []Slide{
	{Key: "evening", Lines: []string{"Ship: Three of my parts fell on Long Dusk.", "Ship: It is always evening there and never night."}},
	{Key: "breakfast", Lines: []string{"Tau: You fight like all my opponents before you.", "Riva: What a coincidence, more soup?"}},
	{Key: "breakfast", Lines: []string{"Tau: What happens to a world that loses a case?", "Riva: It loses what the case was about."}},
	{Key: "harbour", Lines: []string{"Harbour Master: Back already for the usual room?", "Riva: Never seen this woman before."}},
	{Key: "bell", Lines: []string{"Harbour Master: My bell swings and says nothing.", "Harbour Master: There's a thief about, after sounds."}},
}}

// meeting comes before the first fight on the roof, ending after it is won. What is
// written on the notice is part of its picture.
var (
	meeting = Scene{Key: "magpie", Slides: []Slide{
		{Key: "chairs", Lines: []string{"Baron Magpie: Tonight I auction your ship.", "Tau: It isn't yours."}},
		{Key: "chairs", Lines: []string{"Baron Magpie: Whatever falls from the sky is for sale."}},
		{Key: "friend", Lines: []string{"Baron Magpie: Lot 13, your opponent from Case 400.", "Another: Hello, I sleep in the other bunk."}},
		{Key: "friend", Lines: []string{"Tau: Stay there, I will come and get you."}},
		{Key: "scarf", Lines: []string{"Baron Magpie: And the scarf, do I hear a price?", "Tau: Not for sale."}},
	}}
	ending = Scene{Key: "ending", Tells: unmasking.Key, Slides: slices.Concat([]Slide{
		{Key: "escape", Lines: []string{"Baron Magpie: I can wait, everybody names a price."}},
	}, unmasking.Slides, []Slide{
		{Key: "bowl", Lines: []string{"Riva: He can only sell a ship that flies.", "Riva: So I'm the one who took it apart."}},
		{Key: "bowl", Lines: []string{"Riva: I dropped each part where it was needed.", "Riva: I always cooked for two, you never asked."}},
		{Key: "takeoff", Lines: []string{"Ship: I can fly, and seven parts are still missing.", "Ship: Case 400 has no winner, so it is not over."}}, {Key: "notice"},
	})}
	// unmasking is a part of the ending. Whoever had seen that before it was new sees it
	// alone, before the first fight of the two.
	unmasking = Scene{Key: "mask", Slides: []Slide{
		{Key: "mask", Lines: []string{"Tau: You have half of my scarf.", "Another: You have half of mine."}},
		{Key: "mask", Lines: []string{"Another: I am Riva, and you are Tau.", "Tau: I never told you that."}},
	}}
	partners = Scene{Key: "duo", Tells: firstShake.Key, Slides: slices.Concat([]Slide{
		{Key: "duo", Lines: []string{"Riva: One champion is for cases, this is a walk.", "Riva: The gloves and the armor were always mine."}},
	}, firstShake.Slides)}
)

// The foe of the finale. A boss has bossHP percent of the HP.
var magpie = EnemyKind{ID: "magpie", Name: "Baron Magpie", HP: 185, Power: 66, Pause: 500 * time.Millisecond, own: magpieSkills}

const (
	firstCall  = 3 * time.Second // until the first auction
	soldFor    = 9 * time.Second
	keptBreaks = 5 // Cracked for who did not get a skill
	DawnSteps  = 3 // auctions to be stopped until the whole morning is back
)

// magpieSkills are what he does. Only the auction is a big move, so that nothing
// else has to be watched for.
var magpieSkills = []*Skill{
	{ID: "magpie_gavel", Name: "Gavel", Slot: Auto, Color: "#F0C454", Spark: "#FFF4B8", Stages: []Move{
		{Name: "Knock", Time: 600 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 6}}},
		{Name: "Order", Time: 700 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}},
	}},
	{ID: "magpie_auction", Name: "Auction", Slot: Free, Color: "#F0C454", Spark: "#FFFFFF", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Sold", Time: 3600 * time.Millisecond, Big: true, Cast: true, Effects: []Effect{{Do: doSell, Amount: 20}}},
	}},
	{ID: "magpie_shiny", Name: "Shiny", Slot: Free, Color: "#A884F0", Spark: "#E4D8FF", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Shiny", Time: 900 * time.Millisecond, Energy: -2, Cast: true, Effects: []Effect{{Do: doTake, Amount: 10}}},
	}},
	{ID: "magpie_print", Name: "Small Print", Slot: Free, Color: "#E8DCC0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Small Print", Time: time.Second, Energy: -3, Cast: true, Effects: []Effect{
			{Do: doDamage, Amount: 3, Hits: 4}, {Do: doApply, Status: Slow, Amount: 3, To: byFoe},
		}},
	}},
}

// The tides, see Tide.
const (
	tideLasts = 5 * time.Second
	tideWarns = time.Second
	tideFast  = 25 // percent on all bars at high tide
	tideHeavy = 50 // percent on the damage of big moves at low tide
	driftSlow = 20 // percent off the bar of who drifts, at low tide
	bigKnock  = 3

	TubBuckets = 8
	rainPower  = 38 // of the Blue Hopper that came for the rain
)

// The rules on the floor, see Stamps.
const (
	stampFirst  = 1500 * time.Millisecond // so that one sees the foe before
	stampLasts  = 6 * time.Second
	stampRest   = 4 * time.Second
	stampHalves = 50 // percent of the damage that is left
	waitCosts   = 1
	stopWorth   = 3 // of a quest, for an interruption

	stretchLasts = 6 * time.Second
	stretchHits  = 30 // percent more damage while it is long
	stretchHolds = 30 // percent less damage while it is short

	cabinetShut  = 7 * time.Second
	cabinetLeast = 3 * time.Second // until it opens again for a debuff
	cabinetOpen  = 3500 * time.Millisecond
	cabinetHits  = 50

	ObjectionShown = 1100 * time.Millisecond
)

var ruleTexts = [ruleCount]struct{ name, text string }{
	SmallSteps: {"Small steps", "Big moves deal half damage."},
	NoRepeats:  {"No repeats", "The same skill twice in a row hits half as hard."},
	PleaseWait: {"Please wait", "Skills that cost energy cost 1 more."},
}

// The surprises of the bosses, see twist.go.
const (
	TwistShown  = 2400 * time.Millisecond
	turnsBack   = 8 * time.Second
	momentEvery = 500 * time.Millisecond

	NapHit     = 20 // damage of one move that ends a nap
	napHeals   = 2  // percent of its HP
	napEvery   = time.Second
	napLongest = 9 * time.Second
)

// littleWick comes out of the Foundry Mother, twice.
var littleWick = EnemyKind{ID: "little_wick", Name: "Little Wick", HP: 70, Power: 34, Pause: 350 * time.Millisecond, Skills: []string{"fire_gloves"}}

// keeperSkills are what only the Timekeeper can do.
var keeperSkills = []*Skill{
	{ID: "keeper_midnight", Name: "Midnight", Slot: Free, Color: "#D9A441", Spark: "#F5EBD0", Cooldown: 14 * time.Second, Stages: []Move{
		{Name: "Midnight", Time: 3 * time.Second, Big: true, Cast: true, Effects: []Effect{{Do: doRewind, Amount: 8}}},
	}},
}

// divaSkills are what only the Diva can do.
var divaSkills = []*Skill{
	{ID: "diva_note", Name: "Held Note", Slot: Free, Color: "#E08CFF", Spark: "#FFFFFF", Cooldown: 14 * time.Second, Stages: []Move{
		{Name: "Held Note", Time: 6 * time.Second, Big: true, Cast: true, Effects: []Effect{{Do: doHold, Amount: 2}, {Do: doDamage, Amount: 30}}},
	}},
}

// captainKite is how the Old Captain answers a big move. The player can find a kite like it.
var captainKite = &Skill{ID: "captain_kite", Name: "Storm Kite", Slot: Free, Color: "#6C7BFF", Spark: "#FFE74A", Cooldown: 4 * time.Second, Stages: []Move{
	{Name: "Storm Kite", Time: 500 * time.Millisecond, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 6}, {Do: doInterrupt}}},
}}

// The numbers of the finale in the opera, see Hall.
const (
	HallSeats       = 10
	HallJars        = 3
	cheerEvery      = 12 * time.Second // each who is awake throws a pillow
	pillowDamage    = 5
	lullabyPutsDown = 4
	jarWakes        = 2
	potFallsAfter   = 10 * time.Second // and wakes the partner at the latest
	tiredAt         = 10               // percent of her HP
	stillFor        = 2 * time.Second
	disturbAfter    = 500 * time.Millisecond // the last hit often comes in the middle of a press
	hintAfter       = 8 * time.Second
)

// jarsBreakAt is the percentage of her HP at which a jar breaks, and textJars what
// comes out of it.
var (
	jarsBreakAt = [HallJars]int{50, 35, 20}
	textJars    = [...]string{"The bell of the harbour rings again", "The laughter of the fair is back", "A tiny hopper chirps"}
)

// hush cannot be beaten, she falls asleep.
var hush = EnemyKind{ID: "hush", Name: "Madame Hush", HP: 215, Power: 40, Pause: 450 * time.Millisecond, own: hushSkills}

// hushSkills take something away, as politely as she can.
var hushSkills = []*Skill{
	{ID: "hush_slipper", Name: "Slipper", Slot: Auto, Color: "#C8B4F0", Spark: "#FFFFFF", Stages: []Move{
		{Name: "Slipper", Time: 600 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "hush_dust", Name: "Moth Dust", Slot: Free, Color: "#E8D8A8", Spark: "#FFF8E0", Cooldown: 5 * time.Second, Stages: []Move{
		{Name: "Moth Dust", Time: 700 * time.Millisecond, Energy: -2, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 8}, {Do: doDrainEnergy, Amount: 2}}},
	}},
	{ID: "hush_may", Name: "May I", Slot: Free, Color: "#F0A8C8", Spark: "#FFE8F0", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "May I", Time: 600 * time.Millisecond, Energy: -2, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 6}, {Do: doStrip, Amount: 1}}},
	}},
	{ID: "hush_lullaby", Name: "Lullaby", Slot: Free, Color: "#8CA8FF", Spark: "#FFFFFF", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Lullaby", Time: 2200 * time.Millisecond, Energy: -4, Big: true, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 24}}},
	}},
}

// puddle holds the tides himself.
var puddle = EnemyKind{ID: "puddle", Name: "Admiral Puddle", HP: 200, Power: 50, Pause: 500 * time.Millisecond, own: puddleSkills}

// puddleSkills are what a very small admiral throws out of a very large tub.
var puddleSkills = []*Skill{
	{ID: "puddle_duck", Name: "Rubber Duck", Slot: Auto, Color: "#FFD84A", Spark: "#FFF6C8", Stages: []Move{
		{Name: "Rubber Duck", Time: 700 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 7}}},
	}},
	{ID: "puddle_bubbles", Name: "Bubbles", Slot: Free, Color: "#F0B8E8", Spark: "#FFFFFF", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Bubbles", Time: 900 * time.Millisecond, Energy: -2, Cast: true, Effects: []Effect{{Do: doApply, Status: Shield, Amount: 14, To: bySelf}}},
	}},
	{ID: "puddle_spoon", Name: "Teaspoon", Slot: Free, Color: "#D8E4F0", Spark: "#FFFFFF", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Teaspoon", Time: 900 * time.Millisecond, Energy: -2, Effects: []Effect{{Do: doDamage, Amount: 6}, {Do: doDrainEnergy, Amount: 1}}},
	}},
	{ID: "puddle_water", Name: "High Water", Slot: Free, Color: "#4AB8E8", Spark: "#D8F8FF", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "High Water", Time: 2200 * time.Millisecond, Big: true, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 22}, {Do: doFlood}}},
	}},
}

// inspector stamps all three rules, see inspect.
var inspector = EnemyKind{ID: "inspector", Name: "Inspector Stamp", HP: 180, Power: 50, Pause: 500 * time.Millisecond, own: stampSkills,
	stamps: stampPlan{rules: []Rule{SmallSteps, NoRepeats, PleaseWait}, lasts: 8 * time.Second, rest: 3 * time.Second}}

// stampSkills are what somebody does who fights strictly by the book.
var stampSkills = []*Skill{
	{ID: "stamp_tick", Name: "Tick", Slot: Auto, Color: "#C8D0F0", Spark: "#FFFFFF", Stages: []Move{
		{Name: "Tick", Time: 700 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}},
	}},
	{ID: "stamp_umbrella", Name: "Umbrella", Slot: Free, Color: "#7484B8", Spark: "#E0E8FF", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Umbrella", Time: 900 * time.Millisecond, Energy: -2, Cast: true, Effects: []Effect{{Do: doApply, Status: Shield, Amount: 16, To: bySelf}}},
	}},
	{ID: "stamp_approved", Name: "Approved", Slot: Free, Color: "#E0484C", Spark: "#FFD8B0", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Approved", Time: 2600 * time.Millisecond, Energy: -4, Big: true, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 30}}},
	}},
}

// nights are what else can be going on in an area, by its id. Those that players
// come back to most have some, with guests from other areas where they fit.
var nights = map[string][]Night{
	"ritual": {
		{
			Name:     "Zombie walk",
			Foes:     []EnemyKind{kindOf("ritual", "zombie").strong(20), kindOf("ritual", "zombie").strong(20), kindOf("ritual", "ghoul"), kindOf("ritual", "phantom")},
			Champion: kindOf("ritual", "zombie").strong(20).as("Oldest Zombie", 130, "basic_blade", "basic_poison", "basic_heavy"),
		},
		{
			Name:     "Spider night",
			Foes:     []EnemyKind{kindOf("wild", "spider").strong(18), kindOf("wild", "spider").strong(18), kindOf("ritual", "phantom"), kindOf("ritual", "ghoul")},
			Champion: kindOf("wild", "spider").strong(18).as("Crypt Spider", 160, "wild_claw", "wild_viper", "wild_shell"),
		},
		{
			Name:     "Bell choir",
			Foes:     []EnemyKind{kindOf("ritual", "ghoul"), kindOf("ritual", "phantom"), kindOf("ritual", "zombie").strong(20)},
			Champion: kindOf("ritual", "phantom").as("Choir Phantom", 130, "ritual_bell", "ritual_call", "ritual_howl"),
		},
	},
	"clockwork": {
		{
			Name:     "Toy parade",
			Foes:     []EnemyKind{kindOf("clockwork", "windup").strong(20), kindOf("clockwork", "windup").strong(20), kindOf("clockwork", "polisher"), kindOf("clockwork", "cuckoo_bird")},
			Champion: kindOf("clockwork", "windup").strong(18).as("Drum Major", 150, "clock_gears", "clock_spring", "clock_pendulum"),
		},
		{
			Name:     "Cuckoo hour",
			Foes:     []EnemyKind{kindOf("clockwork", "cuckoo_bird"), kindOf("clockwork", "cuckoo_bird"), kindOf("clockwork", "polisher"), kindOf("clockwork", "windup").strong(20)},
			Champion: kindOf("clockwork", "cuckoo_bird").as("Noon Cuckoo", 150, "basic_jab", "clock_cuckoo", "clock_spring"),
		},
		{
			Name:     "Boiler shift",
			Foes:     []EnemyKind{kindOf("fire", "bellows").strong(27), kindOf("fire", "bellows").strong(27), kindOf("clockwork", "polisher"), kindOf("fire", "toast").strong(26)},
			Champion: kindOf("clockwork", "polisher").as("Foreman", 130, "clock_gears", "clock_shell", "clock_pendulum"),
		},
	},
	"shadow": {
		{
			Name:     "Owl patrol",
			Foes:     []EnemyKind{kindOf("shadow", "soot_owl"), kindOf("shadow", "soot_owl"), kindOf("shadow", "lamplighter"), kindOf("neon", "scrapcat").strong(30)},
			Champion: kindOf("shadow", "soot_owl").as("Captain Hoot", 140, "basic_jab", "shadow_smoke", "shadow_knives"),
		},
		{
			Name:     "Pillow heist",
			Foes:     []EnemyKind{kindOf("shadow", "pickpocket").strong(10), kindOf("shadow", "pickpocket").strong(10), kindOf("shadow", "soot_owl"), kindOf("neon", "scrapcat").strong(24)},
			Champion: kindOf("shadow", "pickpocket").as("Master Pickpocket", 135, "shadow_dagger", "shadow_knives", "shadow_end"),
		},
	},
	"illusion": {
		{
			Name:     "Card night",
			Foes:     []EnemyKind{kindOf("illusion", "card_shark"), kindOf("illusion", "card_shark"), kindOf("illusion", "mirror_monkey"), kindOf("illusion", "hat_rabbit")},
			Champion: kindOf("illusion", "card_shark").as("House Shark", 140, "basic_jab", "illusion_cards", "basic_kick"),
		},
		{
			Name:     "Monkey business",
			Foes:     []EnemyKind{kindOf("illusion", "mirror_monkey"), kindOf("illusion", "mirror_monkey"), kindOf("wild", "ape").strong(28), kindOf("illusion", "hat_rabbit"), kindOf("illusion", "ticket_man")},
			Champion: kindOf("illusion", "mirror_monkey").as("Seventh Monkey", 135, "illusion_shard", "illusion_tea", "illusion_mirage"),
		},
	},
	"mesmer": {
		{
			Name:     "Dress rehearsal",
			Foes:     []EnemyKind{kindOf("mesmer", "understudy"), kindOf("mesmer", "prompter"), kindOf("mesmer", "usher").strong(26)},
			Champion: kindOf("mesmer", "understudy").as("First Understudy", 90, "basic_blade", "mesmer_fright"),
		},
		{
			Name:     "Late entrance",
			Foes:     []EnemyKind{kindOf("mesmer", "usher"), kindOf("mesmer", "usher"), kindOf("mesmer", "prompter"), kindOf("mesmer", "understudy")},
			Champion: kindOf("mesmer", "usher").as("Head Usher", 135, "mesmer_whip", "mesmer_calm", "basic_heavy"),
		},
	},
	"forest": {
		{
			Name:     "Hug day",
			Foes:     []EnemyKind{kindOf("forest", "bristle"), kindOf("forest", "bristle"), kindOf("forest", "sprig"), kindOf("forest", "sporecap")},
			Champion: kindOf("forest", "bristle").as("Biggest Hug", 135, "basic_jab", "forest_bramble", "basic_heavy"),
		},
		{
			Name:     "Hat parade",
			Foes:     []EnemyKind{kindOf("forest", "sporecap"), kindOf("forest", "sporecap"), kindOf("forest", "sprig"), kindOf("basic", "gnome").strong(32)},
			Champion: kindOf("forest", "sporecap").as("Tallest Hat", 140, "forest_vine", "forest_spores", "forest_sap"),
		},
	},
	"earth": {
		{
			Name:     "Pebble count",
			Foes:     []EnemyKind{kindOf("earth", "pebbler"), kindOf("earth", "pebbler"), kindOf("earth", "mudling"), kindOf("earth", "brick")},
			Champion: kindOf("earth", "pebbler").as("Largest Pebble", 130, "earth_maul", "earth_slide"),
		},
		{
			Name:     "Mud hour",
			Foes:     []EnemyKind{kindOf("earth", "mudling"), kindOf("earth", "mudling"), kindOf("earth", "pebbler"), kindOf("wild", "troll").strong(30)},
			Champion: kindOf("earth", "mudling").as("Wettest Mudling", 130, "basic_blade", "earth_mud", "earth_quake"),
		},
	},
	"frost": {
		{
			Name:     "Snowball match",
			Foes:     []EnemyKind{kindOf("frost", "snowhare"), kindOf("frost", "snowhare"), kindOf("frost", "frozen_sailor"), kindOf("frost", "penguin")},
			Champion: kindOf("frost", "snowhare").as("Hare Referee", 150, "basic_jab", "frost_snowball", "frost_cube"),
		},
		{
			Name:     "Boot season",
			Foes:     []EnemyKind{kindOf("frost", "ice_fisher"), kindOf("frost", "ice_fisher"), kindOf("frost", "snowhare"), kindOf("frost", "frozen_sailor"), kindOf("frost", "penguin")},
			Champion: kindOf("frost", "ice_fisher").as("Boot Breeder", 115, "frost_pick", "frost_snowball"),
		},
	},
	"storm": {
		{
			Name:     "Rain trip",
			Foes:     []EnemyKind{kindOf("basic", "blue_hopper").strong(rainPower), kindOf("basic", "blue_hopper").strong(rainPower), kindOf("storm", "sparkfly"), kindOf("storm", "weathercock")},
			Champion: kindOf("basic", "blue_hopper").strong(rainPower).as("Rain Tourist", 150, "basic_jab", "basic_guard", "storm_rain"),
		},
		{
			Name:     "Sail drill",
			Foes:     []EnemyKind{kindOf("storm", "deckhand"), kindOf("storm", "sparkfly"), kindOf("storm", "weathercock")},
			Champion: kindOf("storm", "deckhand").as("First Mate", 112, "basic_blade", "basic_heavy", "storm_rain"),
		},
	},
	"square": {
		{
			Name:     "Suitcase day",
			Foes:     []EnemyKind{kindOf("basic", "hopper").strong(33), kindOf("basic", "blue_hopper").strong(33), kindOf("square", "clip"), kindOf("basic", "gnome").strong(30)},
			Champion: kindOf("basic", "hopper").strong(33).as("Overpacked Hopper", 160, "basic_blade", "square_hat"),
		},
		{
			Name:     "Tape parade",
			Foes:     []EnemyKind{kindOf("square", "tape_measure"), kindOf("square", "tape_measure"), kindOf("square", "clip"), kindOf("basic", "gnome").strong(30)},
			Champion: kindOf("square", "tape_measure").as("Longest Tape", 120, "square_pen", "square_hat"),
		},
	},
	"alley": {
		{
			Name:     "Collar hunt",
			Foes:     []EnemyKind{kindOf("neon", "scrapcat").strong(26), kindOf("neon", "scrapcat").strong(26), kindOf("alley", "paper_stack"), kindOf("neon", "doorman").strong(21)},
			Champion: kindOf("neon", "scrapcat").strong(26).as("Chief Suspect", 110, "neon_pistol", "alley_ticket", "basic_heavy"),
		},
		{
			Name:     "Paper storm",
			Foes:     []EnemyKind{kindOf("alley", "paper_stack"), kindOf("neon", "patchwork").strong(24), kindOf("neon", "doorman").strong(21)},
			Champion: kindOf("alley", "paper_stack").as("Dampest Stack", 105, "alley_paint", "alley_ticket", "alley_blanket"),
		},
	},
	"office": {
		{
			Name:     "Late shift",
			Foes:     []EnemyKind{kindOf("alley", "paper_stack"), kindOf("office", "water_cooler"), kindOf("clockwork", "polisher").strong(30), kindOf("illusion", "ticket_man").strong(22)},
			Champion: kindOf("alley", "paper_stack").as("Tallest Stack", 130, "alley_paint", "office_form", "office_decaf"),
		},
		{
			Name:     "Lunch break",
			Foes:     []EnemyKind{kindOf("office", "water_cooler"), kindOf("office", "water_cooler"), kindOf("alley", "paper_stack"), kindOf("square", "clip")},
			Champion: kindOf("square", "clip").as("Permanent Clip", 100, "office_staple", "office_cabinet", "square_blow"),
		},
	},
}

func init() { maps.Copy(nights, depotNights) }

// greenSpots are the spots of Green World in the order of the road. An area is
// open by its rank, not by the road.
var greenSpots = []Spot{
	{Key: shipSpot, Name: "Tiebreaker", At: Point{60, 326}},
	{Key: "basic", At: Point{168, 338}},
	{Key: "millstead", Name: "Millstead", After: "basic", At: Point{284, 322}, Lines: []string{"Miller: The mill turns without any wind."}, News: []Hearsay{
		{"fire", []string{"Miller: I sold my Tuesday to a very polite bird."}},
		{"clockwork", []string{"Miller: My clock's been right since you were there."}},
		{"shadow", []string{"Miller: You smell of warm milk, I could nap."}},
		{"illusion", []string{"Miller: Did you bring candy floss for the mill?"}},
		{"mesmer", []string{"Miller: A song came by and the mill turned slower."}},
		{"hush", []string{"Miller: Slept right till the soup was cold."}},
		{"forest", []string{"Miller: You have leaves in your headscarf."}},
		{"earth", []string{"Miller: Heard a king took an evening off, lucky him."}},
		{"frost", []string{"Miller: You let the cold in, now I'm awake."}},
		{"storm", []string{"Miller: The wind smells of salt this morning."}},
		{"bath", []string{"Miller: They say a whole town took off its hats."}},
		{"parcel", []string{"Miller: Two moons now, and still only one mill."}},
		{"mail", []string{"Miller: Dreamed of flour, woke up to snow."}},
		{"freight", []string{"Miller: Even my well's gone salty today."}},
		{"drawer", []string{"Miller: Two bowls of soup, as you always say."}},
		{"noses", []string{"Miller: Who orders forty carrots without a horse?"}},
		{"crystal", []string{"Miller: I said hello, the hill said it back."}},
		{"dawn", []string{"Miller: Waved when you flew over, then I dozed."}},
		{"dawn", []string{"Miller: Tuesday again, I've missed it."}},
	}},
	{Key: "bottle", Name: "Bottle", At: Point{348, 328}, Stop: &Stop{
		Before: "fire", At: Point{374, 342}, Touch: Point{358, 332}, Supplies: 2,
		Hint: "Something glitters by the road",
		Text: "The note inside invites you to an auction at sunrise.",
	}},
	{Key: "fire", At: Point{440, 334}},
	{Key: "mould", Name: "Old mould", At: Point{374, 254}, Stop: &Stop{
		Before: "wild", At: Point{398, 244}, Touch: Point{382, 258}, Gold: 20,
		Hint: "Somebody stands by the road",
		Text: "A cake tin as tall as you, with a scarf.",
	}},
	{Key: "wild", At: Point{306, 222}, Way: []Point{{408, 276}}},
	{Key: "hopper", Name: "Tiny hopper", At: Point{232, 211}, Stop: &Stop{
		Before: "wild", At: Point{208, 222}, Touch: Point{232, 226}, Supplies: 1,
		Hint: "Something small sits there",
		Text: "It is always here before you.",
	}},
	{Key: "highbough", Name: "Highbough", At: Point{180, 152}, Way: []Point{{224, 208}}, After: "basic", Market: true,
		Lines: []string{"Lookout: Lights ahead at night, that's Midnight."},
		News: []Hearsay{
			{"basic", []string{"Trader: That door in the meadow, I'd have sold it."}},
			{"basic", []string{"Trader: A fat bird priced my ladder, the cheek."}},
			{"fire", []string{"Smith: Foundry Mother still humming?"}},
			{"wild", []string{"Lookout: Jungle awake all night, so was I."}},
			{"ritual", []string{"Trader: Sold the dead some pillows, full price."}},
			{"ritual", []string{"Lookout: Tower roof, big bird, measuring."}},
			{"clockwork", []string{"Lookout: Past midnight in Midnight, at last."}},
			{"neon", []string{"Lookout: Lights going pale, they call it morning."}},
			{allParts("green"), []string{"Lookout: Tower roof, chairs, reason unknown."}},
			{"shadow", []string{"Lookout: One star, much sleepier than before."}},
			{"illusion", []string{"Smith: Some fool melts sand better than me."}},
			{"mesmer", []string{"Trader: Heard a song, paid a fair price for it."}},
			{"hush", []string{"Lookout: Third star, snoring."}},
			{"forest", []string{"Lookout: Forest sighted where the map is blue."}},
			{"earth", []string{"Smith: Forty-one basins and not one nail."}},
			{"frost", []string{"Trader: Ice, lovely stuff, shrinks in stock."}},
			{"storm", []string{"Lookout: Waves, and I live on a hill."}},
			{"bath", []string{"Trader: One bucket, for a crab, don't ask."}},
			{"parcel", []string{"Lookout: Two moons, need more paper."}},
			{"mail", []string{"Smith: Baby counted to two."}},
			{"freight", []string{"Trader: Low Tide needs a new name, I've got some."}},
			{"drawer", []string{"Smith: Baby shook my hand, twice."}},
			{"drawer", []string{"Lookout: No ring lit up, all night."}},
			{"doors", []string{"Trader: I sold a snow shovel to a snow shovel."}},
			{"july", []string{"Smith: Baby's got a whistle, help."}},
			{"thaw", []string{"Lookout: White star, one green dot."}},
			{"kitchen", []string{"Smith: An oven with feelings, well I never."}},
			{"shore", []string{"Lookout: One star, no colour, or a new one."}},
			{"skies", []string{"Trader: Sold a tin of Almost as nearly full."}},
			{"picnic", []string{"Miller: King dropped by and wanted nothing, odd."}},
			{"jokes", []string{"Smith: Baby laughs at my hat."}},
			{"house", []string{"Lookout: Kitchen sighted, light's on."}},
			{"waiting", []string{"Trader: That parcel, I thought it was mine too."}},
			{"closing", []string{"Lookout: Lantern at sea, going up and down."}},
			{"shelf", []string{"Trader: Every towel sold, I'm drying on curtains."}},
			{"plot", []string{"Miller: My hedge asked me what it should be."}},
			{"hedge", []string{"Trader: Sold one sweater twice, how efficient."}},
			{"gate", []string{"Smith: Baby shouted, we clapped."}},
			{"dawn", []string{"Lookout: Your ship, past the moon, nice line."}},
			{"dawn", []string{"Smith: Baby waved at your ship."}},
			{"dawn", []string{"Trader: Bring me something rare, I pay well."}},
		}},
	{Key: "stone", Name: "Old stone", At: Point{251, 125}, Stop: &Stop{
		Before: "ritual", At: Point{266, 102}, Touch: Point{258, 125}, Gold: 40,
		Hint:  "There is a picture on the stone",
		Text:  "There were two moons until a bird sold one.",
		Later: "Ghoul: Nobody sits on his bench, even now.", When: since("picnic"),
	}},
	{Key: "ritual", At: Point{336, 108}},
	{Key: "wall", Name: "Painted wall", At: Point{412, 140}, Stop: &Stop{
		Before: "clockwork", At: Point{434, 128}, Touch: Point{442, 116}, Supplies: 3,
		Hint: "The paint is still wet",
		Text: "Sold by a bird: a bridge, a song and all Tuesdays.",
	}},
	{Key: "neon", At: Point{466, 190}, Way: []Point{{412, 140}}},
	{Key: "clockwork", At: Point{556, 200}},
	{Key: "dawn", At: Point{556, 106}},
}

// greenPaths lead around the areas that may be shut: to the village from the meadow,
// and to Midnight Tower, which opens before Neon Alley. art/map.py paints them.
var greenPaths = []Path{
	{From: "basic", To: "highbough", Way: []Point{{144, 280}, {132, 220}, {152, 184}}},
	{From: "fire", To: "clockwork", Way: []Point{{500, 292}, {552, 252}}},
}

// duskSpots are the spots of Long Dusk. The road starts at the harbour, and the wind blows
// from the ice on the right to the desert on the left.
var duskSpots = []Spot{
	{Key: "harbour", Name: "Tiebreaker", At: Point{84, 330}},
	{Key: "eventide", Name: "Eventide", At: Point{204, 306}, Host: true, Lines: []string{"Harbour Master: No nights free, the Mayor rents them."}, News: []Hearsay{
		{"shadow", []string{"Harbour Master: Ask the fair, they saw the thief."}},
		{"illusion", []string{"Harbour Master: The thief's got a room at the opera."}},
		{"mesmer", []string{"Harbour Master: All guests asleep, down at the opera."}},
		{"hush", []string{"Harbour Master: Hear that, my bell's back."}},
		{"hush", []string{"Ringmaster: Only one of me came to work today!"}},
		{"hush", []string{"Usher: I liked it better before, to be honest."}},
		{"square", []string{"Night Mayor: Nobody measures an evening here."}},
		{"alley", []string{"Ringmaster: I'd have paid to see her tail!"}},
		{"office", []string{"Night Mayor: The letter S... so comfortable."}},
		{"parcel", []string{"Night Mayor: The other moon says hello to ours."}},
		{"mail", []string{"Ringmaster: She smiled! At my tent!"}},
		{"jokes", []string{"The Diva: They laugh in the right places, darling."}},
		{"freight", []string{"Night Mayor: A wave came for us... how restful."}},
		{"drawer", []string{"Harbour Master: The usual room, or are you home now?"}},
		{"doors", []string{"Harbour Master: You left snow on my stairs."}},
		{"noses", []string{"Ringmaster: My clowns demand real noses!"}},
		{"july", []string{"Night Mayor: A whole July in one night, I was awake."}},
		{"thaw", []string{"Harbour Master: Room 3 came for a tan, at night."}},
		{"skies", []string{"Night Mayor: I always said that stripe was Almost."}},
		{"jokes", []string{"Ringmaster: A clown wrote to me! I laughed!"}},
		{"lane", []string{"Harbour Master: Our Mayor checked in at seven."}},
	}},
	{Key: "pillow", Name: "Roof pillow", At: Point{282, 262}, Stop: &Stop{
		Before: "shadow", At: Point{306, 276}, Touch: Point{290, 268}, Gold: 60,
		Hint: "Somebody left a pillow up here",
		Text: "Thank you for being quiet. H.",
	}},
	{Key: "shadow", At: Point{362, 214}, Way: []Point{{282, 262}}},
	{Key: "chimney", Name: "Chimney", At: Point{300, 164}, Stop: &Stop{
		Before: "shadow", At: Point{320, 146}, Touch: Point{300, 160}, Supplies: 3,
		Hint: "Something is odd about it",
		Text: "Somebody has painted a shadow on this chimney.",
	}},
	{Key: "illusion", At: Point{170, 150}, Way: []Point{{300, 164}}},
	{Key: "gondola", Name: "Big wheel", At: Point{260, 96}, Stop: &Stop{
		Before: "illusion", At: Point{276, 78}, Touch: Point{262, 88}, Gold: 80,
		Hint: "The wheel turns without a sound",
		Text: "Children: We laugh, but nothing comes out.",
	}},
	{Key: "mesmer", At: Point{446, 128}, Way: []Point{{260, 96}, {352, 92}}},
	{Key: "jar", Name: "Jar", At: Point{502, 158}, Stop: &Stop{
		Before: "hush", At: Point{486, 144}, Touch: Point{502, 154}, Gold: 100,
		Hint: "Something small moves in it",
		Text: "On the jar: Doorbell, small.",
	}},
	{Key: "hush", At: Point{524, 196}, Way: []Point{{502, 158}}},
}

// lowSpots are the spots of Low Tide, where a sea used to be. The road starts at the
// lighthouse on the old shore and ends at the lowest point.
var lowSpots = []Spot{
	{Key: "lowshore", Name: "Tiebreaker", At: Point{76, 178}},
	{Key: "drydock", Name: "Drydock", At: Point{178, 200}, Host: true, Lines: []string{"Keeper: Nine boats, all still lift at high tide."}, News: []Hearsay{
		{"forest", []string{"Keeper: There's a forest where I learned to swim."}},
		{"earth", []string{"Keeper: We dug forty-one harbours for nine boats."}},
		{"earth", []string{"Swimmer: The hill was further left yesterday!"}},
		{"frost", []string{"Keeper: I still count the spoons every evening."}},
		{"storm", []string{"Keeper: He never once looked down at my lamp."}},
		{"bath", []string{"Swimmer: It's so much wetter than the lawn!"}},
		{"square", []string{"Swimmer: Is it still a lawn if it's rolled up?"}},
		{"alley", []string{"Keeper: One red minute, that was our lamp."}},
		{"office", []string{"Quarry King: A sandwich is a good reason."}},
		{"parcel", []string{"Keeper: The tide pulls twice as hard tonight."}},
		{"mail", []string{"Swimmer: I dreamed the lawn was wet! It wasn't!"}},
		{"freight", []string{"Quarry King: I wrote the date very neatly."}},
		{"freight", []string{"Lake Queen: The sea is back, so I may melt a bit."}},
		{"freight", []string{"Old Stag: I am a ship again, on Sundays."}},
		{"drawer", []string{"Swimmer: Swam to the edge and back! Twice!"}},
		{"doors", []string{"Keeper: Half my lamp wears a white hat."}},
		{"noses", []string{"Swimmer: I tried a carrot, it doesn't float!"}},
		{"july", []string{"Quarry King: He guards ice, I respect that."}},
		{"thaw", []string{"Keeper: They invited us for a swim in August."}},
		{"noon", []string{"Keeper: Our King asked me for a bucket."}},
	}},
	{Key: "board", Name: "Notice board", At: Point{237, 187}, Stop: &Stop{
		Before: "forest", At: Point{252, 204}, Touch: Point{254, 212}, Gold: 60,
		Hint: "Many notes hang on top of each other",
		Text: "Lost: one sea, blue, very large.",
		More: []string{
			"Swimming lessons are on the lawn.",
			"The choir still sings the wave parts.",
			"Report every puddle to the Admiral.",
			"Wanted: the champion with the red scarf.",
			"Below, in pencil: We only want to ask why.",
		},
	}},
	{Key: "forest", At: Point{300, 146}, Way: []Point{{237, 187}}},
	{Key: "basin", Name: "Basin 41", At: Point{366, 112}, Stop: &Stop{
		Before: "earth", At: Point{404, 152}, Touch: Point{384, 140}, Supplies: 3,
		Hint: "It is very deep and very clean",
		Text: "Your pebble goes clack.",
		More: []string{"Your pebble lands on a freshly swept floor.", "Swimmer: I bring it a cup of water every day!"},
	}},
	{Key: "earth", At: Point{452, 122}, Way: []Point{{366, 112}}},
	{Key: "corner", Name: "Clear ice", At: Point{528, 142}, Stop: &Stop{
		Before: "frost", At: Point{546, 126}, Touch: Point{532, 130}, Gold: 100,
		Hint: "Something is under the ice",
		Text: "Under the ice a boot stands very straight.",
		More: []string{
			"Under the ice a brass helmet shines in the ring.",
			"Under the ice someone in a red scarf is bowing.",
			"Under the ice nobody in the crowd is clapping.",
			"Tau: I thought they were quiet out of respect.",
			"Riva: Come inside, it's only ice.",
		},
	}},
	{Key: "frost", At: Point{560, 214}, Way: []Point{{528, 142}}},
	{Key: "bottles", Name: "Three bottles", At: Point{520, 292}, Stop: &Stop{
		Before: "storm", At: Point{538, 306}, Touch: Point{526, 298}, Supplies: 4,
		Hint: "They hang in the ropes",
		Text: "To my successor: The stove needs a kick.",
		More: []string{"To my successor: Nobody tells you that you may stop.", "To my successor: Climb up, I have a second chair."},
	}},
	{Key: "storm", At: Point{436, 290}, Way: []Point{{520, 292}}},
	{Key: "bath", At: Point{302, 284}},
	{Key: "dryring", Name: "Dry sand", From: "lowshore", At: Point{80, 244}, Hidden: true, Stop: &Stop{
		Before: "shelf", At: Point{56, 266}, Touch: Point{56, 264}, Supplies: 4,
		Hint:  "A ring of dry sand",
		Text:  "A boat used to lie here.",
		Later: "It is back, and tied up twice.", When: since("shelf"),
	}},
	{Key: "shelf", At: Point{148, 332}, Way: []Point{{92, 208}, {80, 244}, {88, 276}, {112, 308}}, Hidden: true},
	{Key: "seagrass", Name: "Seagrass", At: Point{148, 332}, Hidden: true, Stop: &Stop{
		Before: "shelf", At: Point{220, 344}, Touch: Point{224, 340}, Gold: 140,
		Hint: "Seagrass, standing in a row",
		Text: "It is waiting, though nobody said for what.",
	}},
}

// caseSpots are the spots of the Green World while the bailiffs pack it. The road starts
// where the ship once crashed, and the queue stands in the middle of it.
var caseSpots = []Spot{
	{Key: "clearing", Name: "Tiebreaker", At: Point{70, 318}},
	{Key: "queue", Name: "The Queue", At: Point{178, 256}, Host: true, Lines: []string{"Smith: Baby bit an official, good teeth."}, News: []Hearsay{
		{"square", []string{"Trader: They stamped my prices as true."}},
		{"square", []string{"Lookout: My stars have numbers now."}},
		{"alley", []string{"Locust: They graded my door, I'm stealing it back."}},
		{"alley", []string{"Smith: Baby hides her red blanket at night."}},
		{"office", []string{"Baron Magpie: I have come to like this place in line."}},
		{"parcel", []string{"Lookout: Board dark, queue still standing."}},
		{"drawer", []string{"Smith: Only queue for soup now."}},
	}},
	{Key: "last", Name: "Baron Magpie", At: Point{250, 300}, Stop: &Stop{
		Before: "square", At: Point{238, 330}, Touch: Point{244, 318}, Gold: 100,
		Hint: "The last one in the queue brought a chair",
		Text: "Baron Magpie: Number 2016, so I brought a chair.",
		More: []string{"Baron Magpie: Taking things for free is simply rude.", "Baron Magpie: I sell a place in line, the one behind me."},
	}},
	{Key: "square", At: Point{336, 318}, Way: []Point{{250, 300}}},
	{Key: "tree", Name: "Lonely tree", At: Point{424, 300}, Stop: &Stop{
		Before: "alley", At: Point{444, 316}, Touch: Point{430, 308}, Supplies: 4,
		Hint: "Something is missing under it",
		Text: "Miller: They took the shade and left me the tree.",
		More: []string{"On a label: Tree, one, without shade."},
	}},
	{Key: "alley", At: Point{500, 238}, Way: []Point{{424, 300}}},
	{Key: "folder", Name: "Folder", At: Point{558, 180}, Stop: &Stop{
		Before: "office", At: Point{576, 194}, Touch: Point{566, 182}, Gold: 110,
		Hint: "Somebody dropped it on the stairs",
		Text: "On a file: King, name to follow.",
	}},
	{Key: "office", At: Point{520, 122}, Way: []Point{{558, 180}}},
	{Key: "ring", Name: "Now Serving 400", At: Point{318, 132}, Way: []Point{{430, 92}}},
}

// Worlds group the areas. The names are preliminary, like all others.
var Worlds = []World{
	{ID: "green", Name: "Green World", Areas: greenAreas, Finale: firstLight, Spots: greenSpots, Paths: greenPaths, Meeting: meeting, Ending: ending, Table: "homely", Blanket: Slide{Key: "blanket", Lines: []string{"Tau: Who put this blanket on me?", "Ship: I have no arms, so it was not me."}}, Aims: Aims{
		Find:  "Find 6 parts to fly",
		Fight: "Someone waits on the roof",
		Done:  "It flies",
	}, Achievements: []Achievement{
		{Key: "foes", Name: "Pest Control", Text: "Defeat 250 foes", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Metronome", Text: "Finish 500 moves perfectly", Need: 500, count: perfectsDone},
		{Key: "narrow", Name: "Close Call", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
		{Key: "master", Name: "Local Hero", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Collector", Text: "Find every skill of this world", count: skillsFound},
		{Key: "challenges", Name: "Nothing Left", Text: "Finish every challenge of this world", count: challengesDone},
	}},
	{ID: "dusk", Name: "Long Dusk", Areas: duskAreas, Finale: goodNight, Spots: duskSpots, After: "dawn", Rank: 6, Arrival: duskArrival, Meeting: lullaby, Ending: twoBowls, Table: "curtains", Blanket: halfABlanket, Host: Tale{
		{"thieves", "Harbour Master", "There are thieves on my roof, put them to bed.", beatFoes(30, "shadow"), Reward{Gold: 100, Supplies: 4}, nil, []string{"Harbour Master: All asleep in my hammock, one night, no charge."}},
		{"laughter", "Harbour Master", "Ask the fair who stole my bell.", beatFoes(30, "illusion"), Reward{Gold: 120, Supplies: 4}, nil, []string{"Harbour Master: The children drew me a guest in slippers."}},
		{"slippers", "Harbour Master", "Get my bell out of the opera.", beLoud(150, "mesmer"), Reward{Gold: 140, Supplies: 4}, nil, []string{"Harbour Master: My bell checked in to a jam jar, with a label."}},
	}, Aims: Aims{
		Fly:   "Fly to Long Dusk",
		Find:  "Find 3 parts on Long Dusk",
		Fight: "Wake the opera",
		Done:  "Four parts left",
	}, Achievements: []Achievement{
		{Key: "foes", Name: "Lullaby", Text: "Put 250 foes to sleep", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Night Shift", Text: "Finish 500 moves perfectly on Long Dusk", Need: 500, count: perfectsDone},
		{Key: "narrow", Name: "Eyes Half Closed", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
		{Key: "master", Name: "Regular Guest", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Full Pillowcase", Text: "Find every skill of this world", count: skillsFound},
		{Key: "challenges", Name: "Wide Awake", Text: "Finish every challenge of this world", count: challengesDone},
	}},
	{ID: "low", Name: "Low Tide", Areas: slices.Concat(lowAreas, shelfAreas), Finale: bathTime, Spots: lowSpots, After: "hush", Rank: 8, Arrival: lowArrival, Meeting: bathMeeting, Ending: bathEnding, Table: "supper", Blanket: Slide{Key: "beam", Lines: []string{"Keeper: Just checking that you're home."}}, Tides: true, Host: append(Tale{
		{"nets", "Keeper", "Count the puddles in the forest for me.", beatFoes(30, "forest"), Reward{Gold: 120, Supplies: 4}, nil, []string{"Keeper: No puddles, and nine nets full of birds."}},
		{"dinner", "Keeper", "Knock at low tide and tell him dinner's ready.", knock(90, "earth"), Reward{Gold: 140, Supplies: 4}, nil, []string{"Keeper: One plate still full, he asked what dinner is."}},
		{"ferry", "Keeper", "I had one ferry, see how she is in the ice.", beatFoes(30, "frost"), Reward{Gold: 160, Supplies: 5}, nil, []string{"Keeper: Not one scratch, and still elegant."}},
		{"lamp", "Keeper", "There's one light above the clouds, who's there?", beatFoes(30, "storm"), Reward{Gold: 180, Supplies: 5}, nil, []string{"Keeper: One captain, at home, so I'll clean the lamp."}},
	}, shelfTale...), Aims: Aims{
		Fly:   "Fly to Low Tide",
		Find:  "Find 4 parts on Low Tide",
		Fight: "Give the town a bit of its sea",
		Done:  "All parts are back",
	}, Achievements: []Achievement{
		{Key: "foes", Name: "Hats Off", Text: "Make 250 foes tip their hats", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Tide Table", Text: "Finish 500 moves perfectly on Low Tide", Need: 500, count: perfectsDone},
		{Key: "narrow", Name: "Almost Dry", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
		{Key: "master", Name: "Harbour Regular", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Full Tackle Box", Text: "Find every skill of this world", count: skillsFound},
		{Key: "challenges", Name: "High Water Mark", Text: "Finish every challenge of this world", count: challengesDone},
	}},
	{ID: "case", Name: "Case 400", Areas: caseAreas, Finale: nowServing, Spots: caseSpots, After: "bath", Rank: 11, Arrival: caseArrival, Meeting: caseMeeting, Ending: verdict, Table: "court", Blanket: halfABlanket, Serving: 397, Host: Tale{
		{"shade", "Miller", "Please find out where my shade went.", beatFoes(20, "square"), Reward{Gold: 200, Supplies: 5}, nil, []string{"Miller: It's still cool from being rolled up."}},
		{"blanket", "Smith", "Baby only sleeps in a red blanket.", beatFoes(20, "alley"), Reward{Gold: 220, Supplies: 5}, nil, []string{"Smith: Baby's asleep, whisper."}},
		{"numbers", "Lookout", "They're numbering my stars, stop them.", stopThem(20, "office"), Reward{Gold: 240, Supplies: 5}, nil, []string{"Lookout: Numbers crossed out, stars greeted."}},
	}, Aims: Aims{
		Fly:   "Fly home to the Green World",
		Find:  "Get back 3 things they took",
		Fight: "Win Case 400",
		Done:  "The queue has stopped talking",
	}, Achievements: []Achievement{
		{Key: "foes", Name: "Next, Please", Text: "Beat 250 foes in the queue", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Many Objections", Text: "Finish 500 moves perfectly in Case 400", Need: 500, count: perfectsDone},
		{Key: "narrow", Name: "Last Minute Appeal", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
		{Key: "master", Name: "Model Citizen", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Complete Records", Text: "Find every skill of Case 400", count: skillsFound},
		{Key: "challenges", Name: "Nothing to Declare", Text: "Finish every challenge of Case 400", count: challengesDone},
	}},
	depot,
	august,
	rounds,
	bay,
	guffaw,
	post,
	yesterday,
	evenfield,
}

// The boss rush, see rush.go.
const (
	TextRush       = "Boss Rush"
	TextRushBest   = "Best time %s"
	textRushTrial  = "Boss Rush of the first act"
	textRushShut   = "Opens at 100 % of this act"
	textAgain      = "Again"
	textRushLost   = "%s stopped you"
	textRushFirst  = "All bosses beaten, %d gold"
	textRushRecord = "A new best time"
	TextRushHeals  = "%d %% HP back after each boss"
	textRushWon    = "All bosses beaten"
	textTired      = "%s rests until half HP"

	rushLevel = 7
	RushGold  = 500 // for the first win under every rule
)

// RushRules are the choice before all bosses in a row.
var RushRules = [...]RushRule{
	{Name: "Plain", Text: "All bosses in a row", Heals: 40},
	{Key: "tired", Name: "Tired Arms", Text: "Your most used skill rests until the next boss is at half HP", Heals: 60, Tires: true},
	{Key: "nerves", Name: "Calm Nerves", Text: "Every Perfect heals 4 HP", Perfect: 4},
}

// The free roam, see roam.go and trip.go.
const (
	textPrototypes = "Prototypes"
	textRoam       = "Free roam: " + RoamName
	RoamName       = "Unsold Acres"
	textRoamShut   = "Opens after the first act"

	textMap        = "Map"
	TextFightFoe   = "Fight"
	textRest       = "Rest"
	textHealed     = "HP is full again"
	textWokeUp     = "You wake up at a campfire"
	textRead       = "Read"
	textTalk       = "Talk"
	textTalkTo     = "Talk to %s"
	textBackTo     = "Go back to %s"
	textGoThrough  = "Go through"
	textStopped    = "Interrupted %d of %d"
	textGateOpen   = "The gate is open"
	textLastWon    = "The chest is yours"
	textFoundTin   = "Somebody's lunch, level up"
	textSetOut     = "Set out"
	textStartOver  = "Start over"
	TextRoamWon    = "Chest open"
	TextRoamLost   = "No campfire left"
	TextRoamKept   = "You keep what the helped ones paid"
	TextChestLuck  = "The chest holds one of them with %d %%"
	TextChestAll   = "You have all skills of this chest"
	TextNextChance = "No skill this time, the next chance is %d %%"
	TextFromChest  = "The chest of " + RoamName + " may hold it"
)

const (
	stepTime       = 185 * time.Millisecond // for one tile
	stickRests     = 14                     // pixels around the middle of the stick in which nobody walks
	StickReach     = 44
	ChestOpens     = 2200 * time.Millisecond
	BurstShown     = 700 * time.Millisecond
	backAfter      = 1100 * time.Millisecond // from the end of a fight to the map
	tasksPerTrip   = 3
	groupsPerField = 2
	foesPerGroup   = 3
	foesPerLevel   = 8
	quietLeast     = 3 // steps in the grass between two groups
	quietMost      = 7
	roamHP         = 130 // percent of what the foes have in their area
	roamPower      = 140
	searchReach    = 13 // tiles around who lost something, to each side
	searchApart    = 5  // tiles between two things at least
	ghostsTire     = 15 // percent of the HP of the last foe

	// What the gate, every neighbour and the last foe bring, and the chest.
	stepGold   = 100
	stepScrap  = 2
	chestGold  = 400
	chestScrap = 4
	chestTins  = 2
	chestLuck  = 5 // percent for a skill, and so much more with every chest that had none
)

var (
	roamStart = Point{27, 41}
	roamFort  = Point{31, 21}
	roamFires = []Point{{19, 24}, {43, 24}, {34, 24}, {52, 30}} // the last one burns only for who helped in the works
	roamFinds = []Point{{34, 37}, {57, 11}, {50, 42}}
	roamDoors = [2]Point{{14, 37}, {27, 21}}
)

// roamGuards shut the two gates of the fort.
var roamGuards = []RoamSpot{
	{Kind: Guard, At: Point{28, 28}, Wide: true, Set: "basic", Foe: setByID("basic").Boss.grown(150, 125).called("Lost Locust")},
	{Kind: Guard, At: Point{32, 15}, Wide: true, Set: "neon", Foe: kindOf("neon", "doorman").grown(130, 110).called("Gate Doorman")},
}

// roamSets lend their foes and scenery, by the letters in acres.txt.
var roamSets = map[byte]string{'g': "ritual", 'n': "neon", 'c': "fire", 'm': "basic"}

var roamGoals = [...]string{
	AtGate: "Get into the fort", AtBoard: "Read the board in the fort",
	AtLastFoe: "Someone is in the fort", AtChest: "Open the chest",
}

// Weathers are the choice before every trip.
var Weathers = []Weather{
	{Key: "rain", Name: "Rain", Text: "Poison lasts twice as long", Longer: []Status{Poison}, Skills: []string{"forest_drip", "clock_steady"}},
	{Key: "drought", Name: "Drought", Text: "Burn lasts twice as long", Longer: []Status{Burn}, Skills: []string{"fire_bonfire", "wild_straw"}},
	{Key: "moon", Name: "Full Moon", Text: "Shields and helpers last twice as long", Longer: []Status{Shield, Ally}, Skills: []string{"earth_ram", "ritual_house"}},
}

// What is said on the free map besides the stories of its areas.
var (
	roamOpening = []string{
		"Sign: Unsold Acres. Nobody bid for any of this.",
		"Riva: Then the chest in the middle is nobody's.",
		"Tau: Two big guards at the gates disagree.",
	}
	roamBoard = []string{"Board: The chest opens for whoever helps three neighbours."}
	roamLast  = []string{
		"The Old Gavel: Last lot of the day! Any bids?",
		"Riva: Is that hammer running an auction?",
		"The Old Gavel: One chest! I hit everybody who does not bid.",
	}
)

// roamZones are the areas of the free map, each with a story of three chapters.
var roamZones = []RoamZone{
	{Set: "basic", Home: Point{12, 35}, Help: "A door leads to the fort now", Chapters: []Plea{
		{Who: "Locust", Kind: Search, Goal: "Find the painted stones", Thing: "stone", Need: 5, Return: true,
			Ask:   []string{"Locust: My other meadow, and a bird took it.", "Locust: I painted five stones here, go look."},
			After: []string{"Locust: My stones, so it's my other meadow."}},
		{Who: "Blue Hopper", Kind: Beat, Goal: "Beat Grandpa Hopper", At: Point{4, 19}, Foe: kindOf("basic", "blue_hopper").as("Grandpa Hopper", 330, "basic_blade", "basic_guard", "basic_heavy").strong(48),
			Ask:   []string{"Blue Hopper: Grandpa lets nobody in from over there.", "Blue Hopper: Beat him once, then he listens."},
			After: []string{"Grandpa Hopper: You come from our old meadow?", "Grandpa Hopper: We thought she had forgotten us."}},
		{Who: "Locust", Kind: Hunt, Goal: "Greet the shy ones in the grass", Need: 3, Return: true,
			Ask:   []string{"Locust: My shy ones won't wave, they hide.", "Locust: They'll only come out for a fight."},
			After: []string{"Locust: I said no while standing in the other one.", "Locust: I knocked, and this time somebody opened."}},
	}},
	{Set: "fire", Home: Point{54, 27}, Help: "A new fire burns at the works", Chapters: []Plea{
		{Who: "Slagback", Kind: Halt, Goal: "Interrupt Bellows 3 times", Need: 3, At: Point{41, 22}, Foe: kindOf("fire", "bellows").as("Full Bellows", 300, "basic_jab", "fire_kindling").strong(44),
			Ask:   []string{"Slagback: Bellows took a deep breath the day we came.", "Slagback: He kept it, so make him breathe out."},
			After: []string{"Full Bellows: Thank you, my cheeks hurt.", "Full Bellows: I could not say no with my mouth full."}},
		{Who: "Wick", Kind: Hunt, Goal: "Collect embers in the grass", Need: 3, Return: true,
			Ask:   []string{"Wick: Everybody took a bit of the big fire home.", "Wick: Now it is out, so get the bits back."},
			After: []string{"Wick: Mine was under my pillow the whole time."}},
		{Who: "Foundry Mother", Kind: Beat, Goal: "Wake The Big Fire", At: Point{41, 22}, Foe: kindOf("fire", "wick").as("The Big Fire", 360, "fire_gloves", "fire_kindling", "fire_flash").strong(46), Return: true,
			Ask:   []string{"Foundry Mother: The big fire sleeps, and supper is raw.", "Foundry Mother: It is a good fire, so wake it gently."},
			After: []string{"Foundry Mother: Breathe out, dear, supper is on."}},
	}},
	{Set: "ritual", Home: Point{10, 9}, Help: "The dead tire out the last foe", Chapters: []Plea{
		{Who: "Phantom", Kind: Hunt, Goal: "Send the loud guests home", Need: 3, Return: true,
			Ask:   []string{"Phantom: Every night I throw a party for one man.", "Phantom: Only loud people come, so send them home."},
			After: []string{"Phantom: He would have hated the loud ones too."}},
		{Who: "Ghoul", Kind: Halt, Goal: "Interrupt Oldest Zombie 3 times", Need: 3, At: Point{16, 5}, Foe: kindOf("ritual", "zombie").as("Oldest Zombie", 330, "basic_blade", "basic_heavy").strong(40),
			Ask:   []string{"Ghoul: I ring, but the first in line never comes.", "Ghoul: He swings at everybody who wakes him."},
			After: []string{"Oldest Zombie: Is it my turn already?", "Oldest Zombie: I forgot what I am waiting for."}},
		{Who: "Phantom", Kind: Search, Goal: "Find the shirt buttons", Thing: "button", Need: 5, Return: true,
			Ask:   []string{"Phantom: The first in line comes to dinner tonight.", "Phantom: I cannot meet him with five buttons missing."},
			After: []string{"Oldest Zombie: It was a warm day when the bird asked.", "Lich: I kept his plate warm for years."}},
	}},
	{Set: "neon", Home: Point{45, 4}, Help: "The lights are on, the grass is empty", Chapters: []Plea{
		{Who: "Doorman", Kind: Beat, Goal: "Beat Doorman", Foe: kindOf("neon", "doorman").grown(270, 145),
			Ask:   []string{"Doorman: You are not on the list.", "Doorman: Nobody gets into the club without a fight."},
			After: []string{"Doorman: There is no list, it was sold with the club."}},
		{Who: "Patchwork", Kind: Search, Goal: "Find the letters of the sign", Thing: "letter", Need: 5, Return: true,
			Ask:   []string{"Patchwork: Five letters fell off the old club.", "Patchwork: Without them nobody finds the door."},
			After: []string{"Patchwork: L, A, T, E, R. The club is called LATER.", "Patchwork: I thought those were the opening hours."}},
		{Who: "Doorman", Kind: Halt, Goal: "Interrupt Mainframe 3 times", Need: 3, At: Point{24, 3}, Foe: setByID("neon").Boss.grown(170, 115),
			Ask:   []string{"Doorman: The big eye turns the lights off each night.", "Doorman: Interrupt it, and the club can open."},
			After: []string{"Mainframe: The bird said a sold club can never close.", "Mainframe: I will watch the door, you may dance."}},
	}},
}

// gavel is the last foe of the free map: a hammer that goes on with the auction alone.
var gavel = EnemyKind{ID: "gavel", Name: "The Old Gavel", HP: 620, Power: 62, Pause: 500 * time.Millisecond, own: gavelSkills}

// LastLot is the place in the fort where it waits.
var LastLot = &Set{ID: "acres", Name: RoamName, Place: RoamName, Color: "#F0C454", Spark: "#FFF1CF", Boss: gavel}

var gavelSkills = []*Skill{
	{ID: "gavel_tap", Name: "Any Bids", Slot: Auto, Color: "#D08C54", Spark: "#FFE8B0", Stages: []Move{
		{Name: "Any Bids", Time: 650 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}},
	}},
	{ID: "gavel_sale", Name: "Going Once", Slot: Free, Color: "#F0C454", Spark: "#FFFFFF", Cooldown: 11 * time.Second, Stages: []Move{
		{Name: "Going Once", Time: 3400 * time.Millisecond, Big: true, Cast: true, Effects: []Effect{{Do: doSell, Amount: 16}}},
	}},
	{ID: "gavel_bang", Name: "Sold", Slot: Free, Color: "#F07840", Spark: "#FFE0A0", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Sold", Time: 2400 * time.Millisecond, Energy: -4, Big: true, Effects: []Effect{{Do: doDamage, Amount: 30}, {Do: doApply, Status: Cracked, Amount: 2, To: byFoe}}},
	}},
}

// The star chart.
const (
	textChart       = "Star chart"
	textNextRegion  = "Next page"
	textLand        = "Land"
	textAfterFinale = "After the finale of %s"
	textAfterWorld  = "After %s"
)

var guideChart = guideText{"chart", "Star chart", "The name of a world on its map leads to the chart, and so does the ship."}

// Regions are the pages of the star chart. A site gets its world as soon as that one is in
// Worlds, and its planet gets a picture from art/chart.py.
var Regions = []Region{
	{Name: "Home Stars", Planets: []Planet{
		{Key: "green", At: Point{122, 256}, Veil: "large"},
		{Key: "dusk", At: Point{312, 162}, Veil: "plain"},
		{Key: "low", At: Point{542, 192}, Veil: "large"},
		{Key: "depot", At: Point{416, 290}, Veil: "ring"},
	}, Sites: []Site{
		{World: "green", Planet: 0, At: Point{-40, 8}},
		{World: "dusk", Planet: 1},
		{World: "low", Planet: 2},
		{World: "case", Planet: 0, At: Point{42, 8}},
		{World: "depot", Planet: 3},
	}},
	{Name: "Far Stars", Planets: []Planet{
		{Key: "august", At: Point{72, 306}, Veil: "small"},
		{Key: "rounds", At: Point{152, 186}, Veil: "moon"},
		{Key: "bay", At: Point{238, 312}, Veil: "small"},
		{Key: "guffaw", At: Point{312, 150}, Veil: "small"},
		{Key: "post", At: Point{352, 270}, Veil: "ring"},
		{Key: "yesterday", At: Point{456, 336}, Veil: "small"},
		{At: Point{436, 166}, Veil: "moon"},
		{At: Point{548, 246}, Veil: "small"},
		{At: Point{580, 126}, Veil: "small"},
	}, Sites: []Site{{World: "august", Planet: 0}, {World: "rounds", Planet: 1}, {World: "bay", Planet: 2}, {World: "guffaw", Planet: 3}, {World: "postoffice", Planet: 4}, {World: "yesterday", Planet: 5}, {Planet: 6}, {Planet: 7}, {Planet: 8}}},
	{Name: "Quiet Stars", Planets: []Planet{
		{Key: "evenfield", At: Point{84, 300}, Veil: "plain"},
		{At: Point{168, 176}, Veil: "small"},
		{At: Point{236, 318}, Veil: "moon"},
		{At: Point{320, 208}, Veil: "small"},
		{At: Point{404, 326}, Veil: "small"},
		{At: Point{436, 160}, Veil: "ring"},
		{At: Point{524, 280}, Veil: "small"},
		{At: Point{578, 150}, Veil: "large"},
	}, Sites: []Site{{World: "evenfield", Planet: 0}, {Planet: 1}, {Planet: 2}, {Planet: 3}, {Planet: 4}, {Planet: 5}, {Planet: 6}, {Planet: 7}}},
}
