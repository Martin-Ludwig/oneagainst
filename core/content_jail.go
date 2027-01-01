package core

import "time"

// All names, texts and numbers of the fourth act of the fifth saga: a jail that nobody can break
// out of, and moves behind bars. The rules are in jail.go.

const (
	CellsMost   = 2
	slapsFaster = 40 // percent, once both big moves of the Warden are locked up

	LockEvery  = 4 * time.Second // Tumbler
	LocksMost  = 5
	lockForce  = 10 // percent for every lock, only her big move
	lockSlower = 3  // percent for every lock
	lockBursts = 8  // damage to Tumbler for every lock that a shared move blows up

	jailedKey = "moves_jailed"
	bothKey   = "both_cells_full"
	brokenKey = "locks_broken"
	jailSeen  = "jail_seen"

	textInACell      = "Baron Magpie: You took that move from him, and now it is in a cell. None of his friends can use it either."
	textHowManyCells = "Tau: How many cells have we got?"
	textTwoCells     = "Baron Magpie: Two. If you lock up a third one, the first goes free."
	textRudeToAGate  = "Warden Wicket: It is five past ten at night, and somebody is being rude to a gate."
	textOnPurpose    = "Tumbler: I took that lock off on purpose. Please carry on."
)

var guideJail = guideText{"jail", "Behind bars", "A move that you steal is locked up. No foe of that kind can use it until the run ends. There are two cells."}

// The skills of the bosses are plain, their rules make the difference.
var wicketSkills = []*Skill{
	jab("wicket_slam", "Slam", "#688058", "#FFF8E8", 900, 9),
	{ID: "wicket_roll_call", Name: "Roll Call", Slot: Free, Color: "#A8B890", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Roll Call", Time: 1100 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 11}}},
	}},
	swing("wicket_closing_time", "Closing Time", "#E8E0C8", "#FFFFFF", 1800, 22),
	swing("wicket_lights_out", "Lights Out", "#6070A0", "#FFFFFF", 1600, 19),
}

var tumblerSkills = []*Skill{
	jab("tumbler_pick", "Pick", "#B07848", "#FFF8E8", 900, 9),
	swing("tumbler_roll_the_ball", "Roll the Ball", "#F0D070", "#FFFFFF", 1800, 22),
	{ID: "tumbler_skeleton_key", Name: "Skeleton Key", Slot: Free, Color: "#A8B8D0", Spark: "#FFFFFF", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Skeleton Key", Time: 1500 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 18}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	jailLabel      = kindOf("mail", "label").strong(11)
	jailDoorman    = kindOf("neon", "doorman").strong(11)
	cellKnob       = kindOf("outerdoors", "door_knob").strong(10)
	cellPickpocket = kindOf("shadow", "pickpocket").strong(10)
	cellLadder     = kindOf("freight", "rolling_ladder").strong(10)
)

var jailAreas = []Area{
	{Set: setByID("outerdoors"), Trick: newCells, Also: []func() Trick{newKnot}, Hails: []string{"Door Knob: Visitors push me, and prisoners pull me. I open both ways."}, After: "gallery", Rank: 47,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Fewer Doors", "Better Doors"}, Line: "Chain: The way on the left has fewer doors, but the doors on the right are better."},
		Supplies: 9, Stages: 10, Gold: 58, Guests: []EnemyKind{jailLabel, jailDoorman}, Words: []string{
			"Warden Wicket: It is ten o'clock at night, and nobody has got out. Visiting hours are over.",
			"Tau: When do they start again?",
			"Warden Wicket: I have never opened, so I do not know.",
			"Riva: We need to talk to Tumbler. It won't take long.",
			"Warden Wicket: If I open the gate for you, she might get out. Then this would be no better than other jails.",
			"Riva: And you'd just be a garden gate again.",
			"Warden Wicket: There was no need to say that. Nobody gets past me.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Warden Wicket")},
			{"cells", counted(bothKey, 1, "Finish a run with both cells full")},
			{"drifted", onlyRoad("Always take the way through the better doors")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("innercell"), Trick: newCells, Also: []func() Trick{newKnot}, Hails: []string{"Master Key: I fit every door in here, and I don't belong to any of them."}, After: "outerdoors",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Narrow Hall", "Wide Hall"}, Line: "Master Key: If I were you, I'd take the narrow door. The wide one has a guard."},
		Supplies: 9, Stages: 10, Gold: 59, Guests: []EnemyKind{cellKnob, cellPickpocket, cellLadder}, Words: []string{
			"Tau: Good morning. We've come to let you out.",
			"Tumbler: Let me out? I'm busy testing this lock. I'll be done any minute now.",
			"Riva: You've been testing for six years.",
			"Tumbler: That's how good the lock is.",
			"Baron Magpie: We need you to open a cabinet. You built the lock on it yourself.",
			"Tumbler: Then you'll have to beat everything I've got. If you can do that, I'll come out.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Tumbler")},
			{"locks", counted(brokenKey, 10, "Break 10 locks off Tumbler's ball")},
			{"drifted", onlyRoad("Always take the Wide Hall")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var jailNights = map[string][]Night{
	"outerdoors": {
		{
			Name:     "Visiting hours",
			Foes:     []EnemyKind{kindOf("outerdoors", "door_knob"), kindOf("outerdoors", "door_knob"), jailLabel, kindOf("outerdoors", "ball_chain")},
			Champion: kindOf("outerdoors", "door_knob").as("Oldest Knob", 155, "basic_jab", "outerdoors_knocker", "basic_heavy"),
		},
		{
			Name:     "Shift change",
			Foes:     []EnemyKind{kindOf("outerdoors", "ball_chain"), jailDoorman, kindOf("outerdoors", "ball_chain"), kindOf("outerdoors", "door_knob")},
			Champion: kindOf("outerdoors", "ball_chain").as("Angriest Pair", 170, "basic_blade", "outerdoors_chain", "basic_heavy"),
		},
	},
	"innercell": {
		{
			Name:     "Lost keys",
			Foes:     []EnemyKind{kindOf("innercell", "master_key"), kindOf("innercell", "master_key"), cellKnob, cellPickpocket},
			Champion: kindOf("innercell", "master_key").as("Loneliest Key", 155, "basic_jab", "innercell_hairpin", "basic_heavy"),
		},
		{
			Name:     "Way out",
			Foes:     []EnemyKind{cellPickpocket, cellLadder, cellPickpocket, kindOf("innercell", "master_key")},
			Champion: cellLadder.as("Tallest Ladder", 165, "basic_blade", "innercell_breakout", "basic_guard"),
		},
	},
}

// jailTale holds nothing up.
var jailTale = Tale{
	{"names_on_the_cells", "Label", "Could you lock up four of their moves? My labels are empty.", countUp(jailedKey, 4, "outerdoors", "Lock up 4 moves", "moves"), Reward{Gold: 840, Supplies: 6},
		[]string{"Label: Every cell needs a name on it, and they're all empty. It's a bit sad for a label."},
		[]string{"Label: All four have got a name now. I may have got two of them the wrong way round."}},
	{"without_falling", "Ball", "Would you show us how two people can fight as one?", beatFoes(15, "innercell"), Reward{Gold: 840, Supplies: 6},
		[]string{
			"Ball: We've been chained together for years.",
			"Chain: He always pulls to the left.",
			"Ball: And she pulls to the right. We'd like to watch how you two do it.",
		},
		[]string{
			"Ball: We both went left today, the same way.",
			"Chain: Going left was my idea.",
		}},
}

var jailSpots = []Spot{
	{Key: "picnic_blanket", Name: "Picnic", From: "gallery", At: Point{540, 308}, Hidden: true, Stop: &Stop{
		Before: "outerdoors", At: Point{540, 296}, Touch: Point{540, 304}, Gold: 150,
		Hint:  "A blanket with a picnic",
		Text:  "There is a cake on it that says: Well done!",
		Later: "There's one slice left, and it has a T on it.", When: since("innercell"),
	}},
	{Key: "outerdoors", From: "gallery", At: Point{588, 228}, Way: []Point{{540, 308}}},
	{Key: "exit_sign", Name: "Sign", From: "outerdoors", At: Point{508, 204}, Hidden: true, Stop: &Stop{
		Before: "innercell", At: Point{508, 188}, Touch: Point{508, 192}, Supplies: 5,
		Hint:  "A sign that says Exit",
		Text:  "It points at a wall.",
		Later: "Somebody has turned it round the other way.", When: since("innercell"),
	}},
	{Key: "innercell", From: "outerdoors", At: Point{428, 180}, Way: []Point{{508, 204}}},
}

var jailFinds = []Part{
	{Key: "visitors_book", Area: "outerdoors", Name: "Visitor's book", Clue: "It goes back six years, and every line has the same name on it.",
		Lines: []string{"Warden Wicket: So this is what being open feels like. There is quite a nice draught."}},
	{Key: "ts_first_lock", Area: "innercell", Name: "First lock", Clue: "Its door has been open for six years, and somebody has oiled it every day.",
		Lines: []string{"Tumbler: That was the first lock I made. Even my mother could open it, but she still always knocked."}},
}

var jailVisits = []Scene{
	{Key: "she_signs_in", After: "outerdoors", Slides: []Slide{
		{Key: "jail_signs_in", Lines: []string{
			"Tau: Who comes to visit her every morning?",
			"Riva: Look at the name. It's her own. She signs herself in as a visitor.",
		}},
	}},
}

var (
	jailArrival = Scene{Key: "back_for_lunch", Slides: []Slide{
		{Key: "ball_plan_on_the_wall_2", Stands: 2 * time.Second},
		{Key: "jail_blankets", Lines: []string{
			"Tau: What are they all waiting for?",
			"Label: For Tumbler. She built this jail, and she said that nobody could break out, not even her.",
			"Riva: When did she go in?",
			"Label: Six years ago. She said that she'd be back for lunch.",
		}},
		{Key: "jail_bets", Lines: []string{
			"Riva: Somebody's bet on today.",
			"Baron Magpie: That was me. She built the lock on my grandmother's cabinet, so we need her out today.",
		}},
		{Key: "jail_two_feelers", Lines: []string{"Tumbler: I can hear you out there. I could come out any time, but I'm still admiring my work."}},
	}}
	jailEnding = Scene{Key: "a_proper_breakout", Slides: []Slide{
		{Key: "jail_that_doors_open", Lines: []string{
			"Tau: That door's open.",
			"Tumbler: The wind blew it open on the second day.",
			"Riva: And you stayed in here?",
			"Tumbler: They'd all brought blankets to watch. How could I tell them that the wind had beaten my best lock?",
		}},
		{Key: "jail_with_a_bang", Lines: []string{
			"Riva: Then break out now. We'll shut the door, and you break it open properly, with a bang.",
			"Tumbler: And what will you say if somebody asks?",
			"Riva: I'll say that I was standing right next to it, and that I've never seen anything like it.",
		}},
		{Key: "jail_hats_in_the_air", Stands: 3 * time.Second},
		{Key: "jail_your_fee", Lines: []string{
			"Baron Magpie: Here is your fee.",
			"Tumbler: Put that money away. You've given me a way to break out, so I owe you.",
		}},
		{Key: "jail_until_lunch", Lines: []string{
			"Tumbler: I once sold somebody a lock for a sky. The key had my T on it. Did it work?",
			"Tau: It worked until lunchtime.",
		}},
		{Key: "jail_receipt", Lines: []string{"One locksmith. She broke out by herself, and we all saw it."}},
	}}
	jailAfter = Scene{Key: "after_new_job", Slides: []Slide{
		{Key: "jail_new_job", Lines: []string{"Warden Wicket: It is a new job. \"Guard my front door on Thursday night, and leave it open.\""}},
	}}
)

var (
	jailEvenings = []lineOfDay{
		{Key: "act37_the_dishes", World: "favours", Lines: []string{
			"Tau: I'll do the dishes.",
			"Riva: You did them yesterday, and the day before.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["outerdoors"] > 0 && !p.beaten("innercell") }},
		{Key: "act37_which_side", World: "favours", Lines: []string{
			"Emil: Tumbler's locked the bathroom.",
			"Riva: From which side?",
		}, When: since("innercell"), Soon: true},
	}
	jailMornings = []lineOfDay{
		{Key: "morning_opened_tins", World: "favours", Lines: []string{"Tumbler: I opened your lunch tins for you. That was easy, because they were hardly shut."}, When: since("innercell")},
	}
)

// jailAct is all of it.
var jailAct = Act{
	Sequel: &Sequel{
		World: "favours", Area: "outerdoors", Last: "innercell", From: "outerdoors", Scene: jailArrival,
		Each: []string{
			"Break into a jail",
			"Free somebody who will not admit it",
		}, Home: jailEnding, Done: "Ask for the last favour", Gentle: true,
	},
	Areas: jailAreas,
	Spots: jailSpots,
	Host:  jailTale,
	Gems: []Gem{
		{Set: setByID("outerdoors"), Stone: "Aventurine", Talk: "It's full of sparks, and none can get out.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("innercell"), Stone: "Astrophyllite", Talk: "It has little golden stars inside.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"outerdoors": "Baron Magpie: He even delivers lunch to a jail. I would pay extra for that.",
		"innercell":  "Baron Magpie: One lunch, locked up with a piece of cheese. Poor thing. Two coins.",
	},
	Rare:   []string{"outerdoors_chain", "innercell_breakout"},
	Nights: jailNights,
	Bosses: map[string]Master{
		"outerdoors": {Moves: wicketSkills, Trick: newWicket},
		"innercell":  {Moves: tumblerSkills, Trick: newTumbler},
	},
	Finds:    jailFinds,
	Visits:   jailVisits,
	Voices:   []string{"Ball", "Chain"},
	Evenings: jailEvenings,
	Mornings: jailMornings,
	Gossip: []Hearsay{
		{"innercell", []string{"Smith: Tumbler fixed the lock on my forge. It's so good that the baby and I couldn't get in all night."}},
	},
	Last: addition{Scene: jailAfter, In: jailEnding.Key, Lead: "This was that night, on the empty meadow."},
	Guide: []lesser{
		{guideJail, jailSeen, "shield"},
	},
}
