package core

import "time"

// All names, texts and numbers of the third act of the eighth saga: the sea has lost its salt,
// and a fish waits for its evening. The rules are in salt.go.

const (
	saltMost   = 5  // grains, every hit leaves one on whoever takes it
	saltStarts = 2  // on the first foe of a run
	saltHero   = 10 // percent faster at five grains
	saltFoe    = 5
	washHero   = 4 // percent more for every grain washed off
	washFoe    = 2

	shakeIn     = 4 * time.Second // two pressed skills shake the Salt Cellar
	trickles    = 5 * time.Second
	trickleMore = 20 // percent

	lampEach  = 6 * time.Second // the Catch
	lampForce = 15              // percent, when it shines on the heroes
	lampTaken = 15              // percent, when it shines on him
	lampOwn   = 10              // percent
	washHolds = 3 * time.Second

	shakeKey  = "salt_cellar_shaken"
	rinseKey  = "salt_rinsed"
	rinsedKey = "full_loads_rinsed"
	saltSeen  = "salt_seen"

	textSaltHoldsUsUp = "Riva: The salt's holding us up. One big wave, and it's all washed off."
	textLosingCount   = "Salt Cellar: Stop that. I am losing count."
	textNineHundred   = "Salt Cellar: Nine hundred and one. Nine hundred. Oh dear."
	textThatsMyLight  = "The Catch: Excuse me, that's my light."
	textIDoMatinees   = "The Catch: I float, I shine, and I do matinees."
	textStillWatching = "The Catch: Hello? Is anybody still watching?"
	textKeepGoing     = "Tau: We are. Keep going."
)

var guideSalt = guideText{"salt", "Salt", "Every hit leaves a grain on whoever takes it. Five grains load faster, and a costly hit washes them off."}

// The skills of the bosses are plain, their rules make the difference.
var saltcellarSkills = []*Skill{
	{ID: "salt_cellar_sprinkle", Name: "Sprinkle", Slot: Auto, Color: "#D8E0E8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Sprinkle", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "salt_cellar_all_of_it", Name: "All of It", Slot: Free, Color: "#F8F8F8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "All of It", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var thebiglumpSkills = []*Skill{
	{ID: "the_big_lump_bump", Name: "Bump", Slot: Auto, Color: "#E8E8F0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Bump", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "the_big_lump_three_hundred", Name: "Three Hundred", Slot: Free, Color: "#C8D8E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Three Hundred", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var thecatchSkills = []*Skill{
	{ID: "the_catch_bow", Name: "Bow", Slot: Auto, Color: "#5888A8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Bow", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "the_catch_matinee", Name: "Matinee", Slot: Free, Color: "#F0E890", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Matinee", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	lowLifebuoy = kindOf("fullharbour", "lifebuoy").strong(11)
	lowBucket   = kindOf("frontseats", "bucket").strong(11)
	lowPenguin  = kindOf("frost", "penguin").strong(11)
	saltMill    = kindOf("noses", "pepper_mill").strong(11)
)

var pinchAreas = []Area{
	{Set: setByID("lowwater"), Trick: newSalt, Also: []func() Trick{newKnot}, Opening: pinchDontLookDown, After: "queueup", Rank: 70,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Shallow Side", "The Deep Side"}, Line: "Lifebuoy: The deep side needs me more. I'd go the deep side."},
		Supplies: 9, Stages: 10, Gold: 91, Guests: []EnemyKind{lowLifebuoy, lowBucket, lowPenguin}, Words: []string{
			"Salt Cellar: Nine hundred and three, nine hundred and four. All the salt in the sea is in here with me.",
			"Riva: The boats are sinking because of that. So please open the lid.",
			"Salt Cellar: The Chef ordered salt. He did not say how much, so I am keeping all of it ready.",
			"Tau: He only needs a pinch, doesn't he?",
			"Salt Cellar: And if it is the wrong pinch? No. Nobody touches it, and nobody shakes me.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Salt Cellar")},
			{"shake", counted(shakeKey, 3, "Make Salt Cellar trickle 3 times")},
			{"drifted", onlyRoad("Always take the deep side")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("saltworks"), Trick: newSalt, Also: []func() Trick{newKnot}, Opening: pinchNumberEight, After: "lowwater",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Dusty Side", "The Clean Side"}, Line: "Dry Cough: It's dusty on the left. I beg your pardon."},
		Supplies: 9, Stages: 10, Gold: 92, Guests: []EnemyKind{saltMill, lowBucket}, Words: []string{
			"The Big Lump: Stop there, please. We are three hundred grains, and we got damp.",
			"Tau: The way to the net goes right through you.",
			"The Big Lump: Then you would have to break us up. We have been stuck together since the rain.",
			"Riva: You'd all be in the sea by tonight. It's a very big place, but it's all salt.",
			"The Big Lump: We would be small again. No, we are staying one lump.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Big Lump")},
			{"rinse", counted(rinsedKey, 10, "Rinse off 10 full loads of salt")},
			{"drifted", onlyRoad("Always take the dusty side")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var pinchFinale = Area{
	Set: &Set{
		ID: "catchoftheday", Name: "Catch of the Day", Place: "The Nets", Color: "#5888A8", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "the_catch", Name: "The Catch", HP: 390, Power: 18, Pause: 450 * time.Millisecond},
	},
	After: "saltworks", Stages: 1, Gold: 42, Duel: true, Won: TextVictory, Trick: newSalt, Also: []func() Trick{newKnot},
	Words: []string{
		"The Catch: Good evening, ladies and gentlemen. It's my turn today. Look, it's written on the hook.",
		"Tau: You know that you could swim away?",
		"The Catch: Away? I've waited three years to be the catch of the day. Tomorrow it's somebody else.",
		"Riva: The nets are full because all the others swim towards your lamp. We need to open them.",
		"The Catch: You want to send my audience home? Not before the show's over.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("The Catch")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(40 * time.Second))},
	},
}

var pinchNights = map[string][]Night{
	"lowwater": {
		{
			Name:     "Everybody bails",
			Foes:     []EnemyKind{lowBucket, kindOf("lowwater", "sunk_buoy"), lowBucket, lowLifebuoy},
			Champion: lowBucket.as("Wettest Bucket", 185, "basic_blade", "lowwater_teacup", "basic_heavy"),
		},
		{
			Name:     "Heads above water",
			Foes:     []EnemyKind{kindOf("lowwater", "sunk_buoy"), lowPenguin, kindOf("lowwater", "sunk_buoy"), lowBucket},
			Champion: kindOf("lowwater", "sunk_buoy").as("Deepest Buoy", 180, "basic_blade", "lowwater_boots", "basic_guard"),
		},
	},
	"saltworks": {
		{
			Name:     "Counting day",
			Foes:     []EnemyKind{kindOf("saltworks", "grain"), kindOf("saltworks", "dry_cough"), kindOf("saltworks", "grain"), saltMill},
			Champion: kindOf("saltworks", "grain").as("Number Eight", 165, "basic_jab", "saltworks_grains", "basic_kick"),
		},
		{
			Name:     "A tickle in the air",
			Foes:     []EnemyKind{kindOf("saltworks", "dry_cough"), saltMill, kindOf("saltworks", "dry_cough"), kindOf("saltworks", "grain")},
			Champion: kindOf("saltworks", "dry_cough").as("Politest Cough", 175, "basic_jab", "saltworks_sneeze", "basic_heavy"),
		},
	},
}

// pinchTale holds nothing up.
var pinchTale = Tale{
	{"only_one_arm", "Lifebuoy", "They're all sinking, and I've only got one arm. Well, none.", beatFoes(20, "lowwater"), Reward{Gold: 1340, Supplies: 6},
		[]string{"Lifebuoy: Somebody keeps pulling them under. If there were twenty fewer down there, I could keep up."},
		[]string{"Lifebuoy: I held up a rowing boat, all by myself. It cried a little."}},
	{"home_to_the_sea", "Grain", "Could you rinse us off them? We'd like to go home to the sea.", countUp(rinseKey, 20, "saltworks", "Wash salt off a foe 20 times", "times"), Reward{Gold: 1340, Supplies: 6},
		[]string{"Grain: We stick to everybody who fights in here. A good splash takes us all the way down to the water."},
		[]string{"Grain: We're the sea now, all of us. I'm still number eight."}},
	{"could_you_win_quietly", "Dry Cough", "I beg your pardon. Could you win quietly?", winFights(15, "saltworks"), Reward{Gold: 1340, Supplies: 6},
		[]string{"Dry Cough: When somebody falls over in here, it's very dusty. I beg your pardon, there I go again."},
		[]string{"Dry Cough: That was lovely. I only coughed twice, and one of them was a laugh."}},
}

var pinchSpots = []Spot{
	{Key: "boat_with_wet_windows", Name: "Boat", From: "queueup", At: Point{504, 172}, Hidden: true, Stop: &Stop{
		Before: "lowwater", At: Point{504, 152}, Touch: Point{504, 144}, Gold: 150,
		Hint:  "A boat with wet windows",
		Text:  "A man inside is baling with a teacup.",
		Later: "Now he is drinking from it.", When: since("catchoftheday"),
	}},
	{Key: "lowwater", From: "queueup", At: Point{436, 204}, Way: []Point{{504, 172}}},
	{Key: "marks_to_the_ceiling", Name: "Tally marks", From: "lowwater", At: Point{360, 180}, Hidden: true, Stop: &Stop{
		Before: "saltworks", At: Point{360, 160}, Touch: Point{360, 152}, Supplies: 5,
		Hint:  "Tally marks up to the ceiling",
		Text:  "The last one is a question mark.",
		Later: "Somebody has written \"enough\" next to it.", When: since("catchoftheday"),
	}},
	{Key: "saltworks", From: "lowwater", At: Point{292, 208}, Way: []Point{{360, 180}}},
	{Key: "catchoftheday", From: "saltworks", At: Point{204, 152}},
}

var pinchFinds = []Part{
	{Key: "small_wooden_spoon", Area: "lowwater", Name: "Small wooden spoon", Clue: "It is exactly big enough for one pinch.",
		Lines: []string{
			"Salt Cellar: That was a good shake. I had not had one for years. Thank you.",
			"Riva: Would you like another one?",
			"Salt Cellar: On Sunday, please.",
		}},
	{Key: "silver_tag_on_a_hook", Area: "saltworks", Name: "Silver tag on a hook", Clue: "It says \"Catch of the day\".",
		Lines: []string{
			"The Big Lump: Three hundred, all still here. Being small isn't so bad.",
			"Tau: There's a fish at the net, and he's combing himself.",
		}},
}

var (
	pinchArrival = Scene{Key: "a_brick_with_good_manners", Slides: []Slide{
		{Key: "pinch_up_to_the_rail", Lines: []string{
			"Old Captain: Look at her. She floats like a brick with good manners.",
			"Riva: The sea isn't salty any more. Salt water carries a boat better than fresh water does.",
		}},
		{Key: "pinch_without_getting_up", Lines: []string{
			"Tau: I can wash my feet without getting up. Where's all the salt gone?",
			"Old Captain: Into that tower, lad, on the sandbank. There's a very dry fellow sitting on it.",
		}},
		{Key: "pinch_row_fast", Lines: []string{"Old Captain: And row fast. She's getting lower while we're talking."}},
		{Key: "pinch_the_white_tower", Button: "Row"},
	}}
	pinchDontLookDown = Scene{Key: "dont_look_down_here", Slides: []Slide{
		{Key: "pinch_i_sank", Lines: []string{
			"Sunk Buoy: Please don't look down here.",
			"Tau: Are you all right?",
			"Sunk Buoy: I'm a buoy, and I sank. How would you feel?",
		}},
	}}
	pinchNumberEight = Scene{Key: "number_eight", Slides: []Slide{
		{Key: "pinch_hello_number_eight", Lines: []string{
			"Grain: I'm number eight. There are nine hundred of us, so please try to remember me.",
			"Tau: Hello, number eight.",
			"Grain: Nobody's ever done that before.",
		}},
	}}
	pinchEnding = Scene{Key: "the_boats_are_up", Slides: []Slide{
		{Key: "pinch_the_nets_open", Stands: 3 * time.Second},
		{Key: "pinch_stayed_to_the_end", Lines: []string{
			"The Catch: They're all leaving. But they stayed to the end, didn't they?",
			"Riva: Every single one.",
		}},
		{Key: "pinch_a_tower_with_a_handle", Button: "Shake"},
		{Key: "pinch_up_she_comes", Lines: []string{"Old Captain: Up she comes. I'll need a ladder to get home tonight."}},
		{Key: "pinch_a_better_one", Lines: []string{
			"Salt Cellar: That is the Chef's. He chose it himself, eleven years ago.",
			"Tau: Then he's had the right one all along. Why did he want the rest?",
			"Salt Cellar: In case there was a better one.",
		}},
		{Key: "pinch_very_nearly_served", Lines: []string{"The Catch: And then, my friends, I was very nearly served."}},
		{Key: "pinch_logbook", Lines: []string{"The boats are up, and the fish has got a chair."}},
		{Key: "pinch_the_third_course", Stands: 2 * time.Second},
	}}
	pinchAfter = Scene{Key: "after_still_warm", Slides: []Slide{
		{Key: "pinch_still_warm", Lines: []string{"Ticket Gull: Who throws something like that away?"}},
	}}
)

var (
	pinchEvenings = []lineOfDay{
		{Key: "act60_sand_in_my_bread", World: "sevencourses", Lines: []string{
			"Tau: There's sand in my bread.",
			"Riva: Then at least it tastes of something.",
		}, When: func(p *Profile) bool {
			return p.LostInARow > 0 && p.Trips["lowwater"] > 0 && !p.beaten("catchoftheday")
		}},
		{Key: "act60_seasoned", World: "sevencourses", Lines: []string{
			"Riva: You're still white behind the ears.",
			"Tau: I'm not dirty. I'm seasoned.",
		}, When: since("lowwater"), Soon: true},
		{Key: "act60_bowed_before_breakfast", World: "sevencourses", Lines: []string{
			"Tau: Would you clap if I bowed before breakfast?",
			"Riva: I'd have to put the bread down first.",
		}, When: since("catchoftheday"), Soon: true},
	}
	pinchMornings = []lineOfDay{
		{Key: "morning_he_doesnt_mind", World: "sevencourses", Lines: []string{"Old Captain: I've got some dried fish for you. I asked him, and he doesn't mind."}, When: since("catchoftheday")},
	}
)

// pinchAct is all of it.
var pinchAct = Act{
	Sequel: &Sequel{
		World: "sevencourses", Area: "lowwater", Last: "catchoftheday", From: "lowwater", Scene: pinchArrival,
		Each: []string{
			"Find out why the boats sit so low",
			"Open the tower full of salt",
			"Get past the fish at the net",
		}, Home: pinchEnding, Done: "The sea has got its salt back", Gentle: true,
	},
	Areas: append(pinchAreas, pinchFinale),
	Spots: pinchSpots,
	Host:  pinchTale,
	Gems: []Gem{
		{Set: setByID("lowwater"), Stone: "Wavellite", Talk: "It's got little stars in it, like salt.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("saltworks"), Stone: "Halite", Talk: "Please don't lick it. Everybody does.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"lowwater":  "Old Captain: Dry bread. Now that's what I call a treasure.",
		"saltworks": "Grain: Somebody forgot to put salt on it. I could help.",
	},
	Rare:   []string{"lowwater_ladder", "saltworks_shaker"},
	Nights: pinchNights,
	Bosses: map[string]Master{
		"lowwater":      {Moves: saltcellarSkills, Trick: newSaltCellar},
		"saltworks":     {Moves: thebiglumpSkills},
		"catchoftheday": {Moves: thecatchSkills, Trick: newCatch},
	},
	Finds:    pinchFinds,
	Voices:   []string{"Salt Cellar", "The Catch", "The Big Lump"},
	Evenings: pinchEvenings,
	Mornings: pinchMornings,
	Gossip: []Hearsay{
		{"catchoftheday", []string{"Swimmer: I floated on my back and read a whole page! The sea's working again!"}},
		{"catchoftheday", []string{"Lookout: The harbour looks taller from up here."}},
	},
	Last: addition{Scene: pinchAfter, In: pinchEnding.Key, Lead: "This was that night, on the beach."},
	Guide: []lesser{
		{guideSalt, saltSeen, "shield"},
	},
}
