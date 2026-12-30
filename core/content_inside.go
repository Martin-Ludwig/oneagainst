package core

import "time"

// All names, texts and numbers of the sixth act of the fourth saga: a house in which everybody
// is warm and nobody may leave. The rules are in inside.go.

const (
	blanketEvery = 8 * time.Second // goes on from fight to fight
	blanketsMost = 3
	blanketSafe  = 15 // percent less damage from the foe for each
	blanketSlow  = 12 // percent slower for each
	thrownSlow   = 20 // percent, the foe
	ThrownFor    = 4 * time.Second

	SitsAfter   = 6 * time.Second // without a pressed skill
	SitsLongest = 10 * time.Second
	sitsHeals   = 2  // HP every second, both
	sitsForce   = 25 // percent more of the costly skill that ends it

	DressEvery = 10 * time.Second
	DressFor   = 4 * time.Second

	TailEvery = 5 * time.Second
	tailHurt  = 5               // of the numbers of the data
	WaveNeeds = 3 * time.Second // from the head to the tail
	headSlow  = 25              // percent

	argueHelps    = 12 // percent faster for the side that is helped
	DoorSteps     = 4
	doorSharedFor = 2 * time.Second // a shared move opens two and holds them

	thrownKey   = "blankets_thrown"
	sundayKey   = "won_under_three"
	lightKey    = "won_light"
	warmPlace   = "warm_place"
	blanketSeen = "blanket_seen"

	textSunday       = "Emil: One blanket's nice. With two you're slow, and with three it's Sunday."
	textHaveIt       = "Riva: Here, you have it."
	textGoBack       = "The Armchair: So they stayed, all of them. But let me go back a bit."
	textOtherClothes = "Riva: The buttons haven't moved. They've only got other clothes on."
	textNobodyInside = "The Doll: Shoulders 42, and nobody inside."
	textTailWags     = "At the far end, a tail starts to wag."
	textCloseIt      = "Madame Hush: Close it, please. I have never slept so well."
	textLeaveOpen    = "Fenna: Leave it open! My tram hasn't got any tracks in here."
	textFallOut      = "Aunt Winter: A gap is where people fall out."
	textDriveThrough = "Fenna: It's also where I drive through."
	textNobodyLeaves = "Tau: Nobody has to leave."
	textNobodyStays  = "Riva: And nobody has to stay."
)

var guideBlankets = guideText{"blankets", "Blankets", "Each blanket keeps you safer and makes you slower. Any skill of Riva's throws one on the foe."}

// The skills of the bosses are plain, their rules make the difference.
var armchairSkills = []*Skill{
	{ID: "armchair_small_change", Name: "Small Change", Slot: Auto, Color: "#A86848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Small Change", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "armchair_long_story", Name: "Long Story", Slot: Free, Color: "#F0D8A8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Long Story", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var tailorsDollSkills = []*Skill{
	{ID: "doll_pin_prick", Name: "Pin Prick", Slot: Auto, Color: "#B088A8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Pin Prick", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "doll_full_costume", Name: "Full Costume", Slot: Free, Color: "#F0E0E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Full Costume", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var sausageSkills = []*Skill{
	{ID: "sausage_cold_nose", Name: "Cold Nose", Slot: Auto, Color: "#C08858", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Cold Nose", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "sausage_roll_over", Name: "Roll Over", Slot: Free, Color: "#F0D8B8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Roll Over", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var housekeeperSkills = []*Skill{
	{ID: "housekeeper_tuck_in", Name: "Tuck In", Slot: Auto, Color: "#C8D8F0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tuck In", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "housekeeper_shut_the_door", Name: "Shut the Door", Slot: Free, Color: "#FFFFFF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Shut the Door", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	carpetSlipper     = kindOf("corridor", "slipper").strong(17)
	carpetToast       = kindOf("fire", "toast").strong(17)
	costumesCosy      = kindOf("carpet", "tea_cosy").strong(17)
	costumesPatchwork = kindOf("neon", "patchwork").strong(17)
	porchBottle       = kindOf("carpet", "water_bottle").strong(16)
	porchDraught      = kindOf("corridor", "draught").strong(16)
	porchHare         = kindOf("frost", "snowhare").strong(16)
)

// insideCarpetOpening comes before the first trip there.
var insideCarpetOpening = Scene{Key: "fenna", Slides: []Slide{
	{Key: "inside_carpet_tram", Lines: []string{
		"Fenna: Careful. If you walk around in here, they tuck you in.",
		"Tau: Who are you?",
		"Fenna: I'm Fenna. I drive the last tram in Neon Alley, or I did, until that man with the keys locked it.",
		"Fenna: Now I drive round this carpet. I asked to leave yesterday, and they tucked me in twice.",
	}},
}}

// insideCostumesOpening comes before the first trip there.
var insideCostumesOpening = Scene{Key: "it_sounds_like_wool", Slides: []Slide{
	{Key: "inside_two_blankets", Lines: []string{"Tau: What I wanted to say is this."}},
}}

var insideAreas = []Area{
	{Set: setByID("carpet"), Trick: newBlankets, Also: []func() Trick{newKnot},
		Midway: Midway{After: 4, Scene: insideThursday}, Opening: insideCarpetOpening,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Long Carpet", "Warmer Way"}, Line: "Fenna: Take the carpet. The other way gets warmer and warmer."},
		Supplies: 9, Stages: 10, Gold: 47, Guests: []EnemyKind{carpetSlipper, carpetToast}, Words: []string{
			"The Armchair: Sit down, sit down. So that's how they all came to live here. Now, how did it start?",
			"Tau: We're looking for the way out.",
			"The Armchair: That comes up later. It's a long story, and everybody stays until the end.",
			"Riva: When's the end?",
			"The Armchair: I've never got there. Whenever I'm close, somebody gets up, and I have to start again.",
			"Riva: We're going to get up now.",
			"The Armchair: Oh, no. Not this time. You two look like a very good audience.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Armchair")},
			{"sunday", counted(sundayKey, 1, "Win a fight under three blankets")},
			{"drifted", onlyRoad("Always take the Warmer Way")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("costumes"), Trick: newBlankets, Also: []func() Trick{newKnot},
		Midway: Midway{After: 7, Scene: insideNotYet}, Opening: insideCostumesOpening, After: "carpet",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Coats", "The Costumes"}, Line: "Riva: The coats are this way. The costumes are that way."},
		Supplies: 9, Stages: 10, Gold: 47, Guests: []EnemyKind{costumesCosy, costumesPatchwork}, Words: []string{
			"The Doll: Shoulders 42, sleeves 60. I have just the thing. Nobody will know that it's you.",
			"Riva: I know that coat. I wore it for a year.",
			"The Doll: And in that whole year nobody asked you a single question. Wasn't it lovely?",
			"Riva: No. It was only quiet.",
			"The Doll: You came in here upset, dear. In a costume it doesn't show.",
			"Riva: I'd rather it showed. I'm not putting any of them on.",
			"The Doll: Hold still. It's only for a while.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Tailor's Doll")},
			{"light", counted(lightKey, 8, "Win 8 fights with one blanket or none")},
			{"noheal", winWithHeals(5)},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(70 * time.Second))},
		}},
	{Set: setByID("porch"), Trick: newBlankets, Also: []func() Trick{newKnot},
		After:    "costumes",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Dry Boards", "The Umbrellas"}, Line: "Emil: One way's dry. The other way's got umbrellas in it."},
		Supplies: 9, Stages: 10, Gold: 48, Guests: []EnemyKind{porchBottle, porchDraught, porchHare}, Words: []string{
			"Tau: There's the door to the outside. And there's a dog in front of it. A lot of dog.",
			"Riva: He's a draught excluder. He keeps the cold out, that's his whole job.",
			"Tau: But he keeps everybody in, too.",
			"Sausage: Hmpf.",
			"Riva: I don't want to hurt him. We only have to get him to roll over.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Sausage")},
			{"throw", counted(thrownKey, 20, "Throw 20 blankets on foes")},
			{"drifted", onlyRoad("Always take the way past the umbrellas")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var insideFinale = Area{
	Set: &Set{
		ID: "halfopen", Name: "Half Open", Place: "The Front Door", Color: "#F0D8A8", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "aunt_winter", Name: "Aunt Winter", HP: 290, Power: 26, Pause: 450 * time.Millisecond},
	},
	After: "porch", Stages: 1, Gold: 20, Duel: true, Trick: newBlankets, Also: []func() Trick{newKnot},
	Words: []string{
		"Aunt Winter: There is a draught in my house.",
		"Tau: We've opened the door a little. Some people here would like to go home.",
		"Aunt Winter: And in the night one of them gets lost, and then nobody knows where to look.",
		"Riva: They know the way. You've counted everybody in, but you didn't ask anybody.",
		"Aunt Winter: I had a door that was open once, dear. Somebody stood outside it, and I came too late.",
		"Aunt Winter: So I am going to shut this one now, and you will go back to bed.",
		"Tau: We can't let you do that.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Aunt Winter")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(36 * time.Second))},
	},
}

var insideNights = map[string][]Night{
	"carpet": {
		{
			Name:     "Bedtime",
			Foes:     []EnemyKind{kindOf("carpet", "water_bottle"), kindOf("carpet", "water_bottle"), carpetSlipper, kindOf("carpet", "tea_cosy")},
			Champion: kindOf("carpet", "water_bottle").as("Warmest Bottle", 155, "basic_blade", "carpet_bottle", "basic_heavy"),
		},
		{
			Name:     "Breakfast in bed",
			Foes:     []EnemyKind{carpetToast, kindOf("carpet", "tea_cosy"), carpetToast, kindOf("carpet", "water_bottle")},
			Champion: carpetToast.as("Crispest Toast", 150, "basic_jab", "carpet_snuffer", "basic_kick"),
		},
	},
	"costumes": {
		{
			Name:     "Fitting",
			Foes:     []EnemyKind{kindOf("costumes", "coat_hanger"), kindOf("costumes", "coat_hanger"), costumesCosy, kindOf("costumes", "costume")},
			Champion: kindOf("costumes", "coat_hanger").as("Widest Hanger", 150, "basic_blade", "costumes_hanger", "basic_kick"),
		},
		{
			Name:     "Old clothes",
			Foes:     []EnemyKind{kindOf("costumes", "costume"), costumesPatchwork, kindOf("costumes", "costume"), kindOf("costumes", "coat_hanger")},
			Champion: kindOf("costumes", "costume").as("Bravest Costume", 155, "basic_jab", "costumes_hat", "basic_heavy"),
		},
	},
	"porch": {
		{
			Name:     "Rainy day",
			Foes:     []EnemyKind{kindOf("porch", "umbrella_stand"), kindOf("porch", "umbrella_stand"), porchDraught, porchBottle},
			Champion: kindOf("porch", "umbrella_stand").as("Fullest Stand", 160, "basic_jab", "porch_umbrella", "basic_guard"),
		},
		{
			Name:     "Wet paws",
			Foes:     []EnemyKind{porchDraught, porchHare, porchDraught, kindOf("porch", "umbrella_stand")},
			Champion: porchHare.as("Politest Hare", 145, "basic_jab", "porch_gap", "basic_kick"),
		},
	},
}

// insideTale holds nothing up.
var insideTale = Tale{
	{"ring_the_tram", "Fenna", "Could you throw off some blankets? I can't see the carpet.", countUp(thrownKey, 10, "carpet", "Throw off 10 blankets", "blankets"), Reward{Gold: 680, Supplies: 6},
		[]string{"Fenna: They even put one over my bell. If you throw off ten, I can ring it again."},
		[]string{"Fenna: I rang it, and somebody said shh. I've missed that so much."}},
	{"walk_together", "Costume 212", "Could you show me how two people walk together?", countUp(knotKey, 5, "costumes", "Land 5 moves together", "moves"), Reward{Gold: 700, Supplies: 6},
		[]string{"Costume 212: I've got no one inside, so I fall over. When you two hit together, I can see how it's done."},
		[]string{"Costume 212: I went to the door and back all by myself. Then I went again, because it was nice."}},
	{"wet_porch", "Madame Hush", "Would you move those people off the porch? They drip.", beatFoes(20, "porch"), Reward{Gold: 720, Supplies: 6},
		[]string{"Madame Hush: I am lying on the best pillow of my life. Twenty of them are wiping their feet beside it."},
		[]string{"Madame Hush: I did not hear a thing. I dreamed that you were both very quiet, and it was true."}},
}

var insideSpots = []Spot{
	{Key: "guestroom", Name: "Guest Room", At: Point{64, 336}},
	{Key: "kitchen_door", Name: "Kitchen", At: Point{152, 340}, Host: true, Lines: []string{"Emil: The kitchen is still ours. Aunt Winter only counts the spoons."}, News: []Hearsay{
		{"carpet", []string{"Fenna: I've been round the carpet six times today, and I was on time every time."}},
		{"halfopen", []string{"Emil: The front door stays open now, and I can smell the snow from in here."}},
	}},
	{Key: "two_welcomes", Name: "Door", At: Point{236, 312}, Stop: &Stop{
		Before: "carpet", At: Point{236, 292}, Touch: Point{236, 276}, Gold: 150,
		Hint:  "A door says Welcome on both sides",
		Text:  "Behind it is the same corridor again.",
		Later: "One more friend is asleep on the carpet.", When: wentTo("carpet"),
	}},
	{Key: "carpet", From: "kitchen_door", At: Point{324, 320}, Way: []Point{{236, 312}}},
	{Key: "wet_umbrellas", Name: "Umbrellas", At: Point{412, 288}, Stop: &Stop{
		Before: "costumes", At: Point{412, 308}, Touch: Point{420, 328}, Supplies: 5,
		Hint:  "A row of very wet umbrellas",
		Text:  "They have not seen any rain for a year.",
		Later: "One of the sleepers has looked up.", When: since("costumes"),
	}},
	{Key: "costumes", From: "carpet", At: Point{496, 240}, Way: []Point{{412, 288}}},
	{Key: "worn_mat", Name: "Mat", At: Point{436, 164}, Stop: &Stop{
		Before: "porch", At: Point{448, 144}, Touch: Point{452, 136}, Supplies: 5,
		Hint:  "A mat with a worn edge",
		Text:  "Somebody stands here every night and listens.",
		Later: "There is a gap in the door, and a cold nose in the gap.", When: since("halfopen"),
	}},
	{Key: "porch", From: "costumes", At: Point{344, 168}, Way: []Point{{436, 164}}},
	{Key: "key_hooks", Name: "Key board", At: Point{264, 116}, Stop: &Stop{
		Before: "halfopen", At: Point{268, 96}, Touch: Point{272, 92}, Gold: 150,
		Hint: "A board with a hook for every door",
		Text: "The biggest hook is empty, and the nail is still swinging.",
	}},
	{Key: "halfopen", At: Point{172, 128}, Way: []Point{{264, 116}}},
}

var insideAchievements = []Achievement{
	{Key: "foes", Name: "House Guest", Text: "Meet 250 foes on the Inside", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Wide Awake", Text: "Finish 300 moves perfectly on the Inside", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Barely Covered", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Made the Bed", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Full Wardrobe", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Fresh Air", Text: "Finish every challenge of this world", count: challengesDone},
}

var insideFinds = []Part{
	{Key: "empty_hook", Area: "carpet", Name: "Empty hook", Clue: "The sign above it says Wim. The hook is very clean.",
		Lines: []string{"The Armchair: Go on, then. I'll tell it to myself. I haven't heard it either."}},
	{Key: "costume_tag", Area: "costumes", Name: "Costume tag", Clue: "On the back somebody has written in pencil: Thursday.",
		Lines: []string{"The Doll: I'll leave that face as it is. It fits you."}},
	{Key: "loose_thread", Area: "porch", Name: "Loose thread", Clue: "Riva does not pull it.",
		Lines: []string{
			"Riva: Good dog. Look, now there's a gap.",
			"Emil: There's weather in the hall.",
		}},
}

var insideVisits = []Scene{
	{Key: "his_name_is_wim", After: "carpet", Slides: []Slide{
		{Key: "inside_clean_hook", Lines: []string{
			"Riva: So that's his name. Wim.",
			"Tau: She's kept a hook for him. He's the one who's missing when she counts.",
		}},
	}},
	{Key: "soup_recipes", After: "costumes", Slides: []Slide{
		{Key: "inside_among_costumes", Lines: []string{
			"Tau: Soup recipes?",
			"Riva: Yes. Soup recipes.",
		}},
		{Key: "inside_open_door", Button: "I'm sorry", Other: "I would've knocked", Quiet: "Tau knocks on the floorboards, twice.", Lines: []string{
			"Riva: When I wore these, I left my door open a little, every night.",
			"Tau: On the ship? I always thought you'd forgotten to close it.",
			"Riva: I wanted somebody to look in. I didn't want to have to ask.",
		}},
		{Key: "inside_two_bowls", Lines: []string{
			"Riva: It was the same with the two bowls.",
			"Tau: I should've counted them.",
			"Riva: And I should've said it. I promised you I'd say things first, and so far I only do it with bad news.",
		}},
		{Key: "inside_she_says_it", Lines: []string{
			"Riva: I'd like to have an evening with you, just us and some soup.",
			"Tau: Then I'm writing it down. Thursday.",
		}},
		{Key: "inside_his_door", Lines: []string{
			"Riva: The scout with the hats does the same, I think. There's a door open somewhere, and we keep shouting.",
			"Tau: Then we stop calling, and we look for his door.",
		}},
	}},
	{Key: "the_front_half", After: "halfopen", Slides: []Slide{
		{Key: "inside_dog_in_the_kitchen", Lines: []string{
			"Tau: There's a dog in the kitchen.",
			"Riva: It's half a dog. The rest of him is still out in the snow.",
			"Aunt Winter: Keep the front, dears. I am looking after the back.",
		}},
		{Key: "inside_no_job", Button: "Scratch his ears", Lines: []string{
			"Riva: The door's open now, so he hasn't got a job any more.",
			"Tau: Should we tell him?",
			"Riva: No. He can stay without one.",
		}},
		{Key: "inside_far_tail", Stands: 2 * time.Second},
	}},
}

var (
	insideArrival = Scene{Key: "soup_for_two", Slides: []Slide{
		{Key: "inside_locked_village", Lines: []string{
			"Smith: Colonel Latch has locked the whole village. I got the anvil out, and the baby, and I forgot my hat.",
			"Tau: Then you'll all stay with us until it's open again.",
		}},
		{Key: "inside_warm_place", Asks: "warm_place", Choices: []string{"Smith", "Trader", "The anvil"}, Lines: []string{"Smith: There's only one warm place. Who gets it?"}},
		{Key: "inside_three_favours", Lines: []string{
			"Smith: Could you help me move the anvil tonight?",
			"Trader: Could you help me count my spoons? I'm sure that one's missing.",
			"Lookout: Could you sit up on the mast with me? I can't find my house from here.",
			"Tau: Yes, yes, and yes.",
		}},
		{Key: "inside_anvil_bath", Stands: 2 * time.Second},
		{Key: "inside_spoons", Stands: 2 * time.Second},
		{Key: "inside_on_the_mast", Stands: 2 * time.Second},
		{Key: "inside_one_plate", Lines: []string{
			"Tau: You should've told me that it matters.",
			"Riva: I told you that I was cooking for two.",
			"Tau: I thought you'd invited somebody.",
			"Riva: I had.",
		}},
		{Key: "inside_still_warm", Stands: 3 * time.Second},
		{Key: "inside_it_knocks", Lines: []string{
			"Tau: Riva, about last night.",
			"Aunt Winter: There you all are, dears. And it is so cold at your table.",
		}},
		{Key: "inside_shut_behind", Lines: []string{
			"Aunt Winter: Now everybody is in, and nobody has to freeze any more.",
			"Tau: We weren't freezing.",
			"Aunt Winter: You are only used to it.",
		}},
		{Key: "inside_guest_room", Lines: []string{
			"Emil: Where's the outside gone?",
			"Ship: She has put me in the guest room. There is a doily on my chimney.",
		}},
		{Key: "inside_one_missing", Lines: []string{"Aunt Winter: Thirty-nine, forty, forty-one. One is still missing."}},
	}}
	insideThursday = Scene{Key: "about_thursday", Slides: []Slide{
		{Key: "inside_like_wool", Lines: []string{
			"Tau: Riva, about Thursday.",
			"Riva: What did you say? It sounds like wool from here.",
		}},
	}}
	insideNotYet = Scene{Key: "not_yet", Slides: []Slide{
		{Key: "inside_under_the_blanket", Lines: []string{
			"Tau: Riva, wait.",
			"Riva: Not yet.",
		}},
	}}
	insideEnding = Scene{Key: "half_open", Slides: []Slide{
		{Key: "inside_a_gap", Lines: []string{"Aunt Winter: Very well. Leave it open. But only a gap, and wipe your feet."}},
		{Key: "inside_eight_more", Lines: []string{
			"Night Mayor: I have slept for eight hours... I would like eight more.",
			"Tau: Then stay as long as you like. We'll bring you some soup.",
		}},
		{Key: "inside_big_hook", Lines: []string{
			"Aunt Winter: The big key was here this morning.",
			"Riva: Where's Colonel Latch?",
		}},
		{Key: "inside_sky_is_closed", Lines: []string{
			"Colonel Latch: A door with a gap is not a door. As of tomorrow, the sky is closed.",
			"Aunt Winter: I never asked for that.",
			"Colonel Latch: No, madam. I did not ask you, either.",
		}},
		{Key: "inside_without_a_coat", Stands: 3 * time.Second},
		{Key: "inside_light_is_back", Lines: []string{
			"Emil: Drydock's back.",
			"Riva: But Highbough isn't, and Neon Alley isn't. He locked those two himself.",
		}},
		{Key: "inside_logbook", Lines: []string{
			"One house, one gap.",
			"Some went home, and many stayed.",
		}},
	}}
	insideAfter = Scene{Key: "after_back_half", Slides: []Slide{
		{Key: "inside_back_half", Lines: []string{
			"Emil: His back half is very happy about something.",
			"Emil: But there's nobody out there.",
		}},
	}}
)

// insideWorld is all of the place.
var insideWorld = World{
	ID: "inside", Name: "The Inside", Areas: insideAreas, Finale: insideFinale, Spots: insideSpots,
	After: "tallorder", Rank: 39, Arrival: insideArrival, Ending: insideEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: insideTale, Aims: Aims{
		Fly: "Find a way out of the house",
		Each: []string{
			"Find a way out of the house",
			"Find out where the coats went",
			"Follow the draught",
		},
		Fight: "Open the door a little",
		Done:  "The big key is gone",
	}, Achievements: insideAchievements,
}

var (
	insideEvenings = []lineOfDay{
		{Key: "act29_under_a_blanket", World: "inside", Lines: []string{"Ship: Tau is talking under a blanket again."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("costumes") }},
		{Key: "act29_monday", World: "inside", Lines: []string{
			"Tau: Is it Thursday yet?",
			"Riva: It's Monday, Tau.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.beaten("costumes") && !p.beaten("halfopen") }},
		{Key: "act29_awake", World: "inside", Lines: []string{"Two bunks, and both of them are awake."}, When: until("costumes"), Soon: true},
		{Key: "act29_what_does_it_cost", World: "inside", Lines: []string{
			"Trader: This is a wonderful house. What does it cost?",
			"Emil: You, I think.",
		}, When: until("costumes")},
		{Key: "act29_anvil", World: "inside", Lines: []string{"Smith: That was kind of you, giving the anvil the warm place. It's never slept indoors."}, When: func(p *Profile) bool { return p.Answered(warmPlace) == "the anvil" }},
		{Key: "act29_written_twice", World: "inside", Lines: []string{
			"Tau: I've written it down twice, so I can't lose it.",
			"Riva: One Thursday's enough.",
		}, When: since("costumes")},
		{Key: "act29_doorstop", World: "inside", Lines: []string{"Smith: I've made us a doorstop, just in case. The baby helped, so it's shaped like a duck."}, When: since("porch")},
	}
	insideMornings = []lineOfDay{
		{Key: "morning_counted_plates", World: "inside", Lines: []string{"Aunt Winter: You have not eaten, dears. I counted the plates."}},
		{Key: "morning_two_cushions", World: "inside", Lines: []string{"Fenna: I found this between two cushions. I found the conductor's glove there as well."}},
	}
)

// insideAct is all of it.
var insideAct = Act{
	World: insideWorld,
	Gems: []Gem{
		{Set: setByID("carpet"), Stone: "Charoite", Talk: "It swirls like a blanket in the wash.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("costumes"), Stone: "Cat's Eye", Talk: "Turn it, and the stripe looks away.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("porch"), Stone: "Snow Quartz", Talk: "It's as white as breath on a window.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"carpet":   "This is for her. She never sits down to eat.",
		"costumes": "This is for whoever is in there.",
		"porch":    "This is for the dog, for both ends.",
	},
	Rare:   []string{"carpet_story", "costumes_hat", "porch_tail"},
	Nights: insideNights,
	Bosses: map[string]Master{
		"carpet":   {Moves: armchairSkills, Trick: newArmchair},
		"costumes": {Moves: tailorsDollSkills, Trick: newTailorsDoll},
		"porch":    {Moves: sausageSkills, Trick: newSausage},
		"halfopen": {Moves: housekeeperSkills, Trick: newHousekeeper},
	},
	Finds:    insideFinds,
	Visits:   insideVisits,
	Voices:   []string{"Emil", "Fenna", "The Doll", "Costume 212"},
	Evenings: insideEvenings,
	Mornings: insideMornings,
	Gossip: []Hearsay{
		{"carpet", []string{"Trader: I sold a chair once, and I still think I let it go too cheaply."}},
		{"halfopen", []string{"Smith: I can see my chimney from here. It's got snow on it, and the best blanket's still in there."}},
	},
	Last:   addition{Scene: insideAfter, In: insideEnding.Key, Lead: "This was that night, outside the hatch."},
	Region: "Quiet Stars", Planet: Planet{Key: "inside", Veil: "plain"},
	Guide: []lesser{
		{guideBlankets, blanketSeen, "slow"},
	},
}
