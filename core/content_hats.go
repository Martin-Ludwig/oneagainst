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

	textLoudLast  = "Riva: The snow falls on whoever was loud last."
	textNotMe     = "Tau: That wasn't me. That was the mountain."
	textPull      = "Riva: Pull when I pull."
	textNotSaved  = "The Rescuer: Hold still, I haven't saved you yet."
	textSheep     = "The Sentry: Sun, spoons and very sudden sheep."
	textThickest  = "Aunt Winter: Take this one, dear. It is my thickest."
	textPullOff   = "Riva: I'll pull it off you. Just keep going."
	textFirstShut = "Colonel Latch: The first one is shut, and the second as good as."
	textTheSnow   = "Tau: Riva, the snow."
	textThirdShut = "Colonel Latch: The third is locked, apart from the key."
)

var guideSnow = guideText{"snow", "Snow", "Every skill that costs energy moves the snow. When it falls, it hits whoever was loud last."}

var guideKnot = guideText{"knot", "The Knot", "Switch between skills of Tau's and Riva's. After three switches, both strike together with the next strong skill."}

// The skills of the bosses are plain, their rules make the difference.
var rescuerSkills = []*Skill{
	{ID: "rescuer_pat_pat", Name: "Pat Pat", Slot: Auto, Color: "#C89058", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Pat Pat", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "rescuer_big_rescue", Name: "Big Rescue", Slot: Free, Color: "#FFFFFF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Big Rescue", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var sentrySkills = []*Skill{
	{ID: "sentry_pebble_toss", Name: "Pebble Toss", Slot: Auto, Color: "#A08860", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Pebble Toss", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "sentry_loud_whistle", Name: "Loud Whistle", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Loud Whistle", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var bigLetterboxSkills = []*Skill{
	{ID: "letterbox_flap", Name: "Flap", Slot: Auto, Color: "#E8C048", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Flap", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "letterbox_full_load", Name: "Full Load", Slot: Free, Color: "#F8F0E0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Full Load", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var auntWinterSkills = []*Skill{
	{ID: "winter_tuck_in", Name: "Tuck In", Slot: Auto, Color: "#C8D8F0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tuck In", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "winter_thick_quilt", Name: "Thick Quilt", Slot: Free, Color: "#FFFFFF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Thick Quilt", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	slopeHare      = kindOf("frost", "snowhare").strong(18)
	slopePenguin   = kindOf("frost", "penguin").strong(18)
	gondolaIcicle  = kindOf("slope", "icicle").strong(21)
	gondolaFisher  = kindOf("frost", "ice_fisher").strong(21)
	gondolaTickets = kindOf("illusion", "ticket_man").strong(21)
	hutsGlobe      = kindOf("slope", "snow_globe").strong(21)
	hutsLetterbox  = kindOf("doors", "letterbox").strong(21)
	hutsSailor     = kindOf("frost", "frozen_sailor").strong(21)
)

// hatsCableOpening comes before the first trip there.
var hatsCableOpening = Scene{Key: "tie_the_knot", Slides: []Slide{
	{Key: "hats_tie_the_knot", Button: "Tie the knot", Lines: []string{
		"Riva: Give me the end of your scarf. I'm tying it to my cape.",
		"Tau: So that nobody falls?",
		"Riva: So that nobody falls alone.",
	}},
}}

var hatsAreas = []Area{
	{Set: setByID("slope"), Trick: newSnow,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Lower Path", "Upper Path"}, Line: "Bell Ringer: The lower path, please. The upper one wakes easily."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{slopeHare, slopePenguin}, Words: []string{
			"The Rescuer: There you are! No. Quietly. There you are. Don't worry, I'll dig you out in a moment.",
			"Tau: We aren't buried. We're only following these tracks.",
			"The Rescuer: That's what they all say. The man with the green hat said it, too.",
			"Riva: Where is he now?",
			"The Rescuer: He kept getting up and walking off. I've dug him out four times.",
			"Riva: Did you bury him first?",
			"The Rescuer: How else would I dig him out? Now lie down, please. You look cold, and I'm a professional.",
			"Tau: Thank you, but we'd rather go on.",
			"The Rescuer: You're confused, poor thing. That's the first sign.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Rescuer")},
			{"snow", counted(fellKey, 12, "Drop the snow on 12 foes")},
			{"drifted", onlyRoad("Always take the Upper Path")},
			{"perfects", perfectsInARow(9)},
			{"healthy", winHealthy(70)},
		}},
	{Set: setByID("cable"), Opening: hatsCableOpening, After: "slope", Trick: newSnow, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"First Cabin", "Tilted Cabin"}, Line: "Ticket Man: Both cabins go up. That one goes up sideways."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{gondolaIcicle, gondolaFisher, gondolaTickets}, Words: []string{
			"The Sentry: Stop. This gondola isn't safe. There's ice, there's wind, there are wolves, and very steep cheese.",
			"Tau: How can cheese be steep?",
			"The Sentry: You haven't seen it. I have.",
			"Riva: We're looking for somebody with a post hat. Did he come through here yesterday?",
			"The Sentry: I warned him, and he rode anyway. He even waved. I couldn't sleep all night.",
			"Riva: Tau, you're holding my sleeve.",
			"Tau: Only in case you fall.",
			"The Sentry: There, you see? Nobody rides any further today. I won't lie awake because of you two as well.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Sentry")},
			{"knot", counted(knotKey, 15, "Land 15 moves together")},
			{"noheal", winWithHeals(3)},
			{"perfects", perfectsInARow(9)},
			{"time", winWithin(75 * time.Second)},
		}},
	{Set: setByID("huts"), After: "cable", Trick: newSnow, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"His Tracks", "Deep Drift"}, Line: "Riva: His tracks go round the drift. We could go through it."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{hutsGlobe, hutsLetterbox, hutsSailor}, Words: []string{
			"Letterbox: He's out. I'm guarding this door until he's back.",
			"Tau: We only want to see who lives here.",
			"Letterbox: Then write him a letter, like everybody else.",
			"Riva: Does he get many?",
			"Letterbox: None. That's why I take it so seriously. You'd have to knock me over first.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("Big Letterbox")},
			{"hidden", counted(dryKey, 10, "Win 10 fights without snow on your head")},
			{"drifted", onlyRoad("Always take the Deep Drift")},
			{"perfects", perfectsInARow(11)},
			{"healthy", winHealthy(70)},
		}},
}

var hatsFinale = Area{
	Set: &Set{
		ID: "ridge", Name: "Draught Excluder", Place: "The Ridge", Color: "#A8C0E8", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "aunt_winter", Name: "Aunt Winter", HP: 350, Power: 36, Pause: 450 * time.Millisecond},
	},
	After: "huts", Stages: 1, Gold: 18, Duel: true, Trick: newSnow, Also: []func() Trick{newKnot},
	Words: []string{
		"Aunt Winter: There is a man out there in the snow, without a hat. That cannot stay like this.",
		"Tau: I think he wants to be out there.",
		"Aunt Winter: Nobody wants to be cold, dear. They only say that because they do not want to be any trouble.",
		"Riva: Did you ask him?",
		"Aunt Winter: I asked somebody once, and I was too slow. Now I shut the door first and ask later.",
		"Aunt Winter: I will close these three huts, then he has to come home with me.",
		"Riva: They're the only places he's got. We won't let you.",
		"Aunt Winter: You are shivering, both of you. Come here, let me tuck you in as well.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Aunt Winter")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(6)},
		{"time", winWithin(42 * time.Second)},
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
	{"make_noise", "Bell Ringer", "Could you make some noise for me? Just take care that the snow lands on somebody else.", countUp(fellKey, 6, "slope", "Drop the snow on 6 foes", "foes"), Reward{Gold: 640, Supplies: 6},
		[]string{"Bell Ringer: I ring bells for a living, and I've been putting socks on them for a year. I miss it."},
		[]string{"Bell Ringer: That was wonderful. The socks stay on, but now I know what I'm covering up."}},
	{"ride_along", "Gondola", "Could you ride along for a while? I go up every hour, and most of the time I'm empty.", winFights(15, "cable"), Reward{Gold: 660, Supplies: 6},
		[]string{"Gondola: They get in when somebody's winning. Nobody rides in a gondola where nothing happens."},
		[]string{"Gondola: You waved when you got out. Only one other person ever does that."}},
	{"up_there", "Emil", "Could you find out who's still up there? I'm making a list for the soup.", beatFoes(20, "huts"), Reward{Gold: 680, Supplies: 6},
		[]string{"Emil: I can't count them while they're fighting you. Would you make them sit down for a moment?"},
		[]string{"Emil: There are eleven of them, and they're all fine. One asked for seconds."}},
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
		Text:  "It rings, and it sounds like a cough.",
		Later: "All the bells wear socks now, and one has stripes.", When: wentTo("slope"),
	}},
	{Key: "slope", From: "bells", At: Point{316, 332}, Way: []Point{{228, 312}}},
	{Key: "two_dents", Name: "Seat", At: Point{404, 304}, Stop: &Stop{
		Before: "cable", At: Point{404, 324}, Touch: Point{412, 340}, Supplies: 5,
		Hint:  "A seat with two dents",
		Text:  "One is from him, and one is from his rucksack.",
		Later: "There is a hat missing in the second hut.", When: since("cable"),
	}},
	{Key: "cable", From: "slope", At: Point{492, 244}, Way: []Point{{404, 304}}},
	{Key: "three_hooks", Name: "Hooks", At: Point{428, 172}, Stop: &Stop{
		Before: "huts", At: Point{436, 152}, Touch: Point{444, 140}, Supplies: 5,
		Hint:  "A wall with three hooks",
		Text:  "The paint is worn below only one of them.",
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
	{Key: "perfects", Name: "Not a Sound", Text: "Finish 500 moves perfectly on Hush Mountain", Need: 500, count: perfectsDone},
	{Key: "narrow", Name: "Cold Feet", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Local Guide", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Packed for Everything", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Summit", Text: "Finish every challenge of this world", count: challengesDone},
}

var hatsFinds = []Part{
	{Key: "first_hut", Area: "slope", Name: "First hut", Clue: "There is one hook, one chair, and a tin that is ready to go.",
		Lines: []string{"The Rescuer: You can walk. I've never had one who could walk. Then the hut is up there, just past the bells."}},
	{Key: "second_hut", Area: "cable", Name: "Second hut", Clue: "It has the same chair as the first one, and the same tin.",
		Lines: []string{
			"The Sentry: You fell over eleven times, and nothing happened to you. Maybe I should ride it myself one day.",
			"The Sentry: He got off at the second hut.",
		}},
	{Key: "third_hut", Area: "huts", Name: "Third hut", Clue: "It has one hook, one stool, and a long list on the wall.",
		Lines: []string{"Emil: There are three hats, but only one pair of boots. I've counted twice."}},
}

var hatsVisits = []Scene{
	{Key: "first_hut_seen", After: "slope", Slides: []Slide{
		{Key: "hats_first_hut", Lines: []string{"Riva: He sleeps here, but he doesn't live here. There isn't a single thing that you'd miss."}},
	}},
	{Key: "second_hut_seen", After: "cable", Slides: []Slide{
		{Key: "hats_same_boots", Lines: []string{
			"Riva: Look at these boots. The left one's got a hole in it, just like the ones in the first hut.",
			"Tau: Do they share their boots?",
		}},
	}},
	{Key: "one_stool", After: "huts", Slides: []Slide{
		{Key: "hats_warm_stool", Lines: []string{"Riva: It's still warm."}},
		{Key: "hats_the_list", Lines: []string{
			"Tau: Here's everybody he's ever visited, and what they like to eat. He's written down my soup.",
			"Riva: It's one man, Tau. There was only ever one, and he knows us all.",
			"Tau: And we didn't even know that he was the same person.",
		}},
	}},
}

var (
	hatsArrival = Scene{Key: "three_hats", Slides: []Slide{
		{Key: "hats_three", Button: "Go on", Looks: []Look{{"Green hat", "Riva: There's a feather on it. That's the scout from Mosswood."}, {"Post hat", "Tau: This one carried our parcels through half the sky."}, {"Woolly hat", "Riva holds this one a little longer than the others."}}},
		{Key: "hats_on_the_table", Lines: []string{
			"Emil: These are the hats of the people who bring us the tins. They're folded, so nobody was in a hurry.",
			"Riva: They took a rucksack and a thermos. I don't think they're coming back tomorrow.",
		}},
		{Key: "hats_three_tracks", Lines: []string{
			"Ship: The tracks start here, and then they split up.",
			"Tau: Three scouts have been out there every morning, and we never even asked them in.",
			"Tau: Let's go and get them. We've got enough chairs.",
		}},
		{Key: "hats_hooks", Lines: []string{
			"Riva: Maybe they want to be on their own for a while.",
			"Tau: In this weather? Nobody wants that.",
		}},
		{Key: "hats_mountain", Lines: []string{
			"Bell Ringer: Please whisper. The mountain can hear you, and it thinks every noise is a cry for help.",
			"Tau: What does it do when it hears one?",
			"Bell Ringer: It comes down to look.",
		}},
		{Key: "hats_buried_bell", Lines: []string{
			"Bell Ringer: So we all keep quiet up here, and we stop anybody who doesn't. Did you want to go up?",
			"Riva: We're looking for three scouts. We'll try to be quiet.",
			"Bell Ringer: The last people who tried were very nice as well.",
		}},
	}}
	hatsMeeting = Scene{Key: "we_brought_the_table", Slides: []Slide{
		{Key: "hats_on_the_ridge", Lines: []string{"Tau: There he is. He's been cold all this time, and we've got a stove."}},
		{Key: "hats_table_on_skis", Button: "Call him", Lines: []string{
			"Riva: Maybe only the two of us should go. He might not like a crowd.",
			"Tau: He's visited every one of them. I want him to see that they've all come.",
		}},
		{Key: "hats_trumpet", Lines: []string{"Tau: We brought the table!"}},
		{Key: "hats_white", Stands: 2 * time.Second},
		{Key: "hats_lanterns", Stands: 2 * time.Second},
		{Key: "hats_in_the_hatch", Lines: []string{"Aunt Winter: Thank you, dears. I have been looking for him for years, and you have shown me where he sleeps."}},
		{Key: "hats_black_tip", Lines: []string{"Colonel Latch: Three huts, madam. All of them locked. Well, nearly."}},
	}}
	hatsEnding = Scene{Key: "he_walked_on", Slides: []Slide{
		{Key: "hats_shaken_off", Lines: []string{
			"Aunt Winter: What a lovely evening. Do wrap up warm on the way home.",
			"Aunt Winter: I still have his tracks, and I walk faster than the night.",
		}},
		{Key: "hats_two_rattles", Stands: 2 * time.Second},
		{Key: "hats_dark_lighthouse", Lines: []string{
			"Emil: That was the lighthouse in Drydock.",
			"Riva: So it isn't only huts. She shuts whole towns.",
		}},
		{Key: "hats_at_the_telescope", Lines: []string{
			"Tau: I only wanted him to have some soup.",
			"Riva: He didn't leave because of the snow.",
			"Tau: Then why did he?",
		}},
		{Key: "hats_piece_of_track", Lines: []string{"Ship: He walked away slowly, and he stopped twice. I believe that he looked back."}},
		{Key: "hats_logbook", Lines: []string{
			"One scout, three hats.",
			"He was not lost.",
		}},
	}}
	hatsAfter = Scene{Key: "after_ready_cup", Slides: []Slide{
		{Key: "hats_ready_cup", Lines: []string{"Aunt Winter: This one has been ready since before you were born."}},
	}}
)

// hatsWorld is all of the place.
var hatsWorld = World{
	ID: "hushmount", Name: "Hush Mountain", Areas: hatsAreas, Finale: hatsFinale, Spots: hatsSpots,
	After: "tablehead", Rank: 33, Arrival: hatsArrival, Meeting: hatsMeeting, Ending: hatsEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: hatsTale, Aims: Aims{
		Fly: "Find out where the scout went",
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
		{Key: "act24_socks", World: "hushmount", Lines: []string{"Ship: I hung your socks on the warm pipe. The mountain sends its regards."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("ridge") }},
		{Key: "act24_listens", World: "hushmount", Lines: []string{
			"Tau: How can a whole mountain listen?",
			"Ship: It does not talk much. I should try that some time.",
		}, When: until("ridge"), Soon: true},
		{Key: "act24_one_hat", World: "hushmount", Lines: []string{
			"Emil: One hat is enough work for me. How did he manage with three?",
			"Riva: It's easy. When you've got a hat on, people talk to the hat.",
		}, When: until("ridge")},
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
		{Set: setByID("slope"), Stone: "Chalcedony", Talk: "It's as blue as the shadow on old snow. The shadow is included.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("cable"), Stone: "Angelite", Talk: "Keep it dry. Water makes it dull, and I don't take it back dull.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("huts"), Stone: "Iolite", Talk: "Turn it round, and the blue goes yellow. You get two colours for one price.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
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
		{"cable", []string{"Trader: There hasn't been a tin for days. I never knew how many people came in just to open one."}},
		{"ridge", []string{"Miller: It's snowing on one half of the mill, and only on that half."}},
	},
	Last:   addition{Scene: hatsAfter, In: hatsEnding.Key, Lead: "This was that same night, behind a door that was shut."},
	Region: "Quiet Stars", Planet: Planet{Key: "hushmount", Veil: "moon"},
	Guide: []lesser{
		{guideSnow, snowSeen, "slow"},
		{guideKnot, knotSeen, "follow"},
	},
}
