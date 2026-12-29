package core

import "time"

// All names, texts and numbers of the seventh act of the fourth saga: somebody who has been
// hiding for twelve years. The rules are in slice.go.

const (
	sorryGives    = 3               // Nibs gives back one part in three of what a hit did
	startledFor   = 4 * time.Second // after a perfect move
	startledSpeed = 12              // percent faster

	calmMost = 2 // perfect moves
	calmKey  = "nibs_kept_calm"

	textSorryTowel = "Nibs: I'm sorry I hit you. I'm sorry about the towel, too, that was in spring."
)

// The skills of the bosses are plain, their rules make the difference.
var nibsSkills = []*Skill{
	{ID: "nibs_oops", Name: "Oops", Slot: Auto, Color: "#C898A8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Oops", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "nibs_it_was_me", Name: "It Was Me", Slot: Free, Color: "#F8E8D0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "It Was Me", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	bridgePepper     = kindOf("noses", "pepper_mill").strong(20)
	bridgePickpocket = kindOf("shadow", "pickpocket").strong(20)
)

var sliceAreas = []Area{
	{Set: setByID("cakebridge"), Hails: []string{"Cake Fork: We know all about the thief. I've got three opinions, one on each prong."},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Stairs", "The Slide"}, Line: "Bridge keeper: The stairs are icy. The slide's worse, but it's icing."},
		Supplies: 9, Stages: 10, Gold: 49, Guests: []EnemyKind{bridgePepper, bridgePickpocket}, Words: []string{
			"Nibs: It was me. I ate the last slice, and when I was six I took a spoon as well.",
			"Tau: We're only looking for a friend.",
			"Nibs: That's what the police would say. I've been waiting for you for twelve years.",
			"Riva: We're not the police. Nobody's sent us.",
			"Nibs: They put out a slice every year, so that I don't forget. Now they've sent two people with a shield.",
			"Nibs: I'm not coming with you. I've got washing on the line.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Nibs")},
			{"calm", counted(calmKey, 1, "Beat Nibs with at most two perfect moves")},
			{"drifted", onlyRoad("Always take the Slide")},
			{"perfects", perfectsInARow(9)},
			{"healthy", winHealthy(70)},
		}},
}

var sliceNights = map[string][]Night{
	"cakebridge": {
		{
			Name:     "Coffee and cake",
			Foes:     []EnemyKind{kindOf("cakebridge", "cake_fork"), kindOf("cakebridge", "cake_fork"), kindOf("cakebridge", "doily"), bridgePepper},
			Champion: kindOf("cakebridge", "cake_fork").as("Sharpest Fork", 155, "basic_blade", "cakebridge_icing", "basic_kick"),
		},
		{
			Name:     "Clean table",
			Foes:     []EnemyKind{kindOf("cakebridge", "doily"), kindOf("cakebridge", "doily"), bridgePickpocket, kindOf("cakebridge", "cake_fork")},
			Champion: kindOf("cakebridge", "doily").as("Whitest Doily", 160, "basic_jab", "cakebridge_rail", "basic_guard"),
		},
	},
}

// sliceTale holds nothing up.
var sliceTale = Tale{
	{"ask_the_forks", "Bridge keeper", "Could you find out what the forks say about us? They go quiet whenever I come past.", beatFoes(20, "cakebridge"), Reward{Gold: 720, Supplies: 6},
		[]string{"Bridge keeper: They only talk when they've lost, and there are twenty of them. I'd like to hear them all."},
		[]string{"Bridge keeper: Sixty opinions, and every one of them was about crumbs. I feel much better."}},
}

var sliceSpots = []Spot{
	{Key: "quietship", Name: "Tiebreaker", At: Point{52, 336}},
	{Key: "last_sign", Name: "Last Sign", At: Point{140, 348}, Host: true, Lines: []string{"Ship: This is the last sign. After it there is only snow, and one row of footprints."}, News: []Hearsay{
		{"cakebridge", []string{"Bridge keeper: There are two plates on the railing now, and nobody's cross about either of them."}},
	}},
	{Key: "one_slice", Name: "Plate", At: Point{220, 324}, Stop: &Stop{
		Before: "cakebridge", At: Point{220, 304}, Touch: Point{220, 300}, Gold: 150,
		Hint:  "A plate on the railing",
		Text:  "The slice is from this year, and the sign is much older.",
		Later: "The plate is empty, and it has been washed.", When: since("cakebridge"),
	}},
	{Key: "cakebridge", From: "last_sign", At: Point{300, 336}, Way: []Point{{220, 324}}},
}

var sliceAchievements = []Achievement{
	{Key: "foes", Name: "Quiet Company", Text: "Meet 250 foes on the Quiet Side", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Soft Hands", Text: "Finish 500 moves perfectly on the Quiet Side", Need: 500, count: perfectsDone},
	{Key: "narrow", Name: "One Crumb Left", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Kind Visitor", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Both Halves", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Room for One More", Text: "Finish every challenge of this world", count: challengesDone},
}

var sliceFinds = []Part{
	{Key: "folded_note", Area: "cakebridge", Name: "Folded note", Clue: "I left half a slice for her. She did not eat it, so I will come back.",
		Lines: []string{"Tau: I hope he comes back before the icing freezes."}},
}

var (
	sliceArrival = Scene{Key: "cakebridge_welcome", Slides: []Slide{
		{Key: "slice_sugar_railing", Lines: []string{
			"Bridge keeper: Welcome to Cakebridge. Don't lick the railing, it's been painted.",
			"Riva: Somebody's left a slice of cake on it.",
			"Bridge keeper: We do that every year. The last slice went missing at a wedding, and now it's a tradition.",
			"Riva: And who eats it?",
			"Bridge keeper: Nobody. It's only there to remind us.",
		}},
		{Key: "slice_two_eyes", Lines: []string{"Tau: Somebody lives down there. Maybe they've seen our friend."}},
	}}
	sliceEnding = Scene{Key: "nobody_was_angry", After: "cakebridge", Slides: []Slide{
		{Key: "slice_through_the_paws", Lines: []string{
			"Nibs: You really aren't angry with me?",
			"Tau: No. Nobody up there is, I think. May I fetch the two who got married?",
		}},
		{Key: "slice_old_couple", Lines: []string{
			"Bride: You ate it? We were so glad. We'd each had one bite, and we didn't know where to hide it.",
			"Bride: It was a terrible cake. We've wanted to tell somebody for twelve years.",
		}},
		{Key: "slice_one_paw_down", Lines: []string{
			"Nibs: I've been hiding for twelve years, and it wasn't even good.",
			"Tau: Would you like to come and have supper with us?",
			"Nibs: Not yet. I have to get used to it first. I haven't done anything, have I?",
		}},
		{Key: "slice_his_writing", Lines: []string{
			"Tau: That's his writing. He was here, and he brought her half.",
			"Riva: Then he knows what it's like to hide.",
		}},
		{Key: "slice_logbook", Lines: []string{
			"One slice, twelve years.",
			"Nobody was ever angry.",
		}},
	}}
	sliceAfter = Scene{Key: "after_two_plates", Slides: []Slide{
		{Key: "slice_second_plate", Lines: []string{"Nibs: I only put out one plate."}},
	}}
)

// sliceWorld is all of the place.
var sliceWorld = World{
	ID: "quietside", Name: "The Quiet Side", Areas: sliceAreas, Spots: sliceSpots,
	After: "halfopen", Rank: 40, Arrival: sliceArrival,
	Table: "hatchlight", Blanket: halfABlanket, Host: sliceTale, Aims: Aims{
		Fly:  "Find out who lives under the bridge",
		Each: []string{"Find out who lives under the bridge"},
		Done: "Follow the tracks",
	}, Achievements: sliceAchievements,
}

var (
	sliceEvenings = []lineOfDay{
		{Key: "act30_spoons", World: "quietside", Lines: []string{
			"Riva: Somebody's washed all our spoons.",
			"Tau: Twice, by the look of them.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("cakebridge") }},
		{Key: "act30_asked_first", World: "quietside", Lines: []string{
			"Riva: You asked her first today, before you ran off to fetch them.",
			"Tau: It takes longer. But she was still there when I got back.",
		}, When: since("cakebridge"), Soon: true},
	}
	sliceMornings = []lineOfDay{
		{Key: "morning_second_slice", World: "quietside", Lines: []string{"Bridge keeper: There were two slices on the railing this morning, so I'm sending you one."}, When: since("cakebridge")},
	}
)

// sliceAct is all of it.
var sliceAct = Act{
	World: sliceWorld,
	Gems: []Gem{
		{Set: setByID("cakebridge"), Stone: "Unakite", Talk: "It's pink and green, like icing on moss. Please don't lick it before you've paid.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"cakebridge": "This is for the railing, in case somebody comes up for it.",
	},
	Rare:   []string{"cakebridge_wedding"},
	Nights: sliceNights,
	Bosses: map[string]Master{
		"cakebridge": {Moves: nibsSkills},
	},
	Finds:    sliceFinds,
	Visits:   []Scene{sliceEnding},
	Voices:   []string{"Tau", "Bridge keeper", "Bride"},
	Evenings: sliceEvenings,
	Mornings: sliceMornings,
	Gossip: []Hearsay{
		{"cakebridge", []string{"Trader: Icing on a railing? In my shop those are two different prices."}},
	},
	Last:   addition{Scene: sliceAfter, In: sliceEnding.Key, Lead: "This was that night, under the bridge."},
	Region: "Quiet Stars", Planet: Planet{Key: "quietside", Veil: "large"},
}
