package core

import "time"

// All names, texts and numbers of the ninth act of the fourth saga: somebody who was there in
// every fight. The rules are in gong.go.

const (
	swingTakes = 3 * time.Second // the only move of the Gong
	swingParts = 3
	sameLess   = 25 // percent less for a costly skill in the same part as the last one
	otherMore  = 25 // percent more in another part

	strongerKey    = "stronger_on_the_gong"
	fightNumberKey = "his_own_fight"

	textFightNumber = "The Gong: That was fight number %s, and it's the first one I've fought myself."
	textStrikeThere = "The Gong: You always strike there. I've been listening to you for a long time."
)

// The skills of the bosses are plain, their rules make the difference.
// gongSkills is the slow swing, over and over. The bar has three parts.
var gongSkills = []*Skill{
	{ID: "gong_slow_swing", Name: "Slow Swing", Slot: Auto, Color: "#C8A050", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Slow Swing", Time: swingTakes, Big: true, Effects: []Effect{{Do: doDamage, Amount: 20}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	ringChalk    = kindOf("lecture", "chalk").strong(16)
	ringHopper   = kindOf("basic", "hopper").strong(16)
	ringPolisher = kindOf("clockwork", "polisher").strong(16)
)

// gongRingroomOpening comes before the first trip there.
var gongRingroomOpening = Scene{Key: "never_here", Slides: []Slide{
	{Key: "gong_never_here", Lines: []string{"Hopper: I was never here."}},
}}

var gongAreas = []Area{
	{Set: setByID("ringroom"), Also: []func() Trick{newKnot}, Opening: gongRingroomOpening, After: "oneroom", Rank: 42,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Left Mat", "Right Mat"}, Line: "Chalk: The left mat's soft. The right one remembers you."},
		Supplies: 9, Stages: 10, Gold: 50, Guests: []EnemyKind{ringChalk, ringHopper, ringPolisher}, Words: []string{
			"The Gong: Good evening. You're early.",
			"Tau: You can talk?",
			"The Gong: I can count, too. I've heard 400 cases and every fight since, and I would've won them all.",
			"Riva: You've never even been in one.",
			"The Gong: I didn't need to. Tau breathes in before he strikes, and you click your tongue.",
			"Tau: What do you want if you win?",
			"The Gong: A chair. And for one week I get to hit you both before every fight.",
			"Riva: And if we win?",
			"The Gong: I haven't thought about that, because it won't happen. Come on, try me.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Gong")},
			{"habit", counted(strongerKey, 3, "Land 3 stronger hits on the Gong")},
			{"drifted", onlyRoad("Always take the Right Mat")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var gongNights = map[string][]Night{
	"ringroom": {
		{
			Name:     "After hours",
			Foes:     []EnemyKind{kindOf("ringroom", "skipping_rope"), kindOf("ringroom", "skipping_rope"), ringHopper, ringChalk},
			Champion: kindOf("ringroom", "skipping_rope").as("Longest Rope", 150, "basic_jab", "ringroom_rope", "basic_kick"),
		},
		{
			Name:     "Clean mats",
			Foes:     []EnemyKind{ringPolisher, ringPolisher, kindOf("ringroom", "skipping_rope"), ringHopper},
			Champion: ringPolisher.as("Quietest Polisher", 160, "basic_blade", "ringroom_mat", "basic_heavy"),
		},
	},
}

// gongTale holds nothing up.
var gongTale = Tale{
	{"count_again", "Emil", "Could you tidy up in there? I'd like to count again, and they won't stand still.", beatFoes(12, "ringroom"), Reward{Gold: 700, Supplies: 6},
		[]string{"Emil: There's a rope, some chalk, and a hopper who says he isn't in there. Twelve of them, I think."},
		[]string{"Emil: I've counted again, and now it's right. There's a bowl for everybody."}},
}

var gongSpots = []Spot{
	{Key: "three_notches", Name: "Door", From: "quietship", At: Point{124, 264}, Hidden: true, Stop: &Stop{
		Before: "ringroom", At: Point{128, 248}, Touch: Point{136, 256}, Gold: 150,
		Hint:  "Three kinds of notches in the wood",
		Text:  "Somebody has written a date beside each of them.",
		Later: "The last one says Today.", When: since("ringroom"),
	}},
	{Key: "ringroom", From: "quietship", At: Point{60, 212}, Way: []Point{{124, 264}}},
}

var gongFinds = []Part{
	{Key: "chalk_list", Area: "ringroom", Name: "Chalk list", Clue: "Every fight and every day are on it, and one small heart.",
		Lines: []string{
			"Tau: You've written down who would've won if you'd been in the fight?",
			"The Gong: Yes. It gets a bit dull after page one, because the winner is always me.",
		}},
}

var (
	gongArrival = Scene{Key: "one_too_many", Slides: []Slide{
		{Key: "gong_counting_heads", Lines: []string{
			"Emil: I've counted us for the soup, and there's one too many. I've done it four times.",
			"Tau: Who is it?",
			"Emil: That's just it. I keep counting somebody, and I don't know his name.",
			"Ship: Somebody has been in the ring room since the day you came aboard. I thought that you knew.",
		}},
		{Key: "gong_moonlit_mats", Lines: []string{"Riva: I haven't been in here since Case 400."}},
	}}
	gongEnding = Scene{Key: "part_of_the_furniture", Slides: []Slide{
		{Key: "gong_hand_on_the_frame", Lines: []string{
			"Riva: I used to hum before every fight. Did you hear that?",
			"The Gong: Of course. You gave me the note. I was always a little nervous before I had to ring.",
			"Riva: So was I.",
		}},
		{Key: "gong_first_chair", Lines: []string{
			"Tau: You lost. Would you like the chair anyway?",
			"The Gong: I'd like that very much. And I want to go again tomorrow.",
			"Ship: Then it was you who switched on my ring, when all thirteen parts were back.",
			"The Gong: I thought it was time. Was it wrong?",
			"Riva: No, it was only very loud.",
		}},
		{Key: "gong_logbook", Lines: []string{
			"One gong, here since the first day.",
			"He has a chair now.",
		}},
	}}
	gongAfter = Scene{Key: "after_counting_chairs", Slides: []Slide{
		{Key: "gong_empty_kitchen", Lines: []string{"The Gong: There's one chair here that nobody has ever pulled out."}},
	}}
)

var (
	gongEvenings = []lineOfDay{
		{Key: "act32_good_night", World: "quietside", Lines: []string{
			"Tau: Did you say good night to the Gong?",
			"Riva: Yes. He says that we can start again tomorrow.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.has("words/ringroom") && !p.beaten("ringroom") }},
		{Key: "act32_supper", World: "quietside", Picture: "gong_first_chair", Lines: []string{
			"Emil: He takes his hat off to eat. I like that.",
			"The Gong: May I say when supper's ready?",
			"Ship: Quietly, please. I have only just had my windows done.",
		}, When: since("ringroom"), Soon: true},
	}
)

// gongAct is all of it.
var gongAct = Act{
	Sequel: &Sequel{
		World: "quietside", Area: "ringroom", From: "ringroom", Scene: gongArrival,
		Aim: "Count the crew once more", Home: gongEnding, Done: "Look for his door", Gentle: true,
	},
	Areas: gongAreas,
	Spots: gongSpots,
	Host:  gongTale,
	Gems: []Gem{
		{Set: setByID("ringroom"), Stone: "Marcasite", Talk: "It looks like gold until you ask if it is.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"ringroom": "This is for the one that nobody ever packs a lunch for.",
	},
	Rare:   []string{"ringroom_gong"},
	Nights: gongNights,
	Bosses: map[string]Master{
		"ringroom": {Moves: gongSkills, Trick: newChalkmark},
	},
	Finds:    gongFinds,
	Voices:   []string{"The Gong"},
	Evenings: gongEvenings,
	Gossip: []Hearsay{
		{"ringroom", []string{"Smith: The gong rang everybody in to supper, and the baby shouted back."}},
	},
	Last: addition{Scene: gongAfter, In: gongEnding.Key, Lead: "This was that night, in the kitchen."},
}
