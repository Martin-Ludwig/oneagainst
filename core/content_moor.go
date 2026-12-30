package core

import "time"

// All names, texts and numbers of the fourth act of the third saga: two ships on one rope,
// at the end of the Smooth Road. The rule of its boss is in moor.go.

const (
	ropeTurns = 6 * time.Second
	ropeWarns = time.Second // before it turns, the ship that pulls next begins to move
	ropeFast  = 20          // percent that all bars run faster while it is taut, or slower while it is slack
	ropeSoft  = 20          // percent less damage of both while it is taut, or more while it is slack
	RopeRests = 3 * time.Second
	ropeOpen  = 25 // percent more damage that it takes meanwhile

	heldKey   = "held_rope"
	pillowKey = "pillow" // the question in the cabin, saved with its answer: never rename it

	textGoneSlack  = "Riva: It's gone slack. We're all slower now, but we hit harder."
	textTauHolds   = "Tau: I've got this end. Riva, can you take the other one?"
	textRivaHolds  = "Riva: I've got this end. Tau, take the other one."
	textNobodyPull = "Rope: Oh. Nobody's pulling."
	textAskTheRope = "Rope: Everybody asks the ships how they are. Nobody asks the rope."
)

var ropeSkills = []*Skill{
	{ID: "rope_tug", Name: "Tug", Slot: Auto, Color: "#D0A878", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tug", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "rope_jerk", Name: "Sudden Jerk", Slot: Free, Color: "#F0D8A0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Sudden Jerk", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// moorDeckhand has one bucket and two decks to scrub.
var moorDeckhand = kindOf("storm", "deckhand").strong(23)

// moorAreas lie at the end of the Smooth Road, see its sequel.
var moorAreas = []Area{
	{Set: setByID("gangway"), After: "baking", Rank: 27, Opening: moorArrival,
		Forks:    Forks{Before: []int{3, 6, 8}, Names: [2]string{"Her Deck", "Our Deck"}, Line: "Ship: Our deck is a little narrower. Some people like that."},
		Supplies: 9, Stages: 10, Gold: 38, Guests: []EnemyKind{moorDeckhand}, Words: []string{
			"Rope: They've both been pulling on me all morning. Good morning, by the way. Nobody ever says that to a rope.",
			"Tau: Good morning. They're only jealous of each other.",
			"Rope: If I let go, they drift apart. If I hold on, I'll be two ropes by noon.",
			"Riva: Let us loosen you a bit, then it won't hurt so much.",
			"Rope: That's what everybody says, and then they pull as well. First show me that you can hold a rope.",
			"Rope: One of you at each end, and no pulling.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Mooring Rope")},
			{"pull", counted(heldKey, 5, "Hold the rope together 5 times")},
			{"drifted", onlyRoad("Always take Our Deck")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

var moorNights = map[string][]Night{
	"gangway": {
		{
			Name:     "Second breakfast",
			Foes:     []EnemyKind{kindOf("gangway", "toast_rack"), kindOf("gangway", "toast_rack"), kindOf("gangway", "porthole"), kindOf("gangway", "tea_egg")},
			Champion: kindOf("gangway", "toast_rack").as("Fullest Rack", 130, "gangway_knife", "gangway_pillow", "basic_guard"),
		},
		{
			Name:     "Tea time",
			Foes:     []EnemyKind{kindOf("gangway", "tea_egg"), kindOf("gangway", "tea_egg"), kindOf("gangway", "porthole"), moorDeckhand},
			Champion: kindOf("gangway", "tea_egg").as("Strongest Tea Egg", 150, "basic_jab", "gangway_swing", "basic_heavy"),
		},
	},
}

// moorTale does not hold up the end.
var moorTale = Tale{
	{"both_bowls", "Emil", "Could you clear the way? I'm carrying both bowls, and I mustn't spill any.", winFights(15, "gangway"), Reward{Gold: 560, Supplies: 6}, []string{
		"Emil: If I spill hers, she'll say it's fine. If I spill ours, she'll say it's fine too, but louder.",
	}, []string{"Emil: I spilled one drop, and it landed exactly in the middle."}},
}

// moorSpots take the place of the last shut one of the road.
var moorSpots = []Spot{
	{Key: "roadend", Name: "Cup", From: "bakery", At: Point{516, 224}, Hidden: true, Stop: &Stop{
		Before: "gangway", At: Point{588, 222}, Touch: Point{588, 232}, Gold: 150,
		Hint:  "One cup hangs between the ships",
		Text:  "Both ships have polished it.",
		Later: "It has no pattern left.", When: wentTo("gangway"),
	}},
	{Key: "cabin", Name: "Cabin", At: Point{520, 184}, Hidden: true, Stop: &Stop{
		Before: "gangway", At: Point{588, 94}, Touch: Point{588, 84}, Supplies: 5,
		Hint:  "The softest cabin of all",
		Text:  "She gave every guest a pillow, and there is none left on her own bed.",
		Asks:  &Slide{Key: "moor_cabin", Lines: []string{"She gave every guest a pillow, and there is none left on her own bed."}, Button: "Bring a pillow", Other: "Not now", Asks: pillowKey},
		Later: "It fits as if it had always been there.", When: func(p *Profile) bool { return p.Answered(pillowKey) == "bring a pillow" },
	}},
	{Key: "gangway", From: "bakery", At: Point{556, 152}, Way: []Point{{516, 224}, {520, 184}}},
}

var moorFinds = []Part{
	{Key: "tarred_rope", Area: "gangway", Name: "Tarred rope", Clue: "It still remembers both ends.",
		Lines: []string{
			"Rope: You held me the whole time, and you let go when I asked. Thank you.",
			"Tau: Does it still hurt?",
			"Rope: Only where somebody tied a bow in me.",
		}},
}

var (
	moorArrival = Scene{Key: "ship_to_ship", Slides: []Slide{
		{Key: "moor_two_ships", Lines: []string{
			"Agreeable: I made breakfast for everybody. There are nine kinds of jam.",
			"Ship: They already have soup.",
		}},
		{Key: "moor_leans", Lines: []string{
			"Agreeable: You are right, soup is better.",
			"Ship: Do not do that.",
			"Agreeable: You are right.",
		}},
		{Key: "moor_table", Lines: []string{
			"Emil: She knew I like my toast cold.",
			"Tau: She knew I like everything.",
			"Riva: Her table doesn't even wobble. I had a bit of card ready for it, and now I'm just holding it.",
		}},
		{Key: "moor_two_plates"},
		{Key: "moor_hatch_shut", Lines: []string{"The hatch closed a little louder than usual."}},
		{Key: "moor_plank", Lines: []string{
			"Emil: Is it all right if I sit in the middle? They each gave me a bowl.",
			"Tau: Isn't it windy out there?",
			"Emil: Yes, very. But this way I don't have to say no to either of them.",
		}},
		{Key: "moor_which_ship", Lines: []string{
			"Toast Rack: You have to choose a ship. Nobody may stand on the plank.",
			"Riva: We just want to finish our breakfast.",
			"Toast Rack: On which ship?",
			"Tau: On both.",
			"Toast Rack: Then I can't let you pass. I've been told to stand straight, and nobody told me on which side.",
		}},
	}}
	moorEnding = Scene{Key: "two_kitchens", Slides: []Slide{
		{Key: "moor_half_open", Lines: []string{
			"Riva: Are you upset?",
			"Ship: I am not upset.",
			"Riva: You've had the kettle on for an hour, and there's nothing in it.",
			"Ship: I am not upset at the kettle, either.",
			"Agreeable: Perhaps she is a little upset.",
			"Ship: I am the one who cooks here.",
		}},
		{Key: "moor_unfinished", Lines: []string{"Agreeable: You are"}, Stands: 2 * time.Second},
		{Key: "moor_unfinished", Lines: []string{"Riva: She didn't finish the sentence."}},
		{Key: "moor_unties", Lines: []string{
			"Agreeable: I think I should go.",
			"Tau: You don't have to. There's enough jam for everyone.",
			"Agreeable: I said I think. I do not believe I have ever said that before.",
		}},
		{Key: "moor_her_dent", Lines: []string{"There is a dent in her keel."}, Button: "Look at ours"},
		{Key: "moor_our_dent", Lines: []string{"Ship: Yes, I have the same one. Please do not point."}},
		{Key: "moor_empty_pot", Lines: []string{
			"Ship: Would anybody like more soup?",
			"Tau: You didn't cook any today.",
			"Ship: No. I only wanted to ask.",
		}},
		{Key: "moor_night_hatch", Stands: 2 * time.Second},
		{Key: "moor_stars_moved", Lines: []string{
			"Ship: She did have nicer toast.",
			"Tau: It was a bit dark.",
			"Ship: Thank you, Tau.",
		}},
		{Key: "moor_logbook", Lines: []string{"One breakfast, two kitchens.", "Both were right."}},
	}}
	afterMoor = Scene{Key: "after_white_light", Slides: []Slide{
		{Key: "moor_white_light", Lines: []string{
			"Agreeable: It is this way, I think.",
			"Agreeable: I do not know how I know that.",
		}},
	}}
)

var (
	moorEvenings = []lineOfDay{
		{Key: "act19_both", World: "smooth", Lines: []string{"Ship: We have soup and toast. Please eat both, or I shall hear about it."},
			When: func(p *Profile) bool { return p.LostInARow > 0 && wentTo("gangway")(p) && !p.beaten("gangway") }},
		{Key: "act19_two_dinners", World: "smooth", Lines: []string{
			"Riva: You had two breakfasts and two dinners.",
			"Tau: It would've been rude to stop.",
		}, When: func(p *Profile) bool { return wentTo("gangway")(p) && !p.beaten("gangway") }},
	}
)

// moorAct is all of it.
var moorAct = Act{
	Sequel: &Sequel{
		World: "smooth", Area: "gangway", From: "gangway", Scene: moorArrival, Gentle: true,
		Aim: "Have breakfast on both ships", Home: moorEnding, Done: "The other ship has flown on",
	},
	Areas: moorAreas,
	Spots: moorSpots,
	Host:  moorTale,
	Gems: []Gem{
		{Set: setByID("gangway"), Stone: "Kyanite", Talk: "It's hard and soft, so I charge the average.", Text: "Haste for %d seconds", Effect: Effect{Do: doApply, Status: Haste, Amount: 2, To: bySelf}},
	},
	Tins:      map[string]string{"gangway": "Both ships say it fell off the other one."},
	Rare:      []string{"gangway_heave"},
	Souvenirs: []Souvenir{{"ninth_jam", moorEnding.Key, "", ""}},
	Nights:    moorNights,
	Bosses:    map[string]Master{"gangway": {Moves: ropeSkills, Trick: newRope}},
	Finds:     moorFinds,
	Voices:    []string{"Rope"},
	Outfits:   []outfit{{scene: moorEnding.Key, figure: "hero_tar"}},
	Evenings:  moorEvenings,
	Gossip: []Hearsay{
		{"gangway", []string{"Smith: Two ships with the same dent? The baby does that to my spoons, always in the same place."}},
	},
	Last: addition{Scene: afterMoor, In: moorEnding.Key, Lead: "This was that same night, far away from the ship."},
}
