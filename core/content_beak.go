package core

import "time"

// All names, texts and numbers of the fifth act of the fifth saga: a harbour without a pier, and
// a very big beak. The rules are in beak.go.

const (
	gulpFirst  = 4 * time.Second
	gulpEvery  = 10 * time.Second
	gulpShows  = time.Second // the beak opens and points at the next one
	GulpKeeps  = 6 * time.Second
	InsideHits = 175 // percent of the damage, and no shield holds it
	insideSlow = 17  // percent slower

	insideKey = "hits_from_inside"

	textQuiteRoomy      = "Tau: It's quite roomy in here. There's a bench."
	textQueueAtTheKiosk = "Riva: One moment, please. There's a queue at the kiosk."
	textWhereWaffI      = "Captain Bill: Where waff I?"
)

// The skills of the bosses are plain, their rules make the difference.
var billSkills = []*Skill{
	{ID: "bill_peck", Name: "Peck", Slot: Auto, Color: "#F0B050", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Peck", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "bill_big_bill", Name: "Big Bill", Slot: Free, Color: "#F8F4E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Big Bill", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	pierDeckhand = kindOf("storm", "deckhand").strong(11)
	pierPenguin  = kindOf("frost", "penguin").strong(11)
)

var beakAreas = []Area{
	{Set: setByID("pier"), Also: []func() Trick{newKnot}, Hails: []string{"Buoy: Yes. Yes. No. Whatever you say."}, After: "innercell", Rank: 48,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"This Way", "The Other Way"}, Line: "Buoy: Either way is fine. Yes. No. The other way, too."},
		Supplies: 9, Stages: 10, Gold: 59, Guests: []EnemyKind{pierDeckhand, pierPenguin}, Words: []string{
			"Baron Magpie: Captain, we need a beak that can hold a ship.",
			"Captain Bill: I haff no room. It iff completely empty in here, and there iff no room.",
			"Tau: Could you open it for a moment? We think that the pier's in there.",
			"Captain Bill: Nobody looks into my beak. The laft one who looked laughed at me.",
			"Riva: We won't laugh. But these people would like their harbour back.",
			"Captain Bill: Then you will haff to make me open it.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Captain Bill")},
			{"inside", counted(insideKey, 4, "Land 4 hits from inside the beak")},
			{"drifted", onlyRoad("Always take the other way")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var beakNights = map[string][]Night{
	"pier": {
		{
			Name:     "Low bridge",
			Foes:     []EnemyKind{kindOf("pier", "buoy"), kindOf("pier", "fish_crate"), pierDeckhand, kindOf("pier", "fish_crate")},
			Champion: kindOf("pier", "fish_crate").as("Ripest Crate", 165, "basic_blade", "pier_plank", "basic_heavy"),
		},
		{
			Name:     "Waiting for the ferry",
			Foes:     []EnemyKind{pierDeckhand, pierPenguin, pierPenguin, kindOf("pier", "buoy")},
			Champion: pierPenguin.as("First Penguin", 160, "basic_jab", "pier_ferry", "basic_guard"),
		},
	},
}

// beakTale holds nothing up.
var beakTale = Tale{
	{"fifteen_breezes", "Fish Crate", "Could you get some air moving in here? Something smells.", beatFoes(15, "pier"), Reward{Gold: 860, Supplies: 6},
		[]string{"Fish Crate: When people get knocked over, there's always a breeze. I'd like about fifteen breezes."},
		[]string{"Fish Crate: That's much better. Or is it still me?"}},
}

var beakSpots = []Spot{
	{Key: "mind_the_gap", Name: "Sign", From: "innercell", At: Point{348, 196}, Hidden: true, Stop: &Stop{
		Before: "pier", At: Point{348, 180}, Touch: Point{348, 184}, Gold: 150,
		Hint:  "A sign with no pier behind it",
		Text:  "It says: Mind the gap.",
		Later: "Now it only says: Mind.", When: since("pier"),
	}},
	{Key: "pier", From: "innercell", At: Point{264, 188}, Way: []Point{{348, 196}}},
}

var beakFinds = []Part{
	{Key: "damp_ticket", Area: "pier", Name: "Damp ticket", Clue: "One adult, one tuba. The ferry has not come yet.",
		Lines: []string{"Captain Bill: It is for the noon ferry. The penguin has one as well, and he is very proud of it."}},
}

var beakVisits = []Scene{
	{Key: "not_my_money", After: "pier", Slides: []Slide{
		{Key: "beak_what_wrong", Lines: []string{"Baron Magpie: That is another one who does not want my money. What am I doing wrong?"}},
	}},
}

var (
	beakArrival = Scene{Key: "mind_your_step", Slides: []Slide{
		{Key: "ball_plan_on_the_wall_3", Stands: 2 * time.Second},
		{Key: "beak_no_pier", Lines: []string{
			"Deckhand: Mind your step. There was a pier here this morning, and the kiosk went last week.",
			"Riva: Does that happen a lot?",
			"Deckhand: Only when Captain Bill's been round. He says that he hasn't seen it.",
		}},
		{Key: "beak_hire_one", Lines: []string{
			"Baron Magpie: We cannot pay the bill, so we shall hire one.",
			"Riva: Because a beak is called a bill as well. We've got it.",
			"Baron Magpie: I have three more of those.",
		}},
		{Key: "beak_brass_band", Lines: []string{
			"Tau: Can you hear a brass band?",
			"Captain Bill: No.",
		}},
		{Key: "beak_wet_hair", Lines: []string{
			"Swimmer: The pier was gone, so I had to swim home!",
			"Riva: In real water?",
			"Swimmer: It's much wetter than the lawn!",
		}},
	}}
	beakEnding = Scene{Key: "it_is_all_back", Slides: []Slide{
		{Key: "beak_inside", Stands: 3 * time.Second},
		{Key: "beak_sneeze", Lines: []string{
			"Captain Bill: Oh. So that is where the pier went. I only pick things up because I like them.",
			"Deckhand: The band's damp, but it still plays. They say that the view was lovely in there.",
			"Captain Bill: Then nobody is cross with me?",
		}},
		{Key: "beak_for_friends", Lines: []string{
			"Baron Magpie: This is for your trouble.",
			"Captain Bill: I put it somewhere, and now I have forgotten where.",
			"Tau: It's under your foot.",
			"Captain Bill: Then leave it there. For friends I fly for free. Where are we going?",
		}},
		{Key: "beak_receipt", Lines: []string{"One very big mouth. Knows how to keep it shut."}},
	}}
	beakAfter = Scene{Key: "after_chalk", Slides: []Slide{
		{Key: "beak_chalk", Lines: []string{
			"Captain Bill: Why are you writing on me?",
			"Baron Magpie: Because you forget things, my friend, and this one matters.",
		}},
	}}
)

var (
	beakEvenings = []lineOfDay{
		{Key: "act38_brass_band", World: "favours", Lines: []string{
			"Tau: The soup tastes a bit of brass band.",
			"Riva: Then we've got music with our supper.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["pier"] > 0 && !p.beaten("pier") }},
		{Key: "act38_why_not", World: "favours", Lines: []string{
			"Baron Magpie: I offered all of them money, and nobody took it. Why?",
			"Emil: They like us. What would they do with money?",
		}, When: since("pier"), Soon: true},
	}
	beakMornings = []lineOfDay{
		{Key: "morning_under_my_tongue", World: "favours", Lines: []string{"Captain Bill: I found this under my tongue. I think that it is yours."}, When: since("pier")},
	}
)

// beakAct is all of it.
var beakAct = Act{
	Sequel: &Sequel{
		World: "favours", Area: "pier", From: "pier", Scene: beakArrival,
		Aim: "Find something that a ship fits into", Home: beakEnding, Done: "Listen to the Baron's plan", Gentle: true,
	},
	Areas: beakAreas,
	Spots: beakSpots,
	Host:  beakTale,
	Gems: []Gem{
		{Set: setByID("pier"), Stone: "Hemimorphite", Talk: "It's as blue as the sea on a postcard.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"pier": "Baron Magpie: The sandwich has got salt on it. That adds a coin.",
	},
	Rare:   []string{"pier_plank"},
	Nights: beakNights,
	Bosses: map[string]Master{
		"pier": {Moves: billSkills, Trick: newBeak},
	},
	Finds:    beakFinds,
	Visits:   beakVisits,
	Voices:   []string{"Swimmer"},
	Evenings: beakEvenings,
	Mornings: beakMornings,
	Gossip: []Hearsay{
		{"pier", []string{"Lookout: Something huge flew past at noon. It was playing the tuba."}},
	},
	Last: addition{Scene: beakAfter, In: beakEnding.Key, Lead: "This was that night, on the pier."},
}
