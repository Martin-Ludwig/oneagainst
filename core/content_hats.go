package core

import "time"

// All names, texts and numbers of the first act of the fourth saga: a mountain that takes
// every noise for a cry for help. The rules are in hats.go.

const (
	SnowSteps = 5                       // costly moves of either side until it falls
	snowHits  = 25                      // damage to a foe
	snowStops = 1500 * time.Millisecond // so long the bar of the heroes stands
	KnotTurns = 3                       // changes between Tau and Riva until the knot is tight
	knotDoes  = 100                     // percent more damage of the shared move

	earsEvery   = 9 * time.Second // the Rescuer listens
	EarsStay    = 3 * time.Second
	DogProtects = 2 * time.Second

	hidesEvery = 8 * time.Second // the Sentry goes into the snow
	HidesFor   = 3 * time.Second
	ComesOut   = 2 * time.Second
	comesTakes = 25 // percent more damage

	quiltEvery = 12 * time.Second // below two thirds
	QuiltStays = 8 * time.Second
	quiltSlows = 20               // percent, only moves of Tau
	quiltKeeps = 20               // percent less damage for both
	LatchWalks = 20 * time.Second // below a third
	latchWaits = 5 * time.Second

	fellKey  = "snow_on_foe"
	knotKey  = "moved_together"
	dryKey   = "won_without_snow"
	snowSeen = "snow_seen" // opens the page of the guide
	knotSeen = "knot_seen"

	textLoudLast  = "Riva: The snow always falls on whoever made the last noise."
	textNotMe     = "Tau: That wasn't me, it was the mountain."
	textPull      = "Riva: Pull when I do."
	textNotSaved  = "The Rescuer: Hold still, I haven't saved you yet."
	textSheep     = "The Sentry: Watch out for sun, spoons and very sudden sheep."
	textThickest  = "Aunt Winter: Take this quilt, dear. It is my thickest one."
	textPullOff   = "Riva: I'll pull the quilt off you. Just keep fighting."
	textFirstShut = "Colonel Latch: The first hut is shut, and the second one is nearly shut."
	textTheSnow   = "Tau: Riva, the snow."
	textThirdShut = "Colonel Latch: The third hut is locked. Only the key is still in it."
)

var guideSnow = guideText{"snow", "Snow", "Every skill that costs energy moves the snow. When it falls, it hits whoever was loud last. A perfect finish makes no noise."}

var guideKnot = guideText{"knot", "The Knot", "Switch between Tau's and Riva's skills. After three switches, both strike together with the next strong skill."}

// The skills of the bosses are plain, their rules make the difference.
var rescuerSkills = []*Skill{
	jab("rescuer_pat_pat", "Pat Pat", "#C89058", "#FFF8E8", 900, 9),
	swing("rescuer_big_rescue", "Big Rescue", "#FFFFFF", "#FFFFFF", 1800, 22),
}

var sentrySkills = []*Skill{
	jab("sentry_pebble_toss", "Pebble Toss", "#A08860", "#FFF8E8", 900, 9),
	swing("sentry_loud_whistle", "Loud Whistle", "#F0D070", "#FFFFFF", 1700, 22),
}

var bigLetterboxSkills = []*Skill{
	jab("letterbox_flap", "Flap", "#E8C048", "#FFF8E8", 900, 9),
	swing("letterbox_full_load", "Full Load", "#F8F0E0", "#FFFFFF", 1800, 22),
}

var auntWinterSkills = []*Skill{
	jab("winter_tuck_in", "Tuck In", "#C8D8F0", "#FFF8E8", 900, 9),
	swing("winter_thick_quilt", "Thick Quilt", "#FFFFFF", "#FFFFFF", 1800, 22),
}

// Those who were here before as well, each as strong as it fits the place.
var (
	slopeHare      = kindOf("frost", "snowhare").strong(16)
	slopePenguin   = kindOf("frost", "penguin").strong(16)
	gondolaIcicle  = kindOf("slope", "icicle").strong(18)
	gondolaFisher  = kindOf("frost", "ice_fisher").strong(18)
	gondolaTickets = kindOf("illusion", "ticket_man").strong(18)
	hutsGlobe      = kindOf("slope", "snow_globe").strong(18)
	hutsLetterbox  = kindOf("doors", "letterbox").strong(18)
	hutsSailor     = kindOf("frost", "frozen_sailor").strong(18)
)

// hatsCableOpening comes before the first trip there.
var hatsCableOpening = Scene{Key: "tie_the_knot", Slides: []Slide{
	{Key: "hats_tie_the_knot", Button: "Tie the knot", Lines: []string{
		"Riva: Give me the end of your scarf. I'm tying it to my cape.",
		"Tau: So that nobody falls?",
		"Riva: So that nobody falls on their own.",
	}},
}}

var hatsAreas = []Area{
	{Set: setByID("slope"), Trick: newSnow,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Lower Path", "Upper Path"}, Line: "Bell Ringer: Take the lower path, please. On the upper one the snow comes down easily."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{slopeHare, slopePenguin}, Words: []string{
			"The Rescuer: There you are! No. Quietly. There you are. Don't worry, I'll dig you out in a moment.",
			"Tau: Thank you, but we're only following these tracks.",
			"The Rescuer: They all say that. The man with the green hat said it, too.",
			"Riva: Where is he now?",
			"The Rescuer: He kept getting up and walking off. I've dug him out four times.",
			"Riva: Did you bury him first?",
			"The Rescuer: How else would I dig him out? Now lie down, please. You look cold, and I'm a professional.",
			"Tau: Thank you, but we'd rather go on.",
			"The Rescuer: You're confused, poor thing. That's the first sign that you're freezing.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Rescuer")},
			{"snow", counted(fellKey, 12, "Drop the snow on 12 foes")},
			{"drifted", onlyRoad("Always take the Upper Path")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("cable"), Opening: hatsCableOpening, After: "slope", Trick: newSnow, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"First Cabin", "Tilted Cabin"}, Line: "Ticket Man: Both cabins go up. That one goes up sideways."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{gondolaIcicle, gondolaFisher, gondolaTickets}, Words: []string{
			"The Sentry: Stop. This gondola isn't safe. There's ice, there's wind, there are wolves, and very steep cheese.",
			"Tau: How can cheese be steep?",
			"The Sentry: You haven't seen it. I have.",
			"Riva: We're looking for somebody with a post hat. Did he come through here yesterday?",
			"The Sentry: I warned him, but he rode anyway and even waved. I was so worried that I couldn't sleep.",
			"Riva: Tau, you're holding my sleeve.",
			"Tau: Only in case you fall.",
			"The Sentry: See? Nobody rides any further today. I'm not lying awake because of you two as well.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Sentry")},
			{"knot", counted(knotKey, 15, "Land 15 moves together")},
			{"noheal", winWithHeals(4)},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(70 * time.Second))},
		}},
	{Set: setByID("huts"), After: "cable", Trick: newSnow, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"His Tracks", "Deep Drift"}, Line: "Riva: His tracks go round the snowdrift. We could go straight through it."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{hutsGlobe, hutsLetterbox, hutsSailor}, Words: []string{
			"Letterbox: He's out. I'm guarding this door until he's back.",
			"Tau: We only want to see who lives here.",
			"Letterbox: Then write him a letter, like everybody else.",
			"Riva: Does he get many?",
			"Letterbox: None. That's why I guard it so well. You'd have to knock me over to get in.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("Big Letterbox")},
			{"hidden", counted(dryKey, 10, "Win 10 fights without snow on your head")},
			{"drifted", onlyRoad("Always take the Deep Drift")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

var hatsFinale = Area{
	Set: &Set{
		ID: "ridge", Name: "Draught Excluder", Place: "The Ridge", Color: "#A8C0E8", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "aunt_winter", Name: "Aunt Winter", HP: 350, Power: 36, Pause: 450 * time.Millisecond},
	},
	After: "huts", Stages: 1, Gold: 18, Duel: true, Trick: newSnow, Also: []func() Trick{newKnot},
	Words: []string{
		"Aunt Winter: There is a man out there in the snow without a hat. I cannot allow that.",
		"Tau: I think he wants to be out there.",
		"Aunt Winter: Nobody wants to be cold, dear. People only say so because they do not want to be any trouble.",
		"Riva: Did you ask him?",
		"Aunt Winter: I was too slow for somebody once. Now I shut the door first and ask later.",
		"Aunt Winter: I will shut these three huts, and then he has to come home with me.",
		"Riva: He's got nowhere else to go. You'll have to fight us first.",
		"Aunt Winter: You are shivering, both of you. Come here, let me tuck you in as well.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Aunt Winter")},
		{"noheal", winWithHeals(2)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(32 * time.Second))},
	},
}

var hatsNights = map[string][]Night{
	"slope": {
		{
			Name:     "Shaken up",
			Foes:     []EnemyKind{kindOf("slope", "snow_globe"), kindOf("slope", "snow_globe"), kindOf("slope", "icicle"), slopePenguin},
			Champion: kindOf("slope", "snow_globe").as("Fullest Globe", 145, "basic_blade", "slope_shake", "basic_heavy"),
		},
		{
			Name:     "Cold noses",
			Foes:     []EnemyKind{slopeHare, slopePenguin, slopeHare, kindOf("slope", "snow_globe")},
			Champion: slopeHare.as("Quietest Hare", 135, "basic_jab", "slope_breath", "basic_kick"),
		},
	},
	"cable": {
		{
			Name:     "Rush hour",
			Foes:     []EnemyKind{kindOf("cable", "hole_punch"), kindOf("cable", "hole_punch"), gondolaTickets, gondolaIcicle},
			Champion: kindOf("cable", "hole_punch").as("Hungriest Punch", 150, "basic_jab", "cable_card", "basic_heavy"),
		},
		{
			Name:     "Night fishing",
			Foes:     []EnemyKind{gondolaFisher, gondolaFisher, gondolaIcicle, kindOf("cable", "hole_punch")},
			Champion: gondolaFisher.as("Most Patient Fisher", 155, "basic_blade", "cable_cabin", "basic_guard"),
		},
	},
	"huts": {
		{
			Name:     "Shoes off",
			Foes:     []EnemyKind{kindOf("huts", "boot_rack"), kindOf("huts", "boot_rack"), hutsGlobe, hutsSailor},
			Champion: kindOf("huts", "boot_rack").as("Tidiest Rack", 155, "basic_blade", "huts_boots", "basic_guard"),
		},
		{
			Name:     "Mail day",
			Foes:     []EnemyKind{hutsLetterbox, hutsLetterbox, hutsSailor, kindOf("huts", "boot_rack")},
			Champion: hutsLetterbox.as("Heaviest Letterbox", 155, "basic_blade", "huts_slide", "basic_guard"),
		},
	},
}

// hatsTale holds nothing up.
var hatsTale = Tale{
	{"make_noise", "Bell Ringer", "Could you make some noise? Just let the snow land on somebody else.", countUp(fellKey, 6, "slope", "Drop the snow on 6 foes", "foes"), Reward{Gold: 640, Supplies: 6},
		[]string{"Bell Ringer: I ring bells for a living, but I've had socks on them for a year. I miss the ringing."},
		[]string{"Bell Ringer: That was wonderful. The socks stay on, but now I know what I'm covering up."}},
	{"ride_along", "Gondola", "Could you ride along for a while? I'm empty most of the time.", winFights(15, "cable"), Reward{Gold: 660, Supplies: 6},
		[]string{"Gondola: People only get in when somebody's winning. Nobody rides a gondola where nothing happens."},
		[]string{"Gondola: You waved when you got out. Only one other person ever waves."}},
	{"up_there", "Emil", "Could you find out who's still up there? I'm making a list for the soup.", beatFoes(20, "huts"), Reward{Gold: 680, Supplies: 6},
		[]string{"Emil: I can't count them while they're fighting you. Would you make them sit down for a moment?"},
		[]string{"Emil: There are eleven of them, and they're all fine. One asked for a second helping."}},
}

var hatsSpots = []Spot{
	{Key: "hushship", Name: "Tiebreaker", At: Point{56, 336}},
	{Key: "bells", Name: "The Bells", At: Point{148, 344}, Host: true, Lines: []string{"Bell Ringer: Please whisper. I've got the kettle on, but I took the whistle off."}, News: []Hearsay{
		{"slope", []string{"Bell Ringer: The dog dug me out twice this morning, and I was indoors."}},
		{"ridge", []string{"Bell Ringer: It's never been this quiet up here. I thought I'd like it more."}},
	}},
	{Key: "bell_sock", Name: "Bell", At: Point{228, 312}, Stop: &Stop{
		Before: "slope", At: Point{228, 292}, Touch: Point{228, 276}, Gold: 150,
		Hint:  "A bell wears a sock",
		Text:  "It rings, but with the sock it sounds like a cough.",
		Later: "All the bells wear socks now, and one sock has stripes.", When: wentTo("slope"),
	}},
	{Key: "slope", From: "bells", At: Point{316, 332}, Way: []Point{{228, 312}}},
	{Key: "two_dents", Name: "Seat", At: Point{404, 304}, Stop: &Stop{
		Before: "cable", At: Point{404, 324}, Touch: Point{412, 340}, Supplies: 5,
		Hint:  "A seat with two dents",
		Text:  "One dent is from him, and one is from his rucksack.",
		Later: "There is a hat missing in the second hut.", When: since("cable"),
	}},
	{Key: "cable", From: "slope", At: Point{492, 244}, Way: []Point{{404, 304}}},
	{Key: "three_hooks", Name: "Hooks", At: Point{428, 172}, Stop: &Stop{
		Before: "huts", At: Point{436, 152}, Touch: Point{444, 140}, Supplies: 5,
		Hint:  "A wall with three hooks",
		Text:  "The paint is only worn under one of the hooks.",
		Later: "Somebody has swept the floor.", When: since("ridge"),
	}},
	{Key: "huts", From: "cable", At: Point{340, 200}, Way: []Point{{428, 172}}},
	{Key: "telescope", Name: "Telescope", At: Point{268, 148}, Stop: &Stop{
		Before: "ridge", At: Point{272, 128}, Touch: Point{276, 116}, Gold: 150,
		Hint: "A telescope that somebody uses a lot",
		Text: "You can see every place you know from here, and there is a light on in each of them.",
	}},
	{Key: "ridge", At: Point{180, 112}, Way: []Point{{268, 148}}},
}

var hatsAchievements = []Achievement{
	{Key: "foes", Name: "Snowed Under", Text: "Meet 250 foes on Hush Mountain", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Not a Sound", Text: "Finish 300 moves perfectly on Hush Mountain", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Cold Feet", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Local Guide", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Packed for Everything", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Summit", Text: "Finish every challenge of this world", count: challengesDone},
}

var hatsFinds = []Part{
	{Key: "first_hut", Area: "slope", Name: "First hut", Clue: "There is one hook, one chair, and a tin that is ready to go.",
		Lines: []string{"The Rescuer: You can both still walk. Nobody ever lets me finish. The hut is just past the bells."}},
	{Key: "second_hut", Area: "cable", Name: "Second hut", Clue: "It has the same chair as the first one, and the same tin.",
		Lines: []string{
			"The Sentry: You fell over eleven times and you're fine. Maybe I should ride the gondola myself one day.",
			"The Sentry: He got off at the second hut.",
		}},
	{Key: "third_hut", Area: "huts", Name: "Third hut", Clue: "It has one hook, one stool, and a long list on the wall.",
		Lines: []string{"Emil: There are three hats, but only one pair of boots. I've counted twice."}},
}

var hatsVisits = []Scene{
	{Key: "first_hut_seen", After: "slope", Slides: []Slide{
		{Key: "hats_first_hut", Lines: []string{"Riva: He sleeps here, but he doesn't live here. There isn't a single thing he'd miss."}},
	}},
	{Key: "second_hut_seen", After: "cable", Slides: []Slide{
		{Key: "hats_same_boots", Lines: []string{
			"Riva: Look at these boots. The left one's got a hole in it, just like the ones in the first hut.",
			"Tau: Do they share their boots?",
		}},
	}},
	{Key: "one_stool", After: "huts", Slides: []Slide{
		{Key: "hats_warm_stool", Lines: []string{"Riva: The stool's still warm."}},
		{Key: "hats_the_list", Lines: []string{
			"Tau: It's a list of everybody he visits, and what they like to eat. He's written down my soup.",
			"Riva: It's one man, Tau. It was always the same one, and he knows all of us.",
			"Tau: And we never even noticed that it was the same person.",
		}},
	}},
}

var (
	hatsArrival = Scene{Key: "three_hats", Slides: []Slide{
		{Key: "hats_three", Button: "Go on", Looks: []Look{{"Green hat", "Riva: There's a feather on it. That's the scout from Mosswood."}, {"Post hat", "Tau: This one carried our parcels through half the sky."}, {"Woolly hat", "Riva holds this hat a little longer than the other two."}}},
		{Key: "hats_on_the_table", Lines: []string{
			"Emil: These hats belong to the people who bring us the tins. They're folded, so they weren't in a hurry.",
			"Riva: They took a rucksack and a thermos. I don't think they're coming back tomorrow.",
		}},
		{Key: "hats_three_tracks", Lines: []string{
			"Ship: The tracks start here, and then they go three different ways.",
			"Tau: Those three scouts came by every morning, and we never even asked them in.",
			"Tau: Let's go and get them. We've got enough chairs.",
		}},
		{Key: "hats_hooks", Lines: []string{
			"Riva: Maybe they want to be left alone for a while.",
			"Tau: In this weather? Nobody wants that.",
		}},
		{Key: "hats_mountain", Lines: []string{
			"Bell Ringer: Please whisper. The mountain can hear you, and it thinks every noise is somebody calling for help.",
			"Tau: What does it do when it hears one?",
			"Bell Ringer: It comes down to look, with all its snow.",
		}},
		{Key: "hats_buried_bell", Lines: []string{
			"Bell Ringer: So we all keep quiet up here, and we stop anybody who doesn't. Did you want to go up?",
			"Riva: We're looking for three scouts. We'll try to be quiet.",
			"Bell Ringer: The last people who tried were very nice as well.",
		}},
	}}
	hatsMeeting = Scene{Key: "we_brought_the_table", Slides: []Slide{
		{Key: "hats_on_the_ridge", Lines: []string{"Tau: There he is. He's been cold the whole time, and we've got a stove."}},
		{Key: "hats_table_on_skis", Button: "Call him", Lines: []string{
			"Riva: Maybe only the two of us should go. He might not like a crowd.",
			"Tau: He's visited every one of us. I want him to see that we've all come.",
		}},
		{Key: "hats_trumpet", Lines: []string{"Tau: We brought the table!"}},
		{Key: "hats_white", Stands: 2 * time.Second},
		{Key: "hats_lanterns", Stands: 2 * time.Second},
		{Key: "hats_in_the_hatch", Lines: []string{"Aunt Winter: Thank you, dears. I have looked for him for years, and you have shown me where he sleeps."}},
		{Key: "hats_black_tip", Lines: []string{"Colonel Latch: Three huts, madam. All of them locked. Well, nearly."}},
	}}
	hatsEnding = Scene{Key: "he_walked_on", Slides: []Slide{
		{Key: "hats_shaken_off", Lines: []string{
			"Aunt Winter: What a lovely evening. Do wrap up warm on the way home.",
			"Aunt Winter: I am still following his tracks, and I can walk faster than the night.",
		}},
		{Key: "hats_two_rattles", Stands: 2 * time.Second},
		{Key: "hats_dark_lighthouse", Lines: []string{
			"Emil: That was the lighthouse in Drydock.",
			"Riva: So now she's shutting up whole towns.",
		}},
		{Key: "hats_at_the_telescope", Lines: []string{
			"Tau: I only wanted him to have some soup.",
			"Riva: The snow isn't why he left.",
			"Tau: Then why did he?",
		}},
		{Key: "hats_piece_of_track", Lines: []string{"Ship: He walked away slowly and stopped twice. I believe that he looked back."}},
		{Key: "hats_logbook", Lines: []string{
			"Three hats, but only one scout.",
			"He was not lost.",
		}},
	}}
	hatsAfter = Scene{Key: "after_ready_cup", Slides: []Slide{
		{Key: "hats_ready_cup", Lines: []string{"Aunt Winter: I have had this cup ready for you since before you were born."}},
	}}
)

// hatsWorld is all of the place.
var hatsWorld = World{
	ID: "hushmount", Name: "Hush Mountain", Areas: hatsAreas, Finale: hatsFinale, Spots: hatsSpots,
	After: "tablehead", Rank: 33, Arrival: hatsArrival, Meeting: hatsMeeting, Ending: hatsEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: hatsTale, Aims: Aims{
		Fly: "Find out where the scouts went",
		Each: []string{
			"Follow the green hat",
			"Follow the post hat",
			"Follow the woolly hat",
		},
		Fight: "Tell the scout that we are here",
		Done:  "He has left, and the lighthouse is dark",
	}, Achievements: hatsAchievements,
}

var (
	hatsEvenings = []lineOfDay{
		{Key: "act24_socks", World: "hushmount", Lines: []string{"Ship: I hung your socks on the warm pipe. The mountain says hello."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("ridge") }},
		{Key: "act24_listens", World: "hushmount", Lines: []string{
			"Tau: How can a whole mountain listen?",
			"Ship: It does not talk much. I should try that some time.",
		}, When: until("ridge"), Soon: true},
		{Key: "act24_one_hat", World: "hushmount", Lines: []string{
			"Emil: One hat is enough work for me. How did he manage with three?",
			"Riva: Easy. When you wear a hat, people only look at the hat.",
		}, When: since("huts")},
		{Key: "act24_tied", World: "hushmount", Lines: []string{
			"Tau: We're still tied together.",
			"Riva: I know. Come with me, I need the salt.",
		}, When: wentTo("cable")},
		{Key: "act24_thursday", World: "hushmount", Lines: []string{
			"Riva: Are you home on Thursday?",
			"Tau: I am, unless somebody asks me for something.",
		}, When: since("ridge")},
	}
	hatsMornings = []lineOfDay{
		{Key: "morning_soup_at_door", World: "hushmount", Lines: []string{"Bell Ringer: I've left some soup at your door. I didn't want to ring."}},
		{Key: "morning_shovelled", World: "hushmount", Lines: []string{"Ship: There was no tin this morning, but somebody has shovelled the step."}},
	}
)

// hatsAct is all of it.
var hatsAct = Act{
	World: hatsWorld,
	Gems: []Gem{
		{Set: setByID("slope"), Stone: "Chalcedony", Talk: "It's as blue as the shadow on old snow.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("cable"), Stone: "Angelite", Talk: "Keep it dry. Water makes it lose its shine.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("huts"), Stone: "Iolite", Talk: "Turn it round, and the blue goes yellow.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"slope": "For whoever is cold. There is bread inside.",
		"cable": "For whoever rides at four.",
		"huts":  "For later, in case somebody comes.",
	},
	Rare:   []string{"slope_shake", "cable_cabin", "huts_slide"},
	Nights: hatsNights,
	Bosses: map[string]Master{
		"slope": {Moves: rescuerSkills, Trick: newRescuer},
		"cable": {Moves: sentrySkills, Trick: newSentry},
		"huts":  {Moves: bigLetterboxSkills},
		"ridge": {Moves: auntWinterSkills, Trick: newAuntWinter},
	},
	Finds:    hatsFinds,
	Visits:   hatsVisits,
	Voices:   []string{"Emil", "Bell Ringer", "Gondola", "Letterbox", "Colonel Latch"},
	Outfits:  []outfit{{scene: "three_hats", figure: "hero_snow"}, {scene: "three_hats", figure: "partner_snow", hers: true}, {scene: "tie_the_knot", figure: "hero_tied"}},
	Evenings: hatsEvenings,
	Mornings: hatsMornings,
	Gossip: []Hearsay{
		{"slope", []string{"Lookout: A big dog dug me out of the snow this morning. I was only sitting down."}},
		{"cable", []string{"Trader: No tins for days. I never knew how many people only came in to get one opened."}},
		{"ridge", []string{"Miller: It's snowing on one half of the mill, and only on that half."}},
	},
	Last:   addition{Scene: hatsAfter, In: hatsEnding.Key, Lead: "This happened that same night, behind a closed door."},
	Region: "Quiet Stars", Planet: Planet{Key: "hushmount", Veil: "moon"},
	Guide: []lesser{
		{guideSnow, snowSeen, "slow"},
		{guideKnot, knotSeen, "follow"},
	},
}
