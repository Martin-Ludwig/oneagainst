package core

import "time"

// All names, texts and numbers of the fifth act of the third saga: the yard in which the
// ships were made, and she who made them. The rules of its bosses are in yard.go.

const (
	patchWeak  = 33 // percent less damage while Old Clinker turns his smooth patch away
	patchRings = 3 * time.Second

	planHides = 0.5 // of the HP of the Blueprint: from then on it draws only the time

	lampStays = 6 * time.Second
	lampWarns = time.Second
	lampHaste = 20 // percent that whoever stands in the light is faster

	channelFollow = 50 // percent more of every follow-up between the glowing channels
	ladleFills    = 10 * time.Second
	ladleSpills   = 30 // HP
	ladleEasy     = 20 // the same on Easy
	ladleKeeps    = 33 // percent of her HP that nothing takes
	songLines     = 3

	pourRest = 6 * time.Second // of the data: a poured effect comes at most so often

	ringKey     = "clinker_rang"
	followedKey = "followed_up"
	inLightKey  = "hit_in_light"
	inTimeKey   = "song_in_time"

	textLouder      = "Old Clinker: Louder, please. I almost heard myself."
	textPageTwo     = "Blueprint: Page two is only for people I trust."
	textCountYou    = "Night Watch: Hold still, sorry, I may have to count you too."
	textMindFeet    = "Foundry Mother: Mind your feet, it's hot there."
	textHoldStill   = "Foundry Mother: Hold still, little one, it's quick."
	textKnowTheTune = "Riva: She's humming. I know that tune."
	textSpilled     = "Foundry Mother: Oh, I've spilled some. Stand still, dear, I'll fill it again."
)

// songOf is what each of the three pressed skills at the end adds.
var songOf = [songLines]string{
	"Tau hums what he heard every evening on board.",
	"The ship hums, and this time it is not the pipes.",
	"The white ship hums, and nobody told her to.",
}

// The screen with the mould.
const (
	guideMouldAfter = "seventh_model" // the scene that brings it

	TextMould         = "Mould"
	textPourFrom      = "What it leaves"
	textPourInto      = "Where it goes"
	textPour          = "Pour"
	textTakeItOut     = "Take it out"
	textChoose        = "Choose"
	textChooseFrom    = "Choose what to pour"
	textChooseInto    = "Choose what to pour it into"
	textPours         = "%s. %s"
	textPourRests     = " Once every %.0f seconds."
	TextLent          = "Its follow-up is in %s"
	textPoured        = "%s now goes with %s"
	textTookOut       = "Both skills are as before"
	textMouldEmpty    = "The mould is empty"
	textIsPoured      = "That's in the mould already"
	textNothingToPour = "None of your skills fits"
)

var guideMould = guideText{"mould", "Mould", "What one skill leaves behind can be poured into another skill. You can always take it back."}

// The skills of the bosses are plain, their rules make the difference.
var clinkerSkills = []*Skill{
	{ID: "clinker_thump", Name: "Thump", Slot: Auto, Color: "#8C7C78", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Thump", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "clinker_big_swing", Name: "Big Swing", Slot: Free, Color: "#F0C050", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Big Swing", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var blueprintSkills = []*Skill{
	{ID: "blueprint_fold", Name: "Fold", Slot: Auto, Color: "#5C9CE0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Fold", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "blueprint_full_scale", Name: "Full Scale", Slot: Free, Color: "#A8D0F8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Full Scale", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 23}}},
	}},
}

var watchSkills = []*Skill{
	{ID: "watch_swing_round", Name: "Swing Round", Slot: Auto, Color: "#7C94B8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Swing Round", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "watch_heavy_hook", Name: "Heavy Hook", Slot: Free, Color: "#FCE8B0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Heavy Hook", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var motherSkills = []*Skill{
	{ID: "mother_oven_gloves", Name: "Oven Gloves", Slot: Auto, Color: "#E8843C", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Oven Gloves", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "mother_big_ladle", Name: "Big Ladle", Slot: Free, Color: "#FFC060", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Big Ladle", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	slagBellows  = kindOf("fire", "bellows").strong(24)
	slagSlagback = kindOf("fire", "slagback").strong(24)
	patternOwl   = kindOf("shadow", "soot_owl").strong(26)
	patternSprig = kindOf("forest", "sprig").strong(26)
	coolingTongs = kindOf("slag", "tongs").strong(19)
	coolingWick  = kindOf("fire", "wick").strong(24)
	coolingHare  = kindOf("frost", "snowhare").strong(20)
)

// yardAreas are where nothing that went wrong was thrown away.
var yardAreas = []Area{
	{Set: setByID("slag"),
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Short Way", "Long Way"}, Line: "Smith: The short way's dirty. The long way's dirty and hot."},
		Supplies: 9, Stages: 10, Gold: 40, Guests: []EnemyKind{slagBellows, slagSlagback}, Words: []string{
			"Old Clinker: Friends, shovels, honoured gravel. We are gathered here today because I was meant to be a bell.",
			"Tau: You'd have made a lovely bell.",
			"Old Clinker: I came out as a lump. She put me here until she had time for me, and I've written a speech.",
			"Riva: We're looking for the ships that were made here. Do you know how many there were?",
			"Old Clinker: I know everything about them. I lay right beside them while they cooled.",
			"Old Clinker: But nobody has ever asked me anything, because I'm a lump. People listen to a bell.",
			"Old Clinker: So make me ring, just once, and loud enough for her to hear it. After that I'll tell you.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("Old Clinker")},
			{"ring", counted(ringKey, 3, "Make Old Clinker ring 3 times")},
			{"drifted", onlyRoad("Always take the Long Way")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("pattern"), After: "slag", Trick: newTracing,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Stairs", "Ladder"}, Line: "Riva: That ladder's missing half its rungs. I like it."},
		Supplies: 9, Stages: 10, Gold: 40, Guests: []EnemyKind{patternOwl, patternSprig}, Words: []string{
			"Blueprint: Stand back. Do not touch the edges, and please do not breathe on the ink.",
			"Tau: Sorry. Are you the plan of the ships?",
			"Blueprint: Every line of them is on me, every bolt and every spoon.",
			"Riva: She wants to melt them down. Is there anything on you that could stop her?",
			"Blueprint: There is a note in my margin, in her own writing. She has forgotten it.",
			"Riva: Then show it to her.",
			"Blueprint: She would have to unfold me, and she never folds me back the right way. I am staying as I am.",
			"Blueprint: Kindly leave by the door shown in figure two.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Blueprint")},
			{"follow", counted(followedKey, 20, "Use up 20 follow-ups")},
			{"noheal", winWithHeals(4)},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(70 * time.Second))},
		}},
	{Set: setByID("cooling"), After: "pattern",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Right Side", "Left Side"}, Line: "Night Watch: Sorry, it's dark on the left. I've only got one lamp."},
		Supplies: 9, Stages: 10, Gold: 40, Guests: []EnemyKind{coolingTongs, coolingWick, coolingHare}, Words: []string{
			"Night Watch: Oh, sorry, is that light in your eyes? I'm waiting for the ships to come home.",
			"Tau: Two of them are right outside.",
			"Night Watch: People tell me that every winter, and every winter it's a chimney.",
			"Riva: This time it's really them. Come to the gate and look, or lend us your lamp.",
			"Night Watch: And what if I leave my post, and they come round the other side, and it's dark?",
			"Night Watch: I promised Foundry Mother there'd be a light on. So I can't leave, and the lamp stays here.",
			"Tau: How long ago did you promise that?",
			"Night Watch: I don't know. I count to seven and start again. Please go, or I'll have to walk you out.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Night Watch")},
			{"light", counted(inLightKey, 8, "Land 8 costly hits in the light")},
			{"drifted", onlyRoad("Always take the Left Side")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

// bigFurnace is where she waits with the ladle.
var bigFurnace = Area{
	Set: &Set{
		ID: "furnace", Name: "The Big Ladle", Place: "The Big Furnace", Color: "#E8843C", Spark: "#FFE0A0",
		Boss: EnemyKind{ID: "mother_at_home", Name: "Foundry Mother", HP: 330, Power: 33, Pause: 450 * time.Millisecond},
	},
	After: "cooling", Stages: 1, Gold: 16, Duel: true, Won: "The ladle stays empty",
	Words: []string{
		"Foundry Mother: There you are, just in time. Wash your hands, then you can pass me the big ladle.",
		"Tau: Please don't do it. They'd forget everything.",
		"Foundry Mother: They'd forget everything that hurts, little one.",
		"Foundry Mother: One of them sat through 399 quarrels and couldn't open her mouth.",
		"Riva: I was in some of those quarrels. She got us out of the last one, and nobody told her to.",
		"Foundry Mother: She'd never have been in there if I'd taken my time. So I'll pour them again, and better.",
		"Ship: Tau, she has taken the lid off.",
		"Tau: There's nothing wrong with them. They've only been away for a long time.",
		"Foundry Mother: Then step aside and let me see for myself. You won't? Oh, you two, you'll get burnt.",
		"Riva: We're staying right here in front of them.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("Foundry Mother")},
		{"song", counted(inTimeKey, 1, "Finish the song before the ladle is full")},
		{"noheal", winWithHeals(2)},
		{"time", hard(winWithin(33 * time.Second))},
	},
}

var yardNights = map[string][]Night{
	"slag": {
		{
			Name:     "Offcut day",
			Foes:     []EnemyKind{kindOf("slag", "offcut"), kindOf("slag", "offcut"), kindOf("slag", "tongs"), slagSlagback},
			Champion: kindOf("slag", "offcut").as("Biggest Offcut", 135, "basic_jab", "slag_offcut", "basic_kick"),
		},
		{
			Name:     "Full blast",
			Foes:     []EnemyKind{slagBellows, slagBellows, slagSlagback, kindOf("slag", "offcut")},
			Champion: slagBellows.as("Loudest Bellows", 145, "slag_ladle", "slag_crust", "basic_heavy"),
		},
	},
	"pattern": {
		{
			Name:     "Riding lesson",
			Foes:     []EnemyKind{kindOf("pattern", "sawhorse"), kindOf("pattern", "sawhorse"), patternSprig, kindOf("pattern", "knothole")},
			Champion: kindOf("pattern", "sawhorse").as("Fastest Sawhorse", 145, "pattern_plane", "pattern_horse", "basic_kick"),
		},
		{
			Name:     "Dusty corners",
			Foes:     []EnemyKind{kindOf("pattern", "knothole"), kindOf("pattern", "knothole"), patternOwl, kindOf("pattern", "sawhorse")},
			Champion: kindOf("pattern", "knothole").as("Oldest Knothole", 130, "basic_jab", "pattern_glue", "basic_guard"),
		},
	},
	"cooling": {
		{
			Name:     "Sand delivery",
			Foes:     []EnemyKind{kindOf("cooling", "sandbag"), kindOf("cooling", "sandbag"), coolingTongs, coolingHare},
			Champion: kindOf("cooling", "sandbag").as("Heaviest Sandbag", 155, "basic_blade", "cooling_sandbag", "basic_guard"),
		},
		{
			Name:     "Night shift",
			Foes:     []EnemyKind{coolingWick, coolingWick, coolingHare, kindOf("cooling", "sandbag")},
			Champion: coolingWick.as("Brightest Wick", 135, "basic_jab", "cooling_lamp", "basic_heavy"),
		},
	},
}

// yardTale holds nothing up.
var yardTale = Tale{
	{"wrong_pieces", TextSmith, "Could you bring me the pieces that went wrong? I know what they were for.", beatFoes(20, "slag"), Reward{Gold: 560, Supplies: 6},
		[]string{"Smith: I threw some of these away myself. The baby would've liked them."},
		[]string{"Smith: This one was going to be a spoon. It only needed a bit more time."}},
	{"real_horse", "Sawhorse", "Can you show me how a real horse would fight?", landCostly(40, "pattern"), Reward{Gold: 580, Supplies: 6},
		[]string{"Sawhorse: I've got the legs for it. I just don't know what to do with them."},
		[]string{"Sawhorse: I galloped today, all the way to that wall."}},
	{"stay_awake", "Night Watch", "Would you stay awake with me for a while?", winFights(15, "cooling"), Reward{Gold: 600, Supplies: 6},
		[]string{"Night Watch: It's easier when somebody else is counting, too."},
		[]string{"Night Watch: I closed one eye today, and when I opened it, you were still here."}},
}

// yardSpots lie in a ring round the furnace.
var yardSpots = []Spot{
	{Key: "yardship", Name: "Tiebreaker", At: Point{60, 320}},
	{Key: "yardgate", Name: "The Gate", At: Point{80, 248}, Host: true, Lines: []string{"Smith: Come in. The door still sticks, you have to push it with your hip."}, News: []Hearsay{
		{"slag", []string{"Smith: He rang. I dropped my cup, I was so pleased for him."}},
		{"cooling", []string{"Night Watch: Two of them are here, so there are five to go."}},
		{"furnace", []string{"Foundry Mother: There's more in the pot, and you're both too thin."}},
	}},
	{Key: "spoons", Name: "Bucket", At: Point{112, 208}, Stop: &Stop{
		Before: "slag", At: Point{216, 216}, Touch: Point{220, 220}, Gold: 150,
		Hint:  "A bucket of bent spoons",
		Text:  "The label says: Not wrong, only early.",
		Later: "One spoon is missing, and Emil is humming.", When: wentTo("slag"),
	}},
	{Key: "slag", From: "yardgate", At: Point{148, 176}, Way: []Point{{112, 208}}},
	{Key: "pattern", From: "slag", At: Point{320, 96}, Way: []Point{{216, 124}}},
	{Key: "door_mould", Name: "Mould", At: Point{436, 116}, Stop: &Stop{
		Before: "cooling", At: Point{400, 112}, Touch: Point{404, 112}, Supplies: 5,
		Hint:  "A mould for a very small door",
		Text:  "It is exactly as high as a Hopper.",
		Later: "Somebody has put a doormat in front of it.", When: wentTo("pattern"),
	}},
	{Key: "cooling", From: "pattern", At: Point{512, 184}, Way: []Point{{436, 116}}},
	{Key: "hollows", Name: "Sand", At: Point{412, 288}, Stop: &Stop{
		Before: "furnace", At: Point{324, 338}, Touch: Point{324, 338}, Supplies: 5,
		Hint:  "Seven hollows in the sand",
		Text:  "They are raked every evening.",
		Later: "Two of them are warm.", When: since("furnace"),
	}},
	{Key: "furnace", At: Point{328, 244}, Way: []Point{{492, 264}, {412, 288}}},
}

var yardAchievements = []Achievement{
	{Key: "foes", Name: "Family Business", Text: "Meet 250 foes in the Casting Yard", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Clean Cast", Text: "Finish 300 moves perfectly in the Casting Yard", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Still Warm", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Solid Work", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Every Mould Filled", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Rings True", Text: "Finish every challenge of this world", count: challengesDone},
}

var yardFinds = []Part{
	{Key: "clay_ship", Area: "slag", Name: "Clay ship", Clue: "It is one of seven, and it fits into a hand.",
		Lines: []string{
			"Old Clinker: That was me. Did you hear that? That was me.",
			"Tau: I think they heard you in Highbough.",
			"Old Clinker: There were seven of them. Look, she made these little ones first, out of clay.",
		}},
	{Key: "margin_note", Area: "pattern", Name: "Margin note", Clue: "On the plan: Table in the middle, for talking.",
		Lines: []string{"Blueprint: All right, unfold me. The left side first, please. The note is there."}},
	{Key: "night_list", Area: "cooling", Name: "Night list", Clue: "Six numbers, and four of them still say: not yet.",
		Lines: []string{
			"Night Watch: One. Two.",
			"Night Watch: I've never got to two before. There was never anything standing there.",
		}},
}

// yardVisits come after the finds. The first one brings the mould.
var yardVisits = []Scene{
	{Key: guideMouldAfter, After: "slag", Slides: []Slide{
		{Key: "yard_seven_models", Button: "Turn it around"},
		{Key: "yard_empty_string", Lines: []string{
			"Riva: Six of them have a name on a string. This one only has the string.",
			"Tau: Perhaps the label fell off.",
			"Riva: There was never a knot in it. Nobody gave this one a name.",
		}},
		{Key: "yard_mould", Lines: []string{"Smith: I've brought you a mould. You can pour what one skill leaves behind into another one."}},
	}},
	{Key: "table_first", After: "pattern", Slides: []Slide{
		{Key: "yard_table_first", Lines: []string{
			"Tau: So the table came first.",
			"Riva: And then she built a ship around it, so that people would sit down and talk.",
			"Tau: On ours nobody did, for 399 cases.",
			"Riva: They do now. It won't stop.",
		}},
	}},
	{Key: "no_number", After: "cooling", Slides: []Slide{
		{Key: "yard_no_number", Lines: []string{
			"Tau: You count to seven, but there are only six numbers here. What about the seventh ship?",
			"Night Watch: Nobody ever gave me a number for that one.",
		}},
	}},
}

var (
	yardArrival = Scene{Key: "casting_yard", Slides: []Slide{
		{Key: "yard_hums", Stands: 2 * time.Second},
		{Key: "yard_square_one", Lines: []string{
			"Foundry Mother: You've grown, little square one.",
			"Ship: I do not know you. I am sure I do not.",
			"Foundry Mother: No, you wouldn't. You were still glowing.",
		}},
		{Key: "yard_hand_in_dent", Stands: 2 * time.Second},
		{Key: "yard_your_mother", Lines: []string{
			"Tau: Is she your mother?",
			"Ship: I thought I came from a catalogue. There was a page number and everything.",
			"Riva: And the dent?",
			"Foundry Mother: That's from carrying her. She was still soft, and I'd burnt my other hand.",
		}},
		{Key: "yard_rivets", Lines: []string{
			"Smith: I put in the rivets. I should've told you that a long time ago.",
			"Riva: How many ships did you two make?",
			"Smith: Seven. She sang to them while they cooled. Not one of them ever wrote.",
		}},
		{Key: "yard_not_a_word", Lines: []string{
			"Foundry Mother: Tell me, little one, are you happy out there?",
			"Ship: For 399 cases I did not say a word.",
			"Foundry Mother: Not a word?",
			"Ship: I thought it was not my place. I was wrong.",
		}},
		{Key: "yard_pour_again", Lines: []string{
			"Foundry Mother: And the white one can't say no to anybody.",
			"Foundry Mother: One can't speak up, and the other can't disagree. I must have hurried.",
			"Foundry Mother: Then I'll melt you both down and pour you again. This time I'll do it properly.",
			"Ship: I would rather stay as I am, if that is all right.",
			"Foundry Mother: You won't remember a thing, dear. That's the nice part.",
		}},
		{Key: "yard_apron_on", Lines: []string{
			"Riva: She's heating the big furnace.",
			"Tau: She isn't even angry. She's put her apron on.",
			"Riva: That's what worries me.",
			"Riva: Let's find out how she made them. There must be something here that changes her mind.",
		}},
	}}
	yardMeeting = Scene{Key: "two_hollows", Slides: []Slide{
		{Key: "yard_in_the_hollows", Lines: []string{
			"Agreeable: She called me, so of course I came.",
			"Ship: You could have said no.",
			"Agreeable: Could I?",
		}},
	}}
	yardEnding = Scene{Key: "her_song", Slides: []Slide{
		{Key: "yard_both_hum", Lines: []string{"Foundry Mother: You remember my song. You've both kept it, all this time."}},
		{Key: "yard_not_crooked", Lines: []string{
			"Foundry Mother: I sang it so you wouldn't warp. Metal goes crooked when you leave it alone while it cools.",
			"Foundry Mother: And you didn't. There's nothing crooked about either of you. You were only far away.",
			"Smith: I told you so. They're good rivets.",
		}},
		{Key: "yard_small_plates", Lines: []string{
			"Foundry Mother: Are you eating enough, both of you?",
			"Tau: Yes.",
			"Riva: He's eating enough for both of us.",
			"Foundry Mother: Then I'll pack some more.",
		}},
		{Key: "yard_a_song", Lines: []string{"Ship: So that was a song. I always said it was the pipes."}},
		{Key: "yard_was_i_wrong", Lines: []string{
			"Agreeable: Was I wrong?",
			"Foundry Mother: Yes, dear, quite often. Come home anyway, whenever you like.",
		}},
		{Key: "yard_flies_off", Lines: []string{
			"Riva: She didn't say \"You are right\" this time.",
			"Tau: She didn't say anything. I think that's new for her.",
		}},
		{Key: "yard_light_on", Lines: []string{"Night Watch: I'll leave the light on for the others."}},
		{Key: "yard_logbook", Lines: []string{"Two ships, one mother.", "Nobody was poured again."}},
	}}
	afterYard = Scene{Key: "after_corrected", Slides: []Slide{
		{Key: "yard_corrected", Lines: []string{
			"Agreeable: I wrote to my other sister and asked if I was wrong.",
			"Agreeable: She has sent it back, corrected.",
		}},
	}}
)

// castingYard is the whole world.
var castingYard = World{
	ID: "yard", Name: "The Casting Yard", Areas: yardAreas, Finale: bigFurnace, Spots: yardSpots,
	After: "gangway", Rank: 28, Arrival: yardArrival, Meeting: yardMeeting, Ending: yardEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: yardTale, Aims: Aims{
		Fly:   "Who has hands as big as this dent?",
		Each:  []string{"Ask about the ships that were made here", "Find the plan of the ships", "Find the place where they landed"},
		Fight: "Stop the big ladle",
		Done:  "Two of seven have been home",
	}, Achievements: yardAchievements,
}

var (
	yardEvenings = []lineOfDay{
		{Key: "act20_counted", World: "yard", Lines: []string{"Night Watch: You two came home tonight. I wrote it down."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("furnace") }},
		{Key: "act20_like_her", World: "yard", Lines: []string{
			"Ship: Do I look like her?",
			"Emil: You both creak when you're thinking.",
		}, Soon: true},
		{Key: "act20_rivets", World: "yard", Lines: []string{
			"Riva: I've tightened every rivet on this ship.",
			"Smith: I can tell which ones. They sit crooked.",
		}, When: until("furnace")},
		{Key: "act20_who_taught", World: "yard", Lines: []string{
			"Tau: You once said that somebody taught you that song.",
			"Ship: I did. It never occurred to me to ask who.",
		}, When: until("furnace")},
		{Key: "act20_too_thin", World: "yard", Lines: []string{
			"Ship: She said that I am too thin.",
			"Riva: You're made of iron.",
			"Ship: She meant the iron.",
		}, When: since("furnace")},
	}
	yardMornings = []lineOfDay{
		{Key: "morning_packed_more", World: "yard", Lines: []string{"Foundry Mother: I've packed you some food, and then some more."}, When: since("furnace")},
		{Key: "morning_rivets", World: "yard", Lines: []string{"Smith: Take these rivets. The baby's only chewed on one of them."}},
	}
)

// yardAct is all of it.
var yardAct = Act{
	World: castingYard,
	Gems: []Gem{
		{Set: setByID("slag"), Stone: "Obsidian", Talk: "It turned into glass because it was in a hurry.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("pattern"), Stone: "Petrified Wood", Talk: "This used to be a tree. I charge by the year.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("cooling"), Stone: "Hematite", Talk: "It looks grey and writes in red, like my bills.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"slag":    "It was the only thing in the whole heap with a lid.",
		"pattern": "I found a mould for a tin, and the tin was still in it.",
		"cooling": "The crane held it up to the light for me.",
	},
	Rare:   []string{"slag_toll", "pattern_plan", "cooling_song"},
	Nights: yardNights,
	Bosses: map[string]Master{
		"slag":    {Moves: clinkerSkills, Trick: newPatch},
		"pattern": {Moves: blueprintSkills, Trick: newPlan},
		"cooling": {Moves: watchSkills, Trick: newLamp},
		"furnace": {Moves: motherSkills, Trick: newLadle},
	},
	Finds:     yardFinds,
	Visits:    yardVisits,
	Voices:    []string{"Old Clinker", "Blueprint", "Night Watch", "Sawhorse"},
	Evenings:  yardEvenings,
	Mornings:  yardMornings,
	Outfits:   []outfit{{scene: yardEnding.Key, figure: "hero_apron"}},
	Souvenirs: []Souvenir{{"bent_spoon", yardEnding.Key, "", ""}},
	Gossip: []Hearsay{
		{"slag", []string{"Miller: I heard a bell this morning, and we don't have one."}},
		{"pattern", []string{"Smith: I left the works years ago, and Foundry Mother's still got my hammer on its hook."}},
		{"furnace", []string{"Trader: Foundry Mother paid with a spoon as long as my shop. I had to give change in ladles."}},
	},
	Last:   addition{Scene: afterYard, In: yardEnding.Key, Lead: "This was that night, somewhere between the stars."},
	Region: "Quiet Stars", Planet: Planet{Key: "yard", Veil: "moon"},
	Guide: []lesser{{guideMould, guideMouldAfter, "onward"}},
}
