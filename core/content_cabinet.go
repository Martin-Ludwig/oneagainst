package core

import "time"

// All names, texts and numbers of the seventh act of the fifth saga: a burglary with bells,
// and a pair of scales. The rules are in cabinet.go.

const (
	BellsMost  = 2  // the second one calls a guard
	guardHP    = 75 // percent of a usual foe
	guardGold  = 2  // times as much
	guardHeals = 10 // HP, a plaster between the two fights
	guardsMost = 2  // in one run

	handsInEvery  = 8 * time.Second // the Attendant takes a skill, never the weapon
	HandsInFor    = 6 * time.Second
	exceptionMore = 50 // percent, for keeping to the rule of the Clause

	weightHits  = 2               // on his side, for a costly hit; one on hers when he lands a big move
	weightForce = 5               // percent for every weight
	weightMost  = 25              // percent
	SwapShows   = 3 * time.Second // at two thirds; a costly hit stops it
	tareFaster  = 12              // percent, below a third

	quietKey     = "stolen_before_a_bell"
	silentKey    = "fights_without_bell"
	exceptionKey = "exceptions_used"
	guardKey     = "guards_beaten"
	bellSeen     = "bell_seen"

	textOneBell       = "Riva: That's one bell. If both of them ring, a guard comes."
	textTwoGuards     = "Emil: So there are bells, and there are two guards."
	textHeWasAsleep   = "Baron Magpie: He was asleep when I told it."
	textItStopped     = "Tau: It stopped! It works if you take the move away from them."
	textNumberNine    = "Attendant: That is number nine. Please do not lose it."
	textExceptTonight = "Grandfather Clause: Everybody is welcome here, except tonight."
	textTurnItRound   = "Mr. Tare: Allow me to turn it round."
	textNoBigMoves    = "No big moves, except after a small one."
	textNoSmallMoves  = "No small moves, except after Riva."
	textNobodyTwice   = "Nobody goes twice, except after the other one."
)

var guideBells = guideText{"bells", "Bells", "A big move that hits you rings a bell. After the second bell a guard joins. Steal a move to stop one."}

// The skills of the bosses are plain, their rules make the difference.
var attendantSkills = []*Skill{
	{ID: "attendant_number,_please", Name: "Number, Please", Slot: Auto, Color: "#A84858", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Number, Please", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "attendant_hang_it_up", Name: "Hang It Up", Slot: Free, Color: "#F0E0C8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Hang It Up", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var clauseSkills = []*Skill{
	{ID: "clause_tick", Name: "Tick", Slot: Auto, Color: "#8C6A48", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tick", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "clause_midnight", Name: "Midnight", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Midnight", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var cabinetDoorSkills = []*Skill{
	{ID: "door_pane", Name: "Pane", Slot: Auto, Color: "#A8D0D8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Pane", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "door_slam_shut", Name: "Slam Shut", Slot: Free, Color: "#FFFFFF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Slam Shut", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var tareSkills = []*Skill{
	{ID: "tare_small_weight", Name: "Small Weight", Slot: Auto, Color: "#B8A070", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Small Weight", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "tare_full_pound", Name: "Full Pound", Slot: Free, Color: "#F8F0D8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Full Pound", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	coatHanger    = kindOf("costumes", "coat_hanger").strong(13)
	coatUmbrella  = kindOf("porch", "umbrella_stand").strong(13)
	coatSoldier   = kindOf("nursery", "tin_soldier").strong(13)
	hallSoldier   = kindOf("nursery", "tin_soldier").strong(11)
	hallPorter    = kindOf("coatcheck", "night_porter").strong(11)
	shelfWindup   = kindOf("clockwork", "windup").strong(13)
	shelfPolisher = kindOf("clockwork", "polisher").strong(13)
	shelfLight    = kindOf("favourites", "display_light").strong(13)
)

var cabinetAreas = []Area{
	{Set: setByID("coatcheck"), Trick: newBells, Also: []func() Trick{newKnot}, Hails: []string{"Night Porter: Good evening. Have you got a number for your coat?"}, After: "toldplan", Rank: 50,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Coats", "Burglars"}, Line: "Night Porter: Coats go left. Burglars usually go right."},
		Supplies: 9, Stages: 10, Gold: 60, Guests: []EnemyKind{coatHanger, coatUmbrella, coatSoldier}, Words: []string{
			"Attendant: Good evening. Guests hand in whatever they are carrying, and they get a number for it.",
			"Tau: We'd rather keep our things, thank you.",
			"Attendant: Then you are not guests. If you are not guests, I have to ring for somebody.",
			"Riva: Could you give us a minute first?",
			"Attendant: I can give you a number. I shall take one thing at a time, and I always give it back.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Cloakroom Attendant")},
			{"silent", counted(silentKey, 20, "Win 20 fights without a single bell")},
			{"drifted", onlyRoad("Always take the way of the burglars")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("favourites"), Trick: newBells, Also: []func() Trick{newKnot}, Opening: cabinetFavourite, After: "coatcheck",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Between the Lamps", "Behind the Cases"}, Line: "Favourite Toy: That way's short, but the lamps gossip."},
		Supplies: 9, Stages: 10, Gold: 61, Guests: []EnemyKind{hallSoldier, hallPorter}, Words: []string{
			"Grandfather Clause: Nobody goes up this ladder except family, except on Thursdays.",
			"Baron Magpie: I am family. Good evening, Grandfather.",
			"Grandfather Clause: Good evening, my boy. What day is it?",
			"Riva: It's Thursday.",
			"Grandfather Clause: Then not even family. I would let you through, except that rules are rules.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Grandfather Clause")},
			{"clause", counted(exceptionKey, 6, "Use 6 exceptions on Grandfather Clause")},
			{"drifted", onlyRoad("Always take the way behind the cases")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("topshelf"), Trick: newBells, Also: []func() Trick{newKnot}, Opening: cabinetThursday, After: "favourites",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Through the Pane", "Round the Pane"}, Line: "Glass Pane: Through me, please. Or round me, if you're shy."},
		Supplies: 9, Stages: 10, Gold: 62, Guests: []EnemyKind{shelfWindup, shelfPolisher, shelfLight}, Words: []string{
			"Cabinet Door: You didn't see me, did you? I'm the door of the highest cabinet.",
			"Riva: Could you open, please? That's our ship behind you.",
			"Cabinet Door: I stay shut until morning. The last door that opened at night is a coffee table now.",
			"Tau: We'd put you back exactly the way you were.",
			"Cabinet Door: That's what the coffee table heard, too.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Cabinet Door")},
			{"guard", counted(guardKey, 3, "Beat 3 extra guards")},
			{"pinch", counted(stolenKey, 8, "Steal 8 moves")},
			{"drifted", onlyRoad("Always take the way round the pane")},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var cabinetFinale = Area{
	Set: &Set{
		ID: "weighed", Name: "Weighed", Place: "The Cabinet", Color: "#B8A070", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "mr_tare", Name: "Mr. Tare", HP: 305, Power: 18, Pause: 450 * time.Millisecond},
	},
	After: "topshelf", Stages: 1, Gold: 26, Duel: true, Won: TextVictory, Also: []func() Trick{newKnot}, Opening: cabinetArmchair,
	Words: []string{
		"Tau: We've come to get our home back.",
		"Grandmother Magpie: I know what you have come for. I left the door open.",
		"Riva: Then why don't you just give it to us?",
		"Grandmother Magpie: I do not give things. Mr. Tare, put them on the scale.",
		"Mr. Tare: The ship may leave for something that weighs the same. You have nothing like that with you.",
		"Riva: Then we'll take it without your scale.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Mr. Tare")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(26 * time.Second))},
	},
}

var cabinetNights = map[string][]Night{
	"coatcheck": {
		{
			Name:     "Late arrivals",
			Foes:     []EnemyKind{kindOf("coatcheck", "night_porter"), coatUmbrella, kindOf("coatcheck", "night_porter"), coatHanger},
			Champion: kindOf("coatcheck", "night_porter").as("Head Porter", 165, "basic_blade", "coatcheck_avalanche", "basic_heavy"),
		},
		{
			Name:     "Unclaimed",
			Foes:     []EnemyKind{coatHanger, coatSoldier, coatHanger, kindOf("coatcheck", "night_porter")},
			Champion: coatHanger.as("Smartest Hanger", 160, "basic_jab", "coatcheck_hook", "basic_heavy"),
		},
	},
	"favourites": {
		{
			Name:     "Good as new",
			Foes:     []EnemyKind{kindOf("favourites", "display_light"), kindOf("favourites", "display_light"), hallSoldier, kindOf("favourites", "favourite_toy")},
			Champion: kindOf("favourites", "display_light").as("Vainest Light", 150, "basic_jab", "favourites_spot", "basic_heavy"),
		},
		{
			Name:     "Lost and loved",
			Foes:     []EnemyKind{kindOf("favourites", "favourite_toy"), hallPorter, kindOf("favourites", "favourite_toy"), kindOf("favourites", "display_light")},
			Champion: kindOf("favourites", "favourite_toy").as("Oldest Toy", 170, "basic_blade", "favourites_train", "basic_guard"),
		},
	},
	"topshelf": {
		{
			Name:     "Do not touch",
			Foes:     []EnemyKind{kindOf("topshelf", "glass_pane"), kindOf("topshelf", "glass_pane"), shelfPolisher, shelfLight},
			Champion: kindOf("topshelf", "glass_pane").as("Clearest Pane", 155, "basic_jab", "topshelf_cutter", "basic_guard"),
		},
		{
			Name:     "Night round",
			Foes:     []EnemyKind{shelfWindup, shelfPolisher, shelfWindup, kindOf("topshelf", "glass_pane")},
			Champion: shelfWindup.as("Quietest Windup", 165, "basic_jab", "topshelf_collapse", "basic_heavy"),
		},
	},
}

// cabinetTale holds nothing up.
var cabinetTale = Tale{
	{"before_the_bell", "Baron Magpie", "Take five moves before the bell rings. That part was in my plan.", countUp(quietKey, 5, "coatcheck", "Steal 5 moves before a bell rings", "moves"), Reward{Gold: 880, Supplies: 6},
		[]string{"Baron Magpie: The stairs are watched, and the bells tell them where we are. Quiet fingers would help."},
		[]string{"Baron Magpie: Not a sound. It was almost the way I told it."}},
	{"any_good", "Night Porter", "Could you try to get past my people? I'd like to test them.", beatFoes(20, "coatcheck"), Reward{Gold: 880, Supplies: 6},
		[]string{"Night Porter: Nobody's ever broken in here, so I can't tell. I'd say twenty tries is fair."},
		[]string{"Night Porter: You got past all twenty. But every one of them wished you a good evening, and that's something."}},
	{"something_to_watch", "Favourite Toy", "Would you win a few fights where we can see it?", winFights(15, "favourites"), Reward{Gold: 900, Supplies: 6},
		[]string{"Favourite Toy: We stand behind glass all day. A teddy told me that he counts the dust."},
		[]string{"Favourite Toy: The teddy clapped. He's only got the one ear, but he heard all of it."}},
	{"off_my_shelf", "Polisher", "Could you keep them off my shelf? I've got one left to do.", beatFoes(20, "topshelf"), Reward{Gold: 900, Supplies: 6},
		[]string{"Polisher: They keep putting their fingers on the glass. If you take them outside, I can finish."},
		[]string{"Polisher: It shines. I did your ship as well, so mind your fingers when you take it."}},
}

var cabinetSpots = []Spot{
	{Key: "thank_you_note", Name: "Coat", From: "toldplan", At: Point{504, 172}, Hidden: true, Stop: &Stop{
		Before: "coatcheck", At: Point{504, 160}, Touch: Point{512, 164}, Gold: 150,
		Hint:  "A coat with something in its pocket",
		Text:  "It is a thank-you note that was never sent.",
		Later: "The pocket is empty now.", When: since("notforsale"),
	}},
	{Key: "coatcheck", From: "toldplan", At: Point{436, 204}, Way: []Point{{504, 172}}},
	{Key: "half_a_pencil", Name: "Pencil", From: "coatcheck", At: Point{360, 180}, Hidden: true, Stop: &Stop{
		Before: "favourites", At: Point{360, 164}, Touch: Point{360, 168}, Supplies: 5,
		Hint:  "Half a pencil in a case",
		Text:  "Somebody small has chewed one end of it.",
		Later: "The case is open, and the pencil is gone.", When: since("notforsale"),
	}},
	{Key: "favourites", From: "coatcheck", At: Point{292, 208}, Way: []Point{{360, 180}}},
	{Key: "beak_print", Name: "Window", From: "favourites", At: Point{216, 236}, Hidden: true, Stop: &Stop{
		Before: "topshelf", At: Point{216, 220}, Touch: Point{216, 224}, Gold: 150,
		Hint:  "A window with a beak print on it",
		Text:  "It is on the outside, and quite high up.",
		Later: "There is a mark on the shelf where the ship was.", When: since("weighed"),
	}},
	{Key: "topshelf", From: "favourites", At: Point{144, 212}, Way: []Point{{216, 236}}},
	{Key: "weighed", From: "topshelf", At: Point{152, 132}, Hidden: true},
}

var cabinetFinds = []Part{
	{Key: "low_hook", Area: "coatcheck", Name: "Low hook", Clue: "It hangs at the height of a child.",
		Lines: []string{"Attendant: I see everybody who comes in here. Tonight I have seen nobody, and I wish them luck."}},
	{Key: "bay_leaf_on_velvet", Area: "favourites", Name: "Bay leaf on velvet", Clue: "The sign says that it is worthless. There is a stool in front of it.",
		Lines: []string{"Grandfather Clause: Go up, all of you. I am not going to tell her, except if she asks."}},
	{Key: "cut_off_tag", Area: "topshelf", Name: "Cut-off tag", Clue: "It says \"One ship\". Somebody has cut the price off, very carefully.",
		Lines: []string{"Cabinet Door: I'm open. It's quite a nice breeze, actually."}},
}

var cabinetVisits = []Scene{
	{Key: "small_waistcoat", After: "coatcheck", Slides: []Slide{
		{Key: "cabinet_small_waistcoat", Lines: []string{
			"Riva: A small waistcoat used to hang there.",
			"Baron Magpie: A very small one. Please let us go on.",
		}},
	}},
	{Key: "dented_old_thing", After: "topshelf", Slides: []Slide{
		{Key: "cabinet_built_this_lock", Lines: []string{"Tumbler: Whoever built this lock was a genius. It'll take me a moment to say goodbye to it."}},
		{Key: "cabinet_dented_old_thing", Lines: []string{"Baron Magpie: There you are, you dented old thing."}},
		{Key: "cabinet_the_light", Stands: 3 * time.Second},
	}},
}

var (
	cabinetArrival = Scene{Key: "as_if_we_owned_it", Slides: []Slide{
		{Key: "cabinet_golden_door", Lines: []string{
			"Baron Magpie: Now we are invisible, apart from the red.",
			"Warden Wicket: Good evening. I have been told to stay open tonight. I do not care for it.",
			"Baron Magpie: Then the plan is going even better than I said.",
		}},
		{Key: "cabinet_polite_bell", Lines: []string{
			"Fenna: You said that there weren't any bells.",
			"Baron Magpie: There were not any in my plan.",
		}},
		{Key: "cabinet_two_of_him", Lines: []string{
			"Tau: He's awake.",
			"Riva: And there are two of him.",
		}},
	}}
	cabinetFavourite = Scene{Key: "somebodys_favourite", Slides: []Slide{
		{Key: "cabinet_somebodys_favourite", Lines: []string{
			"Tau: Everything in here used to be somebody's favourite thing.",
			"Riva: And nobody's touched any of it since.",
		}},
	}}
	cabinetThursday = Scene{Key: "its_thursday", Slides: []Slide{
		{Key: "cabinet_its_thursday", Lines: []string{
			"Riva: It's Thursday.",
			"Tau: I know. I brought the flask.",
			"Riva: In the middle of a burglary?",
			"Tau: We have supper on Thursdays, just the two of us. I didn't want to leave one out.",
		}},
		{Key: "cabinet_two_dented_spoons", Stands: 3 * time.Second},
		{Key: "cabinet_you_are_late", Lines: []string{
			"Ship: You are late. I have counted the nights, and I have kept your lamp on.",
			"Emil: Hello, ship!",
		}},
	}}
	cabinetArmchair = Scene{Key: "cold_tea", Slides: []Slide{
		{Key: "cabinet_cold_tea", Lines: []string{
			"Grandmother Magpie: You are late. My tea has gone cold.",
			"Tau: You're the lady from the ball.",
			"Grandmother Magpie: Yes. That dance was nine coins, and you stepped on my foot twice.",
		}},
	}}
	cabinetEnding = Scene{Key: "one_friend_short", Slides: []Slide{
		{Key: "cabinet_exactly_the_same", Lines: []string{
			"Mr. Tare: One ship and one grandson. They weigh exactly the same.",
			"Riva: He knew. That's why there were only fourteen on the way back.",
		}},
		{Key: "cabinet_enough", Lines: []string{
			"Baron Magpie: I could never pay for anything that I loved. Now I have found something that is enough.",
			"Tau: But we've got fifteen chairs.",
			"Baron Magpie: I know. I counted them every evening.",
		}},
		{Key: "cabinet_shuts_the_door", Stands: 3 * time.Second},
		{Key: "cabinet_written_on_my_beak", Lines: []string{"Captain Bill: It is written on my beak. It says: Take them home, even if they argue."}},
		{Key: "cabinet_from_outside", Stands: 3 * time.Second},
		{Key: "cabinet_logbook", Lines: []string{"One ship back. One friend short."}},
	}}
	cabinetAfter = Scene{Key: "after_the_stool", Slides: []Slide{
		{Key: "cabinet_the_stool", Lines: []string{"Mr. Tare: I have weighed him, madam. You will not like the number."}},
	}}
)

var (
	cabinetEvenings = []lineOfDay{
		{Key: "act40_one_blanket", World: "nestborough", Lines: []string{
			"Riva: We've got fifteen people and one blanket.",
			"Tau: It's a very long blanket.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["coatcheck"] > 0 && !p.beaten("weighed") }},
		{Key: "act40_two_bells", World: "nestborough", Lines: []string{
			"Emil: There were two bells.",
			"Baron Magpie: They were small ones.",
		}, When: since("coatcheck"), Soon: true},
		{Key: "act40_in_a_case", World: "nestborough", Lines: []string{
			"Tau: What would you put in a case like that?",
			"Riva: Nothing. I'd want to use it.",
		}, When: since("favourites"), Soon: true},
		{Key: "act40_keep_his_warm", World: "nestborough", Lines: []string{
			"Tau: There's one chair too many.",
			"Ship: There are fifteen chairs, and that is the right number. I shall keep his warm.",
		}, When: since("weighed"), Soon: true},
	}
	cabinetMornings = []lineOfDay{
		{Key: "morning_dropped_this", World: "nestborough", Lines: []string{"Night Porter: You dropped this while you were breaking in. I thought you might want it back."}, When: since("coatcheck")},
	}
)

// cabinetAct is all of it.
var cabinetAct = Act{
	Sequel: &Sequel{
		World: "nestborough", Area: "coatcheck", Last: "weighed", From: "coatcheck", Scene: cabinetArrival,
		Each: []string{
			"Steal your own ship",
			"Go up, and do not ring anything",
			"The ship is one ladder away",
			"Carry it out",
		}, Home: cabinetEnding, Done: "Set the table for fifteen", Gentle: true,
	},
	Areas: append(cabinetAreas, cabinetFinale),
	Spots: cabinetSpots,
	Host:  cabinetTale,
	Gems: []Gem{
		{Set: setByID("coatcheck"), Stone: "Sugilite", Talk: "It's as purple as a forgotten coat.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("favourites"), Stone: "Morganite", Talk: "It's named after a banker, and it blushes.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("topshelf"), Stone: "Danburite", Talk: "It's so clear that I lost it on my shelf.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"coatcheck":  "Baron Magpie: Two coins, and please chew quietly.",
		"favourites": "Baron Magpie: This sandwich is the best thing in the room. I mean it.",
		"topshelf":   "Baron Magpie: No price today. Would you leave me the crust?",
	},
	Rare:   []string{"coatcheck_avalanche", "favourites_train", "topshelf_collapse"},
	Nights: cabinetNights,
	Bosses: map[string]Master{
		"coatcheck":  {Moves: attendantSkills, Trick: newAttendant},
		"favourites": {Moves: clauseSkills, Trick: newClause},
		"topshelf":   {Moves: cabinetDoorSkills},
		"weighed":    {Moves: tareSkills, Trick: newTare},
	},
	Outfits: []outfit{ // dark coats for the burglary, and nothing of them afterwards
		{scene: cabinetArrival.Key, figure: "hero_cloak"}, {scene: cabinetArrival.Key, figure: "partner_cloak", hers: true},
		{scene: cabinetEnding.Key, figure: "hero_bigbow"}, {scene: cabinetEnding.Key, figure: "partner_sash", hers: true},
	},
	Finds:    cabinetFinds,
	Visits:   cabinetVisits,
	Voices:   []string{"Attendant", "Cabinet Door", "Grandmother Magpie"},
	Evenings: cabinetEvenings,
	Mornings: cabinetMornings,
	Gossip: []Hearsay{
		{"weighed", []string{"Smith: You've got your ship back. So why does nobody look happy? Even the baby's gone quiet."}},
	},
	Last: addition{Scene: cabinetAfter, In: cabinetEnding.Key, Lead: "This was that night, in front of the cabinet."},
	Guide: []lesser{
		{guideBells, bellSeen, "haste"},
	},
}
