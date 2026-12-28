package core

import (
	"fmt"
	"time"
)

// All names, texts and numbers of Ambush Survival: the attacks on places where people live,
// see ambush.go.

const (
	RaidLasts = 150 * time.Second // until the boss comes
	RaidAim   = 320 * time.Millisecond
	RaidSteps = 3 // of a helper

	raidStep  = 20 * time.Second // from one choice to the next
	raidOffer = 3
	raidTeam  = 4 // so many helpers have a place on the wall
	raidDown  = 8 * time.Second
	raidHeals = 30 // HP with every choice
	raidPause = 700 * time.Millisecond

	raidLevel  = 5                // of the heroes, all the time
	raidStage  = 3                // of the foes
	raidHP     = 80               // percent more with every choice
	raidPower  = 9                // the same for their damage
	raidBossHP = 6400             // with all that the helpers do
	raidEasy   = 75               // percent of their damage on Easy
	raidCalm   = 20 * time.Second // that the boss takes longer than others until it grows stronger

	crowdLeast = 2 // foes to be seen behind the one in front
	CrowdMost  = 5

	raidPays = 40 // foes are worth as much gold as the victory
	raidXP   = 80

	raidFirst  = 2 // quiet days before the first one
	raidRest   = 2 // that are always quiet afterwards
	raidOdds   = 3 // on one of so many days somebody comes then
	raidSurely = 5 // and on this one for sure
)

const (
	TextRaid      = "Ambush Survival"
	TextBoth      = HeroName + " and " + PartnerName
	TextRaidLeft  = "Boss in %s"
	TextRaidDown  = "%s was knocked over"
	TextRaidRally = "All together!"
	TextRaidPick  = "Who comes to the wall?"
	TextRaidStep  = "Step %d"
	TextRaidJoins = "New"
	TextRaidHeal  = "Heal %d"
	TextRaidWon   = "The gate holds"
	TextRaidLost  = "They got through"
	TextRaidFell  = "%d foes beaten"
	TextRaidShare = "%d%% of the damage"
	TextGuards    = "Protects"
	TextStrikes   = "Strikes"

	textDefend   = "Defend"
	textNotToday = "Not today"
	textGateHeld = "The village held the gate without you"

	textFolkHit    = "Hit for %d every %s"
	textFolkShield = "Hit for %d and give Shield %d every %s"
	textFolkHeal   = "Hit for %d and heal %d every %s"
	textFolkHurry  = "Hit for %d every %s, and everybody is %d%% faster"

	textBellRings = "Ship: Somebody is ringing the bell in Highbough. I can be there before dark."
)

// guideRaid comes once somebody has attacked.
var guideRaid = guideText{"raid", "Ambush", fmt.Sprintf("Hold the gate for %v seconds, then beat the boss. Your helpers strike by themselves, and one of them falls over when a big move hits you.", RaidLasts.Seconds())}

// RaidHeals is what a choice heals.
const RaidHeals = raidHeals

// highboughFolk are those who live there and help from the wall.
var highboughFolk = []*Folk{
	{Key: "lookout", Name: "Lookout", Hit: 80, Every: 6 * time.Second},
	{Key: "trader", Name: TextTrader, Hit: 40, Every: 3 * time.Second},
	{Key: "hopper", Name: "Tiny Hopper", Hit: 20, Every: 1500 * time.Millisecond},
	{Key: "smith", Name: TextSmith, Guards: true, Hit: 40, Every: 6 * time.Second, Shield: 8},
	{Key: "miller", Name: "Miller", Guards: true, Hit: 40, Every: 6 * time.Second, Heal: 7},
	{Key: "baby", Name: "Baby", Guards: true, Hit: 20, Every: 3 * time.Second, Hurry: 15},
}

var bolsterSkills = []*Skill{
	{ID: "bolster_swing", Name: "Pillow Swing", Slot: Auto, Color: "#C9B4F0", Spark: "#FFFFFF", Stages: []Move{
		{Name: "Thump", Time: 800 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 14}}},
		{Name: "Whump", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 18}}},
	}},
	{ID: "bolster_night", Name: "Good Night", Slot: Free, Color: "#A884F0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Good Night", Time: 2800 * time.Millisecond, Big: true, Effects: []Effect{{Do: doDamage, Amount: 44}}},
	}},
	{ID: "bolster_fluff", Name: "Fluff Up", Slot: Free, Color: "#E8DCF8", Spark: "#FFFFFF", Cooldown: 9 * time.Second, Stages: []Move{
		{Name: "Fluff Up", Time: 1100 * time.Millisecond, Cast: true, Effects: []Effect{{Do: doApply, Status: Shield, Amount: 30, To: bySelf}}},
	}},
}

var bolster = EnemyKind{ID: "bolster", Name: "Old Bolster", HP: 290, Power: 85, Pause: 350 * time.Millisecond, own: bolsterSkills}

// Raids are all attacks, in the order in which they come.
var Raids = []Raid{{
	Key: "pillows", Name: "The Pillow Night",
	Area: Area{
		Set: &Set{
			ID: "gate", Name: "Highbough Gate", Place: "Highbough Gate", Color: "#7FE0C3", Spark: "#E6E1CF",
			Enemies: setByID("ritual").Enemies, Boss: bolster,
		},
		Stages: raidStage + 1,
		Words: []string{
			"Old Bolster: I've slept on a stone for a hundred years, and I never cried once.",
			"Old Bolster: Then I bought a pillow from your trader. Now I'm in tears all night, every night.",
			"Tau: Maybe you're sad about something?",
			"Old Bolster: I'm not sad, I'm tired. I want my money back.",
			"Trader: There are no refunds. It says so on the sign.",
			"Old Bolster: Then I'll take the shop.",
		},
	},
	First: []string{
		"Lookout: Come to the gate, both of you. The dead are walking up the hill, and they've brought their pillows.",
		"Trader: I sold them those pillows, at full price. Now they want their money back.",
		"Riva: And will they get it?",
		"Trader: I've already spent it.",
		"Smith: The gate won't hold on its own. Stand in front of it, and we'll help you from the wall.",
	},
	Again: [][]string{
		{"Lookout: The dead are at the gate again. They say the hay in the new pillows tickles.", "Trader: I'm not paying for that either."},
		{"Lookout: The dead are back, and they've brought their blankets this time.", "Trader: I told them that wool shrinks when you wash it, and nobody listened."},
		{"Lookout: The dead are coming up the hill. Somebody told them the trader has a new mattress.", "Trader: It's mine. I sleep on it."},
	},
	Won: []string{
		"Riva: Wait, this pillow smells. Tau, there are onions in it.",
		"Trader: I had four hundred onions left, and nobody would buy them.",
		"Tau: So that's why they cry all night.",
		"Miller: I've got plenty of hay. Bring me the pillows, and we'll fill them again for free.",
		"Old Bolster: I slept on hay when I was a boy. I'd like that.",
	},
	Folk: highboughFolk,
}}

func init() {
	for _, s := range bolsterSkills {
		s.link()
	}
}
