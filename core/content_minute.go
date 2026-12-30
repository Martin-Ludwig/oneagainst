package core

import "time"

// All names, texts and numbers of the first act of the seventh saga: a minute is missing, and a
// narrow door leads into yesterday. The rules are in jump.go, backdoor.go and minute.go.

const (
	jumpEvery  = 10 * time.Second
	jumpStart  = 6 * time.Second // where the hand stands in the first fight of a run
	jumpHeroes = 3 * time.Second // so far back, and never down
	jumpFoe    = 2500 * time.Millisecond

	turnFast  = 8 // percent for every notch of the Millstone
	turnsMost = 5
	WallStops = 3 * time.Second

	cardFirst = 4 * time.Second // the Prompter
	cardEvery = 6 * time.Second
	PageStays = 4 * time.Second
	pageLess  = 25 // percent, if he gets what the card says
	pageMore  = 25 // percent, if he does not

	glassEvery  = 8 * time.Second // Auntie Once
	GreetsFor   = 2 * time.Second
	greetsTaken = 33 // percent

	jumpKey   = "jumps_seen"
	undoneKey = "hits_undone"
	wallKey   = "millstone_wall"
	backKey   = "back_doors"
	jumpSeen  = "jump_seen"
	backSeen  = "back_door_seen"

	textBruiseGone       = "Riva: The hand jumped back, and my bruise is gone."
	textRightBefore      = "Tau: So whatever hits us right before the jump doesn't count."
	textAllTheWayRound   = "The Millstone: This time I will get all the way round."
	textWallAgain        = "The Millstone: That was the wall again."
	textNotWhatItSays    = "The Prompter: That is not what it says here."
	textAnybodyGotMyLine = "The Prompter: Line, please. Has anybody got my line?"
	textDoNotThinkWeMet  = "Auntie Once: Good evening. I do not think we have met."
	textYouWereWinning   = "Tau: We have. We were in the middle of a fight, and you were winning."
	textHalfEmpty        = "Auntie Once: My glass is half empty. Did I do that?"
	backDoors            = "back doors"
	textBackDoor         = "Back door"
	TextBossFirst        = "The boss comes first"
	textBackDoors        = "Every place you have finished has a back door now."
)

var guideJump = guideText{"jump", "The Jump", "Every ten seconds the hand jumps back. If you had more HP 3 seconds before, you get them back."}

var guideThinLine = guideText{"thinline", "The thin line", "It shows where a bar will jump to. A fallen foe stays down."}

var guideBackDoor = guideText{"backdoor", "The Back Door", "Enter a finished area from behind. The boss comes first, and you get weaker instead of stronger."}

// The skills of the bosses are plain, their rules make the difference.
var millstoneSkills = []*Skill{
	{ID: "millstone_grind", Name: "Grind", Slot: Auto, Color: "#B8A888", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Grind", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "millstone_whole_round", Name: "Whole Round", Slot: Free, Color: "#F0E8D0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Whole Round", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var theprompterSkills = []*Skill{
	{ID: "the_prompter_hiss", Name: "Hiss", Slot: Auto, Color: "#A86048", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Hiss", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "the_prompter_wrong_page", Name: "Wrong Page", Slot: Free, Color: "#F0E0B8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Wrong Page", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var auntieSkills = []*Skill{
	{ID: "auntie_once_splish", Name: "Splish", Slot: Auto, Color: "#E88838", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Splish", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "auntie_once_pleased_to_meet", Name: "Pleased to Meet", Slot: Free, Color: "#A8D8E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Pleased to Meet", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	millBellows      = kindOf("fire", "bellows").strong(11)
	millWeathercock  = kindOf("storm", "weathercock").strong(11)
	meadowHopper     = kindOf("basic", "hopper").strong(11)
	meadowUnderstudy = kindOf("mesmer", "understudy").strong(11)
)

// minuteMillworksOpening comes before the first trip there.
var minuteMillworksOpening = Scene{Key: "hard_boiled", Slides: []Slide{
	{Key: "minute_hard_boiled", Lines: []string{
		"Egg Timer: I give you three minutes. After that you're hard-boiled.",
		"Tau: We only need one.",
		"Egg Timer: That's what they all say.",
	}},
}}

// minuteBackmeadowOpening comes before the first trip there.
var minuteBackmeadowOpening = Scene{Key: "from_behind", Slides: []Slide{
	{Key: "minute_how_clean_you_are", Lines: []string{
		"Tau: That's the morning after we crashed. That's me.",
		"Riva: Look how clean you are.",
	}},
	{Key: "minute_wrong_side", Lines: []string{
		"Stagehand: Are you two in this scene?",
		"Tau: In a way, yes.",
		"Stagehand: Then you're on the wrong side of it. This side's for people who carry trees.",
	}},
}}

var minuteAreas = []Area{
	{Set: setByID("millworks"), Trick: newJump, Also: []func() Trick{newKnot}, Opening: minuteMillworksOpening,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Quiet Cogs", "The Loud Cogs"}, Line: "Egg Timer: That way takes three minutes. The other one takes nerves."},
		Supplies: 9, Stages: 10, Gold: 76, Guests: []EnemyKind{millBellows, millWeathercock}, Words: []string{
			"Miller: That's my millstone. He even turns when the mill stands still, and I've never found out why.",
			"The Millstone: I started this round a hundred years ago. Let me finish it, and then I will let you by.",
			"Tau: The door is right behind you. Could you stop for a moment?",
			"The Millstone: If I stop, I have to begin again from the start. So no.",
			"Riva: He could roll another hundred years. We'll have to slow him down.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Millstone")},
			{"crash", counted(wallKey, 3, "Make the Millstone hit the wall 3 times")},
			{"drifted", onlyRoad("Always take the loud cogs")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("backmeadow"), Trick: newJump, Also: []func() Trick{newKnot}, Opening: minuteBackmeadowOpening, After: "millworks",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Past the Trees", "Past the Sun"}, Line: "Stagehand: Mind the sun on the right. It hangs on a very thin rope."},
		Supplies: 9, Stages: 10, Gold: 77, Guests: []EnemyKind{meadowHopper, meadowUnderstudy}, Words: []string{
			"The Prompter: You two are not in my book. In a moment you will ask why.",
			"Tau: Why?",
			"The Prompter: I know every line of this morning. He says his, she says hers. Two more people would spoil it.",
			"Riva: We only want to look for a minute. We won't say a word.",
			"The Prompter: You have said four sentences already. Out you go, before they hear you at the front.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Prompter")},
			{"undone", counted(undoneKey, 20, "Have 20 hits undone by a jump")},
			{"drifted", onlyRoad("Always take the way past the sun")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var minuteFinale = Area{
	Set: &Set{
		ID: "goodevening", Name: "Good Evening", Place: "Sixty Hooks", Color: "#A8D8E8", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "auntie_once", Name: "Auntie Once", HP: 300, Power: 14, Pause: 450 * time.Millisecond},
	},
	After: "backmeadow", Stages: 1, Gold: 33, Duel: true, Won: TextVictory, Trick: newJump, Also: []func() Trick{newKnot},
	Words: []string{
		"Auntie Once: Good evening. I do not think we have met. I look after the minutes here.",
		"Tau: There are sixty hooks on your glass, and one of them's empty. So you've got our minute.",
		"Auntie Once: Oh, but I have not. People come in here and touch things, and then a minute is missing.",
		"Riva: We'd like to go home, please. You're standing in front of the door.",
		"Auntie Once: Then turn out your pockets first. Nobody takes a piece of yesterday home with them.",
		"Tau: We haven't taken anything.",
		"Auntie Once: That is what the last one said, too. I am so sorry about this.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Auntie Once")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(38 * time.Second))},
	},
}

var minuteNights = map[string][]Night{
	"millworks": {
		{
			Name:     "Three minutes each",
			Foes:     []EnemyKind{kindOf("millworks", "egg_timer"), kindOf("millworks", "egg_timer"), millBellows, kindOf("millworks", "loose_spring")},
			Champion: kindOf("millworks", "egg_timer").as("Softest Egg", 165, "basic_jab", "millworks_flour", "basic_heavy"),
		},
		{
			Name:     "Everything is wound up",
			Foes:     []EnemyKind{kindOf("millworks", "loose_spring"), millWeathercock, kindOf("millworks", "loose_spring"), kindOf("millworks", "egg_timer")},
			Champion: kindOf("millworks", "loose_spring").as("Tightest Spring", 155, "basic_jab", "millworks_turn", "basic_kick"),
		},
	},
	"backmeadow": {
		{
			Name:     "Change of scenery",
			Foes:     []EnemyKind{kindOf("backmeadow", "stagehand"), kindOf("backmeadow", "stagehand"), meadowHopper, kindOf("backmeadow", "second_thought")},
			Champion: kindOf("backmeadow", "stagehand").as("Head Stagehand", 180, "basic_blade", "backmeadow_tree", "basic_heavy"),
		},
		{
			Name:     "Come to think of it",
			Foes:     []EnemyKind{kindOf("backmeadow", "second_thought"), meadowUnderstudy, kindOf("backmeadow", "second_thought"), kindOf("backmeadow", "stagehand")},
			Champion: kindOf("backmeadow", "second_thought").as("Third Thought", 155, "basic_jab", "backmeadow_cue", "basic_kick"),
		},
	},
}

// minuteTale holds nothing up.
var minuteTale = Tale{
	{"between_the_cogs", "Miller", "Something's rattling between the cogs. Could you have a look?", beatFoes(20, "millworks"), Reward{Gold: 1140, Supplies: 6},
		[]string{"Miller: I can't get near them, they all snap at my apron. Twenty fewer, and I'll put my arm in."},
		[]string{"Miller: It was only a feather. So there really was a bird in my mill."}},
	{"too_shy_to_ring", "Egg Timer", "Would you make some noise? I'm supposed to ring, and I'm shy.", winFights(15, "millworks"), Reward{Gold: 1140, Supplies: 6},
		[]string{"Egg Timer: When you win, everybody shouts. I could ring at the same time, and nobody would notice."},
		[]string{"Egg Timer: I rang, and everybody looked at you. It was perfect."}},
	{"where_the_tree_goes", "Stagehand", "I'm carrying this tree, and I've forgotten where it goes.", countUp(jumpKey, 20, "backmeadow", "See 20 jumps", "jumps"), Reward{Gold: 1160, Supplies: 6},
		[]string{"Stagehand: Every time the hand jumps, I see for a second where I was. Twenty jumps should do it."},
		[]string{"Stagehand: It goes right here, where I was standing. I could've put it down on Monday."}},
	{"talent_behind_the_scenery", "Understudy", "Would you win a few fights back here, where all the talent is?", winFights(15, "backmeadow"), Reward{Gold: 1160, Supplies: 6},
		[]string{"Understudy: I know his whole part by heart. All I need is for him to be late once."},
		[]string{"Understudy: The Prompter asked me what my name is. He's never asked me anything before."}},
	{"in_through_the_back", "Emil", "Would you go in through a back door and tell me what's there?", countUp(backKey, 1, "backmeadow", "Finish 1 run through a back door", backDoors), Reward{Gold: 1160, Supplies: 6},
		[]string{"Emil: Any place will do. I only want to know if there's anything scary behind it."},
		[]string{"Emil: Only nails and boards? Then somebody built it all. That's very comforting."}},
}

var minuteSpots = []Spot{
	{Key: "milldoor", Name: "The Mill", At: Point{52, 344}},
	{Key: "greenroom", Name: "The Green Room", At: Point{136, 348}, Host: true, Lines: []string{"Stagehand: The tea's from yesterday, so it's as fresh as it gets here."}},
	{Key: "thursday_pages", Name: "Calendar", At: Point{216, 332}, Stop: &Stop{
		Before: "millworks", At: Point{216, 312}, Touch: Point{216, 300}, Gold: 150,
		Hint:  "A calendar on a nail",
		Text:  "Every page says Thursday.",
		Later: "Somebody has drawn a fish on one of the pages.", When: since("millworks"),
	}},
	{Key: "millworks", From: "greenroom", At: Point{300, 336}, Way: []Point{{216, 332}}},
	{Key: "spare_cloud", Name: "Clouds", At: Point{372, 308}, Stop: &Stop{
		Before: "backmeadow", At: Point{372, 288}, Touch: Point{372, 280}, Supplies: 5,
		Hint:  "A row of painted clouds",
		Text:  "The last one has a label that says \"spare\".",
		Later: "The spare cloud is gone. It must be raining somewhere.", When: since("backmeadow"),
	}},
	{Key: "backmeadow", From: "millworks", At: Point{452, 332}, Way: []Point{{372, 308}}},
	{Key: "goodevening", From: "backmeadow", At: Point{540, 316}},
}

var minuteAchievements = []Achievement{
	{Key: "foes", Name: "Stage Crew", Text: "Meet 250 foes backstage", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Right on Time", Text: "Finish 300 moves perfectly backstage", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "In the Nick of Time", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "One Scene Done", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Every Costume", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Curtain Call", Text: "Finish every challenge of this world", count: challengesDone},
}

var minuteFinds = []Part{
	{Key: "tiny_feather", Area: "millworks", Name: "Tiny feather", Clue: "It was stuck between two cogs. It's much too small for a pigeon.",
		Lines: []string{
			"The Millstone: I have thought about it. I am round. There is no end that I could get to.",
			"Riva: Then stop whenever you like. It counts just the same.",
		}},
	{Key: "back_of_the_sun", Area: "backmeadow", Name: "Back of the sun", Clue: "There is chalk on it. It says \"This side up\".",
		Lines: []string{
			"The Prompter: You may stay. But please do not talk to yourself, he would only get mixed up.",
			"Tau: I never listen to me anyway.",
		}},
}

var minuteVisits = []Scene{
	{Key: "one_little_root", After: "backmeadow", Slides: []Slide{
		{Key: "minute_he_is_losing", Lines: []string{
			"Tau: He's losing.",
			"Riva: You won this one, Tau. You told me so. Sit down.",
			"Tau: I told you that I was lucky.",
		}},
		{Key: "minute_a_root", Stands: 2 * time.Second},
		{Key: "minute_he_stumbles", Lines: []string{
			"Tau: There. Nobody will ever know.",
			"Riva: I know. And you were cheating for yourself.",
		}},
		{Key: "minute_click", Stands: 2 * time.Second},
		{Key: "minute_painted_at_the_front", Lines: []string{"Emil: It's only painted at the front. From here you can see how it's held up."}},
	}},
	{Key: "missing_a_minute", After: "goodevening", Slides: []Slide{
		{Key: "minute_he_turns_the_bowl", Stands: 3 * time.Second},
		{Key: "minute_id_have_noticed", Lines: []string{
			"Tau: Emil, are you missing a minute? Nearly said that our door cost somebody one.",
			"Emil: I don't think so. I remember every biscuit. What about you, Riva?",
			"Riva: No. I'd have noticed.",
		}},
		{Key: "minute_logbook", Lines: []string{"One thief found. He was very honest about it. Three minutes to fetch."}},
	}},
}

var (
	minuteArrival = Scene{Key: "still_thursday", Slides: []Slide{
		{Key: "minute_page_wont_come_off", Lines: []string{
			"Emil: The page won't come off. It's been Thursday for four days now.",
			"Tau: Maybe the calendar's stuck.",
			"Emil: I've looked outside, too. It's Thursday everywhere.",
		}},
		{Key: "minute_soup_for_two", Lines: []string{
			"Riva: It's Thursday, so it's soup for two.",
			"Tau: That's the fourth one this week.",
			"Riva: I'm not complaining.",
		}},
		{Key: "minute_now_listen", Lines: []string{"Miller: Eleven fifty-eight. Eleven fifty-nine. And now listen."}},
		{Key: "minute_the_wheel_stops", Stands: 3 * time.Second},
		{Key: "minute_never_got_to_twelve", Lines: []string{
			"Miller: There. The mill's turning again, and we never got to twelve. So it's Thursday tomorrow as well.",
			"Tau: How do you lose a minute?",
			"Miller: No idea. I once sold a Tuesday, but this one I never sold.",
		}},
		{Key: "minute_im_nearly", Lines: []string{
			"Nearly: You're nearly too late. That's my name, too. I'm Nearly.",
			"Riva: We're looking for a minute. It was the last one before midnight.",
			"Nearly: It went in there. I saw it go. Yesterday's behind this door, you know. All of it.",
		}},
		{Key: "minute_behind_the_scenery", Lines: []string{
			"Nearly: You'll come out behind the scenery. Stay at the back, and nobody will turn round.",
			"Nearly: I can hold the door open for you. I keep one minute each time, that's all.",
			"Tau: Whose minute?",
			"Nearly: Oh, one that nobody needs.",
		}},
		{Key: "minute_the_narrow_door", Button: "Go in"},
	}}
	minuteEnding = Scene{Key: "one_thief_found", Slides: []Slide{
		{Key: "minute_the_rain_barrel", Button: "Pour"},
		{Key: "minute_who_might_you_be", Lines: []string{"Auntie Once: How kind of you. And who might you be?"}},
		{Key: "minute_the_poor_bird", Lines: []string{"Auntie Once: Oh, that is his. The poor bird is still trying, then."}},
		{Key: "minute_only_borrowed", Lines: []string{
			"Riva: She guards them. It was you who took them.",
			"Nearly: But I told you that. I keep one minute each time somebody walks through.",
			"Tau: And Thursday's last one? The one before midnight?",
			"Nearly: I've got that as well. I've only borrowed it. You'll get it back as soon as I'm finished.",
			"Riva: Could we have it now, please?",
			"Nearly: It's right at the bottom, under all the others. If I pull it out now, everything falls down.",
			"Tau: What are you doing with them all?",
			"Nearly: It's a surprise.",
		}},
		{Key: "minute_three_good_ones", Stands: 3 * time.Second},
		{Key: "minute_thats_fair", Lines: []string{
			"Nearly: Oh dear. Those were three good ones. Somebody's going to miss those.",
			"Tau: We'll bring them back to their owners. And then you give Thursday back.",
			"Nearly: That's fair. All the others are useless, I promise. Nobody has ever come to ask for one.",
		}},
	}}
	minuteAfter = Scene{Key: "after_fourteen_more", Slides: []Slide{
		{Key: "minute_fourteen_more", Lines: []string{"Nearly: Fourteen more. And then somebody will have to listen."}},
	}}
)

// behinds is what lies behind some of the areas.
var behinds = []Hidden{
	{"basic", Scene{Key: "behind_basic", Slides: []Slide{{Key: "minute_back_meadow", Lines: []string{"Riva: I always came early, so that I'd get a good seat."}}}}},
	{"fire", Scene{Key: "behind_fire", Slides: []Slide{{Key: "minute_back_cinder", Lines: []string{"On the note: He eats the crust first."}}}}},
	{"ritual", Scene{Key: "behind_ritual", Slides: []Slide{{Key: "minute_back_graveyard", Lines: []string{"On the back: Please knock twice, I'm a deep sleeper."}}}}},
	{"frost", Scene{Key: "behind_frost", Slides: []Slide{{Key: "minute_back_lake", Lines: []string{"One of them isn't painted."}}}}},
	{"illusion", Scene{Key: "behind_illusion", Slides: []Slide{{Key: "minute_back_fair", Lines: []string{"On the back: You look fine. Go home."}}}}},
	{"clockwork", Scene{Key: "behind_clockwork", Slides: []Slide{{Key: "minute_back_tower", Lines: []string{"Somebody sat here for a very long time."}}}}},
}

// minuteWorld is all of the place.
var minuteWorld = World{
	ID: "backstage", Name: "Backstage", Areas: minuteAreas, Finale: minuteFinale, Spots: minuteSpots,
	After: "hob", Rank: 60, Arrival: minuteArrival, Ending: minuteEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: minuteTale, Aims: Aims{
		Fly: "Miller: Could you help me look for a minute?",
		Each: []string{
			"Find the door in the mill",
			"See what is behind the door",
		},
		Fight: "Get past the one who guards the minutes",
		Done:  "Bring back three lost minutes",
	}, Achievements: minuteAchievements,
}

var (
	minuteEvenings = []lineOfDay{
		{Key: "act50_four_thursdays_ago", World: "backstage", Lines: []string{
			"Tau: Tomorrow I'll cook something else.",
			"Riva: You said that four Thursdays ago.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["millworks"] > 0 && !p.beaten("goodevening") }},
		{Key: "act50_see_you_on_thursday", World: "backstage", Lines: []string{
			"Riva: Good night. See you on Thursday.",
			"Tau: I was really hoping for a Friday.",
		}, When: func(p *Profile) bool { return p.beaten("millworks") && !p.beaten("rushhour") }, Soon: true},
		{Key: "act50_so_lost_out_there", World: "backstage", Lines: []string{
			"Tau: He looked so lost out there on that meadow.",
			"Riva: You still do, every morning before breakfast. And then it works out.",
		}, When: since("backmeadow"), Soon: true},
		{Key: "act50_good_evening_tau", World: "backstage", Lines: []string{
			"Riva: The lady in the glass was happy to meet us, all four times.",
			"Tau: I'd like to be greeted like that every day.",
			"Riva: Good evening, Tau. I do not think we have met.",
		}, When: since("goodevening"), Soon: true},
	}
	minuteMornings = []lineOfDay{
		{Key: "morning_a_whole_extra_thursday", World: "backstage", Lines: []string{"Miller: I've baked you something. I had a whole extra Thursday for it."}, When: until("rushhour")},
	}
)

// minuteAct is all of it.
var minuteAct = Act{
	World: minuteWorld,
	Gems: []Gem{
		{Set: setByID("millworks"), Stone: "Bloodstone", Talk: "It's green, with a single orange spot.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("backmeadow"), Stone: "Hiddenite", Talk: "I spent the whole morning finding it.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"millworks":  "Miller: That bread's made with my flour. I'd know it anywhere.",
		"backmeadow": "Stagehand: Is that real bread, or is it painted?",
	},
	Rare:   []string{"millworks_turn", "backmeadow_sun"},
	Nights: minuteNights,
	Bosses: map[string]Master{
		"millworks":   {Moves: millstoneSkills, Trick: newMillstone},
		"backmeadow":  {Moves: theprompterSkills, Trick: newPrompter},
		"goodevening": {Moves: auntieSkills, Trick: newAuntie},
	},
	Finds:    minuteFinds,
	Visits:   minuteVisits,
	Voices:   []string{"Nearly", "Shopkeeper"},
	Outfits:  []outfit{{scene: minuteArrival.Key, figure: "hero_thursday"}, {scene: minuteArrival.Key, figure: "partner_thursday", hers: true}},
	Evenings: minuteEvenings,
	Mornings: minuteMornings,
	Gossip: []Hearsay{
		{"millworks", []string{"Smith: I promised you those boots for Friday. So the baby and I are taking our time."}},
		{"goodevening", []string{"Trader: Thursday's market day. I've had four market days this week, and I'm nearly rich."}},
		{"goodevening", []string{"Swimmer: My swimming lesson's on Friday! I've got my cap on already!"}},
		{"goodevening", []string{"Miller: I tried counting more slowly. It doesn't help, but I do sleep better."}},
	},
	Last:   addition{Scene: minuteAfter, In: minuteEnding.Key, Lead: "This was that night, behind a very small door."},
	Region: "Lost Minutes", Planet: Planet{Key: "backstage", Veil: "plain"},
	Guide: []lesser{
		{guideJump, jumpSeen, "haste"},
		{guideThinLine, jumpSeen, "follow"},
		{guideBackDoor, backSeen, "cooldown"},
	},
}
