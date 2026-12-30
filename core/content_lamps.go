package core

import "time"

// All names, texts and numbers of the fourth act of the fourth saga: a harbour with a lamp for
// everybody who is missed. The rules are in lamps.go.

const (
	LeansEvery = 6 * time.Second // Old Tusk leans in front of the empty chair
	LeansFor   = 3 * time.Second
	leansFirst = time.Second      // before that the flipper lies on the table
	leansHurt  = 50               // percent of the damage of pressed skills meanwhile
	restsAt    = 4                // below this part of his HP nobody goes on
	sitsAlone  = 10 * time.Second // then Riva sits down first

	seatKey = "chair_left_alone"

	textMindHisTea = "Old Tusk: Mind his tea."
	buttonSitDown  = "Sit down on the ground"
)

// The skills of the bosses are plain, their rules make the difference.
var oldTuskSkills = []*Skill{
	{ID: "tusk_flipper", Name: "Flipper", Slot: Auto, Color: "#8C9CB8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Flipper", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "tusk_heavy_sigh", Name: "Heavy Sigh", Slot: Free, Color: "#D8E4F0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Heavy Sigh", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	lampsSailor  = kindOf("frost", "frozen_sailor").strong(17)
	lampsLighter = kindOf("shadow", "lamplighter").strong(17)
)

var lampsAreas = []Area{
	{Set: setByID("lamps"), After: "carnine", Rank: 36, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Pier", "Over the Ice"}, Line: "Harbour girl: Go by the pier. Over the ice you wake the fish."},
		Supplies: 9, Stages: 10, Gold: 46, Won: "You stayed for tea", Guests: []EnemyKind{lampsSailor, lampsLighter}, Words: []string{
			"Old Tusk: Please get up. That chair's taken.",
			"Tau: I only wanted to keep you company.",
			"Old Tusk: That's what the bear said, and then she carried it away.",
			"Riva: We've brought it back for you.",
			"Old Tusk: And your friend was going to sit in it.",
			"Tau: I'm sorry. I didn't think.",
			"Old Tusk: You're all sorry, and you all move his chair. If anybody touches it again, they deal with me.",
		}, Challenges: []Challenge{
			{bossKey, wonAs("Sit down with Old Tusk")},
			{"seat", counted(seatKey, 1, "Never hit the empty side in one fight")},
			{"drifted", onlyRoad("Always take the way over the ice")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var lampsNights = map[string][]Night{
	"lamps": {
		{
			Name:     "Every boat out",
			Foes:     []EnemyKind{kindOf("lamps", "lantern_fish"), kindOf("lamps", "lantern_fish"), lampsSailor, kindOf("lamps", "bollard")},
			Champion: kindOf("lamps", "lantern_fish").as("Brightest Fish", 140, "basic_jab", "lamps_foghorn", "basic_heavy"),
		},
		{
			Name:     "Shore leave",
			Foes:     []EnemyKind{lampsSailor, lampsSailor, lampsLighter, kindOf("lamps", "bollard")},
			Champion: kindOf("lamps", "bollard").as("Firmest Bollard", 165, "basic_blade", "lamps_lantern", "basic_guard"),
		},
	},
}

// lampsTale holds nothing up.
var lampsTale = Tale{
	{"light_the_lamps", "Harbour girl", "Could you help me light the lamps before it gets dark?", beatFoes(10, "lamps"), Reward{Gold: 650, Supplies: 6},
		[]string{"Harbour girl: The fish keep swimming off with the light, and the bollards won't let me past."},
		[]string{"Harbour girl: That's forty lamps, and yesterday it was thirty-nine. Somebody must have brought one."}},
}

var lampsSpots = []Spot{
	{Key: "knitted_lamp", Name: "Lamp", From: "carnine", At: Point{512, 212}, Hidden: true, Stop: &Stop{
		Before: "lamps", At: Point{512, 192}, Touch: Point{512, 188}, Gold: 150,
		Hint:  "A lamp with a knitted cover",
		Text:  "The cover is there so that the light does not catch a cold.",
		Later: "Every lamp has a cover now.", When: since("lamps"),
	}},
	{Key: "lamps", From: "carnine", At: Point{432, 180}, Way: []Point{{512, 212}}},
}

var lampsFinds = []Part{
	{Key: "tea_bag", Area: "lamps", Name: "Tea bag", Clue: "It was dried carefully, for a second cup.",
		Lines: []string{"Old Tusk: Take it with you. If you're patient, there's a second cup in it."}},
}

var (
	lampsArrival = Scene{Key: "two_cups", Slides: []Slide{
		{Key: "lamps_harbour", Lines: []string{
			"Harbour girl: Every lamp is for somebody we miss. You say good evening to it, and then you go home for supper.",
			"Tau: That's a lot of lamps.",
			"Harbour girl: It's an old harbour.",
		}},
		{Key: "lamps_old_tusk", Lines: []string{
			"Tau: Would you like to come and have supper with us?",
			"Old Tusk: I can't tonight. My husband will be here any moment, and he hates it when I start without him.",
		}},
		{Key: "lamps_nine_winters", Lines: []string{
			"Harbour girl: He died nine winters ago. Old Tusk knows that. He just likes to pour two cups.",
			"Harbour girl: But the bear took the second chair inside today. She thought it made him sad.",
			"Riva: Did she ask him?",
			"Harbour girl: No. And now he hasn't touched his tea.",
		}},
		{Key: "lamps_not_that_one", Lines: []string{"Bollard: Not on that one."}},
	}}
	lampsEnding = Scene{Key: "he_is_late", Slides: []Slide{
		{Key: "lamps_in_the_snow", Lines: []string{
			"Tau: What was he like?",
			"Old Tusk: Late.",
		}},
		{Key: "lamps_two_sugars", Lines: []string{
			"Old Tusk: He takes two sugars, and he tells everybody that it's one.",
			"Old Tusk: Once he was late for our own wedding. He'd stopped to help a duck.",
			"Riva: Did the duck come to the wedding?",
			"Old Tusk: She gave a speech.",
		}},
		{Key: "lamps_he_laughs", Stands: 3 * time.Second},
		{Key: "lamps_behind_the_shed", Stands: 3 * time.Second},
		{Key: "lamps_morning", Lines: []string{"Old Tusk: That was a good evening. You can come again on Sunday, and bring your own cups."}},
		{Key: "lamps_third_cup", Lines: []string{
			"Riva: I left mine there.",
			"Tau: Good.",
		}},
		{Key: "lamps_all_night", Lines: []string{
			"Tau: The bear stood behind the shed all night.",
			"Riva: She was listening. I don't think she knew about the duck, either.",
		}},
		{Key: "lamps_logbook", Lines: []string{
			"One chair, and it is taken.",
			"We sat on the ground.",
		}},
	}}
	lampsAfter = Scene{Key: "after_new_lamp", Slides: []Slide{
		{Key: "lamps_empty_boat", Lines: []string{
			"Harbour girl: Who is that one for?",
			"Aunt Winter: I never learned the name, dear.",
		}},
	}}
)

var (
	lampsEvenings = []lineOfDay{
		{Key: "act27_cold_tea", World: "tracks", Lines: []string{
			"Tau: Your tea's getting cold.",
			"Riva: I like to look at it first.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["lamps"] > 0 && !p.beaten("lamps") }},
		{Key: "act27_right", World: "tracks", Lines: []string{
			"Riva: You didn't fix anything today.",
			"Tau: Was that all right?",
			"Riva: Yes. I think that was exactly right.",
		}, When: since("lamps"), Soon: true},
	}
	lampsMornings = []lineOfDay{
		{Key: "morning_one_sugar", World: "tracks", Lines: []string{"Harbour girl: Old Tusk sends you some tea. He's heard that you take one sugar, and he doesn't believe it."}, When: since("lamps")},
	}
)

// lampsAct is all of it.
var lampsAct = Act{
	Sequel: &Sequel{
		World: "tracks", Area: "lamps", From: "lamps", Scene: lampsArrival,
		Aim: "Have tea with somebody who waits", Home: lampsEnding, Done: "Follow the tracks", Gentle: true,
	},
	Areas: lampsAreas,
	Spots: lampsSpots,
	Host:  lampsTale,
	Gems: []Gem{
		{Set: setByID("lamps"), Stone: "Prehnite", Talk: "It's as green as tea. I rounded down.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"lamps": "This is for him, and there is one in it for his husband.",
	},
	Rare:   []string{"lamps_foghorn"},
	Nights: lampsNights,
	Bosses: map[string]Master{
		"lamps": {Moves: oldTuskSkills, Trick: newVigil},
	},
	Finds:    lampsFinds,
	Voices:   []string{"Tau", "Harbour girl"},
	Evenings: lampsEvenings,
	Mornings: lampsMornings,
	Gossip: []Hearsay{
		{"lamps", []string{"Miller: I put out a second cup this morning, for my mother. She always said my dough was too wet."}},
	},
	Last: addition{Scene: lampsAfter, In: lampsEnding.Key, Lead: "This was the next morning, before anybody was up."},
}
