package core

import "time"

// All names, texts and numbers of the seventh act of the third saga: one long night on
// board, and one pillow. The rule of its boss is in night_talk.go.

const (
	featherSlow = 20 // percent that the next move of whoever has feathers on them is slower
	thinFast    = 15 // percent that the Pillow is faster below half of its HP
	thinSoft    = 10 // and so much weaker

	textBothSnore = "The Pillow: You both snore, and I never said a word."
)

// What the smith does once the act is over: he hammers the rivet of a skill tight. What
// becomes of the skills stands with them, see Upgrade.
const (
	guideUpgradeAfter = "two_pillows" // the scene that brings it

	upgradeGold  = 1000
	upgradeScrap = 4
	upgradeRaw   = 1 // shards of the area of the skill, most have one or two left from there

	TextUpgrade   = "Upgrade"
	TextUpgraded  = "Upgraded"
	TextToday     = "Now"
	TextBefore    = "Before"
	textLoose     = TextSmith + ": Every skill hangs on a rivet, and yours have come loose. Shall I hammer one tight?"
	textTight     = TextSmith + ": There, that one's tight. The baby slept right through it."
	TextFoeSteady = "Foe is steady"
)

var guideUpgrades = guideText{"upgrades", "Upgrades", "The smith in Highbough can make some skills better for good."}

// doorLines are what the two say through the doors, one after every fight that is won.
// Where they are is saved with the number of those that were heard.
var doorLines = []string{
	"Riva: You also took the window last week.",
	"Tau: You said that you did not mind.",
	"Riva: I always say that.",
	"Tau: Your pot hums at night.",
	"Riva: Your socks are in my drawer.",
	"Tau: Your drawer is in my room.",
	"Riva: You talk in your sleep.",
	"Tau: What do I say?",
	"Riva: You say good morning to people.",
	"Tau: Is it cold on your side, too?",
	"Riva: A little.",
	"Tau: Are you still awake?",
}

var pillowSkills = []*Skill{
	{ID: "pillow_flop", Name: "Flop", Slot: Auto, Color: "#C8C0E8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Flop", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "pillow_big_flop", Name: "Big Flop", Slot: Free, Color: "#F4F0FF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Big Flop", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	corridorPhantom = kindOf("ritual", "phantom").strong(24)
	corridorCuckoo  = kindOf("clockwork", "cuckoo_bird").strong(24)
)

// nightAreas are four steps long, and tonight much longer.
var nightAreas = []Area{
	{Set: setByID("corridor"), After: "lastword", Rank: 31, Opening: nightArrival,
		Forks: Forks{Before: []int{4, 7, 10}, Names: [2]string{"Quiet Boards", "Creaky Boards"}, Line: "Ship: If you must walk, please take the quiet boards."},
		Trick: newDoorTalk, Supplies: 10, Stages: 13, Gold: 50, Guests: []EnemyKind{corridorPhantom, corridorCuckoo}, Words: []string{
			"The Pillow: Mmf. No. I'm not going with either of you. I've had enough.",
			"Tau: Is that our pillow?",
			"Riva: It is my pillow.",
			"The Pillow: You both pull at me, every single night. She drags me left, he drags me right.",
			"The Pillow: One of my seams is coming undone, and I haven't slept since the Smooth Road.",
			"Tau: We are sorry. Where would you like to lie?",
			"The Pillow: In the middle of this corridor, on my own, with both doors shut.",
			"Riva: Then we cannot get to each other.",
			"The Pillow: Good, because when you do, you start pulling. Go back to bed, or I'll throw you there myself.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Pillow")},
			{"noheal", hard(winWithHeals(3))},
			{"drifted", onlyRoad("Always take the Creaky Boards")},
			{"perfects", perfectsInARow(5)},
			{"healthy", winHealthy(60)},
		}},
}

var nightNights = map[string][]Night{
	"corridor": {
		{
			Name:     "Lost pairs",
			Foes:     []EnemyKind{kindOf("corridor", "slipper"), kindOf("corridor", "slipper"), corridorCuckoo, kindOf("corridor", "draught")},
			Champion: kindOf("corridor", "slipper").as("Left Slipper", 145, "basic_jab", "corridor_feet", "basic_kick"),
		},
		{
			Name:     "Windy night",
			Foes:     []EnemyKind{kindOf("corridor", "draught"), kindOf("corridor", "draught"), corridorPhantom, kindOf("corridor", "slipper")},
			Champion: kindOf("corridor", "draught").as("Coldest Draught", 145, "corridor_swing", "corridor_door", "basic_heavy"),
		},
	},
}

// nightTale does not hold up the end.
var nightTale = Tale{
	{"other_slipper", "Slipper", "Could you find the other one? Please don't tell him that I asked.", beatFoes(20, "corridor"), Reward{Gold: 640, Supplies: 6},
		[]string{"Slipper: He's the left one. He's always been a step ahead of me."},
		[]string{"Slipper: He was under the bed the whole time. He says he was busy."}},
}

// nightSpots open the ship in the middle.
var nightSpots = []Spot{
	{Key: "crooked", Name: "Picture", From: "threeship", At: Point{244, 338}, Hidden: true, Stop: &Stop{
		Before: "corridor", At: Point{244, 330}, Touch: Point{252, 292}, Gold: 150,
		Hint:  "The picture of the feast hangs crooked",
		Text:  "Everybody in it is talking at once.",
		Later: "It hangs straight, somebody was up early.", When: since("corridor"),
	}},
	{Key: "four_doors", Name: "Four doors", From: "crooked", At: Point{284, 342}, Hidden: true, Stop: &Stop{
		Before: "corridor", At: Point{284, 350}, Touch: Point{276, 372}, Supplies: 5,
		Hint: "Four doors, all of them shut",
		Text: "Emil: It got very loud, and nobody was pushed out of a window.",
		More: []string{
			"Postmaster Snail: I have two notes here. Neither of them wants to be delivered first.",
			"Ship: I made the corridor longer. I panicked.",
			"Something small is hopping in there.",
		},
	}},
	{Key: "corridor", From: "threeship", At: Point{340, 324}, Way: []Point{{244, 338}, {284, 342}}},
}

var nightFinds = []Part{
	{Key: "pillowcase", Area: "corridor", Name: "Empty pillowcase", Clue: "It is much lighter without the quarrel.",
		Lines: []string{"The Pillow: There's enough in me for two pillows. You only had to share the feathers."}},
}

var (
	nightArrival = Scene{Key: "my_pillow", Slides: []Slide{
		{Key: "night_my_pillow", Lines: []string{
			"Riva: That is my pillow.",
			"Tau: It was on my side.",
			"Riva: It was on your side because you put it there.",
		}},
		{Key: "night_four_corners", Lines: []string{
			"Tau: You may have it tomorrow.",
			"Riva: I would like it now.",
			"Tau: You could ask in a more friendly way.",
			"Riva: The window is on your side, Tau, and the lamp, and the warm pipe. Everything is on your side.",
		}},
		{Key: "night_two_doors", Stands: 2 * time.Second},
		{Key: "night_emils_hat", Lines: []string{
			"Emil: That was loud.",
			"Ship: On Low Tide they were angry without a sound, for days. I like this better.",
			"Emil: Shall I take them some tea?",
			"Ship: Not yet.",
		}},
		{Key: "night_long_corridor", Lines: []string{
			"Tau: I only want to tell her one more thing.",
			"Slipper: Nobody walks here at night. Everybody else is asleep. Back to bed.",
			"Tau: It is only four steps to her door.",
			"Slipper: She said that too, on the other side. I'm not letting either of you through.",
		}},
	}}
	nightEnding = Scene{Key: guideUpgradeAfter, After: "corridor", Slides: []Slide{
		{Key: "night_her_door", Button: "Knock"},
		{Key: "night_needle", Lines: []string{
			"Tau: I was wrong about the side.",
			"Riva: I was not finished being angry.",
			"Tau: I can wait.",
			"Riva: It could take a while.",
			"Tau: I brought the feathers.",
		}},
		{Key: "night_sewing", Lines: []string{
			"Riva: And you never close the lid of the pot.",
			"Tau: That's true.",
			"Riva: And you say yes to everybody. So I'm the one who has to say no, and they all think I'm grumpy.",
			"Tau: I didn't know that.",
			"Riva: Well, now you do. Hold this end.",
		}},
		{Key: "night_lights_out", Lines: []string{
			"Riva: Those socks really were in my drawer, by the way.",
			"Tau: I know. It's warmer in there.",
		}},
		{Key: "night_thin_pillows", Stands: 2 * time.Second},
		{Key: "night_logbook", Lines: []string{"One pillow, two sides.", "Now it is two pillows."}},
	}}
	afterNight = Scene{Key: "after_no_prices", Slides: []Slide{
		{Key: "night_white_card", Lines: []string{
			"Baron Magpie: A dinner for everybody, and I am asked not to bring any prices.",
			"Baron Magpie: That is fine. Everything is fine as it is.",
		}},
	}}
)

var (
	nightEvenings = []lineOfDay{
		{Key: "act22_shorter", World: "ships", Lines: []string{"Ship: The corridor will still be there tomorrow. I can make it shorter, if you like."},
			When: func(p *Profile) bool { return p.LostInARow > 0 && wentTo("corridor")(p) && !p.beaten("corridor") }},
	}
	nightMornings = []lineOfDay{
		{Key: "morning_seconds", World: "ships", Lines: []string{"Emil: Everybody talked at breakfast today. I had seconds just to stay longer."}, When: since("corridor")},
	}
)

// nightAct is all of it.
var nightAct = Act{
	Sequel: &Sequel{
		World: "ships", Area: "corridor", From: "corridor", Scene: nightArrival,
		Aim: "Get through the night", Home: nightEnding, Done: "There are two pillows now", Gentle: true,
	},
	Areas: nightAreas,
	Spots: nightSpots,
	Host:  nightTale,
	Gems: []Gem{
		{Set: setByID("corridor"), Stone: "Celestine", Talk: "It's pale blue, like five in the morning.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins:   map[string]string{"corridor": "It was right outside my door. I never heard anybody put it there."},
	Rare:   []string{"corridor_feathers"},
	Nights: nightNights,
	Bosses: map[string]Master{"corridor": {Moves: pillowSkills, Trick: newPillow}},
	Finds:  nightFinds,

	Souvenirs: []Souvenir{{"feather_glass", nightEnding.Key, "", ""}},
	Voices:    []string{"Slipper"},
	Evenings:  nightEvenings,
	Mornings:  nightMornings,
	Gossip: []Hearsay{
		{"corridor", []string{"Miller: We argued about the blanket all night. It was lovely, we haven't talked that long for years."}},
	},
	Guide: []lesser{{guideUpgrades, guideUpgradeAfter, "anvil"}},
	Last:  addition{Scene: afterNight, In: nightEnding.Key, Lead: "This was the next morning, in the shop of the magpie."},
}
