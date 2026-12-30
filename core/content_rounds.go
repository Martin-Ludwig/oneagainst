package core

import (
	"maps"
	"slices"
	"time"
)

// All names, texts and numbers of the second world of the second saga: two crates go
// home, in the order that the player likes. It has no finale. content.go puts it together
// with the others.

const (
	OvenHeat    = 12  // strokes on its thermometer
	ovenRise    = 1.5 // a second
	ovenCold    = 0.8 // times the damage
	ovenPerHeat = 0.07
	OvenOpen    = 3 * time.Second
	ovenCooled  = 3 // for the challenge

	firstMove     = 1 // the skill with which the echo opens the fight
	echoWaits     = 1500 * time.Millisecond
	echoEvery     = 6 * time.Second
	echoListens   = 3 * time.Second
	echoRaises    = 700 * time.Millisecond // before it listens one sees it coming
	echoHolds     = 2 * time.Second
	echoApart     = 500 * time.Millisecond
	echoRemembers = 2
	echoShare     = 30 // percent
	echoCall      = 20 // damage, if nobody says anything

	listenTime = 2 * time.Second // at a stop on the map

	textListen   = "Listen"
	textShh      = "Shh"
	textAllHeard = "Challenge done, %d gold"

	textSmellsGood = "The Old Oven: Do not mind the smell. It is fine, it is only me."
	textTwoAtOnce  = "The Echo: Now I remember two at once."
)

// ovenSkills smell of bread.
var ovenSkills = []*Skill{
	{ID: "oven_crust", Name: "Crust", Slot: Auto, Color: "#D08C54", Spark: "#FFE8B0", Stages: []Move{
		{Name: "Crust", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "oven_steam", Name: "Let Off Steam", Slot: Free, Vents: true, Color: "#E8ECF8", Spark: "#FFC868", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Let Off Steam", Time: 1600 * time.Millisecond, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
	{ID: "oven_loaf", Name: "Hot Loaf", Slot: Free, Color: "#F0A040", Spark: "#FFF0C0", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Hot Loaf", Time: 800 * time.Millisecond, Energy: -2, Effects: []Effect{{Do: doDamage, Amount: 8}, {Do: doApply, Status: Burn, Amount: 2, To: byFoe}}},
	}},
}

// echoSkills are all that it says by itself. The second one opens the fight.
var echoSkills = []*Skill{
	{ID: "echo_hum", Name: "Hum", Slot: Auto, Color: "#80E8DC", Spark: "#E8FFF8", Stages: []Move{
		{Name: "Hum", Time: 700 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 7}}},
	}},
	{ID: "echo_first", Name: "Me First", Slot: Free, Color: "#A88CF0", Spark: "#C8FFF4", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Me First", Time: 1300 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 20}}},
	}},
}

// batSip is how it finds the right note.
var batSip = &Skill{ID: "bat_sip", Name: "Borrow a Note", Slot: Free, Color: "#B490F0", Spark: "#E8FFF8", Cooldown: 7 * time.Second, Stages: []Move{
	{Name: "Borrow a Note", Time: 900 * time.Millisecond, Energy: -1, Effects: []Effect{{Do: doDamage, Amount: 8}, {Do: doDrainEnergy, Amount: 2}}},
}}

// tunerBat has a skill that nobody can find.
var tunerBat = func() EnemyKind {
	k := kindOf("crystal", "tuner_bat")
	k.own = []*Skill{batSip}
	return k
}()

func init() {
	for _, all := range [][]*Skill{ovenSkills, echoSkills, {batSip}} {
		for _, s := range all {
			s.link()
		}
	}
	oven, echo := &setByID("kitchen").Boss, &setByID("crystal").Boss
	oven.heats, oven.Skills, oven.own = true, nil, ovenSkills
	echo.echoes, echo.Skills, echo.own = true, nil, echoSkills
	bats := setByID("crystal").Enemies
	for i := range bats {
		if bats[i].ID == tunerBat.ID {
			bats[i] = tunerBat
		}
	}
	maps.Copy(nights, roundsNights)
}

// roundsAreas are open at the same time.
var roundsAreas = []Area{
	{Set: setByID("kitchen"), After: "thaw", Forks: Forks{Before: []int{3, 7, 8}, Names: [2]string{"Dry", "Muddy"}, Line: "Emil: Mud keeps a parcel nice and warm."},
		Supplies: 9, Stages: 10, Gold: 31, Opening: ovenArrival, Guests: []EnemyKind{
			kindOf("fire", "bellows").strong(31), kindOf("fire", "toast").strong(31),
		}, Words: []string{
			"The Old Oven: I waited for 399 cases. Every evening I thought they would light me tomorrow. It was fine.",
			"Tau: And now you're standing in the rain.",
			"The Old Oven: The new oven is inside, where it is dry. He is very shiny, he has a little window. It is fine.",
			"Riva: The old one's getting awfully hot, Tau.",
			"The Old Oven: I only steam. I have a hundred loaves in me that nobody asked for.",
			"The Old Oven: They would all like to come out at once. Please step back.",
			"Tau: Then let's cool him down before he bursts.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Old Oven")},
			{"cool", coolDown(3, "the Old Oven")},
			{"perfects", perfectsInARow(5)},
			{"healthy", winHealthy(50)},
			{"time", hard(winWithin(65 * time.Second))},
		}},
	{Set: setByID("crystal"), After: "thaw", Instead: "listen", Forks: Forks{Before: []int{2, 4, 8}, Names: [2]string{"Lit", "Dark"}, Line: "Emil: Something rustles like paper in the dark."},
		Supplies: 9, Stages: 10, Gold: 31, Opening: echoArrival, Guests: []EnemyKind{
			kindOf("earth", "pebbler").strong(28), kindOf("shadow", "soot_owl").strong(28),
		}, Words: []string{
			"The Echo: I only say what others say, what others say.",
			"Tau: Good evening. An old yes is stuck in here, and there's a man who'd like to hear it. May we have it?",
			"The Echo: May we have it, may we have it. They all want what the others said.",
			"The Echo: I have had the last word all my life, and it was never my own.",
			"Riva: What would you say, if you could go first?",
			"The Echo: Go first?",
			"The Echo: Yes. From now on I want to be first, and I will fight for it.",
			"Riva: Then you start, and we'll answer.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Echo")},
			{"listen", listenAt("entrance", "water", "deep")},
			{"unhurt", unhurtFight()},
			{"noheal", winWithHeals(4)},
			{"time", hard(winWithin(60 * time.Second))},
		}},
}

// roundsNights are what else goes on there.
var roundsNights = map[string][]Night{
	"kitchen": {
		{
			Name:     "Dough day",
			Foes:     []EnemyKind{kindOf("kitchen", "dumpling"), kindOf("kitchen", "dumpling"), kindOf("kitchen", "whisk"), kindOf("fire", "toast").strong(31)},
			Champion: kindOf("kitchen", "dumpling").as("Unfilled Dumpling", 135, "kitchen_ladle", "kitchen_helping", "basic_heavy"),
		},
		{
			Name:     "Job interview",
			Foes:     []EnemyKind{kindOf("fire", "bellows").strong(31), kindOf("fire", "bellows").strong(31), kindOf("kitchen", "whisk"), kindOf("kitchen", "dumpling")},
			Champion: kindOf("fire", "bellows").strong(31).as("Hopeful Bellows", 140, "basic_jab", "fire_kindling", "kitchen_iron"),
		},
	},
	"crystal": {
		{
			Name:     "Gem hour",
			Foes:     []EnemyKind{kindOf("crystal", "glimmer"), kindOf("crystal", "glimmer"), kindOf("earth", "pebbler").strong(28), tunerBat},
			Champion: kindOf("crystal", "glimmer").as("Most Precious Glimmer", 145, "crystal_chisel", "crystal_fork", "crystal_geode"),
		},
		{
			Name:     "Tuning night",
			Foes:     []EnemyKind{tunerBat, tunerBat, kindOf("shadow", "soot_owl").strong(28), kindOf("earth", "pebbler").strong(28)},
			Champion: tunerBat.as("Sleepless Tuner", 130, "crystal_chisel", "crystal_fork"),
		},
	},
}

// roundsSpots lie on one round road with the ship in its middle. From there one way leads
// to each crate's home, and none of them has a gate.
var roundsSpots = []Spot{
	{Key: "van", Name: "Tiebreaker", At: Point{320, 224}},
	{Key: "signs", Name: "Two signs", At: Point{236, 244}, Stop: &Stop{
		Before: "kitchen", At: Point{216, 262}, Touch: Point{222, 264}, Gold: 120,
		Hint:  "Two signs point to the same door",
		Text:  "On a sign: Best bread in town.",
		More:  []string{"On the other: Also the best bread in town."},
		Later: "Two bitten loaves lie by the road.",
	}},
	{Key: "kitchen", At: Point{124, 208}, Way: []Point{{300, 228}, {236, 244}, {180, 224}}},
	{Key: "entrance", Name: "Entrance", From: "van", At: Point{408, 240}, Stop: &Stop{
		Before: "crystal", At: Point{464, 212}, Touch: Point{430, 232}, Supplies: 3, Listen: true,
		Hint:  textCalled,
		Text:  "Echo: Last one in cooks dinner.",
		Later: "Echo: Is it my turn yet?",
	}},
	{Key: "crystal", At: Point{512, 200}, Way: []Point{{344, 228}, {408, 240}, {460, 216}}},
	{Key: "deep", Name: "Far inside", At: Point{520, 164}, Stop: &Stop{
		Before: "crystal", At: Point{580, 164}, Touch: Point{604, 164}, Gold: 130, Listen: true,
		Hint: textCalled,
		Text: "Echo: Is there anybody without a name?",
	}},
	{Key: "mainstreet", Name: "Main Street", At: Point{432, 116}, Stop: &Stop{
		Before: "picnic", At: Point{452, 134}, Touch: Point{452, 130}, Supplies: 4,
		Hint:  "A tiny sign stands in the crumbs",
		Text:  "Main Street, please do not sneeze.",
		Later: "On the ant map: New lake, shaped like a boot.", When: func(p *Profile) bool { return p.Trips["picnic"] > 0 },
	}},
	{Key: "picnic", At: Point{344, 100}, Way: []Point{{520, 164}, {432, 116}}},
	{Key: "water", Name: "Still water", From: "crystal", At: Point{490, 240}, Stop: &Stop{
		Before: "crystal", At: Point{552, 244}, Touch: Point{560, 262}, Supplies: 4, Listen: true,
		Hint: textCalled,
		Text: "Echo: I am not lost, I am resting.",
	}},
	{Key: "house", At: Point{232, 316}, Way: []Point{{490, 240}, {464, 276}, {360, 320}}},
	{Key: "bed", Name: "Fourth floor", At: Point{232, 316}, Stop: &Stop{
		Before: "house", After: "house", At: Point{180, 330}, Touch: Point{158, 316}, Supplies: 4, Still: bedside,
		Hint: "There is a bed by the window",
		Text: "Below, somebody holds a letter to the light.",
		More: []string{"Postmaster Snail: It is not mine to read.", "On the back: Please do not sit on this letter.", "Postmaster Snail: That was once, and only briefly."},
	}},
}

const textCalled = "Somebody once called something here"

// roundsAchievements are the long goals there.
var roundsAchievements = []Achievement{
	{Key: "foes", Name: "Door to Door", Text: "Meet 250 foes on the rounds", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "On the Minute", Text: "Finish 300 moves perfectly on the rounds", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Slightly Dented", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Regular Route", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Nothing Left Behind", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Signed For", Text: "Finish every challenge of this world", count: challengesDone},
}

var roundsFinds = []Part{
	{Key: "holder", Area: "kitchen", Name: "Pot holder", Clue: "On the pot holder: For the good one.",
		Lines: []string{
			"The Old Oven: It is fine, I have no home, it is fine.",
			"Tau: You said that twice.",
			"The Old Oven: The second one was for me.",
		}},
	{Key: "cloth", Area: "crystal", Name: "Rustling cloth", Clue: "It rustles a moment after you move it.",
		Lines: []string{
			"The Echo: I spoke first, and you listened, you listened.",
			"Tau: What does it feel like?",
			"The Echo: It is so quiet before you speak. I never knew that.",
		}},
}

// The openings bring a crate home, and neither of them is wanted there.
var (
	ovenArrival = Scene{Key: "oven", Slides: []Slide{
		{Key: "oven_deck", Lines: []string{
			"Ship: This is the oven from your very first case. Two bakers wanted it, and it rained a little.",
			"Tau: I remember the rain. Both of them wanted it, and one of them won.",
		}},
		{Key: "oven_shelf", Lines: []string{
			"Riva: So he's been baking with it?",
			"Ship: The Claimant kept it as a fee. It has stood on a shelf since, first on the left.",
			"Emil: I dusted it, but I never dared to light it. Sorry.",
			"Riva: So nobody's baked with it at all.",
		}},
		{Key: "bakers", Lines: []string{
			"Baker: Oh no. Take it away again, please.",
			"Tau: But it's yours. You won it.",
			"Baker: We shouted at each other for three years over that oven. We only stopped when it was gone.",
		}},
		{Key: "wedding", Lines: []string{
			"Other baker: He means he was wrong.",
			"Baker: I mean we got married.",
			"Other baker: Because he was wrong.",
		}},
		{Key: "courtyard", Lines: []string{
			"Old Oven: Is this home?",
			"Riva: It used to be.",
			"Old Oven: It is fine. It has a new gutter.",
		}},
		{Key: "dough", Lines: []string{
			"Something heavy falls over in the kitchen.",
			"Baker: That's the dough. My whole kitchen's fighting over whether the old oven or the new one is better.",
			"Tau: Let us through, we just want to talk.",
		}},
	}}
	echoArrival = Scene{Key: "echo", Slides: []Slide{
		{Key: "cave", Lines: []string{
			"Ship: Nobody ever gets an answer in these caves. They lost their echo in Case 233.",
			"Tau: Who fights over an echo?",
			"Ship: A choir and a man with a headache.",
		}},
		{Key: "empty", Beaten: "kitchen", Lines: []string{
			"The crate is open, and nothing falls out.",
			"Riva: Hello?",
			"Tau: Perhaps it's shy.",
		}},
		{Key: "bridge", Lines: []string{
			"Echo: Yes, I would love to marry you.",
			"Tau: Pardon?",
			"Old woman: That is my own voice. That is me, and I was young.",
		}},
		{Key: "railing", Lines: []string{
			"Old woman: He asked me from the hill up there. We always talked like that, and the echo carried it over.",
			"Old woman: I said yes, and I said it loudly. But no echo ever came. That was the morning after your case.",
		}},
		{Key: "uphill", Beaten: "kitchen", Lines: []string{
			"Riva: So he never heard it.",
			"Tau: He's been thinking all these years that you said nothing?",
			"Old woman: He was always very polite. He would not have asked twice.",
			"Tau: Then let's bring it back so he can hear.",
		}},
		{Key: "loud", Lines: []string{
			"Old woman: It is shy. It hides in the crystal, and it only answers to noise.",
			"Tau: We can be very loud.",
			"Riva: He can. You should hear him do the dishes.",
		}},
	}}
)

// Both crates find a home, but only one of them where it came from.
var (
	ovenHome = Scene{Key: "oven_home", After: "kitchen", Slides: []Slide{
		{Key: "window", Lines: []string{
			"Tau: Would you like to have him back?",
			"Baker: No.",
			"Other baker: No. We'd be shouting at each other again by Tuesday, and I'd win.",
			"Baker: You see, she even agrees with me for once.",
		}},
		{Key: "pot", Lines: []string{
			"Tau: And you? Would you like to live with them?",
			"Old Oven: Yes, very much.",
		}},
		{Key: "yardwall", Beaten: "crystal", Lines: []string{
			"Riva: They both told you the truth.",
			"Tau: They say no, and he says yes, and nobody's wrong. Then I don't know what to do.",
			"Riva: Me neither. Move over, the wall's dry here.",
		}},
		{Key: "cheeks", Lines: []string{
			"Bellows: Who here is cold?",
			"Tau: Nobody. Well.",
			"Riva: Whitecap.",
		}},
		{Key: "warm", Beaten: "crystal", Lines: []string{
			"Nana Flake: The oven can stay here, lamb. My little ones have nowhere to warm their mittens.",
			"Tau: How is it?",
			"Old Oven: They stand very close to me, all sixty. One of them has asked for bread. It is fine.",
			"Tau: Really fine?",
			"Old Oven: Yes.",
		}},
		{Key: "sled", Lines: []string{"Baker: One of us visits him every Sunday.", "Other baker: We take turns, and he likes my Sundays better."}},
		{Key: "case1", Lines: []string{"Case 1, one oven.", "Returned to somebody else."}},
	}}
	echoHome = Scene{Key: "echo_home", After: "crystal", Slides: []Slide{
		{Key: "bench44", Beaten: "kitchen", Lines: []string{
			"Tau: You waited all this time?",
			"Old man: I thought no answer was an answer. But I left the light on, in case she wanted to change it.",
		}},
		{Key: "hills", Lines: []string{"Old man: Would you like to marry me?", "Echo: Would you like to marry me?"}},
		{Key: "answer", Lines: []string{"Old woman: Yes, I would love to.", "Echo: Yes, I would love to."}},
		{Key: "answer", Lines: []string{
			"Old woman: You stood down there that day, with your scarf. You thanked us all, and no echo came.",
			"Tau: I thought that I'd said it too quietly.",
		}},
		{Key: "lantern"},
		{Key: "ask_echo", Beaten: "kitchen", Lines: []string{"Tau: You carried everybody's words, all these years. What would you like to say first?"}, Button: "Ask the echo"},
		{Key: "ask_echo", Beaten: "kitchen", Stands: 2 * time.Second},
		{Key: "ask_echo", Beaten: "kitchen", Lines: []string{
			"Echo: Good evening, how are you?",
			"Tau: Very well, thank you. How are you?",
			"Echo: Nobody has ever asked me that second.",
		}},
		{Key: "case233", Lines: []string{"Case 233, one echo.", "Returned, returned."}},
	}}
	roundsVisits = []Scene{ovenHome, echoHome}
)

// deliveries come on board after the first and after the second crate, whichever that is.
// They are about the parcel for Riva, see boardParcel.
var deliveries = []Scene{
	{Key: "ironing", Slides: []Slide{{Key: "ironing", Beaten: "crystal"}}},
	{Key: "wall", Slides: []Slide{
		{Key: "unpacked", Lines: []string{
			"Tau: Soup recipes?",
			"Riva: No. That parcel, the one with my name on it. And I know what's in it.",
			"Tau: You haven't opened it.",
			"Riva: I knocked on it.",
		}},
		{Key: "unpacked", Lines: []string{"Riva: It's the wall between your room and mine. One board of it."}},
	}},
}

// delivered is how many of the two crates are home.
func (p *Profile) delivered() int {
	n := 0
	for _, s := range roundsVisits {
		n += one(p.beaten(s.After))
	}
	return n
}

// rounds is the whole world.
var rounds = World{
	ID: "rounds", Name: "The Rounds", Areas: slices.Concat(roundsAreas, picnicAreas, houseAreas), Spots: roundsSpots,
	After: "thaw", Rank: 16, Arrival: Scene{Key: "rounds", Slides: []Slide{
		{Key: "crates", Lines: []string{"Emil: Two are ready, one warm, one very quiet. Which one first, if I may ask?"}},
	}},
	Table: "hatchlight", Blanket: halfABlanket, Host: slices.Concat(picnicTale, houseTale), Aims: Aims{
		Fly:  "Two crates are next",
		Find: "Deliver the oven and the echo",
		Last: "One crate to go",
		Done: "Both have a home",
	}, Achievements: roundsAchievements,
}

// roundsEvenings and roundsMornings are what is said on board on the rounds.
var (
	roundsEvenings = []lineOfDay{
		{Key: "act7_loaves", World: "rounds", Lines: []string{
			"Riva: The bakers sent two loaves, one from each.",
			"Tau: Which one do we eat first?",
			"Riva: Both. At the same time. And we never tell them.",
		}, When: lostAt("oven", "kitchen")},
		{Key: "act8_night", World: "rounds", Lines: []string{"Ship: Somebody down there still says good night."}, When: lostAt("echo", "crystal")},
		{Key: "act7_asked", World: "rounds", Lines: []string{
			"Tau: I never asked them what the oven was for.",
			"Riva: You were busy bowing.",
			"Tau: You were there too.",
			"Riva: I was busy being a knight with a squeaky knee.",
		}, When: told("oven")},
		{Key: "act7_mother", World: "rounds", Lines: []string{
			"Riva: The Foundry Mother wrote to the oven.",
			"Tau: She calls him Sir.",
			"Riva: He's read it aloud eleven times.",
		}, When: since("kitchen")},
		{Key: "act8_twice", World: "rounds", Lines: []string{"Tau: Good night.", "Ship: Good night, good night."}, When: since("crystal")},
		{Key: "act8_waved", World: "rounds", Lines: []string{"Riva: I waved at the cave today.", "Tau: Did it wave back?"}, When: told("echo")},
	}
	roundsMornings = []lineOfDay{
		{Key: "morning_burned", World: "rounds", Lines: []string{"Other baker: Baked by me, burned by him."}, When: since("kitchen")},
		{Key: "morning_apples", World: "rounds", Lines: []string{"Ship: The old man sent apples, and so did his wife."}, When: since("crystal")},
	}
)

// lostAt fits after a lost run, as long as the player knows an area and has not won there.
func lostAt(scene, area string) func(*Profile) bool {
	return func(p *Profile) bool { return p.LostInARow > 0 && p.has(scene) && !p.beaten(area) }
}
