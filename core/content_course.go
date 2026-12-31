package core

import "time"

// All names, texts and numbers of the first act of the eighth saga: nothing tastes of anything,
// because somebody has bought the best one of everything. The rules are in flame.go and course.go.

const (
	flameMost    = 5               // steps, every pressed costly move adds one, whoever makes it
	flameStarts  = 2               // in the first fight of a run
	flameMore    = 4               // percent for every step, for the heroes
	flameCools   = 5 * time.Second // one step down
	flameAfter   = 1               // here it goes on after boiling over
	flameBurnsIt = 12              // HP, when the foe makes it boil over
	flameBurnsUs = 1

	coats      = 5  // Old Onion
	coatIs     = 15 // percent of the HP
	coatFaster = 6  // percent
	coreTaken  = 25 // percent

	crustCold  = 2  // steps and below
	crustLess  = 20 // percent
	crustHot   = 4  // steps and above
	crustMore  = 30 // percent
	crustForce = 15 // percent

	thymeStove = 6 * time.Second // Miss Thyme
	thymeStill = 2 * time.Second
	thymeBag   = 3 * time.Second

	boilKey   = "foes_boiled_over"
	glowKey   = "hits_at_flame_three"
	flameSeen = "flame_seen"

	textHotter            = "Riva: The hotter it gets, the harder we hit. But don't be the one who makes it boil over."
	textHeTurnedItUp      = "Tau: That wasn't me. I only watched."
	textOneTooMany        = "Riva: That was one too many. Next time we'd better stop a step earlier."
	textLookAwayPlease    = "Old Onion: Look away, please. I have four more."
	textThatOneWasPrivate = "Old Onion: That one was private."
	textTurningIntoABoard = "The Crust: It's too cold in here. I'm turning into a board."
	textNowImGolden       = "The Crust: Now I'm golden. Quick, somebody look."
	textThatsDone         = "Miss Thyme: That's done. Next."
	textNeverOnceLate     = "Miss Thyme: I have never once been late, and I'm not starting today."
	textNotOnTheList      = "Miss Thyme: That wasn't on the list."
	textWhereToBuyThat    = "Miss Thyme: \"Somebody to eat it.\" Where am I supposed to buy that?"
)

var guideFlame = guideText{"flame", "The flame", "Every costly move turns it up. You hit harder with every step, and whoever reaches step 5 gets burned."}

// The skills of the bosses are plain, their rules make the difference.
var oldonionSkills = []*Skill{
	{ID: "old_onion_peel", Name: "Peel", Slot: Auto, Color: "#D8B868", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Peel", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "old_onion_everybody_cries", Name: "Everybody Cries", Slot: Free, Color: "#F0F0D8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Everybody Cries", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var thecrustSkills = []*Skill{
	{ID: "the_crust_crunch", Name: "Crunch", Slot: Auto, Color: "#C88840", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Crunch", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "the_crust_golden_minute", Name: "Golden Minute", Slot: Free, Color: "#F0C870", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Golden Minute", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var missthymeSkills = []*Skill{
	{ID: "miss_thyme_handbag", Name: "Handbag", Slot: Auto, Color: "#789858", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Handbag", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "miss_thyme_last_on_the_list", Name: "Last on the List", Slot: Free, Color: "#D8D0E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Last on the List", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	marketGnome = kindOf("basic", "gnome").strong(11)
	larderLabel = kindOf("mail", "label").strong(11)
	larderRing  = kindOf("concord", "napkin_ring").strong(11)
)

// courseTastelessOpening comes before the first trip there.
var courseTastelessOpening = Scene{Key: "second_place", Slides: []Slide{
	{Key: "course_i_came_second", Lines: []string{
		"Runner-Up Radish: I came second, out of the whole field!",
		"Tau: Congratulations. Who came first?",
		"Runner-Up Radish: My sister. A lady carried her off on a cushion. I'm still here, as you can see.",
	}},
}}

// courseLarderOpening comes before the first trip there.
var courseLarderOpening = Scene{Key: "on_cushions", Slides: []Slide{
	{Key: "course_where_they_all_wait", Lines: []string{"Riva: So this is where they all wait. They look quite comfortable."}},
	{Key: "course_dont_breathe_on_the_pea", Lines: []string{
		"Glass Bell: Please don't breathe on the pea.",
		"Riva: Doesn't she want to go home?",
		"Glass Bell: She's got a cushion now. She never had a cushion at home.",
	}},
}}

var courseAreas = []Area{
	{Set: setByID("tasteless"), Trick: newFlame, Also: []func() Trick{newKnot}, Opening: courseTastelessOpening,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Past the Soup Stalls", "The Long Way"}, Line: "Trader: The short way's got soup stalls. That's a warning."},
		Supplies: 9, Stages: 10, Gold: 88, Guests: []EnemyKind{marketGnome}, Words: []string{
			"Old Onion: Make way, please. I am the best onion in the world, and I have been chosen.",
			"Tau: Since you left, all the other onions taste of nothing.",
			"Old Onion: They laughed at me for years. \"You think you are special,\" they said. Now look who is special.",
			"Riva: They can't even make anybody cry any more.",
			"Old Onion: Good. Tonight I am going to be served on silver, and nobody is taking me back to that sack.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Old Onion")},
			{"boil", counted(boilKey, 2, "Let 2 foes boil over")},
			{"drifted", onlyRoad("Always take the way past the soup stalls")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("larder"), Trick: newFlame, Also: []func() Trick{newKnot}, Opening: courseLarderOpening, After: "tasteless",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Past the Cushions", "Along the High Shelf"}, Line: "Prize Pea: Left is cushions. Right is a shelf with a view."},
		Supplies: 9, Stages: 10, Gold: 89, Guests: []EnemyKind{larderLabel, larderRing}, Words: []string{
			"The Crust: Don't touch me. I'm crisp for exactly one minute, and it's coming up.",
			"Riva: Tau, don't eat her.",
			"Tau: I was only looking.",
			"The Crust: The Chef's going to call me any moment now. I've been waiting on this shelf since Monday.",
			"Riva: At home all the bread tastes of plate because you're gone. Won't you come with us?",
			"The Crust: And miss my one minute? No. Get away from my shelf.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Crust")},
			{"meals", counted(mealKey, 1, "Win a run after a meal")},
			{"drifted", onlyRoad("Always take the high shelf")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var courseFinale = Area{
	Set: &Set{
		ID: "somebodytoeatit", Name: "Somebody to Eat It", Place: "The Back Door", Color: "#789858", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "miss_thyme", Name: "Miss Thyme", HP: 390, Power: 18, Pause: 450 * time.Millisecond},
	},
	After: "larder", Stages: 1, Gold: 41, Duel: true, Won: TextVictory, Trick: newFlame, Also: []func() Trick{newKnot},
	Words: []string{
		"Riva: You're the lady with the heavy paper.",
		"Miss Thyme: Miss Thyme. I do the shopping for Chef Pumpkin. One best of each, and I always pay in full.",
		"Tau: Two villages can't taste their dinner any more.",
		"Miss Thyme: I'm sorry to hear that. But he's cooking for a guest, and it has to be perfect.",
		"Riva: Who's the guest?",
		"Miss Thyme: I never asked. But everything in here is paid for, so nothing leaves this larder.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Miss Thyme")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(32 * time.Second))},
	},
}

var courseNights = map[string][]Night{
	"tasteless": {
		{
			Name:     "Second prize for all",
			Foes:     []EnemyKind{kindOf("tasteless", "runner_up_radish"), kindOf("tasteless", "price_sticker"), kindOf("tasteless", "runner_up_radish"), marketGnome},
			Champion: kindOf("tasteless", "runner_up_radish").as("Proudest Radish", 170, "basic_jab", "tasteless_radish", "basic_heavy"),
		},
		{
			Name:     "It looks like rain",
			Foes:     []EnemyKind{kindOf("tasteless", "stall_awning"), kindOf("tasteless", "price_sticker"), kindOf("tasteless", "stall_awning"), kindOf("tasteless", "runner_up_radish")},
			Champion: kindOf("tasteless", "stall_awning").as("Fullest Awning", 190, "basic_blade", "tasteless_awning", "basic_guard"),
		},
	},
	"larder": {
		{
			Name:     "Do not touch",
			Foes:     []EnemyKind{kindOf("larder", "glass_bell"), kindOf("larder", "prize_pea"), kindOf("larder", "glass_bell"), larderLabel},
			Champion: kindOf("larder", "glass_bell").as("Loudest Bell", 185, "basic_blade", "larder_cover", "basic_guard"),
		},
		{
			Name:     "Peas on the loose",
			Foes:     []EnemyKind{kindOf("larder", "prize_pea"), larderRing, kindOf("larder", "prize_pea"), kindOf("larder", "glass_bell")},
			Champion: kindOf("larder", "prize_pea").as("Roundest Pea", 165, "basic_jab", "larder_jar", "basic_kick"),
		},
	},
}

// courseTale holds nothing up.
var courseTale = Tale{
	{"an_apple_without_a_sorry", "Trader", "Could you find me one apple that I don't have to apologise for?", beatFoes(20, "tasteless"), Reward{Gold: 1300, Supplies: 6},
		[]string{"Trader: They've rolled in under that lot. Get rid of twenty, and I'll go through the crates."},
		[]string{"Trader: It's sour. It's so sour that my ears moved. I'm charging double."}},
	{"something_to_cry_about", "Smith", "Could you bring back something that makes us cry?", winFights(10, "tasteless"), Reward{Gold: 1300, Supplies: 6},
		[]string{"Smith: I mean an onion. We used to cut one together every evening, the baby on my arm."},
		[]string{"Smith: Look at us. I haven't cried like that since the hammer."}},
	{"eat_it_on_purpose", "Emil", "Would you eat something that I've cooked? On purpose, I mean.", countUp(mealKey, 1, "larder", "Win 1 run after a meal", "meals"), Reward{Gold: 1300, Supplies: 6},
		[]string{"Emil: Everybody says that it was very filling. I'd like to know if it's any good for anything."},
		[]string{"Emil: You came back, and you'd finished it. I'm going to write that down."}},
	{"a_shivering_pea", "Glass Bell", "Could you keep the stove hot? My pea is shivering.", countUp(glowKey, 30, "larder", "Land 30 costly hits at flame 3 or hotter", "hits"), Reward{Gold: 1300, Supplies: 6},
		[]string{"Glass Bell: It only gets warm on this shelf when somebody really hits something. Thirty should do it."},
		[]string{"Glass Bell: She's warm now, and a little bigger. We're both very proud."}},
}

var courseSpots = []Spot{
	{Key: "breadboard", Name: "The Breadboard", At: Point{52, 344}},
	{Key: "backtable", Name: "The Back Table", At: Point{136, 348}, Host: true, Lines: []string{"Trader: Sit down here. At the moment the chairs are the best part."}},
	{Key: "a_word_missing", Name: "Sign", At: Point{216, 332}, Stop: &Stop{
		Before: "tasteless", At: Point{216, 312}, Touch: Point{216, 300}, Gold: 150,
		Hint:  "A sign with a word missing",
		Text:  "It says \"The best\".",
		Later: "Now it says \"The best we've got\".", When: since("tasteless"),
	}},
	{Key: "tasteless", From: "backtable", At: Point{300, 336}, Way: []Point{{216, 332}}},
	{Key: "empty_cushion", Name: "Cushion", At: Point{372, 308}, Stop: &Stop{
		Before: "larder", At: Point{372, 288}, Touch: Point{372, 280}, Supplies: 5,
		Hint:  "An empty cushion",
		Text:  "The label says \"Somebody to eat it\".",
		Later: "A pea is asleep on it.", When: since("somebodytoeatit"),
	}},
	{Key: "larder", From: "tasteless", At: Point{452, 332}, Way: []Point{{372, 308}}},
	{Key: "somebodytoeatit", From: "larder", At: Point{540, 316}},
}

var courseAchievements = []Achievement{
	{Key: "foes", Name: "Hungry Crowd", Text: "Meet 250 foes between the courses", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Done to a Turn", Text: "Finish 500 moves perfectly between the courses", Need: 500, count: perfectsDone},
	{Key: "narrow", Name: "Scraped the Plate", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "First Course", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Full Cutlery Drawer", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Compliments to the Cook", Text: "Finish every challenge of this world", count: challengesDone},
}

var courseFinds = []Part{
	{Key: "shopping_list", Area: "tasteless", Name: "Shopping list", Clue: "There are forty lines, and thirty-nine are crossed out. The last one says \"Somebody to eat it\".",
		Lines: []string{
			"Old Onion: Can they really not cry without me?",
			"Tau: They've been trying since breakfast.",
			"Old Onion: Then I had better go home. They are hopeless.",
		}},
	{Key: "very_small_shoe", Area: "larder", Name: "Very small shoe", Clue: "Something behind the jar is giggling.",
		Lines: []string{
			"The Crust: He never called, did he?",
			"Tau: No. But you looked wonderful.",
			"The Crust: Then butter me and take me home.",
		}},
}

var courseVisits = []Scene{
	{Key: "dish_of_the_day", After: "tasteless", Slides: []Slide{
		{Key: "course_eat_first", Lines: []string{
			"Emil: We've got an onion again, so I can cook you something. Eat first, and then go and be brave.",
		}},
	}},
}

var (
	courseArrival = Scene{Key: "tastes_of_plate", Slides: []Slide{
		{Key: "course_no_decent_onion", Lines: []string{
			"Auntie Once: Good morning. I do not think we have met. Who does the cooking here?",
			"Tau: Thursdays are Riva's. There are so many of us now that Emil does the rest, in one big pot.",
			"Emil: Not today. There isn't a decent onion anywhere, so it's bread and jam.",
			"Emil: Do sit down, Riva. The jam's getting warm.",
			"Riva: In a moment. Somebody needs more bread.",
		}},
		{Key: "course_everybody_bites", Button: "Take a bite"},
		{Key: "course_only_red", Lines: []string{
			"Tau: Is this jam? Or is it only red?",
			"Night Mayor: My bread tastes of plate... and my plate doesn't taste of anything.",
		}},
		{Key: "course_forty_apples", Lines: []string{
			"Trader: I've got forty apples, and they all taste of Tuesday. I'm actually giving them away.",
			"Tau: What's that gap in the middle?",
			"Trader: That was the best one. A lady bought it last night, and since then the others have been like this.",
		}},
		{Key: "course_bit_the_anvil", Lines: []string{"Smith: The baby won't eat, and I can't blame her. I bit the anvil to compare, and it was better."}},
		{Key: "course_the_best_one", Lines: []string{
			"Riva: \"One apple, the best one. Paid in full.\" That's a hundred times what an apple costs.",
			"Tau: So she took the best one away, and the rest have forgotten how it goes?",
		}},
		{Key: "course_the_same_heavy_paper", Lines: []string{
			"Riva: Look, it's the same heavy paper. This is what was lying under our door.",
			"On the card: Seven courses. Tonight, for one guest.",
			"Tau: Then somebody's cooking with all of that. We'll go and ask for it back.",
		}},
	}}
	courseEnding = Scene{Key: "no_name_on_it", Slides: []Slide{
		{Key: "course_eleven_years", Lines: []string{
			"Miss Thyme: He's been cooking the same dinner for eleven years. He always took what there was.",
			"Tau: And now?",
			"Miss Thyme: Now he wants the best of everything, all at once. He thinks that it's the last thing he can try.",
		}},
		{Key: "course_it_was_full", Lines: []string{
			"Riva: There's no name on it. Have you ever seen this guest?",
			"Miss Thyme: I've seen his plate. It was full.",
		}},
		{Key: "course_three_on_the_railing", Button: "Home"},
		{Key: "course_only_the_onion", Lines: []string{"Smith: It's only the onion. The baby's crying as well, so everything's fine."}},
		{Key: "course_the_first_course", Stands: 3 * time.Second},
		{Key: "course_logbook", Lines: []string{"One onion is home again. One guest hasn't got a name."}},
	}}
	courseAfter = Scene{Key: "after_start_again_tomorrow", Slides: []Slide{
		{Key: "course_start_again_tomorrow", Lines: []string{
			"Chef Pumpkin: Where is my onion?",
			"Miss Thyme: He went home, Chef. They were missing him there.",
			"Chef Pumpkin: I see. Then we shall start again tomorrow.",
		}},
	}}
)

// courseWorld is all of the place.
var courseWorld = World{
	ID: "sevencourses", Name: "Seven Courses", Areas: courseAreas, Finale: courseFinale, Spots: courseSpots,
	After: "rushhour", Rank: 68, Arrival: courseArrival, Ending: courseEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: courseTale, Aims: Aims{
		Fly: "Trader: Would you taste this for me? And please be honest.",
		Each: []string{
			"Find out who takes the best ones",
			"Follow the heavy paper",
		},
		Fight: "Stop the lady with the list",
		Done:  "Bring back the taste, course by course",
	}, Achievements: courseAchievements,
}

var (
	courseEvenings = []lineOfDay{
		{Key: "act58_you_can_hear_it", World: "sevencourses", Lines: []string{
			"Tau: I made some toast. You can hear it.",
			"Riva: I heard it from upstairs.",
		}, When: func(p *Profile) bool {
			return p.LostInARow > 0 && p.Trips["tasteless"] > 0 && !p.beaten("somebodytoeatit")
		}},
		{Key: "act58_went_home_at_four", World: "sevencourses", Lines: []string{
			"Riva: Are you crying?",
			"Tau: It's only the onion.",
			"Riva: The onion went home at four.",
		}, When: since("tasteless"), Soon: true},
		{Key: "act58_the_bread_said_good_night", World: "sevencourses", Lines: []string{
			"Tau: The bread jumped out of the toaster to say good night.",
			"Riva: Did you say it back?",
			"Tau: Of course. And then I ate it. We're both a bit upset.",
		}, When: since("larder"), Soon: true},
		{Key: "act58_one_line_left", World: "sevencourses", Lines: []string{
			"Emil: That lady's still got one line on her list. \"Somebody to eat it.\"",
			"Tau: I'd do it.",
			"Riva: I think that she knows that, Tau. Everybody knows that.",
		}, When: since("somebodytoeatit"), Soon: true},
	}
	courseMornings = []lineOfDay{
		{Key: "morning_apologise_later", World: "sevencourses", Lines: []string{"Trader: Take these apples. I'll apologise for them later."}},
	}
)

// courseAct is all of it.
var courseAct = Act{
	World: courseWorld,
	Gems: []Gem{
		{Set: setByID("tasteless"), Stone: "Thulite", Talk: "It's as pink as jam.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("larder"), Stone: "Taaffeite", Talk: "Nobody saw that it's different. I did.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"tasteless": "Runner-Up Radish: It's only half a sandwich. So it didn't quite make it, either.",
		"larder":    "Prize Pea: It hasn't got a cushion. Poor thing.",
	},
	Rare:   []string{"tasteless_coats", "larder_minute"},
	Nights: courseNights,
	Bosses: map[string]Master{
		"tasteless":       {Moves: oldonionSkills, Trick: newOldOnion},
		"larder":          {Moves: thecrustSkills, Trick: newCrust},
		"somebodytoeatit": {Moves: missthymeSkills, Trick: newMissThyme},
	},
	Outfits:  []outfit{{scene: courseArrival.Key, figure: "hero_course"}, {scene: courseArrival.Key, figure: "partner_course", hers: true}},
	Finds:    courseFinds,
	Visits:   courseVisits,
	Voices:   []string{"Miss Thyme", "Chef Pumpkin"},
	Evenings: courseEvenings,
	Mornings: courseMornings,
	Gossip: []Hearsay{
		{"underneath", []string{"Lookout: I put sand on my supper by mistake, and I only noticed because it crunched."}},
		{"tasteless", []string{"Smith: My bread's bread again, and the anvil's having a rest."}},
		{"somebodytoeatit", []string{"On the board: Lost, one best apple. Please describe it to me."}},
	},
	Last:   addition{Scene: courseAfter, In: courseEnding.Key, Lead: "This was that night, in a very large kitchen."},
	Region: "Set Tables", Planet: Planet{Key: "sevencourses", Veil: "plain"},
	Guide: []lesser{
		{guideFlame, flameSeen, "burn"},
		{guideDish, dishSeen, "heal"},
	},
}
