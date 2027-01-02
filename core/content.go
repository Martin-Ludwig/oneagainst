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
	TextAddGem      = "Add gem"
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
	textEasier      = "You can switch to Easy in the options"
	textParry       = "Press the clock at the golden end to parry"
	textParryNow    = "The foe loads a big move. Press the clock now to parry it."
	textParryDone   = "A parry softens the hit and heals you."
	textParryIsNot  = "An interrupt stops a move completely."
	textPassesOn    = "The next foe stands in your %s"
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
	TextPart      = "Part %d of %d"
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
	textRenamed       = "Renamed to %s"
	textIsOn          = "This loadout is equipped"
	textHooks         = "Save your skills under one name"
	textTakenOut      = "%s taken out"
	textTooLittle     = "Not enough material"
	textFoundGold     = "You found %d gold"
	textFoundSupplies = "You found %d supplies"
	textFoundSupply   = "You found a supply"
	textToday         = "Today's quests are in %s"
	textShare         = "The quests that you began paid %s"
	TextQuestsHere    = "Quests of today: %d of %d done"
	textQuestsToday   = "Today in %s"
	textQuestsLater   = "New ones after the night"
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
	textCosts    = "Costs %d energy"
	textGives    = "Gives %d energy"
	textRests    = "Cooldown %v s"
	textMost     = "up to %d"
	textMostTime = "up to %d s"
	textDebuffs  = "Harmful effects: %s."

	// Effects come one after the other.
	textNeedEffect   = "Needs %s"
	textEffectSkills = "Your skills can do more now"
	textEffectPacks  = "Lunch tins bring skills with it"
	textFirstGem     = "A gem adds a small effect to a piece of your equipment."
	textGemHint      = "Two shards make one"
	textStoneHint    = "Take it to the smith"
	textStoneForSale = "Trader: I've got stones now, but I only take favours for them."
	textStoneSold    = "Trader: I can invent a price but not a favour."
	TextPurse        = "What you collect"
	textGoldFor      = "Pays for supplies, for scouts and for better equipment."
	textSuppliesFor  = "Every trip costs some, except into the first area."
	textRankFor      = "Quests and won trips bring it. A full bar is a new rank, and ranks open new places."
	textFavoursFor   = "Every quest pays one, and the trader in Highbough sells special goods for them."
	textScrapUse     = "Puts new skills into your equipment, and the smith needs it to improve a piece."
	textShardsFor    = "Every area has its own kind. The strongest skills take one the first time you equip them."
	textCrumbsFor    = "The smith needs them to raise a piece to the next rarity."
	textNeedFavours  = "You need %d favours from quests"

	// The ship and what is missing in it.
	textPartCount = "%d of %d parts"
	textServing   = "Now serving %d"
	textHasPart   = "%s has it, %s"
	textPartBack  = "%s is back in the ship"
	textNeedParts = "Needs %d ship parts"

	// Other worlds and the hosts there.
	textNeedFinale  = "Not before %s"
	textNeedQuest   = "%s needs your help"
	textHostWaits   = "%s has something for you"
	textHostWants   = "%s: %d of %d %s"
	TextFork        = "The road splits"
	TextEasier      = "Easier foe"
	TextStronger    = "Stronger foe, more loot"
	textPickRoad    = "Left or right"
	TextHealth      = "Health %d of %d"
	textLunch       = "One level at once"
	textScrapParcel = "%d scrap if you win"
	textTip         = "A scout's tip if you win"
	TextMoreToCome  = "More comes in the next update"
	textFly         = "Fly"
	textOtherWorld  = "Other world"
	TextFavours     = "Favours"
	TextStoneWaits  = "The trader in Highbough has a stone"
	textNap         = "Night Mayor: Five more minutes, please."
	textNote        = "The Diva: Darling, I can hold this note all night."
	textBeLoud      = "Riva: Perfects and big moves are loud."
	textRivaAsleep  = "Riva is asleep"
	textRivaAwake   = "Riva: I'm just resting my good arm."
	textYawn        = "Madame Hush: I am not tired at all, dear."
	TextLetSleep    = "Let her sleep"
	TextGoodNight   = "Good night"
	textAlmost      = "Madame Hush: Almost."
	textMirrored    = "Ringmaster: Behold! Your left is my right!"
	textTides       = "High tide is fast and low tide hits harder."
	textWaits       = "Old Stag: This tree waits for low tide."
	textDrifts      = "Quarry King: My blocks drift at high tide."
	textKiteSwings  = "Old Captain: Every time you swing big, lad, my kite swings back."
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
	textHighTide    = "High tide"
	textLowTide     = "Low tide"
	textTideFast    = "Speed +%d%%"
	textTideHeavy   = "Big moves +%d%%"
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
	TextAboard     = "On board"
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

	TextFollow      = "Next skill: %s"
	TextFollowBasic = "Next: %s"
	TextLink        = "Link: %s"
	TextLasting     = "%d seconds: %s"
	TextTurnedOn    = "For %d seconds"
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
	TextMaterialFor = "Use it under Equipment"
	TextUnlockAt    = "Unlock it under Equipment"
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
	TextGemFits     = "You can add a gem"
	TextSmithGems   = "The smith in Highbough can add a gem"
	TextNotReady    = "Not yet"
	TextLater       = "Later"
	TextHard        = "Hard"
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
	questsPerDay     = 3  // and so many of them hang on the board at once
	talesShown       = 1  // beside them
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
	askedAfter         = 400 * time.Millisecond // so that none chooses, see venture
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
	enemyHP            = 100 // percent of what its kind has
	enemyPower         = 100 // the same for its damage
	enemyHPPerStage    = 10
	enemyPowerPerStage = 1
	bossHP             = 320 // percent of what its kind has, because the hero has grown on the way
	hardPays           = 2   // times the gold of a usual challenge
	challengeGold      = 4   // times the gold per enemy
	AchievementReward  = 3   // supplies
	narrowHP           = 10  // or less left makes a fight a close one
	NewsShown          = 2400 * time.Millisecond
	rankXPBase         = 65 // one good run
	rankXPPerRank      = 125
	rankXPLater        = 300 // from the last rank of the first world on, about four runs
	questXP            = 30  // rank experience for a quest on the board
	hostXP             = 60  // for one that opens an area
	chestXP            = 250 // for the chest of the free roam
	finaleXP           = 300 // for the first victory in a finale if the world after it needs a higher rank: nobody should have to wait right after it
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
	{Set: setByID("fire"), Stone: "Ruby", Talk: "Still warm from the shelf.", Text: "%d Burn", Effect: Effect{Do: doApply, Status: Burn, Amount: 1, To: byFoe}},
	{Set: setByID("wild"), Stone: "Tiger's Eye", Talk: "It blinked.", Text: "Bleed for %d seconds", Effect: Effect{Do: doApply, Status: Bleed, Amount: 3, To: byFoe}},
	{Set: setByID("ritual"), Quest: "thieves", Price: 3, Stone: "Moonstone", Talk: "The dead pay with these.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 1, To: bySelf}},
	{Set: setByID("clockwork"), Stone: "Sapphire", Talk: "Hold it close, it ticks.", Text: "Haste for %d seconds", Effect: Effect{Do: doApply, Status: Haste, Amount: 2, To: bySelf}},
	{Set: setByID("neon"), Stone: "Opal", Talk: "It has every colour but the one you want.", Text: "%d Cracked", Effect: Effect{Do: doApply, Status: Cracked, Amount: 1, To: byFoe}},
	{Set: setByID("shadow"), Stone: "Onyx", Talk: "Drop it at night and you'll never find it.", Text: "Veil for your next hit", Effect: Effect{Do: doApply, Status: Veil, Amount: 1, To: bySelf}},
	{Set: setByID("illusion"), Stone: "Desert Glass", Talk: "It's cheap sand, melted at great expense.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
	{Set: setByID("mesmer"), Stone: "Amethyst", Talk: "It's the loudest colour the opera allows.", Text: "Steal %d energy", Effect: Effect{Do: doDrainEnergy, Amount: 1}},
	{Set: setByID("forest"), Stone: "Moss Agate", Talk: "There's a whole garden in this pebble.", Text: "%d Poison", Effect: Effect{Do: doApply, Status: Poison, Amount: 1, To: byFoe}},
	{Set: setByID("earth"), Stone: "Flint", Talk: "It sparks when you are late.", Text: "Weak for %d seconds", Effect: Effect{Do: doApply, Status: Weak, Amount: 2, To: byFoe}},
	{Set: setByID("frost"), Stone: "Aquamarine", Talk: "Hide it from the Admiral.", Text: "Slow for %d seconds", Effect: Effect{Do: doApply, Status: Slow, Amount: 2, To: byFoe}},
	{Set: setByID("storm"), Stone: "Topaz", Talk: "It hums whenever it is about to rain.", Text: "%d Rage", Effect: Effect{Do: doApply, Status: Rage, Amount: 1, To: bySelf}},
	{Set: setByID("square"), Stone: "Chalk", Talk: "It only draws one line, so aim well.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	{Set: setByID("alley"), Stone: "Carnelian", Talk: "It's my last red one.", Text: "%d Rage", Effect: Effect{Do: doApply, Status: Rage, Amount: 1, To: bySelf}},
	{Set: setByID("office"), Stone: "Slate", Talk: "Every mistake wipes right off it.", Text: "Shake off %d debuffs", Effect: Effect{Do: doCleanse, Amount: 1}},
	{Set: setByID("parcel"), Stone: "Selenite", Talk: "The moon tipped me with it.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("mail"), Stone: "Lapis", Talk: "It looks twice as expensive at night.", Text: "%d Cracked", Effect: Effect{Do: doApply, Status: Cracked, Amount: 1, To: byFoe}},
	{Set: setByID("freight"), Stone: "Pearl", Talk: "The oyster drove a hard bargain.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("doors"), Stone: "Rock Crystal", Talk: "It's like ice, but it never melts.", Text: "Slow for %d seconds", Effect: Effect{Do: doApply, Status: Slow, Amount: 2, To: byFoe}},
	{Set: setByID("noses"), Stone: "Coral", Talk: "It's the same colour as a very good nose.", Text: "%d Rage", Effect: Effect{Do: doApply, Status: Rage, Amount: 1, To: bySelf}},
	{Set: setByID("july"), Stone: "Citrine", Talk: "There's a bit of July in this one.", Text: "%d Burn", Effect: Effect{Do: doApply, Status: Burn, Amount: 1, To: byFoe}},
	{Set: setByID("kitchen"), Stone: "Sunstone", Talk: "It lay next to an oven for years.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("crystal"), Stone: "Agate", Talk: "Hold it to your ear and say hello.", Text: "Haste for %d seconds", Effect: Effect{Do: doApply, Status: Haste, Amount: 2, To: bySelf}},
	{Set: setByID("shore"), Stone: "Milk Quartz", Talk: "Please don't put it in your tea.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
	{Set: setByID("paint"), Stone: "Tanzanite", Talk: "It's blue today. Ask again tomorrow.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("picnic"), Stone: "Garnet", Talk: "It's not jam, I lost a tooth on it.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("fair"), Stone: "Rose Quartz", Talk: "Praise it and it blushes.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("jokes"), Stone: "Jasper", Talk: "If you look long enough, it's got a face.", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
	{Set: setByID("house"), Stone: "Fluorite", Talk: "Hold it up and you'll see further.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("post"), Stone: "Malachite", Talk: "The rings show how long I've had it.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("waiting"), Stone: "Jade", Talk: "Everybody touches it, nobody buys it.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	{Set: setByID("lane"), Stone: "Turquoise", Talk: "It was more expensive yesterday.", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
	{Set: setByID("noon"), Stone: "Larimar", Talk: "It's as blue as the sky at noon.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
	{Set: setByID("supper"), Stone: "Spinel", Talk: "It's the last drop of a very good evening.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	{Set: setByID("shelf"), Stone: "Linarite", Talk: "It comes from a very old family.", Text: "%d energy", Effect: Effect{Do: doGainEnergy, Amount: 1}},
}

// strengths are what the difficulties give the foes.
var strengths = map[string]strength{
	Easy:   {heavy: 120, heavyAtFirst: 80, power: 30, step: 4, later: 1, finale: 40},
	Normal: {heavy: 280, heavyAtFirst: 190, power: 50, step: 9, later: 2, finale: 70},
}

// behindWeight is how much of that the foes have in a run through the back door, in percent.
const behindWeight = 80

// In the modes one foe follows the other and little heals in between, so the big moves of
// the foes have ventureWeight and what all of them hit harder venturePower percent of it.
const ventureWeight, venturePower = 75, 30

// laterAfter is the last area, counted from 0, before the foes start to keep up with what
// the hero finds.
const laterAfter = 9

// tooManyLost is how many trips in a row somebody has to lose on Normal to hear of Easy.
const tooManyLost = 3

// LastingSeconds is how long a lasting power works for the player.
const LastingSeconds = int(lastingTime/time.Second) * 100 / heroPace

// How the player fights, compared with the data of the skills, in percent. Later sagas may
// raise the pace.
const (
	heroPace  = 50  // of all that loads, cools down or runs out
	heroMight = 200 // of damage, healing and Shield

	healRests = 60 // percent of the cooldown that a healing skill keeps

	moveCounts = 2 // what a move of the hero is worth for rules that wait for many
)

// The rules of the bar combat.
const (
	earlyFinishAt = 90 // percent of the bar, lowered by bonuses
	chainWindow   = 2500 * time.Millisecond
	lastingTime   = 10 * time.Second // of a lasting power

	parriedShare  = 50                     // percent of a parried move
	parryHeals    = 8                      // HP for whoever parries, so that every build has some defense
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
	Ally:   {key: "ally", buff: true, clock: own, lasts: 10 * time.Second, most: 3, tick: 4, every: 2 * time.Second, amount: 7},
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
	termCombo:     {"Combo", fmt.Sprintf("Use the skill again within %v seconds for its next move.", paced(chainWindow, heroPace).Seconds())},
	termFollow:    {"Next", "Helps the next other skill that you press. The basic attack only uses it if the text names it."},
	termLink:      {"Link", "Works as long as the effect that it names is active."},
	termPassive:   {"Passive", "Works on its own while the skill is equipped."},
	termLasting:   {"Lasting", fmt.Sprintf("Starts when you use the skill and works for %v seconds, also against the next foe.", paced(lastingTime, heroPace).Seconds())},
	termInterrupt: {"Interrupt", fmt.Sprintf("Stops what the foe is loading and dazes it, at most every %v seconds.", steadyTime.Seconds())},
	termEarly:     {"Early finish", "Press the clock or a skill just before the ring is full, and your move lands at once."},
	termBig:       {"Big move", "A heavy move that takes long to load."},
	termDebuff:    {"Debuff", "A harmful effect that stays for a while."},
	termBuff:      {"Buff", "A helpful effect that stays for a while."},
	termEnergy:    {"Energy", fmt.Sprintf("Pays for skills, and you can hold up to %d.", MaxEnergy)},
	termCharges:   {"Charges", "Each use takes one, and they fill up again one after the other."},
	termCooldown:  {"Cooldown", "The time until you can use a skill again."},
}

// guideText is an entry of the guide that everybody can read: the key of its sign and
// what it says. The words of termTexts need only their key.
type guideText struct{ Key, Name, Text string }

// guideFights explain a fight, in the order in which one gets to know it.
var guideFights = []guideText{
	{"ring", "Ring", "It fills while your move loads, and the move lands when it is full."},
	{Key: termEarly},
	{"parry", "Parry", "A perfect finish while the foe loads a big move takes most of its damage away and heals you. A parried move still lands, while an interrupt stops it."},
	{"tooearly", "Too early", "A skill that you press too early replaces the one that loads. The clock has one try per move."},
	{"health", "Health", "Each of the ten flowers is a tenth of your HP."},
	{"basic", "Basic attack", "It goes on by itself, gives energy with every hit and starts over when you use a skill."},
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
	{"passing", "From foe to foe", "Debuffs lie on the ground, so the next foe stands in them too. Your own effects also go on until their time is up."},
	{"counter", "Counter", "It counts your moves in a row, and an early finish counts twice."},
	{"level", "Level", "You grow stronger with every level until the trip ends."},
	{"overtime", "Long fights", fmt.Sprintf("After %v seconds the foe hits harder and harder.", overtimeAfter.Seconds())},
}

// guideTravel explain everything around the fights.
var guideTravel = []guideText{
	{"trip", "Trip", "You keep the gold and the experience of a trip only if you beat the boss."},
	{"rank", "Rank", "Quests and the trips that you win bring experience, and new ranks open new places."},
	{"gold", "Gold", "It pays for supplies, for scouts and for better equipment."},
	{"supplies", "Supplies", "Every trip costs some, except into the first area."},
	{"day", "Day and night", fmt.Sprintf("A day ends after %d trips or a lost one, and in the morning you find some supplies.", TripsPerDay)},
	{"gear", "Equipment", "Each of the five pieces holds one skill and helps you a little."},
	{"scouts", "Scouts", fmt.Sprintf("%d boss fights or hired scouts in an area bring a lunch tin, and later areas give one for the first victory.", ScoutSteps)},
	{"tins", "Lunch tins", fmt.Sprintf("Each one holds %d skills, %d scrap and a shard.", skillsPerPack, scrapPerPack)},
	{"scrap", "Scrap", fmt.Sprintf("It puts new skills into your equipment, and %d scrap parts make one.", PartsPerScrap)},
	{"shards", "Shards", "The strongest skills take one the first time you equip them."},
	{"trader", "Trader", "Sells supplies and scrap, and buys the scrap you can spare."},
	{"quests", "Quests", "Every day the village needs help in one area. A quest that tells a story waits until you have done it."},
	{"smith", "Smith", "Makes your equipment better for gold and scrap."},
	{"challenges", "Challenges", "Each one pays gold, and the hard one of an area pays double."},
	{"achievements", "Achievements", "They count over all trips and pay supplies."},
	{"parts", "Ship parts", "The bosses have what the ship needs to fly."},
}

// These come only when they matter.
var (
	guideDuo     = guideText{"duo", "Duo", "Weapon and jewelry are his, gloves and armor are hers."}
	guideNights  = guideText{"nights", "Special trips", "Some areas change from trip to trip once their boss is beaten."}
	guideFavours = guideText{"favours", "Favours", "Every quest pays one, and the trader in Highbough takes them instead of gold."}
	guideLoud    = guideText{"loud", "Loud moves", "Perfect moves, interruptions, big hits and used follow-ups are loud."}
	guideTides   = guideText{"tides", "Tides", "At high tide all bars load faster, and at low tide big moves hit harder."}
	guideStamps  = guideText{"stamps", "Stamped rules", "A rule on the floor holds for both until you finish a costly move early."}
	guideRing    = guideText{"helpers", "Helpers at the ring", "Skills that land and perfect moves fill the sign beside you, and a full sign calls your helper."}
	guideHooks   = guideText{"hooks", "Loadouts", "A hook in the ship holds the skills of all pieces under one name."}
	guideForks   = guideText{"forks", "Forks", "One of the two roads has a stronger foe and more loot."}
	guideGems    = guideText{"gems", "Gems", fmt.Sprintf("%d shards of a kind make a gem, and the smith adds it to a piece of equipment for a small extra effect.", CutPrice)}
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
	"basic_poison": {[]Status{Slow}, "Give the foe 5 Poison."},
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
	"ritual_ward":  {[]Status{Weak}, "Hit for 10 and gain Shield 16."},
	"clock_rewind": {[]Status{Haste}, "Heal 14 and cut cooldowns by 4 seconds."},
	"clock_shell":  {[]Status{Thorns}, "Shield 16."},
	"neon_rail":    {[]Status{Cracked}, "Hit for 28, or 38 if you hold 10 energy."},
	"neon_glitch":  {[]Status{Decoy}, "Hit for 21."},

	"shadow_dagger": {[]Status{Blind}, "Two quick cuts."},
	"shadow_sip":    {[]Status{Veil}, "Hit for 10 and heal 12."},

	"illusion_shard":  {[]Status{Decoy}, "One quick throw."},
	"illusion_tea":    {[]Status{Decoy}, "Heal 19."},
	"illusion_door":   {[]Status{Blind}, "Hit for 21 and crack the armor."},
	"illusion_mirage": {[]Status{Decoy}, "Hit for 24."},

	"mesmer_whip":   {[]Status{Hex}, "Three lashes."},
	"mesmer_fright": {[]Status{Weak}, "Hit for 16, or for 40 during a big move."},
	"mesmer_calm":   {[]Status{Slow}, "Hit for 20 and remove a buff."},

	"forest_sap":   {[]Status{Regen}, "Heal 20."},
	"forest_bloom": {[]Status{Regen}, "Heal 22."},
	"forest_roots": {[]Status{Slow}, "Interrupts and hits for 14."},
	"forest_oak":   {[]Status{Regen}, "A tree falls for 28."},

	"earth_slide": {[]Status{Slow}, "Three rocks hit for 9 each."},

	"frost_breath": {[]Status{Weak}, "Hit for 21 and slow for 4 seconds."},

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
	"basic":     "It smells of grass and a little cheese.",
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
	"parcel":    "It was the only box without an address.",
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
}

// given are those that are in no pack either: a scene hands them out, see Scene.Gives.
var given = map[string]string{"shelf_plate": "Breakfast on the shore", "ovendoor_berries": "The square under the old sun"}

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

// Quests are what the people of the village ask for, a few every day, all of them in one
// area. Those without an area of their own fit into any, see Profile.newDay. A player who is
// often late should be done with each of them after one or two trips.
var Quests = []Quest{
	{"hat", "Miller", "They ate my Sunday hat.", beatFoes(8, "basic"), Reward{Gold: 30, Scrap: 1}, []string{"Miller: I put my Sunday hat down on the grass, and the hoppers ate it. All of it, even the ribbon."}, nil},
	{"clean", "Lookout", "Finish cleanly, I'm watching.", finishPerfect(12), Reward{Scrap: 3}, []string{
		"Lookout: From up here I see every swing, and yours wobble.",
		"Lookout: Try to finish right on the golden end. I'm watching, and I'm writing it down.",
	}, nil},
	{"loud", "Smith", "Big moves wake baby.", stopMoves(2), Reward{Gold: 40}, []string{
		"Smith: Baby sleeps fine when I hammer. But the big moves out there shake her cradle.",
		"Smith: Could you stop a few before they land? I'll put your pay on the anvil.",
	}, nil},
	{"evening", "Miller", "One quiet evening, then I'll sleep.", winRuns(1, "basic"), Reward{Shards: 1, Gold: 20}, []string{
		"Miller: Ever since that door landed on the meadow, the hoppers queue up all night to walk through it.",
		"Miller: Give me one quiet evening, and I'll sleep right through to the harvest.",
	}, nil},
	{"road", "Trader", "Make the road safe, I'll pay a share.", beatFoes(15, ""), Reward{Supplies: 3}, []string{
		"Trader: This used to be the busiest road in the world, full of carts. Yesterday I sold one onion.",
		"Trader: Make it safe again, and you get a share.",
	}, nil},
	{"coal", "Smith", "Good coal over there.", winRuns(1, "fire"), Reward{Shards: 1, Scrap: 2}, []string{
		"Smith: The best coal is at the works. I used to bring it home in my cap.",
		"Smith: I don't go there any more, but you could.",
	}, nil},
	{"fruit", "Trader", "That's where my best fruit grows.", beatFoes(12, "wild"), Reward{Supplies: 4}, []string{
		"Trader: My best fruit grows in that jungle, sweeter than anything you've ever eaten.",
		"Trader: I haven't been in there myself, it's full of teeth. Would you clear me a way to the tree?",
	}, nil},
	{"rhythm", "Smith", "Iron needs a rhythm.", finishPerfect(20), Reward{Scrap: 4}, []string{
		"Smith: I listened to you fight. It sounds like a drawer falling down the stairs.",
		"Smith: Iron needs a rhythm. Wait for the gold, then hit, and keep going until it feels easy.",
	}, nil},
	{"bell", "Lookout", "A bell rings at night, find out why.", winRuns(1, "ritual"), Reward{Shards: 1, Gold: 60}, []string{
		"Lookout: There's a bell ringing by the old chapel every night, and there's nobody on the rope.",
		"Lookout: I can't leave the tower, so go and find out who's ringing. Knock first.",
	}, nil},
	{"late", "Miller", "Ask them why my clock keeps stopping.", beatFoes(15, "clockwork"), Reward{Gold: 100}, []string{
		"Miller: My clock keeps stopping. On Tuesday it stood still until Wednesday.",
		"Miller: It started when the big clock in that tower stopped. Could you ask the people there what happened?",
	}, nil},
	{"shadow", "Lookout", "That big bird was here again.", stopMoves(3), Reward{Gold: 40, Supplies: 1}, []string{
		"Lookout: That big bird flew over again. It's the second time now, and it had a notebook.",
		"Lookout: I have to watch it, but my ladder shakes with every big move. Could you stop some of them?",
	}, nil},
	{"light", "Lookout", "There are lights over there all night.", winRuns(1, "neon"), Reward{Shards: 2}, []string{
		"Lookout: There are lights over there all night long, mostly pink. I can't see eleven of my stars.",
		"Lookout: Find out who left them on.",
	}, nil},
	{"pillows", "Trader", "Nobody who's awake buys a pillow.", winRuns(1, "shadow"), Reward{Gold: 90}, []string{
		"Trader: I bought two hundred pillows for that town with the long evening. A bargain, I thought.",
		"Trader: But nobody who's awake buys a pillow. Get them sleepy, and I'll sell them two each.",
	}, nil},
	{"sand", "Smith", "Find out how they melt sand.", beatFoes(15, "illusion"), Reward{Scrap: 4}, []string{
		"Smith: They make glass out of sand at that fair. I tried it all week, and I got a brown lump.",
		"Smith: Find out how they do it. Don't say it's for me.",
	}, nil},
	{"quiet", "Miller", "My clock got quieter since you went there.", winRuns(1, "mesmer"), Reward{Shards: 1}, []string{
		"Miller: My clock has got so quiet since you started going there. I have to put my ear on it to hear it.",
		"Miller: Somebody over there is doing that. Please make them stop, I can only sleep when it ticks loudly.",
	}, nil},
	{"umbrellas", "Trader", "Forty umbrellas in stock, bring me rain.", winRuns(1, "storm"), Reward{Gold: 100}, []string{
		"Trader: Forty umbrellas, finest quality, and it hasn't rained since the spring. I can't sell a single one.",
		"Trader: I'm told there are storms on that dry planet. Could you bring me some rain? A drizzle would do.",
	}, nil},
	{"waves", "Smith", "I need iron from the sea.", beatFoes(15, "earth"), Reward{Scrap: 4}, []string{
		"Smith: I need iron from the sea. It's been in salt water so long that it doesn't rust any more.",
		"Smith: The people in the quarry dig it up and throw it away.",
	}, nil},
	{"tide", "Miller", "Does the tide move mills as well?", winRuns(1, "forest"), Reward{Shards: 1}, []string{
		"Miller: Could the tide turn a mill? Then mine would only turn twice a day, and I could sleep in between.",
		"Miller: Please go and see how strong the tide is. If it can move a tree, it can turn a mill.",
	}, nil},
	{"receipts", "Trader", "They want receipts for all the jokes I sold.", beatFoes(15, "alley"), Reward{Scrap: 4}, nil, nil},
	{"stand", "Miller", "Go and stand on the meadow, I'd only lie down.", winRuns(1, "square"), Reward{Gold: 110}, nil, nil},
	{"ticks", "Inspector Stamp", "Everything that goes home gets a tick.", beatFoes(15, "parcel"), Reward{Scrap: 5}, nil, nil},
	{"look", "Trader", "I won't sell it, just let me look.", winRuns(1, "mail"), Reward{Gold: 120}, nil, nil},
	{"lamplight", "Whelk", "Two buckets for the lighthouse, please.", winRuns(1, "freight"), Reward{Shards: 1}, nil, nil},
	{"floor", "Lookout", "Light on floor thirteen, which does not exist.", winRuns(1, "office"), Reward{Shards: 1}, nil, nil},
	{"crows", "Miller", "There are crows in my flour again.", landSkills(15), Reward{Gold: 40}, []string{
		"Miller: There are crows in my flour again. I shouted at them on Wednesday, and one of them shouted back.",
		"Miller: Your big skills scare them for miles. Use a few, and I can lie down again.",
	}, nil},
	{"rattle", "Smith", "One of them has Baby's rattle.", beatFoes(10, ""), Reward{Scrap: 3}, []string{
		"Smith: Baby threw her rattle over the fence, and one of those people picked it up. I don't know which one.",
		"Smith: Could you ask them one after the other? She won't sleep without it.",
	}, nil},
	{"sign", "Trader", "Put my sign up at the far end.", winRuns(1, ""), Reward{Supplies: 3}, []string{
		"Trader: I've painted a sign with all my prices. It belongs at the far end, where everybody turns round.",
		"Trader: Carry it there for me, and you get a share of what it brings in.",
	}, nil},
	{"doze", "Miller", "Your clean finishes help me doze off.", finishPerfect(10), Reward{Gold: 30}, []string{
		"Miller: I fell asleep while I was watching you on Friday. It all looked so even.",
		"Miller: Do a few more of those clean finishes, and I'll get a whole nap out of it.",
	}, nil},
	{"column", "Lookout", "I counted twelve too many over there.", beatFoes(12, ""), Reward{Gold: 20, Scrap: 2}, []string{
		"Lookout: I count everybody I can see through the telescope. Today there were twelve more than yesterday.",
		"Lookout: That doesn't fit in my column. Could you bring the number down?",
	}, nil},
	{"seats", "Trader", "My customers want to hear a proper bang.", landSkills(12), Reward{Gold: 50}, []string{
		"Trader: I've told my customers that they can hear you fight from here. It's two coins a seat.",
		"Trader: So please use the skills that cost something. Nobody pays to hear you poke a foe.",
	}, nil},
	{"behind", "Lookout", "Go and see what's at the back.", winRuns(1, ""), Reward{Gold: 50}, []string{
		"Lookout: My telescope only shows me the front of that place. I'd like to know what's at the back.",
		"Lookout: Go right to the end, please, and tell me what's there.",
	}, nil},
	{"jars", "Trader", "Every big move costs me a jar.", stopMoves(2), Reward{Gold: 40}, []string{
		"Trader: Whenever something big lands over there, a jar falls off my shelf. That's four coins each.",
		"Trader: Stop a few of them for me. It's cheaper than a new shelf.",
	}, nil},
	{"singing", "Miller", "They sing until two, and I can't sleep.", beatFoes(10, ""), Reward{Gold: 40}, []string{
		"Miller: They sing over there until two in the morning, and only one of them knows the words.",
		"Miller: Send a few of them home, please. I've been tired since Thursday.",
	}, nil},
}

// halfway is what somebody says in the fight once half of a quest is done.
var halfway = map[string]string{
	"shade":   "Hopper: I packed some grass, so it smells like home.",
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
		{"flour", "Miller", "My mill makes flour without any grain.", beatFoes(15, "basic"), Reward{Gold: 30, Shards: 1}, []string{
			"Miller: My mill makes flour, and I've never put any grain in. I didn't like to mention it before.",
			"Miller: Keep the hoppers off the sacks for a bit, and I'll find out what it tastes like.",
		}, []string{"Miller: It's so good that it keeps me awake. I got up twice to have another look at it."}},
		{"soup", "Miller", "The mill turns faster when you fight.", stopMoves(5), Reward{Gold: 60}, []string{
			"Miller: The mill turns faster when you fight. Yesterday it threw my soup at the wall.",
			"Miller: It's the big moves that do it. Could you stop a few, at least around supper?",
		}, []string{"Miller: My soup stayed in the bowl, thank you. I'd forgotten that it has carrots."}},
		{"minute", "Miller", "Ask why the mill stops a minute each night.", beatFoes(25, "clockwork"), Reward{Gold: 100, Shards: 1}, []string{
			"Miller: Every night the mill stops for one minute, and then it goes on as if nothing had happened.",
			"Miller: Those clock people know about minutes. Ask them where mine goes.",
		}, []string{"Miller: They don't know what turns my mill either. But one of them heard something under my floor."}},
		{"chair", "Miller", "There's a hum under my floor when you come.", winRuns(3, ""), Reward{Gold: 120, Supplies: 4}, []string{
			"Miller: There's a hum under my floor. It gets louder every time you come up the road.",
			"Miller: Go on a few more trips, and I'll listen when you're back.",
		}, []string{"Miller: It sounds happy when you're here. I've put a chair down there, in case somebody lives there."}},
	},
	{
		{"stars", "Lookout", "I've got the sky, you take the ground.", beatFoes(25, ""), Reward{Gold: 50}, []string{
			"Lookout: Let's share the work. I've got the sky, and you take the ground.",
			"Lookout: I count the stars every night, and I can't do that with a fight going on under me.",
		}, []string{"Lookout: All the stars are there, but there's only one moon. I'll check that again."}},
		{"moon", "Lookout", "Ask the dead what they know about the moon.", winRuns(1, "ritual"), Reward{Gold: 60, Shards: 1}, []string{
			"Lookout: My grandfather's chart has two moons on it. I've only ever seen the one.",
			"Lookout: The dead have been looking up at the sky for a hundred years. Ask them how many moons they've seen.",
		}, []string{"Lookout: They asked you which moon? Then there must have been two. I'm writing that down."}},
		{"dial", "Lookout", "Count the moons on the old dial.", winRuns(1, "clockwork"), Reward{Gold: 80, Shards: 1}, []string{
			"Lookout: There are moons painted on the old clock tower. I can't make them out from here.",
			"Lookout: Go up and count them for me, twice if you can.",
		}, []string{"Lookout: So there are two moons, and one's been painted over. Somebody did that on purpose."}},
		{"ladder", "Lookout", "Hold my ladder steady.", finishPerfect(60), Reward{Gold: 150, Scrap: 4}, []string{
			"Lookout: I'm going up the long ladder tonight, right to the top, with the good telescope.",
			"Lookout: Please fight evenly out there, or the ladder starts to swing.",
		}, []string{"Lookout: That big bird sold the second moon. It's in his book, but the buyer's name is missing."}},
	},
	{
		{"stayed", "Smith", "I left the works, and she stayed.", winRuns(1, "fire"), Reward{Gold: 40, Shards: 1}, []string{
			"Smith: I used to work over there with Foundry Mother. Then I left, and she stayed.",
			"Smith: If you go in, have a look at how she is. You don't have to say who's asking.",
		}, []string{"Smith: So her fire's still going. That's good. Did she make you eat something? She always does that."}},
		{"noise", "Smith", "Her little ones follow every noise.", beatFoes(20, "fire"), Reward{Scrap: 3, Shards: 1}, []string{
			"Smith: Her little ones run after every noise. Mine does too, she crawled into the bellows once.",
			"Smith: Make sure they don't follow you out of the gate.",
		}, []string{"Smith: I told Baby about them, and she laughed. This week she's only ever laughed at my nose."}},
		{"lid", "Smith", "I'm making her a lid, show me a clean cut.", finishPerfect(35), Reward{Scrap: 6}, []string{
			"Smith: I'm making Foundry Mother a lid. That furnace of hers always lets the draught in.",
			"Smith: I want to give it a clean edge. Show me some clean hits out there, so I can copy them.",
		}, []string{"Smith: It fits, and I never even measured it. My hands still know her size."}},
		{"hum", "Smith", "I can't hear her hum over the loud ones.", stopMoves(6), Reward{Gold: 120, Scrap: 4}, []string{
			"Smith: On quiet evenings I could hear her hum all the way over here. Now I only hear bangs.",
			"Smith: Could you quieten the loud ones for me? I only want to hear one verse.",
		}, []string{"Smith: I heard it. I hum that tune to Baby every night, and I'd forgotten where I had it from."}},
	},
	{
		{"candles", "Trader", "Are my castle candles really from a castle?", beatFoes(15, "ritual"), Reward{Gold: 60, Shards: 1}, []string{
			"Trader: Genuine castle candles, my best seller. A customer has asked me which castle.",
			"Trader: They come from the dead people's place. Have a look round and tell me it's got a tower.",
		}, []string{"Trader: So it's a chapel with no roof? I'll write on the label that it's a castle with a view."}},
		{"green", "Trader", "I sell it as very green, go and check.", winRuns(1, "wild"), Reward{Supplies: 4, Shards: 1}, []string{
			"Trader: I sell a paint called Jungle Green. I've told everyone it's the greenest green there is.",
			"Trader: Could you go and check? Be quick, before a customer does.",
		}, []string{"Trader: Greener than I said? Then I've been giving it away. The price goes up tomorrow."}},
		{"button", "Trader", "I was paid with a button, find me its coat.", beatFoes(20, "neon"), Reward{Gold: 100, Shards: 1}, []string{
			"Trader: Somebody bought soup bowls from me and paid with a button. It's a good one, though, it's teal.",
			"Trader: Find me the coat that's missing it. Try the bright street, they notice coats there.",
		}, []string{"Trader: So it's off a teal coat? Then I know who to thank, if that coat ever comes back for more bowls."}},
		{"enormous", "Trader", "Make it safe, I want to go there myself.", beatFoes(40, ""), Reward{Gold: 100, Supplies: 5}, []string{
			"Trader: I tell everybody about my great travels. Between you and me, I've never been past the well.",
			"Trader: Make it safe out there, I want to go and see it all myself.",
		}, []string{"Trader: I went down one whole ladder and back up again. It was enormous."}},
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
	Gold      int            // per enemy
	Cold      int            // so much percent harder the foes strike until the player knows Burn
	Teaches   Status         // the effect the player learns from the first victory, maybe none
	Hush      Hush           // what the fights do not show there, see hush.go
	Peaceful  []string       // foes, by ID, who never attack here, see peace.go
	Unspoiled bool           // and its foes do without it until then
	Instead   string         // the key of a challenge that opens what comes next as well as the boss does, maybe none
	Won       string         // what is written over a victory instead of the usual words
	Lost      string         // the same for a defeat
	Alone     bool           // one champion for each side: his partner only watches
	Duel      bool           // only one fight, against somebody who gets away
	Hall      bool           // it is fought before an audience, see Hall
	Rescue    bool           // the finale of the first saga, see rescue
	Lid       bool           // the finale on the market, see Lid
	Moody     bool           // its foes have moods, see Temper
	Crooked   bool           // the upper floors lean, see House
	Search    bool           // one box has to be found before the first trip
	Guests    []EnemyKind    // old friends from other areas who fight here as well
	Rules     []Rule         // that are stamped on the floor there, see Stamps
	Forks     Forks          // where the road splits, see Fork
	Opening   Scene          // before the first trip: who waits there and what the fight is about, maybe none
	Midway    Midway         // a scene in the middle of a run, maybe none
	Trick     func() Trick   // the rule of the place, which holds in all of its fights, maybe none
	Also      []func() Trick // more of them, such as one that comes back from an earlier act
	InOrder   bool           // its foes come in the order of the list, see tale.go
	Told      bool           // it is only told by somebody, see tale.go
	Pulls     bool           // a current goes through the ring instead of the tides, see Pull
	Counts    bool           // its fights are places in a queue, counted from behind
	Hails     []string       // what is said before the very first fight, by the foe who begins
	Words     []string       // what is said before the first fight with the boss, one line for every press

	Challenges []Challenge
}

// Reward is the gold for a usual challenge, see Pays.
func (a Area) Reward() int { return a.Gold * challengeGold }

// allAreas lists every area in the order they unlock.
var allAreas = slices.Concat(homeAreas, depotAreas, augustAreas, roundsAreas, bayAreas, picnicAreas, guffawAreas, houseAreas, postAreas, yesterdayAreas, shelfAreas)

// homeAreas are those of the first four worlds.
var homeAreas = []Area{
	{Set: setByID("basic"), Teaches: Poison, Supplies: 0, Rank: 1, Stages: 8, Gold: 5, Words: []string{
		"Ship: That is my hatch, Tau. It is standing in the middle of her meadow.",
		"Locust: Finders keepers.",
		"Tau: Excuse me, but what do you do with a door out here?",
		"Locust: I put it up here, and every morning I walk through it. It makes the meadow feel twice as big.",
		"Tau: That does sound nice. But it's the door of my ship, and I live in there.",
		"Ship: I cannot fly without it. Everything would fall out, and so would Tau.",
		"Locust: It's mine now. If you want it back, you'll have to fight me for it.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Locust")},
		{"perfects", perfectsInARow(4)},
		{"poison", foeHas(8, Poison, "Poison")},
		{"stops", stopBigMoves(3)},
		{"healthy", hard(winHealthy(80))},
	}},
	{Set: setByID("fire"), Cold: 30, Supplies: 2, Rank: 2, Stages: 10, Gold: 8, Words: []string{
		"Ship: That fire inside her is mine. It is the hearth from my kitchen.",
		"Foundry Mother: It fell down my chimney, little one. There was still some bread in it.",
		"Foundry Mother: This furnace had been cold for years. My little ones slept in the ash to keep warm.",
		"Foundry Mother: Now they sit round your fire every night, and some of them have started to hum.",
		"Tau: I'm sorry, they look so comfortable. But my ship can't fly without it.",
		"Foundry Mother: You're thin. When did you last eat something warm?",
		"Tau: Last night. There was soup.",
		"Foundry Mother: Good. Then you're strong enough to fight me for it, little one.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Foundry Mother")},
		{"burn", foeHas(5, Burn, "Burn")},
		{"hit", hard(hitFor(270))},
		{"stops", stopBigMoves(4)},
		{"time", winWithin(65 * time.Second)},
	}},
	{Set: setByID("wild"), Teaches: Rage, Supplies: 2, Rank: 2, Stages: 10, Gold: 8, Words: []string{
		"Ship: My scanner is inside her, Tau. I can hear it beep.",
		"Mantis: Yes, I swallowed it.",
		"Mantis: Since then I can smell the entire jungle at once, every wolf and every wet sock in it.",
		"Tau: Doesn't that keep you awake?",
		"Mantis: It does, all night. But nothing sneaks up on me now.",
		"Tau: My ship can't see without it. It would fly into the first mountain.",
		"Mantis: A big bird asked for it too. He stank of coins, so I bit him.",
		"Mantis: You asked nicely, so I won't bite you. But you don't get it without a fight.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Mantis")},
		{"wolves", heroHas(2, Ally, "Helpers")},
		{"counter", movesInARow(35)},
		{"unhurt", unhurtFight()},
		{"noheal", hard(winWithHeals(3))},
	}},
	{Set: setByID("ritual"), Teaches: Ally, Supplies: 4, Rank: 3, Stages: 12, Gold: 12, Guests: []EnemyKind{kindOf("wild", "spider").strong(18)}, Words: []string{
		"Ship: Those are the bunks from my cabin.",
		"Lich: Good evening, sir. Please join the queue. Everybody here has waited a hundred years for a bed.",
		"Lich: A grave is hard and cold, sir. When your bunks fell through our roof, some of them cried.",
		"Tau: How long does each of them get?",
		"Lich: One hour, sir, with a blanket. The gentleman in front went twice, and now the others are angry with him.",
		"Tau: I'd like to lie down too, please. I've been sleeping on the grass since we crashed.",
		"Lich: I cannot send a hundred guests away for one, sir.",
		"Lich: But if you defeat me, sir, you may have the bunks.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Lich")},
		{"perfects", perfectsInARow(5)},
		{"helpers", heroHas(3, Ally, "Helpers")},
		{"time", hard(winWithin(80 * time.Second))},
		{"set", winWithSet("ritual")},
	}},
	{Set: setByID("clockwork"), Supplies: 5, Rank: 4, Stages: 12, Gold: 14, Guests: []EnemyKind{kindOf("fire", "bellows").strong(27)}, Words: []string{
		"Ship: My engine is stuck in his clock.",
		"The Timekeeper: It is 11:59. My shift ends at twelve, and they pay me double for the last hour.",
		"The Timekeeper: So I stopped the clock with your engine. I have been paid double for nine days now.",
		"Tau: That's a lot of overtime.",
		"The Timekeeper: Yes, and I have already ordered a boat with the money.",
		"Tau: I'm sorry about your boat, but my ship can't fly without its engine.",
		"The Timekeeper: Without it the clock strikes twelve, and I cannot pay for the boat. So you cannot have it.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("The Timekeeper")},
		{"perfects", perfectsInARow(5)},
		{"stops", stopBigMoves(4)},
		{"time", hard(winWithin(80 * time.Second))},
		{"set", winWithSet("clockwork")},
	}},
	{Set: setByID("neon"), Teaches: Cracked, Supplies: 6, Rank: 5, Stages: 12, Gold: 16, Guests: []EnemyKind{kindOf("clockwork", "windup").strong(20)}, Words: []string{
		"Ship: My core powers every sign in this street.",
		"Mainframe: We found it at our door in the rain. Somebody had wrapped it in a coat. We plugged it in.",
		"Mainframe: Now the street has light again, and the noodle shop has customers.",
		"Tau: It's beautiful, I mean it. But my ship can't take off without it.",
		"Mainframe: We have calculated for nine days whether we can give it back.",
		"Tau: And?",
		"Mainframe: Either our street goes dark or your ship does. We prefer your ship.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Mainframe")},
		{"counter", movesInARow(45)},
		{"time", hard(winWithin(75 * time.Second))},
		{"cracked", winHealthy(60)}, // the key is older than the goal
		{"set", winWithSet("neon")},
	}},
	{Set: setByID("shadow"), Opening: mayorOpening, After: "dawn", Supplies: 6, Stages: 12, Gold: 17, Guests: []EnemyKind{kindOf("neon", "scrapcat").strong(30)}, Words: []string{
		"Night Mayor: Good evening... or good morning. You're ringing very late.",
		"Riva: You cut up our cloak.",
		"Night Mayor: Only into small pieces... There's an election on Friday, and I've promised everybody a good night.",
		"Night Mayor: The barber slept on Monday... now he's putting up my posters.",
		"Tau: I'm glad he slept, I really am. But a bird is after our ship, and only the cloak can hide it.",
		"Night Mayor: Your ship can't vote... but four hundred people in this town can.",
		"Riva: You should go to bed yourself. You can hardly stand.",
		"Night Mayor: Not before I've won the election... If you want the cloak, you'll have to fight me for it.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Night Mayor")},
		{"unhurt", unhurtFight()},
		{"perfects", perfectsInARow(5)},
		{"time", hard(winWithin(72 * time.Second))},
		{"set", winWithSet("shadow")},
	}},
	{Set: setByID("illusion"), Opening: sixOpening, Parts: 7, Quest: "thieves", Supplies: 7, Stages: 12, Gold: 18, Guests: []EnemyKind{kindOf("clockwork", "windup").strong(21)}, Words: []string{
		"Ringmaster: Behold! Five of us, and one is real!",
		"Tau: Our projector made the other four. Switch it off, and you'll see who's real.",
		"Ringmaster: And if I'm not?",
		"Riva: If you're not what?",
		"Ringmaster: The real one! Then I'd be gone, and he'd get my tent and my cat!",
		"Tau: You look very real to me.",
		"Ringmaster: He said that to all five of us! The projector stays!",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Ringmaster")},
		{"hit", hard(hitFor(320))},
		{"interrupt", stopBigMoves(4)},
		{"counter", movesInARow(70)},
		{"set", winWithSet("illusion")},
	}},
	{Set: setByID("mesmer"), Opening: ariaOpening, Parts: 8, Quest: "laughter", Supplies: 7, Stages: 12, Gold: 19, Guests: []EnemyKind{kindOf("ritual", "phantom").strong(24)}, Words: []string{
		"The Diva: You are late, darling. Sit down. I sing until somebody stops me.",
		"Tau: You sing with the voice of our ship. It would like to say good night again, and it can't.",
		"The Diva: And what do I sing with then? I am not allowed to use my own voice.",
		"Riva: But you've still got it. Nobody can take that away from you.",
		"The Diva: I have not used it for so long. It will be rusty.",
		"Tau: I'd like to hear it anyway.",
		"The Diva: No audience has ever said that to me. But I do not give this one up without a fight, darling.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("The Diva")},
		{"noheal", winWithHeals(5)},
		{"healthy", winHealthy(80)},
		{"burn", foeHas(6, Burn, "Burn")},
		{"time", hard(winWithin(80 * time.Second))},
	}},
	{Set: setByID("forest"), After: "hush", Supplies: 7, Stages: 10, Gold: 20, Guests: []EnemyKind{kindOf("wild", "spider").strong(27)}, Hails: []string{
		"Sporecap: Wipe your feet, this forest is new.",
		"Riva: It's new because it grew out of our ship.",
		"Sporecap: Then you should know that we keep it clean.",
	}, Words: []string{
		"Ship: My garden fell here and became a forest. I only had herbs.",
		"Old Stag: I lay here on the sand for many years. At first the boats still went by, and then they stopped.",
		"Old Stag: One morning something green was growing beside me. Now I have roots and leaves, and I have company.",
		"Tau: I'm glad you're not alone any more.",
		"Riva: We only need the garden. Your trees can stay where they are.",
		"Old Stag: That is what people always say before they dig.",
		"Riva: We've only got one spade, and it's bent.",
		"Old Stag: It always starts with one spade. I will not let you dig here.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Old Stag")},
		{"light", perfectsAtHighTide(11)},
		{"stops", stopBigMoves(3)},
		{"time", hard(winWithin(55 * time.Second))},
		{"set", winWithSet("forest")},
	}},
	{Set: setByID("earth"), Parts: 10, Quest: "nets", Supplies: 7, Stages: 10, Gold: 21, Guests: []EnemyKind{kindOf("wild", "troll").strong(30)}, Hails: []string{
		"Pebbler: Halt, you are standing in my collection.",
		"Tau: Sorry, aren't these all the same stone?",
		"Pebbler: A thief would say exactly that.",
		"Riva: What are they sorted by?",
		"Pebbler: By how friendly they are. You are standing on a very shy one.",
	}, Words: []string{
		"Ship: My keel is the arm of that crane.",
		"Quarry King: I dig harbours for the sea. One day it will come back, and then it needs somewhere to go.",
		"Quarry King: I want everything to be ready for it.",
		"Tau: How many have you got?",
		"Quarry King: Forty-one. And since that crane arm fell out of the sky, I dig twice as fast.",
		"Tau: But there are only nine boats here.",
		"Quarry King: The others weren't deep enough. The next one will be just right.",
		"Riva: You said that about the forty-first.",
		"Quarry King: Who told you that? Anyway, I need the crane, so you can't have it.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Quarry King")},
		{"heavy", bigHitsAtLowTide(5)},
		{"healthy", hard(winHealthy(80))},
		{"unhurt", unhurtFight()},
		{"set", winWithSet("earth")},
	}},
	{Set: setByID("frost"), Teaches: Slow, Parts: 11, Quest: "dinner", Supplies: 8, Stages: 12, Gold: 22, Hails: []string{
		"Ice Fisher: Not so loud, something is biting.",
		"Tau: What do you catch here, if anything?",
		"Ice Fisher: Boots, but only left ones.",
		"Tau: And if you catch a right one?",
		"Ice Fisher: Then I have a pair, and I can go home.",
	}, Words: []string{
		"Ship: My cooling froze the last water of this sea.",
		"Lake Queen: Good evening. Please do not stamp. Everything that is left of our sea is under your feet.",
		"Lake Queen: People take it away in buckets. One gentleman even comes with a teaspoon. So I keep it frozen.",
		"Riva: Our ship's been boiling hot without that cooling.",
		"Tau: We fried an egg on the stairs.",
		"Lake Queen: That does sound unpleasant.",
		"Tau: It was quite a good egg.",
		"Lake Queen: All the same, I must ask you to leave. If you will not, I shall have to fight you.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Lake Queen")},
		{"cold", beatSlowed()},
		{"perfects", perfectsInARow(5)},
		{"noheal", hard(winWithHeals(3))},
		{"set", winWithSet("frost")},
	}},
	{Set: setByID("storm"), Parts: 12, Quest: "ferry", Supplies: 8, Stages: 12, Gold: 23, Guests: []EnemyKind{kindOf("basic", "blue_hopper").strong(rainPower)}, Hails: []string{
		"Deckhand: All aboard, we sail when the sea is back.",
		"Riva: And if it never comes back?",
		"Deckhand: Then we're just very early.",
	}, Words: []string{
		"Ship: My antenna sits on top of his mast.",
		"Old Captain: Mind the ropes. I haven't had a visitor since the sea went away.",
		"Old Captain: At night I can hear the lost sea in that antenna. If you take it, I'll never hear the sea again.",
		"Tau: But our ship can't hear anybody without it. If someone calls for help, we don't know.",
		"Old Captain: I know that scarf, lad.",
		"Tau: This one? I've always had it.",
		"> Take it off",
		"Old Captain: No, keep it on. I wore that scarf myself, for four hundred cases. Now show me how you fight.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Old Captain")},
		{"three", stopBoss(1, "Interrupt one of his lightnings")},
		{"counter", movesInARow(70)},
		{"time", hard(winWithin(60 * time.Second))},
		{"set", winWithSet("storm")},
	}},
	{Set: setByID("square"), After: "bath", Supplies: 8, Stages: 10, Gold: 24, Rules: []Rule{SmallSteps}, Opening: squareOpening, Guests: []EnemyKind{
		kindOf("basic", "hopper").strong(33), kindOf("basic", "blue_hopper").strong(33), kindOf("basic", "gnome").strong(30),
	}, Words: []string{
		"Riva: He's cut out the meadow and rolled it up like a carpet.",
		"Tau: You sound almost impressed.",
		"Riva: It's a very tidy roll.",
		"The Surveyor: Please do not touch anything. I have to measure this world to 3 decimals, and I am at 2.",
		"Tau: But the hoppers live on that grass. They're sitting on their suitcases.",
		"The Surveyor: They were in the way, so I measured them too. They are 41 centimetres tall, without the ears.",
		"Tau: Could they have it back while you work?",
		"The Surveyor: No. You can have it back when I am done, in 9 years.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Surveyor")},
		{"objection", liftRules(5)},
		{"time", hard(winWithin(75 * time.Second))},
		{"healthy", winHealthy(80)},
		{"unhurt", unhurtFight()},
	}},
	{Set: setByID("alley"), After: "square", Quest: "shade", Supplies: 8, Stages: 10, Gold: 25, Rules: []Rule{NoRepeats}, Opening: alleyOpening, Guests: []EnemyKind{
		kindOf("neon", "scrapcat").strong(30), kindOf("neon", "patchwork").strong(30), kindOf("neon", "doorman").strong(21),
	}, Words: []string{
		"Miss Beige: Do come in. Wipe your colours off, please.",
		"Riva: She's taken all the red out of the city.",
		"Miss Beige: I used to wear all of them. I walked down this street like a parrot, and people laughed at me.",
		"Miss Beige: So now I wear beige, and so does the city. Nobody laughs at beige.",
		"Tau: But now nobody laughs at all. Haven't you noticed how sad they look?",
		"Miss Beige: They look very tidy, dear.",
		"Miss Beige: And you are wearing the last red in town around your neck. How brave. Hand it over, dear.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Miss Beige")},
		{"twice", withoutBounce("Miss Beige")},
		{"stops", stopBigMoves(3)},
		{"perfects", perfectsInARow(5)},
		{"noheal", hard(winWithHeals(3))},
	}},
	{Set: setByID("office"), After: "alley", Quest: "blanket", Supplies: 8, Stages: 10, Gold: 26, Rules: []Rule{PleaseWait}, Opening: officeOpening, Guests: []EnemyKind{
		kindOf("square", "clip"), kindOf("alley", "paper_stack"), kindOf("clockwork", "polisher").strong(30), kindOf("illusion", "ticket_man").strong(22),
	}, Hails: []string{
		"Water Cooler: Have you heard about the Archivist?",
		"Riva: No, and we're in a hurry.",
		"Water Cooler: He eats his lunch with the cabinets. I stand here all day, and nobody ever eats with me.",
	}, Words: []string{
		"The Archivist: Shut the door, there's a draught. Paper hates a draught.",
		"Tau: We need the file of Case 400. The court won't call our number without it.",
		"The Archivist: You can't have it. Years ago something went missing in here, and it never came back.",
		"The Archivist: Since then no paper leaves this room. I keep it all in my cheeks, so I can't lose it.",
		"Tau: You've gone very quiet, Riva.",
		"Riva: Let's just get the file.",
		"Tau: Do you know what's in it?",
		"Riva: Paper.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Archivist")},
		{"overtime", winUnder(PleaseWait)},
		{"time", hard(winWithin(75 * time.Second))},
		{"set", winWithSet("office")},
		{"counter", movesInARow(70)},
	}},
}

// Areas are the ones that can be explored, world after world.
var (
	greenAreas = allAreas[:6:6]
	duskAreas  = allAreas[6:9:9]
	lowAreas   = allAreas[9:13:13]
	caseAreas  = allAreas[13:16:16]
	Areas      = allAreas[:36:36]
)

// finds are what the bosses give back, in the order of the areas. Those of the first world
// open by rank, so every clue has to make sense on its own.
var finds = slices.Concat([]Part{
	{Key: "hatch", Area: "basic", Name: "Hatch", Clue: "Somebody else unlocked this hatch from the inside.",
		Lines: []string{
			"Locust: Fine, take it.",
			"Tau: You can come and look out of it whenever you like.",
			"Locust: Every morning?",
			"Tau: Every morning.",
			"Locust: Then it's still a bit mine.",
		}},
	{Key: "hearth", Area: "fire", Name: "Hearth", Clue: "You live alone, but two bowls were used.",
		Lines: []string{
			"Foundry Mother: You fought well. Take it, little one, but leave us a flame.",
			"Tau: Of course. Keep two, in case one goes out.",
			"Foundry Mother: There were two bowls in it, both used. Who eats with you?",
			"Tau: Nobody, I live alone.",
			"Foundry Mother: Then you eat very well for one, little one.",
		}},
	{Key: "scanner", Area: "wild", Name: "Scanner", Clue: "A second trail leads away from your ship.",
		Lines: []string{
			"Mantis: Good, it's out. Now I can finally sleep.",
			"Tau: I hope it didn't hurt coming out.",
			"Mantis: It only tickled. By the way, I smelled two people on that ship of yours, and only one of them is you.",
			"Tau: What does the other one smell of?",
			"Mantis: Oil, and the same soup as you.",
		}},
	{Key: "bunks", Area: "ritual", Name: "Bunks", Clue: "Somebody has been sleeping in the second bunk.",
		Lines: []string{
			"Lich: Well fought, sir. My guests have tried to sleep on the grass, and they quite like it.",
			"Tau: Thank you. But why are both bunks made? I've only ever used one.",
			"Ship: I would rather not say who sleeps there.",
			"Tau: So you do know.",
			"Ship: Yes.",
			"Log: Case 400 ended without a winner.",
		},
		Log: "Log: Case 400 ended without a winner."},
	{Key: "engine", Area: "clockwork", Name: "Engine", Clue: "Somebody had loosened every single part.",
		Lines: []string{
			"The Timekeeper: It is 12:01. My shift is over, and nobody is paying me.",
			"Tau: Then you could have some lunch.",
			"The Timekeeper: Lunch. I have not had lunch for nine days.",
			"Ship: Nobody tore my engine out, Tau. Somebody took out every screw by hand.",
			"Tau: Who would take you apart so carefully?",
			"Ship: Somebody with a very good spanner.",
		}},
	{Key: "core", Area: "neon", Name: "Core", Clue: "The other champion carried it here very gently.",
		Lines: []string{
			"Mainframe: You have won. We kept enough light for one sign. It says: Noodles.",
			"Tau: Then I'll come back for noodles.",
			"Mainframe: One more thing. We saw the champion with the mask on the tower roof, next to a large bird.",
			"Tau: The champion from Case 400? What's happening up there?",
			"Mainframe: Somebody is putting out chairs.",
		}},
	{Key: "cloak", Area: "shadow", Name: "Cloak", Clue: "One guest rented a night after almost every case.",
		Lines: []string{
			"Night Mayor: I gave everyone eight hours of sleep... except myself.",
			"Tau: You can keep the corner pieces. The ship won't mind a few holes.",
			"Night Mayor: A corner is enough for me... I'm not very tall.",
			"Riva: Who's this in your book? Same guest, every few weeks, for years.",
			"Night Mayor: She always came after a fight... and paid with buttons.",
		},
	},
	{Key: "projector", Area: "illusion", Name: "Projector", Clue: "One person wore the costumes of all 399 foes.",
		Lines: []string{
			"Ringmaster: Ouch! Then I must be the real one!",
			"Riva: Does it hurt? Good, then you're real.",
			"Ringmaster: It hurts wonderfully! And the others don't even have a bruise!",
			"Tau: Wait, there are more pictures in the projector. It's the same face every time, in different costumes.",
			"Log: One ticket without a destination.",
		},
		Log: "Log: One ticket without a destination."},
	{Key: "voice", Area: "mesmer", Name: "Voice", Clue: "The voice of your ship sings: I knew them both.",
		Lines: []string{
			"Ship: Good evening. Oh, that is my own voice.",
			"Tau: You sound lovely.",
			"Ship: Thank you. There is something I have to tell you both, and I should have done it long ago.",
			"Ship: I told each of you that you lived here alone. When you heard noises next door, I said it was the pipes.",
			"Riva: So I was the pipes?",
			"Ship: I am sorry. You were very quiet pipes.",
		}},
	{Key: "garden", Area: "forest", Name: "Garden", Clue: "Cut into the garden bench: For the next one in red.",
		Lines: []string{
			"Old Stag: All my trees are still here, just as you said.",
			"Tau: Every one. I counted twice, because one of them moved.",
			"Old Stag: Yes, that one likes to walk around.",
		}},
	{Key: "keel", Area: "earth", Name: "Keel", Clue: "Cut into the keel: Hung up the scarf and went to sea.",
		Lines: []string{
			"Quarry King: I dug forty-one harbours, and nobody ever told me to stop.",
			"Tau: Has anybody ever told you how good they are?",
			"Quarry King: No. Are they good?",
			"Tau: They're the best harbours I've ever stood in.",
		}},
	{Key: "cooling", Area: "frost", Name: "Cooling", Clue: "On her side: The captain waits on the highest mast.",
		Lines: []string{
			"Lake Queen: So now the ice will melt. I am so used to lying still.",
			"Tau: Will you be all right?",
			"Lake Queen: I used to be a ferry, with a band on Sundays. When the ice melts, I would like to sail again.",
			"Riva: Sail as much as you like.",
		}},
	{Key: "antenna", Area: "storm", Name: "Antenna", Clue: "The antenna picks up waves from very far away.",
		Lines: []string{
			"Old Captain: I've seen you fight before. You were very good that day.",
			"Tau: Which day?",
			"Old Captain: Sit down, lad. Both of you.",
		}},
	{Key: "meadow", Area: "square", Name: "Meadow", Clue: "On the plan: Champion of the Claimant is Another.",
		Lines: []string{
			"The Surveyor: I have been measuring for 11 years and 4 months.",
			"Tau: Have you ever just lain down on a meadow?",
			"The Surveyor: No. How long does it take?",
		}},
	{Key: "red", Area: "alley", Name: "Red", Clue: "On the bucket: A champion who will not fight pays.",
		Lines: []string{
			"Miss Beige: Nobody laughs at beige, dear.",
			"Tau: I don't think they laughed because it looked silly. I think they were pleased to see you.",
			"Miss Beige: Oh.",
		}},
	{Key: "file", Area: "office", Name: "File", Clue: "Page 13, the fee: This page has been removed.",
		Lines: []string{
			"The Archivist: I'm so sorry, it's a bit damp. I had it in my left cheek.",
			"Tau: That doesn't matter. Thank you for looking after it.",
			"The Archivist: You're the first to say that. But one page is missing, and I never lose a page.",
		}},
}, depotFinds, augustFinds, roundsFinds, bayFinds, picnicFinds, guffawFinds, houseFinds, postFinds, yesterdayFinds, shelfFinds)

// Parts are those of them that the ship needs.
var Parts = finds[:shipParts:shipParts]

// voices are all who speak and are neither a foe nor somebody with a quest. Their names
// have a color in front of what they say, see Speaker.
var voices = []string{HeroName, PartnerName, textShip, TextTrader, TextSmith, textScout, "Another", "Baron Magpie", "Children", "Harbour Master", "Lookout", "Madame Hush", "Miller",
	"Admiral Puddle", "Choir Leader", "Whelk", "Swimmer", "Inspector Stamp",
	"Emil", "Old man", "Sign", "Board", "The Old Gavel", "Grandpa Hopper", "Full Bellows", "Oldest Zombie",
	"Little one", "Postmaster Snail", "Visitor",
	"Baker", "Other baker", "Old Oven", "Echo", "Old woman",
	"Mayor", "Painter", "Flag Bearer",
	"Old king", "King Ant", "King Tofollow",
	"Clown", "Straight Man", "Old Laugh", "Giggles",
	"Old Bolster",
	"Lodger", "Number 44",
	"Everybody", "Night Mail", "String", "Quarry King", "Scrapcat", "Miss Beige",
	"Emil, back then", "Night Mayor", "Quarry Prince", "Tablecloth", "Agreeable",
	"Undertow", "Note", TextOldCobalt,
	"Polite voice"}

// prologueKey is how it is saved that the prologue was seen. When the prologue has
// changed so much that old players should see it once more, it gets another number.
const prologueKey = "prologue/2"

// prologue is what a new player sees first.
var prologue = []Slide{
	{Key: "case", Lines: []string{
		"When two villages want the same river, or two worlds want the same moon, they go to court.",
		"Each side hires a champion. The two champions fight, and whoever wins gets it.",
	}},
	{Key: "tiebreaker", Lines: []string{
		"You are Tau, a champion for hire. You live on the ship that takes you from one fight to the next.",
		"Ship: Good morning, Tau. Today is Case 400, and your scarf is dry.",
		"Tau: Thank you. What are they fighting about this time?",
		"Ship: It is all in the file.",
		"Tau: I'll read it afterwards.",
	}},
	{Key: "gong", Lines: []string{
		"Tau: Good morning, I'm Tau. I hope we have a good fight.",
		"The other champion wears a mask and does not move.",
		"Tau: Is something wrong? We could start a little later.",
		"The other champion refuses to fight. A gong sounds, and your ship comes apart around you.",
	}},
	{Key: "landing", Lines: []string{
		"Ship: Good morning again, Tau. We have crashed. You are in a meadow, and so is most of me.",
		"Tau: Are you hurt?",
		"Ship: I am missing thirteen parts. Six of them fell down near here, and with those six I can fly again.",
		"Tau: Then I'll go and ask for them.",
	}},
	{Key: "carried", Lines: []string{
		"Ship: People have found my parts, and they are using them. One of them is a front door now.",
		"Tau: They'll want to keep them, then.",
		"Ship: Then we do it the usual way. You fight them, and the winner keeps the part.",
		"Tau: I'll ask nicely first.",
	}},
}

// visits are how the hero gets to know the foe of the finale, long before it.
var visits = []Scene{
	{Key: "visit", Parts: 3, Slides: []Slide{{Key: "visit", Lines: []string{
		"Baron Magpie: What a lovely wreck. Shall we start the bidding at ten?",
		"Tau: Good morning. Can I help you?",
		"Baron Magpie: I am Baron Magpie, and I sell whatever falls from the sky. Do I hear eleven for the left wing?",
		"Ship: I am broken, and I am not for sale.",
		"Baron Magpie: Quite right, nobody pays for a wreck. Mend it first, my friend, and then I sell it.",
	}}}},
	{Key: "shadow", Parts: 5, Slides: []Slide{{Key: "shadow", Lines: []string{
		"Ship: Tau, a shadow has been circling over us since breakfast.",
		"Baron Magpie: You have five parts already, my friend. I have been counting.",
		"Baron Magpie: One more, and your ship can fly again. Then I will sell it. I have already ordered the chairs.",
		"Tau: We told you, it isn't for sale.",
		"Baron Magpie: It is on page one of my catalogue, my friend. With a picture.",
	}}}},
	{Key: "parked", Parts: 7, Slides: []Slide{{Key: "parked", Lines: []string{
		"Ship: I will park here above the roofs. My shadow is very dark, so people can sleep in it.",
		"Night Mayor: You'd do that... for nothing?",
		"Ship: You would only have to rent me the parking space.",
		"Night Mayor: Oh good... I'll say that it was my idea.",
	}}}},
	{Key: "tucked", Parts: 7, Tells: twoLists.Key, Slides: slices.Concat([]Slide{
		{Key: "tucked", Lines: []string{
			"Late in the evening, a lady in slippers finds the Mayor asleep on his own doorstep.",
			"She tucks him in, up to the chin.",
			"Then she steals his snoring and takes it home in a jar.",
		}},
		{Key: "coat", Lines: []string{
			"Riva: Try this on. It's my old coat, it was always too long for me.",
			"Tau: It fits. What happened to the shoulder?",
			"Riva: Don't ask about the shoulder.",
		}},
		{Key: "breakfast", Lines: []string{
			"Tau: I only asked him whether he'd like a blanket.",
			"Riva: And now we're sewing forty of them. You start things, and I finish them.",
			"Tau: Is that bad?",
			"Riva: I didn't say that. Pass me the blue thread.",
		}},
	}, twoLists.Slides)},
	{Key: "steps", Parts: 8, Slides: []Slide{
		{Key: "daybreak", Lines: []string{
			"Ringmaster: This dagger has no reflection! I looked everywhere, even behind the mirror!",
			"Tau: May I really have it?",
			"Ringmaster: Of course! Come back, and I'll teach you my mirror trick!",
		}},
		{Key: "wheel", Lines: []string{
			"Tau: So you were the one with the horns? And the one with the beard, on the very small horse?",
			"Riva: Yes.",
			"Tau: All my 399 opponents were you.",
			"Riva: It was always me. The horns itched.",
			"Tau: And I bowed to every one of you, and I never noticed.",
			"Riva: I noticed. You bow lower when it rains.",
		}},
		{Key: "wheel", Lines: []string{"Tau: Did the ship know?", "Riva: Its voice is at the opera, let's ask it."}},
		{Key: "steps", Lines: []string{
			"Madame Hush: Such loud steps, dear. May I have those as well?",
			"Tau: My steps? Of course, I...",
			"Riva: No, you may not. And we want his sneeze back.",
			"Madame Hush: I am sorry, dear, it is on the top shelf, and I do not dare to open that jar.",
		}},
	}},
	{Key: "bunks", Parts: 9, Slides: []Slide{
		{Key: "encore", Lines: []string{
			"The Diva: The ship may have the voice by day, and I shall sing with it at night.",
			"Tau: Is that allowed?",
			"The Diva: Not at all. Come back, darling, and I shall teach you how to stay silent. That is the hardest part.",
		}},
		{Key: "costume", Lines: []string{
			"The Diva: This one hung in my wardrobe. Riva beat you in it, in Case 212.",
			"Tau: You won?",
			"Riva: Just once. I didn't enjoy it.",
			"Ship: I am sorry that I made you strangers. I thought two champions who like each other would not fight.",
			"Tau: We probably wouldn't have.",
		}},
		{Key: "jars", Lines: []string{
			"Behind the stage there are jars, right up to the ceiling. In each one there is a stolen sound.",
			"The labels say: Doorbell, small. Seagull, cross. Soup, boiling over.",
			"On every jar it also says: Property of Madame Hush.",
		}},
	}},
	{Key: "bench", Parts: 10, Slides: []Slide{
		{Key: "bench", Lines: []string{
			"Old Stag: I was a ship before I became a forest.",
			"Ship: Good evening, colleague.",
			"Old Stag: Good evening. Do your two ever listen to you?",
			"Ship: Sometimes, on Tuesdays.",
		}},
		{Key: "bench", Lines: []string{
			"Riva: Did you ever read what you won in your cases?",
			"Tau: They give me a slip of paper each time. For Low Tide it said: water, assorted.",
			"Riva: Assorted.",
			"Tau: I thought they meant bottles.",
		}},
	}},
	{Key: "deep", Parts: 11, Tells: quarrel.Key, Slides: slices.Concat([]Slide{
		{Key: "deep", Lines: []string{
			"Quarry King: Is it deep enough?",
			"Tau: It's deep enough.",
			"Quarry King: You haven't even looked.",
			"Tau: I threw a pebble in, and it still hasn't landed.",
		}},
		{Key: "deep", Lines: []string{
			"Quarry King: Am I sitting down the right way?",
			"Riva: A bit lower. There, that's it.",
			"Quarry King: And what do we do now?",
			"Tau: Nothing. That's the best part.",
			"Ship: I lie still now, so your loadouts stay sorted.",
		}},
		{Key: "gulls", Lines: []string{
			"Admiral Puddle: Crew, I smell tea. Search the place.",
			"Three gulls look under the table. One of them finds a biscuit and says nothing about it.",
		}},
	}, quarrel.Slides)},
	oneEvening,
	{Key: chairs, Parts: 13, Tells: promise.Key, Slides: slices.Concat([]Slide{
		{Key: "nest", Lines: []string{"Old Captain: I remember Case 288. You came up the ramp, wished us all a good morning, and bowed."}, Button: "Say it"},
		{Key: "nest", Lines: []string{
			"Tau: I won your sea for somebody else.",
			"Old Captain: You did. It took you four minutes.",
			"Old Captain: You fought very well that day.",
		}},
		{Key: "nest", Lines: []string{
			"Tau: I never asked what the case was about.",
			"Old Captain: I never asked either, for four hundred cases. Then one day I did ask, and I quit.",
			"Tau: What did you do then?",
			"Old Captain: I moved up here. It's a very long ladder, and nobody climbs it just to bring me a case.",
		}},
		{Key: "halves", Lines: []string{
			"Riva: Give me your half for a moment. I've never held them side by side.",
			"Old Captain: It was one scarf when I wore it.",
			"Two halves of red cloth fit together at the cut.",
		}},
		{Key: "choir", Lines: []string{
			"The ship sends the sound of the sea to the town. It comes out of the antenna very quietly, and it crackles.",
			"In the town the choir sings. They always leave a pause where the wave used to come. Now a real wave fills it.",
		}},
		{Key: "choir", Lines: []string{
			"Old Captain: My opponent always hummed too. I could hear it through the wall.",
			"Riva: Which wall?",
			"Old Captain: The one between your two cabins.",
			"Old Captain: And look after the Admiral. He used to live in my bucket.",
		}},
	}, promise.Slides)},
}

// saidYesKey is how it is saved what Tau has said yes to.
const saidYesKey = "said_yes"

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
		{Key: "nudge", Lines: []string{
			"Tau: Who taught you that?",
			"Riva: There is a hole in the wall.",
			"Tau: You watched me do it with the door?",
			"Riva: Every morning. I practised it on my side, against a pipe.",
		}},
	}}
	// twoLists says who the two are, in their own handwriting. The lists stay on the wall of
	// the galley, and what is said about them later is in evenings and chatter.go.
	twoLists = Scene{Key: "lists", Slides: []Slide{
		{Key: "curtains", Lines: []string{"Riva: What else did you say yes to today?"}, Choices: []string{"A piano", "A goat", "A wedding cake"}, Asks: saidYesKey},
		{Key: "lists", Lines: []string{
			"Riva: That's it. I'm making a list of everything you say yes to, and it goes on the wall.",
			"Riva: And from now on you count to three before you answer.",
			"Tau: Yes.",
			"Riva: That wasn't three.",
		}},
		{Key: "lists", Lines: []string{
			"Tau: Then I'm making one as well. It's called: Things Riva fixed that weren't broken.",
			"Riva: Name one.",
			"Tau: The tap, the stairs, and my left sock.",
			"Riva: That sock was about to fall apart.",
		}},
	}}
	whomToShow = Scene{Key: "whom", Slides: []Slide{
		{Key: "whom", Lines: []string{
			"Tau: Who would it show you?",
			"Riva: Somebody who lives quite close.",
			"Tau: Then you could just knock.",
			"Riva: Yes, that's the difficult bit.",
		}},
	}}
	nextDoor = Scene{Key: "room", Slides: []Slide{
		{Key: "room", Lines: []string{
			"Tau: \"Case 90, he yawned.\" \"Case 131, he asked if I was cold.\"",
			"Riva: You can stop reading now.",
			"Riva: I slept next door and never dared to knock.",
			"Tau: I would have opened.",
		}},
	}}
	// oneEvening says what became of the lake, and whom to look for after its last guard.
	oneEvening = Scene{Key: "evening_lake", Parts: 12, Slides: []Slide{
		{Key: "thaw", Lines: []string{"The ice has melted, so the Lake Queen can sail again. Whelk has hired a band for her."}},
		{Key: "mud", Lines: []string{
			"Tau: Where's the lake gone?",
			"Whelk: The Admiral took it all, overnight, with a teaspoon.",
			"Tau: But you only had it for one evening.",
			"Lake Queen: I do not mind. I sailed round it eleven times, and it was a lovely evening.",
		}},
	}}
	// In the quarrel both are right, so it does not end on the same evening.
	quarrel = Scene{Key: "quarrel", Slides: []Slide{
		{Key: "quarrel", Lines: []string{
			"Tau: The slip of paper said water, but it meant their whole sea. And you knew that.",
			"Riva: Yes.",
			"Tau: You write down every blanket I say yes to, and you never said a word about a sea.",
			"Riva: You were so proud of that day.",
			"Tau: You should have told me anyway.",
			"Riva: I know. I just didn't want to be the one who tells you.",
		}},
	}}
	promise = Scene{Key: "promise", Slides: []Slide{
		{Key: "promise", Lines: []string{
			"Tau: Next time tell me. Even if it's bad, even at breakfast.",
			"Riva: I promise. Even before the soup.",
			"Tau: You can wait until after the soup.",
			"Riva: I'll put it on the wall, next to the lists. Then I can't say that I forgot.",
		}},
	}}
)

// additions are in the order of the story.
var additions = []addition{
	{Scene: firstFist, In: ending.Key, Lead: "This was after your first trip."},
	{Scene: afterRoof, In: ending.Key, Lead: "This was on the roof, after everybody had left.", Last: true},
	{Scene: firstShake, In: partners.Key, Lead: "This was before your first trip with Riva."},
	{Scene: twoLists, In: "tucked", Lead: "This was the evening on which you sewed forty blankets."},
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
}

// lateMakeUp waits for a run after a late quarrel, see afterwards.
var lateMakeUp = addition{Scene: promise, In: chairs, Lead: "This was a few evenings later."}

// evenings are what is said on board before the night, in the order in which it comes: those
// of the world first, then those that fit anywhere. See day.go.
var evenings = append([]lineOfDay{
	{Key: "act1_spoons", World: "green", Lines: []string{"Tau: I washed one spoon and dried two.", "Ship: Then you were very thorough."}, When: (*Profile).alone},
	{Key: "act1_chair", World: "green", Lines: []string{
		"Tau: The other chair is still warm.",
		"Ship: The kitchen is a warm room.",
		"Tau: Mine was cold, though.",
	}, When: (*Profile).alone},
	{Key: "stove", World: "green", Lines: []string{
		"Tau: Who put soup on the stove?",
		"Ship: It looked like a soup evening.",
		"Tau: It's good. It's really good, there's something green in it that I can't place.",
		"Ship: Parsley, I believe.",
		"Tau: But there's far too much for one person. I'd be eating it until Friday.",
		"Ship: Leave the rest where it is. The pot is always empty in the morning.",
		"Tau: Always?",
	}, When: (*Profile).alone},
	{Key: "act1_root", World: "green", Lines: []string{
		"Tau: I was lucky today. The Locust tripped over a root.",
		"Ship: There was no root there when we landed.",
	}, When: func(p *Profile) bool { return p.alone() && p.beaten("basic") }},
	{Key: "act1_fire", World: "green", Lines: []string{
		"Tau: The fire was lit before I came in.",
		"Ship: Yes, that is right.",
		"Tau: Did you light it?",
		"Ship: I have no hands, Tau.",
		"Tau: I know. That's why I'm asking.",
	}, When: func(p *Profile) bool { return p.alone() && p.beaten("fire") }},
	{Key: "act1_song", World: "green", Lines: []string{
		"Tau: You hum the same song every night.",
		"Ship: Somebody taught it to me long ago.",
		"Tau: Who was it?",
		"Ship: I only know that it was very warm there.",
		"Tau: Hum it again, please, I'll do the low part.",
	}, When: (*Profile).alone},
	{Key: "act1_table", World: "green", Lines: []string{
		"Tau: It is a big table for one person.",
		"Ship: It was not built for one.",
		"Tau: I could put a plant on the other side.",
		"Ship: Please leave that side free, Tau. I like it that way.",
	}, When: (*Profile).alone},
	{Key: "act1_yes", World: "green", Lines: []string{
		"Ship: What did the hopper ask you today?",
		"Tau: I don't know. I said yes before it had finished.",
		"Ship: It may have been about our spoons.",
		"Tau: Then I've promised it some spoons.",
	}, When: (*Profile).alone},
	{Key: "act1_book", World: "green", Lines: []string{
		"Tau: Somebody put a bookmark in my book.",
		"Ship: It is a very good book.",
		"Tau: It's on page 90, and I'm on page 12.",
		"Ship: Then please do not ask me how it goes on.",
	}, When: (*Profile).alone},
	{Key: "act1_bow", World: "green", Lines: []string{
		"Tau: I like it when people ask me for help.",
		"Ship: They like you too. You bow so nicely.",
		"Tau: Sometimes I lie awake and worry that one day nobody will ring any more.",
		"Ship: And what do you do then?",
		"Tau: I get up and polish the bell.",
		"Ship: So that is what I hear at night. If nobody rings any more, Tau, we will just have dinner earlier.",
	}, When: (*Profile).alone},
	{Key: "light", World: "green", Lines: []string{
		"Ship: I left the light on for you.",
		"Tau: Good night, Ship.",
	}, When: (*Profile).alone},
	{Key: "act1_door", World: "green", Lines: []string{
		"Tau: There's a hole where my door was. I can see the whole meadow.",
		"Ship: I find it quite airy.",
		"Tau: A hopper looked in while I was changing my socks.",
		"Ship: It asked me first, and I said you were nearly done.",
	}, When: until("basic")},
	{Key: "act1_salt", World: "green", Lines: []string{
		"Tau: Why is the salt always on the left?",
		"Ship: Somebody liked it better there.",
		"Tau: But I'm right-handed.",
		"Ship: Yes, I know.",
	}, When: (*Profile).alone},
	{Key: "act1_floor", World: "green", Lines: []string{"Tau: Does the floor always creak at three?", "Ship: Only when somebody walks on it."}, When: (*Profile).alone},
	{Key: "act1_fly", World: "green", Lines: []string{
		"Tau: Where would you like to fly first?",
		"Ship: Anywhere, as long as we all fit in.",
		"Tau: I'd like to see the sea, one so big that you can't make out the other side.",
		"Ship: Then we fly to the sea.",
		"Tau: What do you mean, all? There's only you and me.",
		"Ship: I like to have a little room to spare.",
	}, When: (*Profile).alone},
	{Key: "act2_harbour", World: "dusk", Lines: []string{
		"Tau: I said yes to the whole harbour today.",
		"Riva: How many is that?",
		"Tau: Fourteen people and a crab. The crab wants something carried, but I couldn't make out what.",
		"Riva: Then tomorrow will be a long day.",
		"Tau: You don't have to come along.",
		"Riva: I've already packed the sandwiches.",
	}},
	{Key: "act2_clock", World: "dusk", Lines: []string{
		"Ship: My clock says that it is night now.",
		"Tau: But it's only seven, and it's still light outside.",
		"Ship: I have closed the shutter. Now it is dark.",
	}},
	{Key: "act2_pot", World: "dusk", Lines: []string{
		"Tau: Why do you sleep with a pot?",
		"Riva: It's a very loud pot.",
		"Tau: What do you need it for?",
		"Riva: In case you ever fall asleep and won't wake up. Then I drop it.",
		"Tau: That's really kind of you.",
	}},
	{Key: "pancakes", World: "dusk", Lines: []string{
		"Riva: I've got pancakes from the harbour. One of them's been bitten.",
		"Tau: By whom?",
		"Riva: I was hungry on the stairs.",
	}, Picture: "pancakes"},
	{Key: "act2_curtains", World: "dusk", Lines: []string{"Tau: Since when do we have curtains?", "Riva: Since I moved in, so for years."}},
	{Key: "act2_voice", World: "dusk", Lines: []string{
		"Ship: I can say good night out loud again.",
		"Riva: You can whisper it, too.",
		"Ship: Good night, Riva. Good night, Tau. Good night, small spider above the sink.",
		"Tau: We've got a spider?",
		"Riva: Go to sleep, Tau.",
	}, When: since("mesmer")},
	{Key: "act2_patches", World: "dusk", Lines: []string{
		"Tau: This coat has eleven patches.",
		"Riva: Your opponents had a very good aim.",
		"Tau: But I was the one who was fighting you.",
		"Riva: Exactly.",
	}, When: told("tucked")},
	{Key: "act2_bread", World: "dusk", Lines: []string{"Riva: This town is so quiet that I can hear you chew.", "Tau: Sorry. I'll chew more quietly."}},
	{Key: "act2_ghost", World: "dusk", Lines: []string{
		"Tau: Which costume was the worst one?",
		"Riva: The ghost, I kept sneezing in the sheet.",
		"Tau: I said bless you. Three times, I think.",
		"Riva: And I nearly said thank you. That would have been the end of it.",
	}, When: told("steps")},
	{Key: "act2_yawn", World: "dusk", Lines: []string{
		"Riva: You yawned at me once, in Case 90.",
		"Tau: I'm sorry, was it a good case?",
		"Riva: No. It was about a garden gate.",
	}, When: told("steps")},
	{Key: "act2_snore", World: "dusk", Lines: []string{
		"Riva: You snore in three voices.",
		"Tau: Which one is the best?",
		"Riva: The middle one. It's got a bit of a tune.",
	}},
	{Key: "act2_tap", World: "dusk", Lines: []string{"Tau: The tap wasn't broken.", "Riva: I know. Now it works even better."}},
	{Key: "act2_sewing", World: "dusk", Lines: []string{"Tau: Who taught you to sew?", "Riva: I had to learn it. You kept tearing my coats."}},
	{Key: "act3_spoons", World: "low", Lines: []string{
		"Tau: You've sorted the spoons by size.",
		"Riva: Yes.",
		"Tau: You only do that when something's wrong.",
		"Riva: Nothing's wrong. Pass me the forks.",
	}, When: func(p *Profile) bool { return p.saw(twoLists) && !p.saw(quarrel) }},
	{Key: "act3_piano", World: "low", Lines: []string{
		"Riva: There's a piano on our stairs.",
		"Tau: It's only until Friday.",
		"Riva: Which Friday?",
		"Tau: I'd already said yes before they got to that part.",
	}, When: saidYes("a piano")},
	{Key: "act3_goat", World: "low", Lines: []string{
		"Riva: There's a goat in our hall, and she's eating the door.",
		"Tau: I promised to walk her. She looked so bored.",
		"Riva: I've fixed that door twice now.",
		"Tau: Then she likes the way you do it.",
	}, When: saidYes("a goat")},
	{Key: "act3_cake", World: "low", Lines: []string{
		"Riva: Why is there a wedding cake in my bunk?",
		"Tau: I'm looking after it. The wedding's in June.",
		"Riva: It was leaning, so I've put a beam in it.",
		"Tau: In the cake?",
		"Riva: It isn't leaning any more.",
	}, When: saidYes("a wedding cake")},
	{Key: "act3_receipt", World: "low", Lines: []string{
		"Riva: The Admiral really gave me a receipt for our soup.",
		"Riva: \"Soup, one, brown, confiscated.\" It's signed by a gull.",
		"Tau: That's very tidy of him.",
		"Riva: I'm keeping it. One day I want that soup back.",
	}},
	{Key: "act3_three", World: "low", Lines: []string{
		"Tau: Somebody asked me for our ladder today. I counted to three first, like you said.",
		"Riva: Good. And then?",
		"Tau: Then I said yes.",
	}, When: told(twoLists.Key), Picture: "lists"},
	{Key: "act3_rocking", World: "low", Lines: []string{
		"Tau: There's something new on your list. \"Whelk's rocking chair.\"",
		"Riva: It wobbled.",
		"Tau: Riva, it's a rocking chair.",
		"Riva: It doesn't wobble any more.",
	}, When: told(twoLists.Key), Picture: "lists"},
	{Key: "act3_biscuit", World: "low", Lines: []string{
		"Riva: That's our last biscuit, and there's a gull looking at it. Don't you dare, Tau.",
	}, Button: textGoodNight, Other: "Feed the gull", Reply: []string{
		"Tau: She asked so nicely.",
		"Riva: She screamed at you.",
	}},
	{Key: "act3_word", World: "low", Lines: []string{
		"Riva: Let's practise. Repeat after me: no.",
		"Tau: Of course.",
		"Riva: Tau.",
		"Tau: Sorry. What was the word again?",
	}},
	{Key: "act3_screwdriver", World: "low", Lines: []string{
		"Tau: You promised not to fix anything for one evening.",
		"Riva: This screwdriver just happened to be in my hand.",
	}, Button: textGoodNight, Other: "Take it away", Reply: []string{
		"Riva: Fine, take it.",
		"Riva: There's another one in my arm.",
	}},
	{Key: "act3_sorry", World: "low", Lines: []string{
		"Riva: You said sorry to a door today.",
		"Tau: I'd walked right into it.",
		"Riva: And then you asked it whether it was hurt.",
		"Tau: It had a dent.",
		"Riva: I know. I've already fixed it.",
	}},
	{Key: "act3_middle", World: "low", Lines: []string{"Tau: The pot is exactly in the middle now.", "Riva: I measured it twice."}, When: told(promise.Key), Picture: "promise"},
	{Key: "lawn", World: "low", Lines: []string{
		"Riva: Pia swam three lengths of the lawn today.",
		"Tau: On her front?",
		"Riva: Backstroke. She's got grass in both ears, and she won't let me take it out.",
	}},
	{Key: "act3_caseone", World: "low", Lines: []string{
		"Tau: Did the captain have a Case 1 as well?",
		"Ship: Every champion starts again at Case 1.",
		"Tau: What was his about?",
		"Ship: I asked him tonight. He has no idea either.",
	}, When: since("storm")},
	{Key: "act3_tree", World: "low", Lines: []string{
		"Tau: A tree followed me home.",
		"Riva: Trees don't follow people, Tau.",
		"Tau: It was at the lighthouse when I looked round. Then it was at the ramp.",
		"Riva: Where is it now?",
		"Tau: Don't turn round, it's shy.",
	}, When: since("forest")},
	{Key: "fish", World: "low", Lines: []string{
		"Riva: Whelk lent us a blanket, it smells of fish.",
		"Tau: I like it.",
		"Riva: You said that about the wet boot, too.",
	}},
	{Key: "act3_ladder", World: "low", Lines: []string{
		"Riva: I fixed the ladder of the lighthouse.",
		"Tau: Was it broken?",
		"Riva: One rung looked a bit loose.",
	}},
	{Key: "act3_jersey", World: "low", Lines: []string{
		"Riva: Your jersey crackles when you laugh.",
		"Tau: Then I can read by the sparks. Tell me something funny.",
	}},
	{Key: "act3_gull", World: "low", Lines: []string{
		"Riva: A gull's been counting our cups.",
		"Tau: Is it any good at it?",
		"Riva: It got to three and took one.",
	}},
	{Key: "act3_boot", World: "low", Lines: []string{
		"Tau: The tide took my left boot again.",
		"Riva: It always brings it back by noon.",
		"Tau: Today it brought back two. They're both left ones, and one of them isn't mine.",
	}},
	{Key: "act3_eggs", World: "low", Lines: []string{"Ship: I am so warm that the stairs fry eggs.", "Riva: Two for me, please."}, When: until("frost")},
	{Key: "quarrel_soup", Lines: []string{"Riva: The soup is over there.", "Tau: Thank you, I can see it."}, Averse: true},
	{Key: "quarrel_cup", Lines: []string{"Riva: I put your blanket on your side.", "Tau: I put your cup on yours."}, Averse: true},
	{Key: "quarrel_door", Lines: []string{"Tau: Did you oil the door?", "Riva: Yes. It's very loud when nobody talks."}, Averse: true},
	{Key: "quarrel_weather", Lines: []string{"Ship: Shall I say something about the weather?", "Riva: No, thank you."}, Averse: true},
	{Key: "act4_cake", World: "case", Lines: []string{
		"Riva: The people in the queue saved us some cake.",
		"Tau: That's kind. They've been standing there since spring.",
		"Riva: So has the cake.",
	}, When: (*Profile).settled},
	{Key: "act4_fridge", World: "case", Lines: []string{"Tau: Who put a form in the fridge?", "Riva: I did. It says on it: Keep in a cool place."}, When: (*Profile).settled},
	{Key: "act4_nothing", World: "case", Lines: []string{"Riva: Move over, I also want to look at nothing."}, When: (*Profile).settled},
	{Key: "act4_days", World: "case", Lines: []string{
		"Tau: You made enough soup for a week.",
		"Riva: Then nobody has to cook tomorrow.",
		"Tau: Or on Thursday.",
		"Riva: Or on Thursday.",
	}, When: (*Profile).secretive},
	{Key: "act4_key", World: "case", Lines: []string{
		"Riva: Where do we keep the spare key?",
		"Tau: In the pot, as always. Why?",
		"Riva: I just wanted to make sure that you know.",
	}, When: (*Profile).secretive},
	{Key: "act4_quiet", World: "case", Lines: []string{
		"Ship: You are both very quiet tonight.",
		"Riva: I am counting the spoons.",
		"Ship: There are two.",
		"Riva: I know. I am counting them again.",
	}, When: (*Profile).secretive},
	{Key: "soup", Lines: []string{
		"Riva: I made soup, and it's mostly a success.",
		"Tau: What's the rest of it?",
		"Riva: The rest is stuck to the pot.",
	}, When: (*Profile).settled, Picture: "breakfast"},
	{Key: "any_bowl", Lines: []string{"Riva: There is a crack in your bowl.", "Tau: That is how I know it is mine."}, When: (*Profile).beforeFriday},
	{Key: "any_scarf", Lines: []string{"Riva: Your scarf is fraying at one end.", "Tau: So is yours, at the same end."}, When: (*Profile).settled},
	{Key: "any_wall", Lines: []string{
		"Riva: I used to have dinner with the wall.",
		"Tau: Was it a good listener?",
		"Riva: It hummed sometimes. That was you, on the other side.",
	}, When: (*Profile).settled},
	{Key: "any_crew", Lines: []string{
		"Ship: Good night, crew.",
		"Riva: Say that again, please.",
		"Ship: Good night, crew.",
	}, When: (*Profile).settled},
	{Key: "any_side", Lines: []string{"Ship: You two are sitting on the same side.", "Tau: The soup is on this side."}, When: (*Profile).settled},
	{Key: "any_loaf", Lines: []string{
		"Riva: You gave our bread away again.",
		"Tau: They asked so nicely.",
		"Riva: They said \"bread\".",
		"Tau: Yes, but they looked so hungry.",
	}, When: (*Profile).settled},
	{Key: "any_promise", Lines: []string{
		"Riva: What did you promise them this time?",
		"Tau: I wrote it down somewhere. It was either a bridge or a fridge.",
		"Riva: How big was the space they showed you?",
		"Tau: There was a river in it.",
		"Riva: Then I'd better find some planks.",
	}, When: (*Profile).settled},
	{Key: "any_looking", Lines: []string{"Tau: What are you repairing?", "Riva: Nothing yet, just looking."}, When: (*Profile).settled},
	{Key: "any_first", Lines: []string{
		"Riva: Tell me about your very first case.",
		"Tau: It rained. They handed me an umbrella and a sword, and I gave back the wrong one.",
		"Riva: And how did it end?",
		"Tau: I won it, and I forgot to ask why.",
	}, When: (*Profile).settled},
	{Key: "any_light", Lines: []string{
		"Ship: Somebody left the light on in the hall.",
		"Riva: It's for whoever gets up first.",
		"Tau: That's always you.",
		"Riva: Then it's for me.",
	}, When: (*Profile).settled},
	{Key: "any_quiet", Lines: []string{"Tau: It's quiet tonight.", "Riva: Yes, but it's a nice kind of quiet."}, When: (*Profile).settled},
	{Key: "any_dumpling", Lines: []string{"Tau: Do you want the last dumpling?", "Riva: I've already cut it in half."}, When: (*Profile).settled},
	{Key: "any_jar", Lines: []string{
		"Tau: Can your arm open this jar?",
		"Riva: It can, but you have to say please.",
		"Tau: Please open this jar.",
		"Riva: There you go.",
	}, When: (*Profile).settled},
	{Key: "any_socks", Lines: []string{"Tau: My socks weren't broken.", "Riva: One of them was about to be."}, When: (*Profile).settled},
	{Key: "any_crank", Lines: []string{
		"Tau: What's this brass crank for? It was in the drawer.",
		"Riva: I don't know any more. I've tried it on everything, even the soup.",
	}, When: (*Profile).puzzled},
	{Key: "any_six", Lines: []string{
		"Tau: You were up at six again.",
		"Riva: I always am. Something used to wake me, and I can't remember what.",
	}, When: (*Profile).puzzled},
	{Key: "any_kick", Lines: []string{
		"Ship: Somebody has kicked our stove.",
		"Tau: That was me. The Old Captain left me a note that says the stove needs a kick now and then.",
		"Riva: Did it help?",
		"Tau: No, but now my foot's warm.",
	}, When: func(p *Profile) bool { return p.settled() && p.beaten("storm") && !p.saw(spoonArrival) }},
	{Key: "any_knock", Lines: []string{
		"Riva: Did you ever knock on my wall, back then?",
		"Tau: No. I didn't know that anybody lived there.",
		"Riva: Then it must have been the pipe.",
	}, When: func(p *Profile) bool { return p.settled() && !p.saw(knockArrival) }}, // from then on she knows better
	{Key: "any_door", Lines: []string{
		"Tau: There's a tiny door at the top of the Timekeeper's clock.",
		"Riva: What's behind it?",
		"Tau: Nobody opened. But when I put my ear to it, I heard a very deep breath.",
	}, When: func(p *Profile) bool { return p.beforeFriday() && p.beaten("clockwork") }},
	{Key: "any_dishes", Lines: []string{
		"Tau: I'll do the dishes today.",
		"Riva: You said that on Tuesday. You did one cup, very well, and then someone rang and needed help with a goat.",
		"Tau: How is the goat?",
		"Riva: She sends her regards.",
	}, When: (*Profile).settled},
}, slices.Concat(shelfEvenings, yesterdayEvenings, postEvenings, houseEvenings, guffawEvenings, picnicEvenings, augustEvenings, roundsEvenings, bayEvenings)...)

// mornings say where the supplies come from.
var mornings = append([]lineOfDay{
	{Key: "morning_step", World: "green", Lines: []string{"Ship: Somebody put a basket on the step."}, When: (*Profile).alone},
	{Key: "morning_hopper", World: "green", Lines: []string{"Ship: The hoppers left something by the hatch."}},
	{Key: "morning_miller", World: "green", Lines: []string{"Ship: The Miller sent bread up with the wind."}},
	{Key: "morning_pancakes", World: "dusk", Lines: []string{"Harbour Master: Room service! We made too many pancakes."}},
	{Key: "morning_thieves", World: "dusk", Lines: []string{"Ship: The thieves put something in our pockets."}, When: since("shadow")},
	{Key: "morning_tide", World: "low", Lines: []string{"Whelk: The tide lifted this onto your deck."}},
	{Key: "morning_lawn", World: "low", Lines: []string{"Swimmer: I found this on the lawn! It's for you!"}},
	{Key: "morning_packed", Lines: []string{"Riva: I was up early. Breakfast's packed."}, When: (*Profile).settled},
	{Key: "morning_clock", Lines: []string{"Riva: I mended a clock, and they paid me in food."}, When: (*Profile).settled},
	{Key: "morning_thanks", Lines: []string{"Tau: Somebody I helped says thank you."}},
	{Key: "morning_cold", Lines: []string{"Ship: This was standing outside both of your doors."}, Averse: true},
}, slices.Concat(shelfMornings, yesterdayMornings, postMornings, houseMornings, guffawMornings, picnicMornings, augustMornings, roundsMornings, bayMornings)...)

// halfABlanket is what the two of them look like after lostInARow lost runs.
var halfABlanket = Slide{Key: "doze"}

// lightLeftOn are the evenings after she has left.
var lightLeftOn = Slide{Key: "homely", Lines: []string{"Ship: I left the light on for both of you."}}

// saidYes fits if that is what Tau has promised in twoLists.
func saidYes(to string) func(*Profile) bool {
	return func(p *Profile) bool { return p.saw(twoLists) && p.Answered(saidYesKey) == to }
}

// chatsAlone and chatsTogether are said during a trip, see chatter.go. Each is read in two
// seconds, so it is short.
var (
	chatsAlone = []chatter{
		{"Tau: I'm so sorry. Did that hurt?", "Ship: You are winning, Tau. You may stop asking."},
		{"Tau: Thank you, that was a lovely fight.", "Ship: Nobody ever thanks you back."},
		{"Tau: Good morning. May I come through?", "Ship: I think that is a no."},
		{"Tau: I've promised the last one a visit.", "Ship: That makes eleven visits this week."},
	}
	chatsTogether = []chatter{
		{"Tau: I told them they could visit us.", "Riva: Count to three, Tau."},
		{"Riva: Their buckle was loose, so I fixed it.", "Tau: During the fight?"},
		{"Tau: I'm so sorry. Did that hurt?", "Riva: Stop saying sorry to them."},
		{"Riva: Your pistol rattled. I've fixed it.", "Tau: When did you do that?"},
		{"Tau: They asked me to hold their hat.", "Riva: Give it back, Tau."},
		{"Riva: Something over there squeaks.", "Tau: Later, Riva. Please."},
		{"Tau: They were actually very nice.", "Riva: They bit you."},
		{"Riva: Did you just thank them?", "Tau: It was a very good punch."},
	}
)

// settled is when any of the usual evenings fits: she is on board, and nothing is on her mind.
func (p *Profile) settled() bool { return p.Duo() && (!p.has("sandwich") || p.Returned()) }

// beforeFriday is settled as long as the last minute of the seventh saga has not ended: the
// crack in the bowl and the little door in the clock are as they were.
func (p *Profile) beforeFriday() bool { return p.settled() && !p.beaten("rushhour") }

// puzzled is settled as long as she does not remember what the crank is from.
func (p *Profile) puzzled() bool { return p.settled() && !p.has(crankVisits[0].Key) }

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
		{Key: "rollout", Lines: []string{
			"The meadow is back, but it does not quite fit. It lies a bit crooked.",
			"Tau: It looks right to me.",
			"Hopper: The hill was over there.",
			"Tau: Would you like us to turn it?",
			"Hopper: No, leave it like this. Now we can see the mill.",
		}},
		{Key: "plan", Lines: []string{
			"Tau: On the plan it says that the champion of the Claimant is Another. That's you.",
			"Riva: Yes. You asked me why I didn't fight you that day.",
			"Riva: I was supposed to win this world for the Claimant. I had the letter in my pocket for a week.",
			"Riva: But when I stood in front of you, I couldn't do it, so I lowered my sword.",
			"Tau: For the hoppers?",
			"Riva: For the hoppers too.",
		}},
		{Key: "footprint", Lines: []string{
			"Inspector Stamp: This foot is not registered.",
			"Tau: It's very small.",
			"Inspector Stamp: Small feet have a small form.",
		}},
		{Key: "bunk", Lines: []string{
			"Riva: Why's there a hopper in my bunk?",
			"Tau: It asked, and I said yes.",
			"Riva: It's got my pillow. It's got both of my pillows.",
		}},
		{Key: "bunk", Lines: []string{
			"Tau: I like it when somebody asks me.",
			"Riva: I know. That's why everybody asks you.",
		}},
		{Key: "bunk", Lines: []string{"Who sleeps at the window?"}, Button: HeroName, Other: PartnerName, Asks: "window"},
	}},
	{Key: "tipped", After: "alley", Slides: []Slide{
		{Key: "bucket", Lines: []string{
			"All the red of Midnight is in this last bucket.",
			"Miss Beige: I could not look at it any more. But I could not throw it away either.",
		}, Button: "Tip it over"},
		{Key: "red", Lines: []string{
			"The red runs down the street, into the lanterns, up the signs and over her toes.",
			"Miss Beige: Oh my. I had forgotten how pretty it is.",
		}},
		{Key: "red", Lines: []string{
			"Tau: What's that note on the bucket?",
			"Riva: It says that a champion who won't fight has to pay.",
			"Tau: Pay what?",
			"Riva: That's all right. I can pay that.",
		}},
		{Key: "owners", Lines: []string{
			"Inspector Stamp: One piece of red cloth, worn. Does it have one owner or two?",
			"Tau: Two.",
		}},
		{Key: "owners", Lines: []string{
			"Inspector Stamp: There is no form for two.",
			"Riva: Then leave the field empty.",
			"Inspector Stamp: I have never left a field empty.",
		}},
		{Key: "mended", Lines: []string{
			"Tau: You mended the good chair.",
			"Riva: It looked like it might break one day.",
			"Tau: And the kettle. And my other boots. And the step I always trip over.",
			"Riva: You'll miss that step.",
		}},
	}},
	{Key: "sandwich", After: "office", Slides: []Slide{
		{Key: "sandwich", Lines: []string{
			"Riva: Look what I found behind the last cabinet. Is this what went missing?",
			"It is a sandwich, and it is very old.",
			"The Archivist: That's it! It was cheese. I accused eleven people of stealing it.",
			"The Archivist: All right, you may take paper out of here again.",
		}},
		{Key: "page", Lines: []string{
			"The pages go from 12 to 14. Page 13 was cut out very neatly.",
			"A turquoise thread hangs from the edge.",
		}},
		{Key: "stove", Lines: []string{
			"Tau: What was on page 13?",
			"Riva: Soup recipes, mostly.",
			"Tau: In a court file?",
			"Riva: It was a long case.",
		}},
		{Key: "stove", Lines: []string{"Tau: Can we cook one of them?", "Riva: I would like that very much."}},
	}},
}, depotVisits, augustVisits, roundsVisits, picnicVisits, guffawVisits, yesterdayVisits)

// The openings of the areas say who waits there, what they want and why there is a fight.
var (
	mayorOpening = Scene{Key: "mayor", Slides: []Slide{
		{Key: "mayor", Lines: []string{
			"Ship: My cloak is as dark as the night. It can make a whole ship invisible.",
			"Ship: The Night Mayor cuts it into pieces and rents them out. He calls them nights.",
			"Tau: Who pays for a night?",
			"Riva: Everybody here. It never gets dark in this town, so nobody can sleep.",
		}},
		{Key: "mayor", Lines: []string{
			"Night Mayor: Before the cloak fell down here, nobody in this town could sleep... and I was the worst.",
			"Night Mayor: Now they hang a piece over the window and start to snore in a minute... I love listening to that.",
			"Tau: But without the cloak the Baron will find our ship.",
			"Night Mayor: I see the problem... but I'm still not giving it back.",
		}},
	}}
	sixOpening = Scene{Key: "six", Tells: whomToShow.Key, Slides: slices.Concat([]Slide{
		{Key: "six", Lines: []string{
			"Ship: My projector can show any person you miss. It was meant for long flights.",
			"Ship: The Ringmaster has found it and switched it on. Now there are five of him.",
		}},
		{Key: "six", Lines: []string{
			"Ringmaster: Ladies! Gentlemen! And the two at the back! Which of us five is the real me?",
			"Riva: Don't you know?",
			"Ringmaster: I did on Tuesday! Then we changed places for a joke! It was such a good joke!",
			"Ringmaster: The projector stays on until we know which of us is real!",
		}},
	}, whomToShow.Slides)}
	ariaOpening = Scene{Key: "aria", Slides: []Slide{
		{Key: "aria", Lines: []string{
			"Ship: I should explain why I sound like this. It is my spare voice. The real one fell into the opera.",
			"Ship: The Diva sings with it every evening. I am told that people cry in the right places.",
		}},
		{Key: "aria", Lines: []string{
			"The Diva: I had a voice of my own once, darling.",
			"The Diva: Then one of my neighbours wanted it quiet after ten, and we went to court.",
			"The Diva: You fought for us in Case 212, and you lost.",
			"Tau: I remember the mask. I never asked what the case was about.",
			"The Diva: It was about me.",
		}},
		{Key: "aria", Lines: []string{
			"The Diva: My own voice has been forbidden since. If I sing one note after ten, they close the house.",
			"The Diva: So I sing with a borrowed one, darling. Nobody has forbidden that.",
		}},
	}}
)

var (
	squareOpening = Scene{Key: "suitcases", Slides: []Slide{
		{Key: "suitcases", Lines: []string{
			"Hopper: Good morning. We're all packed, we just need the grass.",
			"Tau: Where are you going?",
			"Hopper: They didn't say. They said it would be the same meadow, only somewhere else.",
			"Riva: They've cut a square out of it, with a ruler.",
		}},
	}}
	alleyOpening = Scene{Key: "grey", Slides: []Slide{
		{Key: "grey", Lines: []string{
			"Riva: They took all the red out of Midnight, even out of the signs and the lanterns.",
			"Patchwork: I had eleven red hearts sewn on, one for every winter. Now they're grey and look like potatoes.",
			"Tau: They're very nice potatoes.",
			"Patchwork: Thank you, but I want my hearts back.",
		}},
	}}
	officeOpening = Scene{Key: "thirteen", Slides: []Slide{
		{Key: "thirteen", Lines: []string{
			"The Timekeeper: It is 9:15. My tower has twelve floors, and then the roof.",
			"Tau: There's light on the thirteenth.",
			"The Timekeeper: I have climbed these stairs for forty years. There is no floor thirteen.",
			"Riva: Well, somebody has rented it.",
		}},
	}}
)

// caseArrival is the flight home.
var caseArrival = Scene{Key: "case", Slides: []Slide{
	{Key: "home", Lines: []string{
		"Ship: Welcome home. Case 400 decides who owns the Green World.",
		"Tau: Doesn't it belong to the people who live there?",
		"Ship: Most people think so. The Claimant does not, and he has already sent his bailiffs.",
	}},
	{Key: "home", Lines: []string{"Ship: This meadow was bigger when we left."}},
	{Key: "inspector", Lines: []string{
		"Inspector Stamp: The winner owns the Green World. That includes trees, mill, and wind.",
		"Riva: Nobody's won yet.",
		"Inspector Stamp: Correct. We have started packing early to save time.",
	}},
	{Key: "number", Lines: []string{
		"Inspector Stamp: You are number 400.",
		"The board says that number 397 is next.",
		"Tau: That's not so bad.",
		"Inspector Stamp: Number 396 was called last spring.",
	}},
	{Key: "number", Lines: []string{
		"Tau: How do I get to the front?",
		"Riva: We take back the meadow, the red and the file. They can't start without them, so they'll call us.",
	}},
	{Key: "suit", Lines: []string{
		"Riva: You wear a suit in court.",
		"Tau: I haven't got one.",
		"Riva: The doorman in Midnight has one. He's a lot wider than you, but I can take it in.",
	}},
}}

// lullaby comes before the first fight in the sleeping opera, twoBowls after it is won.
var (
	lullaby = Scene{Key: "lullaby", Slides: []Slide{
		{Key: "asleep", Lines: []string{
			"Madame Hush has not slept for years.",
			"At first she thought it was the noise. So she stole the bells, the gulls and the creak of the stairs.",
			"But even when the whole town was quiet, she still could not sleep.",
		}},
		{Key: "asleep", Lines: []string{
			"Now she is singing the whole town to sleep. She hopes that it will make her sleepy too.",
			"Riva: If she doesn't stop, they'll never wake up again.",
		}},
		{Key: "moth", Lines: []string{
			"Madame Hush: After ten o'clock every sound belongs to me, dear. That is the law.",
			"Tau: That law's my fault. I lost Case 212.",
			"Madame Hush: So it was you. I sent you a thank-you card, dear.",
		}},
		{Key: "moth", Lines: []string{
			"Tau: I lost that case, so I'll put it right.",
			"Riva: She'll try to sing you to sleep as well.",
			"Tau: Then what do I do?",
			"Riva: Make a lot of noise, like you do in the kitchen every morning. Wake them all up.",
		}},
	}}
	twoBowls = Scene{Key: "bowls", Tells: nextDoor.Key, Slides: slices.Concat([]Slide{
		{Key: "snore", Lines: []string{
			"Riva: She's asleep, and all the jars are open. What was that bang?",
			"Tau: That was my sneeze. It's back.",
			"Harbour Master: Bless you. And listen to her, she snores louder than my bell.",
		}},
		{Key: "snore", Lines: []string{
			"Tau: Nobody can forbid you to sing any more.",
			"The Diva: Then I will sing, darling, in my own voice.",
			"Her voice is a little rusty, but nobody goes home before two in the morning.",
		}},
		{Key: "receipt", Lines: []string{
			"Riva: Look what was under her pillow. She sold her sleep at an auction, years ago.",
			"Tau: Who buys somebody's sleep?",
			"The receipt says: Buyer: Bidder 1.",
		}},
		{Key: "receipt", Lines: []string{
			"Riva: Bidder 1 calls himself the Claimant.",
			"Tau: You know him?",
			"Riva: I've never met him. But he started most of our cases, and he always sent me a letter.",
		}},
		{Key: "notes", Lines: []string{
			"Harbour Master: Your room's on the third floor, as always. Am I allowed to know you now?",
			"Riva: I rented this room after each case. I couldn't sleep on board on those evenings.",
			"Tau: There are notes all over the wall.",
			"Riva: I kept one for every case we fought. You're in all of them.",
		}},
	}, nextDoor.Slides, []Slide{
		{Key: "hull", Lines: []string{
			"Riva: I got the name for my mask from this old sign. The rest of it had fallen off.",
			"Tau: It belongs on our ship.",
			"Riva: Our ship.",
			"Tau: Well, yes. Did I say it wrong?",
		}},
		{Key: "second", Lines: []string{"Ship: Case 400 is still open, and it needs you both.", "Ship: The last four parts are on Low Tide."}},
		{Key: "second", Lines: []string{
			"Riva: You won Case 288 there.",
			"Tau: I did? Then they'll be pleased to see me.",
			"Riva: Tau.",
			"Tau: Then why do you look so worried?",
		}},
	})}
)

// lowArrival is the first flight to Low Tide.
var lowArrival = Scene{Key: "low", Slides: []Slide{
	{Key: "seabed", Lines: []string{
		"Ship: My last four parts fell on Low Tide.",
		"Tau: That's a lot of sand.",
		"Ship: There should be a sea here. I have turned the map round twice, and it is still blue.",
	}},
	{Key: "lighthouse", Lines: []string{
		"Whelk: I'm Whelk, I take the bets here. We used to have a sea, and we lost it in a court case.",
		"Whelk: Now we only get a bit of water twice a day. It lifts our nine boats and puts them down again.",
		"Tau: I'm so sorry. Who took it?",
		"Whelk: Ask me again when we know each other better.",
	}},
	{Key: "helmet", Lines: []string{
		"Whelk: Our champion wore this helmet in Case 288. It's brass, and the water always got in on the left.",
		"Tau: It must have been hard to fight in.",
		"Riva: It was. I mean, it looks like it. I have no idea whose helmet that is.",
	}},
	{Key: "headscarf", Lines: []string{
		"Riva: Hold still. It's polite to wear a hat here.",
		"Tau: But this is a headscarf.",
		"Riva: It's on your head, so it counts as a hat.",
		"Whelk: Take this jersey too. I bet three to one that you'll need it.",
	}},
	{Key: "soup", Lines: []string{
		"Whelk: Keep an eye on your soup. The Admiral takes anything that's wet.",
		"Admiral Puddle: Crew, secure that soup.",
		"Tau: Careful, it's hot. Shall I carry it for you?",
		"Riva: Tau, he's stealing it.",
		"Admiral Puddle: I am confiscating it. You will get a receipt.",
	}},
}}

// bathMeeting comes before the first fight in the tub, bathEnding after it is won.
var (
	bathMeeting = Scene{Key: "bath", Slides: []Slide{
		{Key: "tub", Lines: []string{
			"Everybody in town has come with a bucket.",
			"Whelk: Everything that's left of our sea is in that bathtub, and the Admiral won't share it.",
		}},
		{Key: "tub", Lines: []string{
			"Admiral Puddle: You won our sea in Case 288.",
			"Admiral Puddle: I was standing in the third row, up to my knees in water. Then you won, and the water was gone.",
			"Admiral Puddle: So I went out every day and collected the puddles with this spoon. This is all I found.",
			"Tau: So you saved the last of it.",
			"Admiral Puddle: Yes, and nobody is going to take it away from me.",
		}},
		{Key: "tub", Lines: []string{
			"Riva: But it's drying up in there, a bit more every day. In a proper harbour it could grow with the tide.",
			"Riva: He can't even hear me, the taps are too loud.",
			"Tau: I took your sea, so I'll bring it back.",
			"Admiral Puddle: Crew, man the taps!",
		}},
	}}
	bathEnding = Scene{Key: "basin", Slides: []Slide{
		{Key: "tub", Lines: []string{
			"Everybody in the crowd holds up a slip of paper.",
			"Riva: Those are all receipts. \"Puddle, one, muddy.\" He wrote one for every drop he took.",
			"Admiral Puddle: Of course. With a receipt you can ask for your water back.",
			"Whelk: And you never told us that?",
			"Admiral Puddle: Nobody ever asked. You all just shouted.",
			"Tau: May we have the sea back, please? You can keep the soup.",
		}},
		{Key: "plug", Lines: []string{
			"Admiral Puddle: Crew, there is less water in here every time I look.",
			"Tau: Then let everybody help you look after it.",
			"Swimmer: Basin 41's deep! Put it in there, and we'll all guard it! I'll guard it from the inside!",
		}},
		{Key: "plug", Lines: []string{"Admiral Puddle: And who keeps watch at night, crew?"}, Button: "Hold out a cup"},
		{Key: "swim", Lines: []string{"The plug goes pop.", "Swimmer: It's so much wetter than the lawn!"}},
		{Key: "swim", Lines: []string{
			"Everybody takes off their hats.",
			"Choir Leader: You took a whole sea, and you brought back a bathtub full. I am still cross with you.",
			"Tau: I understand that.",
			"Choir Leader: Good. Now pass me a towel, please.",
		}},
		{Key: "jetty", Lines: []string{"Whelk: I knew on day one who you were.", "Tau: Why didn't you say so?"}},
		{Key: "jetty", Lines: []string{
			"Whelk: Because I'd bet on you in Case 288. You won, I got thirty coins, and our town lost its sea.",
			"Tau: Do the others know that?",
			"Whelk: No. I wanted to shout at you, but then I'd have had to tell them about my bet.",
		}},
		{Key: "lamp", Lines: []string{
			"Old Captain: You always hummed before the gong.",
			"Whelk: And you bowed before every fight.",
			"Tau: Did I? Every time?",
			"Whelk: Once you bowed for a whole minute, and nobody liked to interrupt.",
		}},
		{Key: "turtle", Lines: []string{"The hill in basin 7 is a turtle, and she is awake."}},
		{Key: "whole", Lines: []string{
			"Ship: All thirteen parts are back.",
			"Riva: What's that noise?",
			"Ship: The ring has switched itself on. I did not touch it.",
		}},
		{Key: "notice3"},
		{Key: "whole", Lines: []string{
			"Riva: Case 400 is about the Green World.",
			"Tau: My meadow? The hoppers live there.",
			"Riva: If nobody turns up, the Claimant gets all of it, hoppers included.",
		}},
		{Key: "swimmer", Lines: []string{"Swimmer: I can do your handshake! I did it with a rock! My knuckles hurt!"}},
		{Key: "whole", Lines: []string{"Tau: Then we go home."}},
	}}
)

// caseMeeting is the evening and the morning before the fight for the Green World, verdict
// what comes after it.
var (
	caseMeeting = Scene{Key: "sewing", Slides: []Slide{
		{Key: "sewing", Lines: []string{
			"Tau: You could sew that tomorrow.",
			"Riva: I would like to finish it tonight.",
			"Tau: It's only a coat. It'll still be a coat in the morning.",
			"Riva: Just hold the lamp a bit lower, please.",
		}},
		{Key: "gloves", Lines: []string{
			"Riva: Take my gloves. You'll need them in there.",
			"Tau: You said they were always yours.",
			"Riva: They are. Bring them back.",
		}},
		{Key: "fists"},
		{Key: "gong400", Lines: []string{
			"Ship: Case 400, two sides and one champion each.",
			"Ship: I am not supposed to take sides. But I have parked a little closer to yours.",
		}},
	}}
	verdict = Scene{Key: "verdict", Slides: []Slide{
		{Key: "won400", Lines: []string{
			"Inspector Stamp: The Green World owns itself again. This has never happened, there is no stamp for it.",
			"Hopper: Can we unpack?",
			"Tau: Yes. Unpack everything.",
		}},
		{Key: "sign", Lines: []string{"Inspector Stamp: Please sign here, here and here."}, Button: "Sign", Other: "Read it first",
			Reply: []string{"The last line is tiny and mentions a fee.", "Riva: Just sign, the soup's getting cold."}},
		{Key: "fee", Lines: []string{
			"Inspector Stamp: The fee must be paid now. The fee is the champion who did not fight.",
			"Tau: I don't understand. Who didn't fight?",
			"Inspector Stamp: Somebody should have read that to you.",
		}},
		{Key: "torn", Lines: []string{"Tau: You knew that.", "Riva: The soup is on the stove."}},
		{Key: "gap", Stands: 2 * time.Second},
		{Key: "served", Stands: 2 * time.Second},
		{Key: "notice4"},
		{Key: "button", Lines: []string{
			"Baron Magpie: Well, I only came for the chairs.",
			"Baron Magpie: I know where Bidder 1 keeps his things.",
			"Tau: What do you want for that?",
		}},
		{Key: "button", Lines: []string{
			"Baron Magpie: Nothing. I have tried to think of a price all evening, and I cannot think of one.",
			"Baron Magpie: I am as surprised as you are.",
		}},
		{Key: "light", After: "window", Stands: 2 * time.Second},
	}}
)

// firstAnswers are what counts for those who never saw a question, by its key.
var firstAnswers = map[string]string{"window": "riva", senderKey: "somebody", keptKey: "the mitten", minuteTwiceKey: "the landing"}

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
}

// duskArrival is the first flight to Long Dusk.
var duskArrival = Scene{Key: "dusk", Slides: []Slide{
	{Key: "evening", Lines: []string{
		"Ship: Three of my parts fell on Long Dusk.",
		"Tau: Is it late there? I'm not very good after ten.",
		"Ship: It is always evening there, and never night.",
		"Ship: The people here are always a little tired.",
	}},
	{Key: "breakfast", Lines: []string{
		"Tau: You fight like all my opponents before you.",
		"Riva: What a coincidence. More soup?",
	}},
	{Key: "breakfast", Lines: []string{
		"Tau: May I ask you something? What happens to a world that loses a case?",
		"Riva: It loses what the case was about.",
		"Tau: And if it was about something big?",
		"Riva: Then it's gone. Eat, your soup's getting cold.",
	}},
	{Key: "harbour", Lines: []string{
		"Harbour Master: Back already? Same room as always, third floor, two towels?",
		"Riva: I've never seen this woman before.",
		"Harbour Master: Of course not. Breakfast's at seven.",
		"Tau: She seems to know you.",
		"Riva: I've got one of those faces.",
	}},
	{Key: "bell", Lines: []string{
		"Harbour Master: Look at my bell. It swings beautifully, and it doesn't make a sound.",
		"Harbour Master: There's a thief about, and for once nobody's stealing towels.",
		"Harbour Master: First the seagulls went silent. Then the stairs stopped creaking.",
		"Tau: A thief who steals sounds?",
		"Harbour Master: Yes, and I want mine back. Without the bell nobody finds my hotel.",
	}},
	{Key: "sneeze", Lines: []string{
		"Madame Hush: Bless you, dear. That was a lovely big sneeze. May I have it, please?",
		"Tau: My sneeze? Of course, help yourself.",
		"She closes the lid of a jar, and Tau's next sneeze makes no sound at all.",
		"Riva: Tau, that was the thief.",
		"Tau: But she said please.",
	}},
}}

// meeting comes before the first fight on the roof, ending after it is won. What is
// written on the notice is part of its picture.
var (
	meeting = Scene{Key: "magpie", Slides: []Slide{
		{Key: "chairs", Lines: []string{
			"Baron Magpie: Good evening. Please take a chair and keep your beaks off the goods.",
			"Baron Magpie: Tonight I am selling your ship. Its pilot has repaired it for me, free of charge.",
			"Tau: It isn't yours.",
		}},
		{Key: "chairs", Lines: []string{
			"Baron Magpie: Whatever falls from the sky is for sale, my friend, and this fell in thirteen pieces.",
			"Ship: I would like to say that I landed.",
		}},
		{Key: "friend", Lines: []string{
			"Baron Magpie: And here is Lot 13, your opponent from Case 400. The mask is included.",
			"Another: Hello, I sleep in the other bunk.",
			"Tau: The other bunk? Then the second bowl was yours.",
			"Another: Yes. I always washed it up, too.",
		}},
		{Key: "friend", Lines: []string{
			"Tau: Did he hurt you?",
			"Another: He stepped on my foot, but he did say sorry.",
			"Tau: Stay there, I will come and get you.",
		}},
		{Key: "scarf", Lines: []string{
			"Baron Magpie: Now, the scarf around your neck. Do I hear a price?",
			"Tau: Not for sale.",
			"Baron Magpie: So neither the ship nor the champion nor the scarf is for sale. You are ruining my evening.",
			"Tau: Then we settle it as always. If I win, you let them both go.",
		}},
	}}
	ending = Scene{Key: "ending", Tells: unmasking.Key, Slides: slices.Concat([]Slide{
		{Key: "escape", Lines: []string{
			"Baron Magpie: Going, going, gone. One ship and one champion, to the gentleman who paid nothing.",
			"Baron Magpie: I can wait, my friend. Everybody names a price, sooner or later.",
		}},
	}, unmasking.Slides, []Slide{
		{Key: "bowl", Lines: []string{
			"Tau: So why did my ship come apart?",
			"Riva: That was me. He can only sell a ship that flies.",
			"Tau: You could've told me.",
			"Riva: I wanted to. Then the gong went, and it was a bit loud.",
		}},
		{Key: "bowl", Lines: []string{
			"Riva: I dropped each part where somebody needed it. The dead got beds, and the cold ones got a fire.",
			"Tau: And the soup, all this time?",
			"Riva: I always cooked for two, you never asked.",
			"Tau: Is there any left?",
		}},
		{Key: "takeoff", Lines: []string{
			"Ship: I can fly, if nobody leans on the left side. Seven parts are still missing.",
			"Tau: And Case 400?",
			"Ship: It has no winner, so it is not over.",
			"Tau: Why didn't you fight me that day?",
			"Riva: I'll tell you, but not tonight. First I'll get my bowl.",
		}}, {Key: "notice"},
	})}
	// unmasking is a part of the ending. Whoever had seen that before it was new sees it
	// alone, before the first fight of the two.
	unmasking = Scene{Key: "mask", Slides: []Slide{
		{Key: "mask", Lines: []string{
			"Tau: You have half of my scarf.",
			"Another: You have half of mine.",
			"Tau: I always thought mine was just a bit short.",
		}},
		{Key: "mask", Lines: []string{
			"Another: Time to take this thing off, it itches.",
			"Another: I am Riva, and you are Tau.",
			"Tau: I never told you that.",
			"Riva: You talk in your sleep.",
		}},
	}}
	partners = Scene{Key: "duo", Tells: firstShake.Key, Slides: slices.Concat([]Slide{
		{Key: "duo", Lines: []string{
			"Riva: You have to fight alone in a case, but this isn't one. I'm coming along.",
			"Tau: I'd like that very much.",
			"Riva: And I'll have the gloves and the armor back, please. They were always mine.",
			"Tau: I did wonder why they pinched.",
		}},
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
	jab("hush_slipper", "Slipper", "#C8B4F0", "#FFFFFF", 600, 9),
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
var puddle = EnemyKind{ID: "puddle", Name: "Admiral Puddle", HP: 200, Power: 56, Pause: 500 * time.Millisecond, own: puddleSkills}

// puddleSkills are what a very small admiral throws out of a very large tub.
var puddleSkills = []*Skill{
	jab("puddle_duck", "Rubber Duck", "#FFD84A", "#FFF6C8", 700, 7),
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
var inspector = EnemyKind{ID: "inspector", Name: "Inspector Stamp", HP: 180, Power: 57, Pause: 500 * time.Millisecond, own: stampSkills,
	stamps: stampPlan{rules: []Rule{SmallSteps, NoRepeats, PleaseWait}, lasts: 8 * time.Second, rest: 3 * time.Second}}

// stampSkills are what somebody does who fights strictly by the book.
var stampSkills = []*Skill{
	jab("stamp_tick", "Tick", "#C8D0F0", "#FFFFFF", 700, 8),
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
// open by its rank, not by the road. The map is seen from a slant: art/map_tilt.py says
// where a point of the flat one lies.
var greenSpots = []Spot{
	{Key: shipSpot, Name: "Tiebreaker", At: Point{61, 324}},
	{Key: "basic", At: Point{168, 337}},
	{Key: "millstead", Name: "Millstead", After: "basic", At: Point{284, 320}, Lines: []string{"Miller: The mill turns without any wind."}, News: []Hearsay{
		{"fire", []string{"Miller: That bird bought my Tuesday. Now I've only got six days a week."}},
		{"clockwork", []string{"Miller: My clock's been right since you went to that tower."}},
		{"shadow", []string{"Miller: You smell of warm milk. It makes me sleepy."}},
		{"illusion", []string{"Miller: Did you bring me candy floss from the fair?"}},
		{"mesmer", []string{"Miller: I heard singing last night, and the mill turned slower."}},
		{"hush", []string{"Miller: I slept so long that my soup got cold."}},
		{"forest", []string{"Miller: You have leaves in your headscarf."}},
		{"earth", []string{"Miller: I heard the Quarry King took an evening off. Lucky him."}},
		{"frost", []string{"Miller: Shut the door, please. Now I'm awake."}},
		{"storm", []string{"Miller: The wind smells of salt this morning."}},
		{"bath", []string{"Miller: They say a whole town took off its hats."}},
		{"parcel", []string{"Miller: There are two moons now, and still only one mill."}},
		{"mail", []string{"Miller: I woke up, and there was snow on my flour."}},
		{"freight", []string{"Miller: Even the water in my well is salty today."}},
		{"drawer", []string{"Miller: Two bowls of soup, as always?"}},
		{"noses", []string{"Miller: Somebody ordered forty carrots, and he hasn't even got a horse."}},
		{"crystal", []string{"Miller: I said hello, and the hill said hello back."}},
		{"dawn", []string{"Miller: I waved when you flew over, and then I dozed off."}},
		{"dawn", []string{"Miller: Was it Tuesday again? I slept right through it."}},
	}},
	{Key: "bottle", Name: "Bottle", At: Point{348, 326}, Stop: &Stop{
		Before: "fire", At: Point{374, 341}, Touch: Point{360, 333}, Supplies: 2,
		Hint: "Something glitters by the road",
		Text: "The note inside invites you to an auction at sunrise.",
	}},
	{Key: "fire", At: Point{440, 333}},
	{Key: "mould", Name: "Old mould", At: Point{372, 253}, Stop: &Stop{
		Before: "wild", At: Point{394, 244}, Touch: Point{383, 257}, Gold: 20,
		Hint: "Somebody stands by the road",
		Text: "A cake tin as tall as you, with a scarf.",
	}},
	{Key: "wild", At: Point{307, 224}, Way: []Point{{405, 274}}},
	{Key: "hopper", Name: "Tiny hopper", At: Point{239, 214}, Stop: &Stop{
		Before: "wild", At: Point{216, 224}, Touch: Point{231, 239}, Supplies: 1,
		Hint: "Something small sits there",
		Text: "It is always here before you.",
	}},
	{Key: "highbough", Name: "Highbough", At: Point{182, 163}, Way: []Point{{231, 211}}, After: "basic", Market: true,
		Lines: []string{"Lookout: If you see lights ahead at night, that's Midnight."},
		News: []Hearsay{
			{"basic", []string{"Trader: I'd have sold that door in the meadow."}},
			{"basic", []string{"Trader: A fat bird put a price on my ladder. What a cheek!"}},
			{"fire", []string{"Smith: Is Foundry Mother still humming?"}},
			{"wild", []string{"Lookout: The jungle was so loud all night that I couldn't sleep."}},
			{"ritual", []string{"Trader: I sold the dead some pillows, at full price."}},
			{"ritual", []string{"Lookout: There's a big bird on the tower roof, measuring it."}},
			{"clockwork", []string{"Lookout: The clocks in Midnight are working again."}},
			{"neon", []string{"Lookout: The lights in Midnight are going out. It's morning there."}},
			{allParts("green"), []string{"Lookout: There are chairs on the tower roof, and I don't know why."}},
			{"shadow", []string{"Lookout: One of my stars looks very sleepy tonight."}},
			{"illusion", []string{"Smith: Some clown at that fair melts sand better than I do."}},
			{"mesmer", []string{"Trader: I bought a song today, and I paid a fair price for it."}},
			{"hush", []string{"Lookout: I think I can hear the third star snoring."}},
			{"forest", []string{"Lookout: I can see a forest where my map says sea."}},
			{"earth", []string{"Smith: They dug forty-one harbours without a single nail."}},
			{"frost", []string{"Trader: I bought some ice, but it keeps getting smaller."}},
			{"storm", []string{"Lookout: I can hear waves, and I live on a hill."}},
			{"bath", []string{"Trader: I sold a bucket to a crab today."}},
			{"parcel", []string{"Lookout: There are two moons again. I need more paper."}},
			{"mail", []string{"Smith: Baby can count to two now."}},
			{"freight", []string{"Trader: Low Tide has a sea again, so it needs a new name. I've got some for sale."}},
			{"drawer", []string{"Smith: Baby shook my hand, twice."}},
			{"drawer", []string{"Lookout: Not a single ring lit up last night."}},
			{"doors", []string{"Trader: A snow shovel came in today and bought a snow shovel."}},
			{"july", []string{"Smith: Baby's got a whistle. Please help."}},
			{"thaw", []string{"Lookout: There's a green dot on the white star now."}},
			{"kitchen", []string{"Smith: I've never met an oven with feelings before."}},
			{"shore", []string{"Lookout: One star has a colour that I've never seen before."}},
			{"skies", []string{"Trader: I sold a tin of Almost, and it was nearly full."}},
			{"picnic", []string{"Miller: A king dropped by, and he didn't want anything."}},
			{"jokes", []string{"Smith: Baby laughs at my hat."}},
			{"house", []string{"Lookout: I can see a kitchen up there, and the light's on."}},
			{"waiting", []string{"Trader: I thought that parcel was for me, too."}},
			{"closing", []string{"Lookout: There's a lantern out at sea, going up and down."}},
			{"shelf", []string{"Trader: I've sold every towel, so now I dry myself with the curtains."}},
			{"dawn", []string{"Lookout: I saw your ship fly past the moon. That looked nice."}},
			{"dawn", []string{"Smith: Baby waved at your ship."}},
			{"dawn", []string{"Trader: Bring me something rare, I pay well."}},
		}},
	{Key: "stone", Name: "Old stone", At: Point{251, 140}, Stop: &Stop{
		Before: "ritual", At: Point{273, 122}, Touch: Point{258, 140}, Gold: 40,
		Hint:  "There is a picture on the stone",
		Text:  "There used to be two moons, until a bird sold one.",
		Later: "Ghoul: That's his bench. Nobody else sits on it, even now.", When: since("picnic"),
	}},
	{Key: "ritual", At: Point{334, 127}},
	{Key: "wall", Name: "Painted wall", At: Point{402, 153}, Stop: &Stop{
		Before: "clockwork", At: Point{420, 143}, Touch: Point{441, 119}, Supplies: 3,
		Hint: "The paint is still wet",
		Text: "Sold by a bird: a bridge, a song and all Tuesdays.",
	}},
	{Key: "neon", At: Point{459, 195}, Way: []Point{{402, 153}}},
	{Key: "clockwork", At: Point{537, 204}},
	{Key: "dawn", At: Point{541, 112}},
}

// greenPaths lead around the areas that may be shut: to the village from the meadow,
// and to Midnight Tower, which opens before Neon Alley. art/map.py paints them.
var greenPaths = []Path{
	{From: "basic", To: "highbough", Way: []Point{{150, 278}, {145, 222}, {160, 190}}},
	{From: "fire", To: "clockwork", Way: []Point{{495, 290}, {540, 251}}},
}

// duskSpots are the spots of Long Dusk, seen from a slant like greenSpots. The road starts at the harbour, and the wind blows
// from the ice on the right to the desert on the left.
var duskSpots = []Spot{
	{Key: "harbour", Name: "Tiebreaker", At: Point{85, 329}},
	{Key: "eventide", Name: "Eventide", At: Point{206, 304}, Host: true, Lines: []string{"Harbour Master: The Mayor's rented out all the nights."}, News: []Hearsay{
		{"shadow", []string{"Harbour Master: Ask at the fair, they saw the thief."}},
		{"illusion", []string{"Harbour Master: The thief's living at the opera."}},
		{"mesmer", []string{"Harbour Master: Everybody at the opera is fast asleep."}},
		{"hush", []string{"Harbour Master: Do you hear that? My bell's back."}},
		{"hush", []string{"Ringmaster: Only one of me came to work today!"}},
		{"hush", []string{"Usher: I liked it better before, to be honest."}},
		{"square", []string{"Night Mayor: Nobody measures an evening here."}},
		{"alley", []string{"Ringmaster: I'd have paid to see her tail!"}},
		{"office", []string{"Night Mayor: I slept in the letter S... it's so comfortable."}},
		{"parcel", []string{"Night Mayor: The other moon says hello to ours."}},
		{"mail", []string{"Ringmaster: She smiled! At my tent!"}},
		{"jokes", []string{"The Diva: They laugh in the right places, darling."}},
		{"freight", []string{"Night Mayor: A wave came for us... how restful."}},
		{"drawer", []string{"Harbour Master: Do you want your usual room, or do you live on the ship now?"}},
		{"doors", []string{"Harbour Master: You left snow on my stairs."}},
		{"noses", []string{"Ringmaster: My clowns demand real noses!"}},
		{"july", []string{"Night Mayor: We had a whole July in one night... I was awake for it."}},
		{"thaw", []string{"Harbour Master: The guest in room 3 got a tan last night."}},
		{"skies", []string{"Night Mayor: I always said that stripe was Almost."}},
		{"jokes", []string{"Ringmaster: A clown wrote to me! I laughed!"}},
		{"lane", []string{"Harbour Master: Our Mayor checked in at seven."}},
	}},
	{Key: "pillow", Name: "Roof pillow", At: Point{284, 261}, Stop: &Stop{
		Before: "shadow", At: Point{307, 274}, Touch: Point{291, 267}, Gold: 60,
		Hint: "Somebody left a pillow up here",
		Text: "Thank you for being quiet. H.",
	}},
	{Key: "shadow", At: Point{359, 216}, Way: []Point{{284, 261}}},
	{Key: "chimney", Name: "Chimney", At: Point{302, 173}, Stop: &Stop{
		Before: "shadow", At: Point{320, 158}, Touch: Point{302, 169}, Supplies: 3,
		Hint: "Something is odd about it",
		Text: "Somebody has painted a shadow on this chimney.",
	}},
	{Key: "illusion", At: Point{186, 161}, Way: []Point{{302, 173}}},
	{Key: "gondola", Name: "Big wheel", At: Point{268, 117}, Stop: &Stop{
		Before: "illusion", At: Point{282, 103}, Touch: Point{270, 111}, Gold: 80,
		Hint: "The wheel turns without a sound",
		Text: "Children: We're laughing, but nobody can hear it.",
	}},
	{Key: "mesmer", At: Point{431, 143}, Way: []Point{{268, 117}, {348, 114}}},
	{Key: "jar", Name: "Jar", At: Point{483, 168}, Stop: &Stop{
		Before: "hush", At: Point{468, 156}, Touch: Point{483, 164}, Gold: 100,
		Hint: "Something small moves in it",
		Text: "On the jar: Doorbell, small.",
	}},
	{Key: "hush", At: Point{507, 200}, Way: []Point{{483, 168}}},
}

// lowSpots are the spots of Low Tide, seen from a slant like greenSpots, where a sea used to be. The road starts at the
// lighthouse on the old shore and ends at the lowest point.
var lowSpots = []Spot{
	{Key: "lowshore", Name: "Tiebreaker", At: Point{99, 185}},
	{Key: "drydock", Name: "Drydock", At: Point{189, 204}, Host: true, Lines: []string{"Whelk: Five to one that all nine boats still float at high tide."}, News: []Hearsay{
		{"forest", []string{"Whelk: There's a forest now where I learned to swim."}},
		{"earth", []string{"Whelk: We dug forty-one harbours for nine boats."}},
		{"earth", []string{"Swimmer: That hill was further left yesterday!"}},
		{"frost", []string{"Whelk: I take bets on the spoons now. The Admiral isn't allowed to play."}},
		{"storm", []string{"Whelk: The Timekeeper in Midnight has ordered a boat from us. Somebody should tell him about the sea."}},
		{"bath", []string{"Swimmer: It's so much wetter than the lawn!"}},
		{"square", []string{"Swimmer: Is it still a lawn if it's rolled up?"}},
		{"alley", []string{"Whelk: Our lamp was red for a whole minute."}},
		{"office", []string{"Quarry King: I'd be upset about a sandwich too."}},
		{"parcel", []string{"Whelk: The tide pulls twice as hard tonight."}},
		{"mail", []string{"Swimmer: I dreamed the lawn was wet! It wasn't!"}},
		{"freight", []string{"Quarry King: I wrote the date very neatly."}},
		{"freight", []string{"Lake Queen: The sea is back, so I can finally sail again."}},
		{"freight", []string{"Old Stag: On Sundays I am a ship again."}},
		{"drawer", []string{"Swimmer: I swam to the edge and back! Twice!"}},
		{"doors", []string{"Whelk: Half my lamp wears a white hat."}},
		{"noses", []string{"Swimmer: I tried a carrot, it doesn't float!"}},
		{"july", []string{"Quarry King: He guards ice, I respect that."}},
		{"thaw", []string{"Whelk: They invited us for a swim in August."}},
		{"noon", []string{"Whelk: Our King asked me for a bucket."}},
	}},
	{Key: "board", Name: "Notice board", At: Point{244, 192}, Stop: &Stop{
		Before: "forest", At: Point{257, 207}, Touch: Point{259, 215}, Gold: 60,
		Hint: "Many notes hang on top of each other",
		Text: "Lost: one sea, blue, very large.",
		More: []string{
			"Swimming lessons are on the lawn.",
			"The choir still leaves a pause for the waves.",
			"Report every puddle to the Admiral.",
			"Wanted: the champion with the red scarf.",
			"Below, in pencil: We only want to ask why.",
		},
	}},
	{Key: "forest", At: Point{302, 158}, Way: []Point{{244, 192}}},
	{Key: "basin", Name: "Basin 41", At: Point{360, 130}, Stop: &Stop{
		Before: "earth", At: Point{395, 163}, Touch: Point{377, 153}, Supplies: 3,
		Hint: "It is very deep and very clean",
		Text: "Your pebble goes clack.",
		More: []string{"Your pebble lands on a freshly swept floor.", "Swimmer: I bring it a cup of water every day!"},
	}},
	{Key: "earth", At: Point{436, 138}, Way: []Point{{360, 130}}},
	{Key: "corner", Name: "Clear ice", At: Point{505, 154}, Stop: &Stop{
		Before: "frost", At: Point{519, 141}, Touch: Point{507, 144}, Gold: 100,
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
	{Key: "frost", At: Point{542, 216}, Way: []Point{{505, 154}}},
	{Key: "bottles", Name: "Three bottles", At: Point{515, 290}, Stop: &Stop{
		Before: "storm", At: Point{534, 304}, Touch: Point{521, 296}, Supplies: 4,
		Hint: "They hang in the ropes",
		Text: "To my successor: The stove needs a kick.",
		More: []string{"To my successor: You are allowed to stop. Nobody will tell you that.", "To my successor: Climb up, I have a second chair."},
	}},
	{Key: "storm", At: Point{433, 288}, Way: []Point{{515, 290}}},
	{Key: "bath", At: Point{303, 282}},
	{Key: "dryring", Name: "Dry sand", From: "lowshore", At: Point{93, 244}, Hidden: true, Stop: &Stop{
		Before: "shelf", At: Point{67, 265}, Touch: Point{68, 263}, Supplies: 4,
		Hint:  "A ring of dry sand",
		Text:  "A boat used to lie here.",
		Later: "The boat is back, and somebody has tied it up twice.", When: since("shelf"),
	}},
	{Key: "shelf", At: Point{148, 331}, Way: []Point{{109, 211}, {93, 244}, {96, 274}, {115, 306}}, Hidden: true},
	{Key: "seagrass", Name: "Seagrass", At: Point{148, 331}, Hidden: true, Stop: &Stop{
		Before: "shelf", At: Point{219, 343}, Touch: Point{224, 339}, Gold: 140,
		Hint: "Seagrass, standing in a row",
		Text: "It looks as if it is waiting for the sea.",
	}},
}

// caseSpots are the spots of the Green World while the bailiffs pack it. The road starts
// where the ship once crashed, and the queue stands in the middle of it.
var caseSpots = []Spot{
	{Key: "clearing", Name: "Tiebreaker", At: Point{70, 318}},
	{Key: "queue", Name: "The Queue", At: Point{178, 256}, Host: true, Lines: []string{"Smith: Baby bit an official with her new teeth."}, News: []Hearsay{
		{"square", []string{"Trader: They put a stamp on my prices, so now they're official."}},
		{"square", []string{"Lookout: My stars have numbers now."}},
		{"alley", []string{"Locust: They put a stamp on my door, so I'm stealing it back."}},
		{"alley", []string{"Smith: Baby hides her red blanket at night."}},
		{"office", []string{"Baron Magpie: I have come to like this place in line."}},
		{"parcel", []string{"Lookout: The board's dark, but people are still queueing."}},
		{"drawer", []string{"Smith: Now people only queue for soup."}},
	}},
	{Key: "last", Name: "Baron Magpie", At: Point{250, 300}, Stop: &Stop{
		Before: "square", At: Point{238, 330}, Touch: Point{244, 318}, Gold: 100,
		Hint: "The last one in the queue brought a chair",
		Text: "Baron Magpie: I am number 2016, so I brought a chair.",
		More: []string{"Baron Magpie: Taking things for free is simply rude.", "Baron Magpie: The place behind me is for sale."},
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
		{Key: "perfects", Name: "Metronome", Text: "Finish 300 moves perfectly", Need: 300, count: perfectsDone},
		{Key: "narrow", Name: "Close Call", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
		{Key: "master", Name: "Local Hero", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Collector", Text: "Find every skill of this world", count: skillsFound},
		{Key: "challenges", Name: "Nothing Left", Text: "Finish every challenge of this world", count: challengesDone},
	}},
	{ID: "dusk", Name: "Long Dusk", Areas: duskAreas, Finale: goodNight, Spots: duskSpots, After: "dawn", Rank: 6, Arrival: duskArrival, Meeting: lullaby, Ending: twoBowls, Table: "curtains", Blanket: halfABlanket, Host: Tale{
		{"thieves", "Harbour Master", "There are thieves on my roof, put them to bed.", beatFoes(30, "shadow"), Reward{Gold: 100, Supplies: 4}, []string{
			"Harbour Master: There are thieves on my roof. They don't take anything, they just can't sleep.",
			"Harbour Master: Would you put them to bed for me? Be gentle, they're my guests now.",
		}, []string{"Harbour Master: All eleven of them are asleep in my hammock. I won't charge them for tonight."}},
		{"laughter", "Harbour Master", "Ask the fair who stole my bell.", beatFoes(24, "illusion"), Reward{Gold: 120, Supplies: 4}, []string{
			"Harbour Master: Somebody's stolen the sound of my bell. The bell's still there, but it doesn't ring.",
			"Harbour Master: The fair's open all evening, and they see everybody who goes by. Could you ask there?",
		}, []string{"Harbour Master: The children drew a lady in slippers. I know those slippers, she lives at the opera."}},
		{"slippers", "Harbour Master", "Get my bell out of the opera.", beLoud(60, "mesmer"), Reward{Gold: 140, Supplies: 4}, []string{
			"Harbour Master: The lady at the opera has the sound of my bell. I ring it, and nothing happens.",
			"Harbour Master: Please get it out of there, and be loud, so it hears you coming.",
		}, []string{"Harbour Master: The sound was in a jam jar. I opened it on the pier, and it rang for an hour."}},
	}, Aims: Aims{
		Fly:   "Fly to Long Dusk",
		Find:  "Find 3 parts on Long Dusk",
		Fight: "Wake the opera",
		Done:  "Four parts left",
	}, Achievements: []Achievement{
		{Key: "foes", Name: "Lullaby", Text: "Put 250 foes to sleep", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Night Shift", Text: "Finish 300 moves perfectly on Long Dusk", Need: 300, count: perfectsDone},
		{Key: "narrow", Name: "Eyes Half Closed", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
		{Key: "master", Name: "Regular Guest", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Full Pillowcase", Text: "Find every skill of this world", count: skillsFound},
		{Key: "challenges", Name: "Wide Awake", Text: "Finish every challenge of this world", count: challengesDone},
	}},
	{ID: "low", Name: "Low Tide", Areas: slices.Concat(lowAreas, shelfAreas), Finale: bathTime, Spots: lowSpots, After: "hush", Rank: 8, Arrival: lowArrival, Meeting: bathMeeting, Ending: bathEnding, Table: "supper", Blanket: Slide{Key: "beam", Lines: []string{"Whelk: Just checking that you're home."}}, Tides: true, Host: append(Tale{
		{"nets", "Whelk", "Count the puddles in the forest for me.", beatFoes(20, "forest"), Reward{Gold: 120, Supplies: 4}, []string{
			"Whelk: There's a forest now where I used to fish. I've bet four coins that there's still a puddle in it.",
			"Whelk: Could you count them for me? I'm not allowed to do it myself when I've placed a bet.",
		}, []string{"Whelk: No puddles, just nine nets full of birds? Then I've lost my four coins."}},
		{"dinner", "Whelk", "Knock at low tide and tell him dinner's ready.", knock(35, "earth"), Reward{Gold: 140, Supplies: 4}, []string{
			"Whelk: The Quarry King's been digging down there since Monday. At high tide he can't hear a thing.",
			"Whelk: Knock hard at low tide and tell him dinner's ready. We're having potatoes.",
		}, []string{"Whelk: He did come up. He looked at his plate for a long time, and then he asked me what dinner is."}},
		{"ferry", "Whelk", "My ferry is stuck in the ice, see how she is.", beatFoes(24, "frost"), Reward{Gold: 160, Supplies: 5}, []string{
			"Whelk: We used to have a ferry. She sailed on Sundays, with a band, and I took bets on the tuba.",
			"Whelk: She's stuck in the ice now. Could you go and see how she is?",
		}, []string{"Whelk: There isn't a scratch on her? And does she remember that the band still owes me six coins?"}},
		{"lamp", "Whelk", "There's a light above the clouds, who's there?", beatFoes(30, "storm"), Reward{Gold: 180, Supplies: 5}, []string{
			"Whelk: There's a light above the clouds. We've got nine boats, and it isn't one of them.",
			"Whelk: My lamp doesn't reach that far any more. Go up and see who's there.",
		}, []string{"Whelk: So the captain lives up there. I'll clean my lamp, so he can see us."}},
	}, shelfTale...), Aims: Aims{
		Fly:   "Fly to Low Tide",
		Find:  "Find 4 parts on Low Tide",
		Fight: "Give the town a bit of its sea",
		Done:  "All parts are back",
	}, Achievements: []Achievement{
		{Key: "foes", Name: "Hats Off", Text: "Make 250 foes tip their hats", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Tide Table", Text: "Finish 300 moves perfectly on Low Tide", Need: 300, count: perfectsDone},
		{Key: "narrow", Name: "Almost Dry", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
		{Key: "master", Name: "Harbour Regular", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
		{Key: "skills", Name: "Full Tackle Box", Text: "Find every skill of this world", count: skillsFound},
		{Key: "challenges", Name: "High Water Mark", Text: "Finish every challenge of this world", count: challengesDone},
	}},
	{ID: "case", Name: "Case 400", Areas: caseAreas, Finale: nowServing, Spots: caseSpots, After: "bath", Rank: 11, Arrival: caseArrival, Meeting: caseMeeting, Ending: verdict, Table: "court", Blanket: halfABlanket, Serving: 397, Host: Tale{
		{"shade", "Miller", "Please find out where my shade went.", beatFoes(20, "square"), Reward{Gold: 200, Supplies: 5}, []string{
			"Miller: My shade's gone. There was a tree with a nice cool bit beside it, and they've rolled it up.",
			"Miller: Would you find out where they keep it? I'm not used to being awake at noon.",
		}, []string{"Miller: It's still cool from being rolled up. I've put it back, a bit further left, where the chair is."}},
		{"blanket", "Smith", "Baby only sleeps in a red blanket.", beatFoes(20, "alley"), Reward{Gold: 220, Supplies: 5}, []string{
			"Smith: Baby only sleeps in her red blanket, and now it's grey. She looked at it, and then she looked at me.",
			"Smith: That was on Tuesday, and she hasn't slept since.",
		}, []string{"Smith: She's asleep, so please whisper."}},
		{"numbers", "Lookout", "They're numbering my stars, stop them.", stopThem(15, "office"), Reward{Gold: 240, Supplies: 5}, []string{
			"Lookout: They're numbering my stars. They stick labels on them with a long pole.",
			"Lookout: The one over the mill's called Doris, and they've made her 1,117. Stop them.",
		}, []string{"Lookout: All the numbers are gone, and the stars have their names back. Doris says thank you."}},
	}, Aims: Aims{
		Fly:   "Fly home to the Green World",
		Find:  "Get back 3 things they took",
		Fight: "Win Case 400",
		Done:  "The queue has stopped talking",
	}, Achievements: []Achievement{
		{Key: "foes", Name: "Next, Please", Text: "Beat 250 foes in the queue", Need: 250, count: foesBeaten},
		{Key: "perfects", Name: "Many Objections", Text: "Finish 300 moves perfectly in Case 400", Need: 300, count: perfectsDone},
		{Key: "narrow", Name: "Last Minute Appeal", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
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
	textTired      = "%s rests until the boss is at 75%% HP"

	rushLevel = 7
	RushGold  = 500 // for the first win under every rule
)

// RushRules are the choice before all bosses in a row.
var RushRules = [...]RushRule{
	{Name: "Plain", Text: "All bosses in a row", Heals: 60},
	{Key: "tired", Name: "Tired Arms", Text: "Your most used skill rests until the next boss is at 75% HP", Heals: 90, Tires: true},
	{Key: "nerves", Name: "Calm Nerves", Text: "Every Perfect heals 8 HP", Perfect: 8},
}

// The modes that are only to be tried so far, see arena.go.
var Modes = [...]Mode{
	{Key: "crowd", Name: "Crowd Control", Text: "You fight many weak foes before the boss. Damage left over from one foe hits the next."},
	{Key: "feud", Name: "Unfinished Business", Text: "The boss runs away after every quarter of its HP and comes back with something new.", Returns: true},
}

const (
	textCrowdWon   = "You beat all %d of them"
	textCrowdLost  = "You beat %d foes"
	textFeudWon    = "%s is not coming back"
	textFeudLost   = "%s has %d%% HP left"
	textOneBlow    = "%d with one blow"
	textCarrier    = "This %s carries soup"
	textFeudLeaves = "%s runs away"
	textBefore     = "%d before the boss"

	arenaWorlds = 3 // whose bosses may come in a mode

	crowdWaves  = 3
	crowdWave   = 12 // foes, the last one of them is a usual one
	crowdLevels = 2  // for each wave
	crowdSeen   = 5  // of those who still wait
	crowdPause  = 350 * time.Millisecond
	weakHP      = 18 // percent of a usual foe
	weakPower   = 60
	soupHeals   = 20 // percent

	feudMeetings = 4
	feudLevel    = 4 // at the start, every meeting brings one more
	feudSkills   = 3 // that the boss uses at first, with the basic attack
	feudShield   = 15
	feudHaste    = 60 // percent of its pause
	feudRage     = 20
	feudHeals    = 15 // percent, whenever the boss leaves
	feudPause    = 1500 * time.Millisecond
)

// feudOthers are the foes before every meeting with the boss. It has less and less time.
var feudOthers = [feudMeetings]int{3, 3, 2, 1}

// feudReturns say what the boss brings when it comes back.
var feudReturns = [feudMeetings - 1]string{"%s is back with a shield", "%s is back and in a hurry", "%s is back and very angry"}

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
	TextRoamKept   = "You keep what the neighbours paid you"
	TextChestLuck  = "Chance for one of these skills: %d%%"
	TextChestAll   = "You have all skills of this chest"
	TextNextChance = "No skill this time, the next chance is %d%%"
	textMakeLong   = "Longer trip"
	textMakeShort  = "Shorter trip"
	TextShortTrip  = "Short trip: 3 neighbours"
	TextLongTrip   = "Long trip: 4 neighbours and stronger foes"
	textCrowdSpot  = "A whole crowd"
	textCrowdGone  = "The crowd is gone"
	textRanTo      = "It ran to %s"
	textStrayWon   = "It will not run away again"
	textStrayLuck  = "Your chance for a skill is now %d%%"
	textFirewood   = "Firewood, %d gold"
	textFiresBurn  = "All campfires still burn"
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
	foesGrow       = 10 // percent with every level of the hero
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

	// Who comes out of the grass, in percent of all groups. The others are usual ones.
	packLuck    = 25
	bigLuck     = 20
	foesPerPack = 7
	packCounts  = 3   // so many weak ones count as one foe
	bigSize     = 230 // percent of a usual foe
	bigPower    = 125

	// What nobody asks for.
	foesPerCrowd  = 13
	strayMeetings = 3
	strayLuck     = 10 // percent more for a skill
	firewoodCosts = 150
	cornersApart  = 9 // tiles between two such places at least
	peopleApart   = 4 // the same from somebody who stands there
	fortReach     = 9 // tiles around the middle of the fort

	// A long trip.
	tasksPerLong = 4
	longHP       = 125 // percent
	longPower    = 120
	longLuck     = 2 // times the chance for a skill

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

// roamWhere is how one says where an area is.
var roamWhere = map[string]string{"ritual": "the Graveyard", "neon": "Neon Alley", "fire": "the Cinder Works", "basic": "the Green Meadow"}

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

// strays run away twice, before they stay. They come from areas that are not on the map.
var strays = []EnemyKind{
	kindOf("clockwork", "cuckoo_bird").as("Runaway Cuckoo", 420, "basic_jab", "clock_cuckoo", "clock_spring").strong(46),
	kindOf("wild", "ape").as("Runaway Ape", 440, "basic_jab", "wild_roar", "wild_croc").strong(42),
}

// What is said on the free map besides the stories of its areas.
const sellerName = "Polisher"

var (
	sellerWords = []string{
		"Polisher: Thank you. I'll light the closest fire for you.",
		"Polisher: You'll see it at once, I polished every single log.",
	}
	roamOpening = []string{
		"Sign: Unsold Acres. Nobody has made a bid for any of this.",
		"Riva: Then the chest in that fort doesn't belong to anybody.",
		"Tau: The two guards at the gates might see that differently.",
	}
	roamBoard = []string{"Board: Help the neighbours who are marked on the map, and the chest opens."}
	roamLast  = []string{
		"The Old Gavel: Last lot of the day! One chest! Do I hear a bid?",
		"Riva: Is that hammer holding an auction all by itself?",
		"The Old Gavel: Whoever doesn't bid gets hit! Going once!",
	}
)

// roamZones are the areas of the free map, each with a story of three chapters.
var roamZones = []RoamZone{
	{Set: "basic", Home: Point{12, 35}, Help: "A door leads to the fort now", Chapters: []Plea{
		{Who: "Locust", Kind: Search, Goal: "Find the painted stones", Thing: "stone", Need: 5, Return: true,
			Ask: []string{
				"Locust: You again. This is my other meadow, just so you know.",
				"Tau: You told us about it. How did it get all the way out here?",
				"Locust: A big bird took it. But I painted five stones when it was mine.",
				"Locust: Find them, and I can prove it.",
			},
			After: []string{
				"Locust: Red flowers, painted by me. So the meadow is mine.",
				"Riva: Nobody said it wasn't.",
				"Locust: The bird did.",
			}},
		{Who: "Blue Hopper", Kind: Beat, Goal: "Beat Grandpa Hopper", At: Point{4, 19}, Foe: kindOf("basic", "blue_hopper").as("Grandpa Hopper", 330, "basic_blade", "basic_guard", "basic_heavy").strong(48),
			Ask: []string{
				"Blue Hopper: Are you from the first meadow? My cousins still live there.",
				"Blue Hopper: Grandpa won't let anybody from there come in. He only listens to people who beat him.",
				"Tau: Can't we just ask him nicely?",
				"Blue Hopper: I've been trying that since I was an egg.",
			},
			After: []string{
				"Grandpa Hopper: All right, you may stay. Did Locust send you?",
				"Tau: She's looking for this meadow. She even painted stones for it.",
				"Grandpa Hopper: Then she didn't give us away. All these years we thought she had forgotten us.",
			}},
		{Who: "Locust", Kind: Hunt, Goal: "Greet the shy ones in the grass", Need: 3, Return: true,
			Ask: []string{
				"Locust: The little ones over here don't know me. They hide in the grass when I wave.",
				"Riva: And what are we supposed to do about that?",
				"Locust: Fight three groups of them. After a good fight, a hopper always says hello.",
			},
			After: []string{
				"Locust: They came out, and one of them waved back at me.",
				"Locust: The bird asked me if I still needed my meadow. I was standing on the other one, so I said no.",
				"Locust: Now I've put up a door between the two. I knocked, and this time they opened.",
			}},
	}},
	{Set: "fire", Home: Point{54, 27}, Help: "A new fire burns at the works", Chapters: []Plea{
		{Who: "Slagback", Kind: Halt, Goal: "Interrupt Bellows 3 times", Need: 3, At: Point{41, 22}, Foe: kindOf("fire", "bellows").as("Full Bellows", 300, "basic_jab", "fire_kindling").strong(44),
			Ask: []string{
				"Slagback: Bellows took a deep breath on the day they moved us here. He still hasn't let it out.",
				"Tau: Since that day? Is he all right?",
				"Slagback: He's purple. Interrupt him three times, and he'll have to breathe out.",
			},
			After: []string{
				"Full Bellows: Thank you. My cheeks hurt so much.",
				"Full Bellows: The bird asked if anybody minded him taking our works. I did, but my mouth was full.",
				"Tau: That's not your fault.",
			}},
		{Who: "Wick", Kind: Hunt, Goal: "Collect embers in the grass", Need: 3, Return: true,
			Ask: []string{
				"Wick: We used to have a really big fire. When they moved us, everybody saved a little piece of it.",
				"Wick: Now the big one is out, and they're all hiding in the grass with their pieces.",
				"Riva: So we go and collect them.",
				"Wick: Three groups should be enough. They won't like it.",
			},
			After: []string{
				"Wick: That's nearly all of it. The last piece is mine.",
				"Riva: Where did you hide it?",
				"Wick: Under my pillow. It was so nice and warm there.",
			}},
		{Who: "Foundry Mother", Kind: Beat, Goal: "Wake The Big Fire", At: Point{41, 22}, Foe: kindOf("fire", "wick").as("The Big Fire", 360, "fire_gloves", "fire_kindling", "fire_flash").strong(46), Return: true,
			Ask: []string{
				"Foundry Mother: There you are, little ones. The big fire has fallen asleep, and supper is still raw.",
				"Foundry Mother: Would you wake it up for me? Be careful, it's always grumpy before supper.",
			},
			After: []string{
				"Foundry Mother: Look how nicely it burns. Thank you, little ones.",
				"Foundry Mother: And you, Bellows, stop worrying about that bird. Nobody's angry with you.",
				"Foundry Mother: Now sit down, all of you. Supper is ready.",
			}},
	}},
	{Set: "ritual", Home: Point{10, 9}, Help: "The dead tire out the last foe", Chapters: []Plea{
		{Who: "Phantom", Kind: Hunt, Goal: "Send the loud guests home", Need: 3, Return: true,
			Ask: []string{
				"Phantom: I give a party here every evening, and it's all for one guest.",
				"Phantom: He never comes. Only loud people come, and they eat his sandwiches.",
				"Tau: Shall we ask them to leave?",
				"Phantom: Please do. Three groups of them are still in the grass.",
			},
			After: []string{
				"Phantom: How quiet it is now. Thank you.",
				"Riva: Who is this guest you're waiting for?",
				"Phantom: I've forgotten his name. I only know his shirt size.",
			}},
		{Who: "Ghoul", Kind: Halt, Goal: "Interrupt Oldest Zombie 3 times", Need: 3, At: Point{16, 5}, Foe: kindOf("ritual", "zombie").as("Oldest Zombie", 330, "basic_blade", "basic_heavy").strong(40),
			Ask: []string{
				"Ghoul: I ring the bell for dinner every night, but the first man in the queue never comes in.",
				"Ghoul: He's asleep on his feet. And if you wake him, he starts swinging.",
				"Riva: Then we stop him until he's properly awake.",
			},
			After: []string{
				"Oldest Zombie: I'm awake, I'm awake. Is it my turn?",
				"Tau: Your turn for what?",
				"Oldest Zombie: I've been standing here for so long that I don't remember.",
			}},
		{Who: "Phantom", Kind: Search, Goal: "Find the shirt buttons", Thing: "button", Need: 5, Return: true,
			Ask: []string{
				"Phantom: The first man in the queue is coming to dinner tonight. I think he's my guest.",
				"Phantom: But I've lost five buttons, and I can't meet him like this.",
				"Riva: I can sew them back on. We just have to find them.",
			},
			After: []string{
				"Oldest Zombie: That's my shirt. That's what I've been queuing for.",
				"Oldest Zombie: A bird asked me if I still needed it. It was a warm day, so I said no.",
				"Lich: Do come in, sir. I have kept your plate warm for years.",
			}},
	}},
	{Set: "neon", Home: Point{45, 4}, Help: "The lights are on, the grass is empty", Chapters: []Plea{
		{Who: "Doorman", Kind: Beat, Goal: "Beat the Doorman", Foe: kindOf("neon", "doorman").grown(270, 145),
			Ask: []string{
				"Doorman: You're not on the list.",
				"Tau: Which list?",
				"Doorman: The list for the club behind me. If you want to go in, you have to get past me.",
			},
			After: []string{
				"Doorman: Fine, go in. There isn't any list.",
				"Riva: Then why do you ask for it?",
				"Doorman: There used to be one, but it was sold together with the club.",
			}},
		{Who: "Patchwork", Kind: Search, Goal: "Find the letters of the sign", Thing: "letter", Need: 5, Return: true,
			Ask: []string{
				"Patchwork: There's a club here somewhere, but five letters have fallen off its sign.",
				"Patchwork: Without them nobody finds the door. Could you look for them? They still glow.",
			},
			After: []string{
				"Patchwork: L, A, T, E and R. The club is called LATER.",
				"Riva: What did you think it said?",
				"Patchwork: I thought it meant they were closed. I've been coming back later for years.",
			}},
		{Who: "Doorman", Kind: Halt, Goal: "Interrupt Mainframe 3 times", Need: 3, At: Point{24, 3}, Foe: setByID("neon").Boss.grown(170, 115),
			Ask: []string{
				"Doorman: Mainframe switches off all the lights of the club, every single night.",
				"Tau: But it loves lights. Why would it do that?",
				"Doorman: Ask it yourselves. You'll have to interrupt it three times before it listens.",
			},
			After: []string{
				"Mainframe: Result accepted. The lights stay on.",
				"Mainframe: We sold this club ourselves. The bird said that a sold club never has to close.",
				"Riva: But nobody could visit it any more.",
				"Mainframe: We had not calculated that. Please go in and dance.",
			}},
	}},
}

// gavel is the last foe of the free map: a hammer that goes on with the auction alone.
var gavel = EnemyKind{ID: "gavel", Name: "The Old Gavel", HP: 620, Power: 62, Pause: 500 * time.Millisecond, own: gavelSkills}

// LastLot is the place in the fort where it waits.
var LastLot = &Set{ID: "acres", Name: RoamName, Place: RoamName, Color: "#F0C454", Spark: "#FFF1CF", Boss: gavel}

var gavelSkills = []*Skill{
	jab("gavel_tap", "Any Bids", "#D08C54", "#FFE8B0", 650, 8),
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
		{At: Point{84, 300}, Veil: "plain"},
		{At: Point{168, 176}, Veil: "small"},
		{At: Point{236, 318}, Veil: "moon"},
		{At: Point{320, 208}, Veil: "small"},
		{At: Point{404, 326}, Veil: "small"},
		{At: Point{436, 160}, Veil: "ring"},
		{At: Point{524, 280}, Veil: "small"},
		{At: Point{578, 150}, Veil: "large"},
	}, Sites: []Site{{Planet: 0}, {Planet: 1}, {Planet: 2}, {Planet: 3}, {Planet: 4}, {Planet: 5}, {Planet: 6}, {Planet: 7}}},
}
