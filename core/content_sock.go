package core

import "time"

// All names, texts and numbers of the fifth act of the sixth saga: a steppe of wool, and
// eleven socks. The rules are in sock.go.

const (
	fluffSizes  = 4
	fluffStart  = 2
	fluffGrows  = 2  // hits of the basic attack
	giantSlower = 20 // percent, large is half of it
	giantHarder = 25 // percent
	giantTakes  = 25 // percent more damage
	tinyFaster  = 20 // percent
	tinySofter  = 20 // percent

	biggestKey = "beaten_at_his_biggest"

	textGiveHimABigOne = "Speck: Small hits only stir up the dust. Give him a big one!"
	textPapaIsBusy     = "Old Fluff: Left One, get behind Right One. Papa is busy."
)

// The skills of the bosses are plain, their rules make the difference.
var fluffSkills = []*Skill{
	{ID: "fluff_puff", Name: "Puff", Slot: Auto, Color: "#A898A0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Puff", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "fluff_roll_over", Name: "Roll Over", Slot: Free, Color: "#E8E0D8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Roll Over", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	rugHopper    = kindOf("basic", "hopper").strong(11)
	rugDandelion = kindOf("basic", "dandelion").strong(11)
)

var sockAreas = []Area{
	{Set: setByID("rug"), Also: []func() Trick{newKnot}, Hails: []string{"Loose Thread: Please don't pull me. I go on for miles."}, After: "ribbons", Rank: 56,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Left End", "The Right End"}, Line: "Loose Thread: Follow me, I go left. I also go right, I think."},
		Supplies: 9, Stages: 10, Gold: 70, Guests: []EnemyKind{rugHopper, rugDandelion}, Words: []string{
			"Speck: That's Old Fluff. He's as old as the ship, and he takes everybody's socks.",
			"Old Fluff: I do not take them. They fall down here all alone, and I look after them. They are my children now.",
			"Riva: Those are ours. I've been looking for them for years.",
			"Tau: You told me that I'd lost them.",
			"Riva: I was very sure about it, too.",
			"Old Fluff: The last one who came through here put one in his pocket. So nobody comes through here now.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Old Fluff")},
			{"big", counted(biggestKey, 1, "Beat Old Fluff at his biggest")},
			{"drifted", onlyRoad("Always take the right end")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var sockNights = map[string][]Night{
	"rug": {
		{
			Name:     "Shearing day",
			Foes:     []EnemyKind{kindOf("rug", "loose_thread"), kindOf("rug", "loose_thread"), rugDandelion, kindOf("rug", "dust_bunny")},
			Champion: kindOf("rug", "loose_thread").as("Longest Thread", 165, "basic_jab", "rug_lasso", "basic_heavy"),
		},
		{
			Name:     "Horse fair",
			Foes:     []EnemyKind{rugHopper, kindOf("rug", "dust_bunny"), rugHopper, rugDandelion},
			Champion: rugHopper.as("Tallest Hopper", 170, "basic_jab", "rug_gallop", "basic_kick"),
		},
	},
}

// sockTale holds nothing up.
var sockTale = Tale{
	{"need_the_exercise", "Dust Bunny", "Could you chase twenty of us? We need the exercise.", beatFoes(20, "rug"), Reward{Gold: 1040, Supplies: 6},
		[]string{"Dust Bunny: We only move when we're scared. The door hasn't been opened much lately, so we're getting round."},
		[]string{"Dust Bunny: I've lost a whole inch! Then I rolled under the sofa, and I've got it back."}},
}

var sockSpots = []Spot{
	{Key: "left_castle", Name: "Shoe", From: "ribbons", At: Point{392, 112}, Hidden: true, Stop: &Stop{
		Before: "rug", At: Point{392, 96}, Touch: Point{392, 100}, Gold: 150,
		Hint:  "A shoe with a flag on it",
		Text:  "The flag says: Left Castle.",
		Later: "The flag says: Looking for Right Castle.", When: since("rug"),
	}},
	{Key: "rug", From: "ribbons", At: Point{472, 104}, Way: []Point{{392, 112}}},
}

var sockFinds = []Part{
	{Key: "eleven_socks", Area: "rug", Name: "Eleven socks", Clue: "Every one of them is missing the other one.",
		Lines: []string{
			"Riva: I've still got the other halves. All eleven. I never threw one away.",
			"Old Fluff: So they are not alone? You must bring them here. They will have so much to talk about.",
		}},
}

var (
	sockArrival = Scene{Key: "over_the_rug", Slides: []Slide{
		{Key: "sock_over_the_rug", Lines: []string{
			"Dot: The hand went that way, over the rug.",
			"Speck: I don't know anybody who's crossed it twice.",
			"Tau: Why not? What happens to them?",
			"Speck: They come back without their socks, and they won't talk about it.",
		}},
		{Key: "sock_the_old_castle", Lines: []string{
			"Speck: That's the old castle.",
			"Riva: Emil's been looking for that since August.",
		}},
		{Key: "sock_ride_on_that", Lines: []string{
			"Tau: Can we ride on that one?",
			"Riva: Ask it nicely. It's taller than you.",
		}},
	}}
	sockEnding = Scene{Key: "not_soup_recipes", After: "rug", Slides: []Slide{
		{Key: "sock_the_big_dog", Lines: []string{
			"Tau: Is there anything that you need down here?",
			"Old Fluff: Nobody has ever asked me that. It would be nice if the big dog wiped his feet.",
		}},
		{Key: "sock_she_walks_ahead", Stands: 3 * time.Second},
		{Key: "sock_soup_recipes", Lines: []string{
			"Tau: Is it soup recipes?",
			"Riva: Not this time. It's about the squeak. I think that I know it from somewhere, and I don't like it.",
			"Tau: Do you want to tell me now?",
			"Riva: When I've seen the drawer. I want to be sure first.",
			"Tau: Shall I come with you, or do you want to look alone?",
			"Riva: Come with me, please.",
		}},
		{Key: "sock_logbook", Lines: []string{"Eleven socks found. They are staying where they are."}},
	}}
	sockAfter = Scene{Key: "after_it_asks_for_a_reason", Slides: []Slide{
		{Key: "sock_it_asks_for_a_reason", Lines: []string{"Inspector Stamp: It asks for a reason. Riva wanted to give me one, and could not. I wonder what it was."}},
	}}
)

var (
	sockEvenings = []lineOfDay{
		{Key: "act46_the_left_one", World: "stove", Lines: []string{
			"Riva: You're sleeping in my sock.",
			"Tau: It's the left one. The left one's warmer.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["rug"] > 0 && !p.beaten("rug") }},
		{Key: "act46_awake_together", World: "stove", Lines: []string{
			"Tau: Are you awake?",
			"Riva: Yes. And I'll be awake at six, too.",
			"Tau: Then wake me up as well. We can be awake together.",
		}, When: since("rug"), Soon: true},
	}
	sockMornings = []lineOfDay{
		{Key: "morning_tangled_since_may", World: "stove", Lines: []string{"Loose Thread: This has been tangled up in me since May. I'm glad to be rid of it."}, When: since("rug")},
	}
)

// sockAct is all of it.
var sockAct = Act{
	Sequel: &Sequel{
		World: "stove", Area: "rug", From: "rug", Scene: sockArrival,
		Aim: "Cross the rug to the drawer", Home: sockEnding, Done: "Open the drawer", Gentle: true,
	},
	Areas: sockAreas,
	Spots: sockSpots,
	Host:  sockTale,
	Gems: []Gem{
		{Set: setByID("rug"), Stone: "Seraphinite", Talk: "It looks like a feather in wool.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"rug": "Old Fluff: Is there a sock in that tin? You can tell me.",
	},
	Rare:   []string{"rug_gallop"},
	Nights: sockNights,
	Bosses: map[string]Master{
		"rug": {Moves: fluffSkills, Trick: newOldFluff},
	},
	Finds:    sockFinds,
	Evenings: sockEvenings,
	Mornings: sockMornings,
	Gossip: []Hearsay{
		{"rug", []string{"Trader: I'll sell you single socks at half price. Everybody laughs, and then everybody buys one."}},
	},
	Last: addition{Scene: sockAfter, In: sockEnding.Key, Lead: "This was at the same time, in front of the stove."},
}
