package core

import "time"

// All names, texts and numbers of the eighth act of the fourth saga: somebody whom nothing is
// wrong with, and foes who never attack. The rules are in alone.go.

const (
	peacefulMost = 3 // of those who never attack, in one run

	pokesEvery = 6 * time.Second // the Goose is worried
	pokesHeal  = 6
	pokesBelow = 60 // percent of the HP, above that they get a casserole
	potsMost   = 3
	PotsHold   = 1500 * time.Millisecond

	quillHurts   = 3 // HP for every pressed skill on Philippa, never the last one
	ListensAfter = 3 * time.Second

	peaceKey    = "left_in_peace"
	potsKey     = "casseroles_pushed"
	noisyKey    = "noisy_guests"
	philippaKey = "philippa_left_in_peace"
	peaceSeen   = "peace_seen"
	shadeKey    = "mind_the_shade"

	TextLeavePeace = "Leave in peace"

	textOnlyStands     = "Riva: It isn't doing anything. It only stands there."
	textSayGoodbye     = "Tau: Then we could just say goodbye."
	textMindTheShade   = "Sunshade: Thank you. Please mind the shade on your way out."
	textThisOneStarted = "This one started it"
	textReallyTerrible = "Goose: And how are you really? Terrible?"
	textDoNotClap      = "Philippa: You may watch. Please do not clap, or I will have to start again."
)

var guidePeace = guideText{"peace", "Leave in peace", "Some foes never attack. You can leave them in peace and still get your reward."}

// The skills of the bosses are plain, their rules make the difference.
var gooseSkills = []*Skill{
	{ID: "goose_pat_pat", Name: "Pat Pat", Slot: Auto, Color: "#E8E0D0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Pat Pat", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "goose_sit_down", Name: "Sit Down, Dear", Slot: Free, Color: "#D88858", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Sit Down, Dear", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var philippaSkills = []*Skill{
	{ID: "philippa_scales", Name: "Scales", Slot: Auto, Color: "#786850", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Scales", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "philippa_second_movement", Name: "Second Movement", Slot: Free, Color: "#E8D8B8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Second Movement", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	boatsDeckhand = kindOf("storm", "deckhand").strong(13)
	boatsSunshade = kindOf("noses", "sunshade").strong(17)
	roomWindup    = kindOf("clockwork", "windup").strong(17)
	roomCard      = kindOf("ringboats", "card").strong(17)
)

var aloneAreas = []Area{
	{Set: setByID("ringboats"), After: "cakebridge", Rank: 41, Peaceful: []string{"sunshade"}, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Small Boats", "Soup Boats"}, Line: "Deckhand: Take the small boats. The big ones have soup in them."},
		Supplies: 9, Stages: 10, Gold: 49, Guests: []EnemyKind{boatsDeckhand, boatsSunshade}, Words: []string{
			"Goose: You can't go in now. That poor lady lives all alone, and nobody's looking after her.",
			"Riva: There are thirty boats here.",
			"Goose: And she hasn't opened the door to one of them. That's how bad it is.",
			"Tau: We only want to ask her about a friend.",
			"Goose: She needs rest, and she needs casseroles. She certainly doesn't need questions.",
			"Riva: Has anybody asked her what she needs?",
			"Goose: She's far too sad to know. And you look pale as well, dear. Sit down, I've got one left.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Concerned Goose")},
			{"pots", counted(potsKey, 3, "Push 3 casseroles off the Goose's ring")},
			{"drifted", onlyRoad("Always take the Soup Boats")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("oneroom"), Opening: aloneAtThePiano, Midway: Midway{After: 5, Scene: aloneRecipe}, After: "ringboats", Peaceful: []string{"metronome", "house_plant"}, Trick: newNoise, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Path", "The Bushes"}, Line: "Riva: The path's quiet. There's singing in the bushes."},
		Supplies: 9, Stages: 10, Gold: 50, Guests: []EnemyKind{roomWindup, roomCard}, Words: []string{
			"Philippa: You are number 31. I do not need another casserole, but thank you for thinking of me.",
			"Tau: Everybody out there says that you must be lonely.",
			"Philippa: They have never asked. I play in the morning and I read in the evening, and I like both.",
			"Tau: But something must have happened.",
			"Riva: Tau. I think she means it.",
			"Philippa: I am going to play now. You may stay as long as you are quiet, and the door is behind you.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Philippa")},
			{"goodbye", counted(philippaKey, 1, "Leave Philippa in peace")},
			{"noise", counted(noisyKey, 15, "Win 15 fights against noisy guests")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var aloneNights = map[string][]Night{
	"ringboats": {
		{
			Name:     "Supper time",
			Foes:     []EnemyKind{kindOf("ringboats", "casserole"), kindOf("ringboats", "casserole"), boatsDeckhand, kindOf("ringboats", "card")},
			Champion: kindOf("ringboats", "casserole").as("Hottest Casserole", 165, "basic_blade", "ringboats_pots", "basic_heavy"),
		},
		{
			Name:     "Kind regards",
			Foes:     []EnemyKind{kindOf("ringboats", "card"), kindOf("ringboats", "card"), boatsSunshade, kindOf("ringboats", "casserole")},
			Champion: kindOf("ringboats", "card").as("Loudest Card", 145, "basic_jab", "ringboats_oar", "basic_kick"),
		},
	},
	"oneroom": {
		{
			Name:     "Scales",
			Foes:     []EnemyKind{kindOf("oneroom", "metronome"), kindOf("oneroom", "metronome"), roomCard, kindOf("oneroom", "house_plant")},
			Champion: kindOf("oneroom", "metronome").as("Strictest Metronome", 150, "basic_jab", "oneroom_lid", "basic_kick"),
		},
		{
			Name:     "Late visitors",
			Foes:     []EnemyKind{roomWindup, roomCard, roomWindup, kindOf("oneroom", "metronome")},
			Champion: roomWindup.as("Last Windup", 155, "basic_blade", "oneroom_piano", "basic_heavy"),
		},
	},
}

// aloneTale holds nothing up.
var aloneTale = Tale{
	{"say_goodbye", "Deckhand", "Could you show me how you say goodbye nicely?", countUp(peaceKey, 3, "ringboats", "Leave 3 foes in peace", "goodbyes"), Reward{Gold: 700, Supplies: 6},
		[]string{"Deckhand: The sunshades never hurt anybody. Leave three of them in peace, and I'll watch how it's done."},
		[]string{"Deckhand: I tried it at home. I said goodbye, and I was out of the door in under an hour."}},
	{"in_three", "Metronome", "Could you keep the noisy ones away from the piano?", winFights(15, "oneroom"), Reward{Gold: 720, Supplies: 6},
		[]string{"Metronome: She plays in three, and the cards sing in two. I can't be in the middle of that every day."},
		[]string{"Metronome: Tock. That means thank you."}},
}

var aloneSpots = []Spot{
	{Key: "clean_pots", Name: "Pots", From: "cakebridge", At: Point{380, 316}, Hidden: true, Stop: &Stop{
		Before: "ringboats", At: Point{380, 296}, Touch: Point{380, 296}, Supplies: 5,
		Hint:  "A stack of clean pots",
		Text:  "Each of them has a name on the bottom.",
		Later: "One of the pots says Me.", When: since("ringboats"),
	}},
	{Key: "ringboats", From: "cakebridge", At: Point{460, 332}, Way: []Point{{380, 316}}},
	{Key: "one_chair", Name: "Tree", From: "ringboats", At: Point{536, 296}, Hidden: true, Stop: &Stop{
		Before: "oneroom", At: Point{548, 312}, Touch: Point{556, 316}, Gold: 150,
		Hint:  "A tree with one chair under it",
		Text:  "There was never a second one. You can tell by the grass.",
		Later: "She has moved her chair into the sun.", When: since("oneroom"),
	}},
	{Key: "oneroom", From: "ringboats", At: Point{580, 216}, Way: []Point{{536, 296}}},
}

var aloneFinds = []Part{
	{Key: "empty_boat", Area: "ringboats", Name: "Empty boat", Clue: "There is snow on every bench but this one.",
		Lines: []string{"Goose: Well. Go in, number 31, but be very gentle. And take her this, it's got peas in it."}},
	{Key: "half_a_biscuit", Area: "oneroom", Name: "Half a biscuit", Clue: "The note beside it says: Thank you for the music.",
		Lines: []string{"Philippa: Somebody left me half a biscuit in an empty boat. I was so pleased that I never ate it."}},
}

var aloneVisits = []Scene{
	{Key: "right_length", After: "oneroom", When: func(p *Profile) bool { return p.Counts[philippaKey] > 0 }, Slides: []Slide{
		{Key: "alone_right_length", Lines: []string{"Philippa: Thank you. That was exactly the right length for a visit."}},
		{Key: "alone_he_looked_back", Lines: []string{
			"Philippa: Your friend was here, too. He listened from a boat, and he never came to the door.",
			"Philippa: He is not like me, though. When I go somewhere, I do not look back. He looked back twice.",
			"Tau: So he didn't really want to go.",
		}},
	}},
	{Key: "now_i_am_tired", After: "oneroom", When: func(p *Profile) bool { return p.Counts[philippaKey] == 0 }, Slides: []Slide{
		{Key: "alone_tired", Lines: []string{
			"Philippa: Now I am tired, and nothing is any better than before.",
			"Riva: She didn't even hit back.",
			"Tau: I know. I feel awful.",
		}},
	}},
	{Key: "right_at_the_back", After: "ringboats", Slides: []Slide{
		{Key: "alone_snowless_bench", Stands: 2 * time.Second},
		{Key: "alone_all_night", Lines: []string{
			"Tau: Somebody sat here all night, right at the back.",
			"Riva: Without a casserole.",
		}},
	}},
	{Key: "this_thursday", After: "oneroom", Evening: true, Slides: []Slide{
		{Key: "alone_friday_is_fine", Lines: []string{
			"Lookout: Are you free on Thursday? I've found my house, but I can't see the door.",
			"Tau: On Thursday I've got something on. On Friday I'm all yours.",
			"Lookout: Friday's fine. It isn't going anywhere.",
		}},
		{Key: "alone_two_bowls", Lines: []string{
			"Riva: I'm cooking for two tonight.",
			"Tau: I know. And I know who's coming.",
		}},
		{Key: "alone_moon", Lines: []string{
			"Emil: Come along, everybody. The moon's very interesting tonight.",
			"Trader: What does it cost?",
		}},
		{Key: "alone_salt_in_the_middle", Stands: 4 * time.Second},
		{Key: "alone_boot_prints", Stands: 3 * time.Second},
	}},
}

var (
	aloneArrival = Scene{Key: "number_31", Slides: []Slide{
		{Key: "alone_island", Lines: []string{
			"Riva: What a lovely place to live on your own.",
			"Tau: All on her own. The poor thing.",
		}},
		{Key: "alone_ring_of_pots", Lines: []string{
			"Deckhand: Take a number, please. We've all come to cheer her up. She's very sad.",
			"Tau: Did she say so?",
			"Deckhand: No. That's how we know.",
			"Riva: Our friend's tracks go down to the water here. She may have seen him.",
		}},
		{Key: "alone_take_a_number", Lines: []string{"Tau: We're number 31."}},
	}}
	aloneAtThePiano = Scene{Key: "what_happened", Slides: []Slide{
		{Key: "alone_at_the_piano", Lines: []string{
			"Tau: So what happened to you?",
			"Philippa: I had breakfast, and then I had a very good morning.",
		}},
	}}
	aloneRecipe = Scene{Key: "a_recipe", Slides: []Slide{
		{Key: "alone_a_letter", Lines: []string{
			"Tau: Was there a letter? Or a storm?",
			"Philippa: There was a letter. It was a recipe for bread.",
		}},
	}}
	aloneHint = []Slide{
		{Key: "alone_empty_boat_talk", Lines: []string{"Swimmer: Somebody listened from that empty boat! He looked back twice when he left!"}},
	}
	aloneEnding = Scene{Key: "nothing_is_wrong", Slides: []Slide{
		{Key: "alone_go_home", Lines: []string{
			"Tau: She's fine. You can all go home.",
			"Deckhand: And what do we do with thirty casseroles?",
			"Riva: Eat them. You've been sitting here since Sunday.",
		}},
		{Key: "alone_towel", Lines: []string{
			"Swimmer: I came to ask if she wants to swim!",
			"Philippa: Not today. But thank you for asking.",
			"Swimmer: Then I'll ask again in summer!",
			"Riva: Out of thirty-one people she's the only one who brought a question.",
		}},
		{Key: "alone_why_doesnt_he", Lines: []string{
			"Riva: She likes it out there on her own. He doesn't.",
			"Tau: Then why doesn't he come in?",
		}},
		{Key: "alone_logbook", Lines: []string{
			"One lady, and nothing was wrong.",
			"We asked the wrong question all day.",
		}},
	}}
	aloneAfter = Scene{Key: "after_open_window", Slides: []Slide{
		{Key: "alone_window_open", Lines: []string{"Philippa: I leave it open a little now. He may still be listening from somewhere."}},
	}}
)

var (
	aloneEvenings = []lineOfDay{
		{Key: "act31_casseroles", World: "quietside", Lines: []string{
			"Tau: We've still got nine casseroles.",
			"Riva: Ten. There was one behind the door.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["ringboats"] > 0 && !p.beaten("oneroom") }},
		{Key: "act31_full", World: "quietside", Lines: []string{
			"Tau: And how are you really?",
			"Riva: Full.",
		}, When: since("ringboats"), Soon: true},
	}
	aloneMornings = []lineOfDay{
		{Key: "morning_with_peas", World: "quietside", Lines: []string{"Deckhand: I've got casseroles left over. They're all with peas, I'm sorry."}, When: since("ringboats")},
	}
)

// aloneAct is all of it.
var aloneAct = Act{
	Sequel: &Sequel{
		World: "quietside", Area: "ringboats", Last: "oneroom", From: "ringboats", Scene: aloneArrival,
		Each: []string{
			"Get past thirty casseroles",
			"Ask Philippa about our friend",
		}, Home: aloneEnding, Detour: Detour{
			Behind: "alone_towel", Slides: aloneHint, When: func(p *Profile) bool { return p.Counts[philippaKey] == 0 },
		}, Done: "Look for his door", Gentle: true,
	},
	Areas: aloneAreas,
	Spots: aloneSpots,
	Host:  aloneTale,
	Gems: []Gem{
		{Set: setByID("ringboats"), Stone: "Variscite", Talk: "It's as green as a pond with nobody in it.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("oneroom"), Stone: "Serpentine", Talk: "It's cool and smooth, like a piano.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"ringboats": "This is for the lady. She does not have to answer.",
		"oneroom":   "This is for the pianist. It does not crumble on the keys.",
	},
	Rare:   []string{"ringboats_pots", "oneroom_piano"},
	Nights: aloneNights,
	Bosses: map[string]Master{
		"ringboats": {Moves: gooseSkills, Trick: newGoose},
		"oneroom":   {Moves: philippaSkills, Trick: newRecital, Peaceful: true},
	},
	Finds:    aloneFinds,
	Visits:   aloneVisits,
	Voices:   []string{"Goose"},
	Evenings: aloneEvenings,
	Mornings: aloneMornings,
	Gossip: []Hearsay{
		{"oneroom", []string{"Trader: Thirty casseroles, and I offered one coin for each. They wanted to give them away. That hurt."}},
	},
	Last: addition{Scene: aloneAfter, In: aloneEnding.Key, Lead: "This was that night, beside the piano."},
	Guide: []lesser{
		{guidePeace, peaceSeen, "heart"},
	},
}
