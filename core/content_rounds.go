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
	ovenCooled  = 4 // for the challenge

	firstMove     = 1 // the skill with which the echo opens the fight
	echoWaits     = 1500 * time.Millisecond
	echoEvery     = 6 * time.Second
	echoListens   = 2 * time.Second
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

	textSmellsGood = "The Old Oven: Can you smell that, it is me."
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
			"The Old Oven: I waited 399 cases to come home.",
			"The Old Oven: Now I stand in the rain behind a new one.",
			"Riva: He is getting very hot.",
			"Tau: Then we cool him down before he bursts.",
			"The Old Oven: I am letting off steam, so step back.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Old Oven")},
			{"cool", coolDown(3, "the Old Oven")},
			{"perfects", perfectsInARow(12)},
			{"healthy", winHealthy(70)},
			{"time", winWithin(80 * time.Second)},
		}},
	{Set: setByID("crystal"), After: "thaw", Instead: "listen", Forks: Forks{Before: []int{2, 4, 8}, Names: [2]string{"Lit", "Dark"}, Line: "Emil: Something rustles like paper in the dark."},
		Supplies: 9, Stages: 10, Gold: 31, Opening: echoArrival, Guests: []EnemyKind{
			kindOf("earth", "pebbler").strong(28), kindOf("shadow", "soot_owl").strong(28),
		}, Words: []string{
			"The Echo: I only ever repeat what others say.",
			"Tau: An old yes is still in here, please pass it on.",
			"The Echo: I answer nobody until I have been first.",
			"Riva: Then you start, and we answer you.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Echo")},
			{"listen", listenAt("entrance", "water", "deep")},
			{"unhurt", unhurtFight()},
			{"noheal", winWithoutHealing()},
			{"time", winWithin(85 * time.Second)},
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
		Later: "Two loaves lie by the road, both already bitten.",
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
	{Key: "perfects", Name: "On the Minute", Text: "Finish 500 moves perfectly on the rounds", Need: 500, count: perfectsDone},
	{Key: "narrow", Name: "Slightly Dented", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Regular Route", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Nothing Left Behind", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Signed For", Text: "Finish every challenge of this world", count: challengesDone},
}

var roundsFinds = []Part{
	{Key: "holder", Area: "kitchen", Name: "Pot holder", Clue: "On the pot holder: For the good one.",
		Speaker: "The Old Oven", Line: "I feel better, but I still have no home."},
	{Key: "cloth", Area: "crystal", Name: "Rustling cloth", Clue: "It rustles a moment after you move it.",
		Speaker: "The Echo", Line: "I went first, and you listened."},
}

// The openings bring a crate home, and neither of them is wanted there.
var (
	ovenArrival = Scene{Key: "oven", Slides: []Slide{
		{Key: "oven_deck", Lines: []string{"Ship: This is the oven from your very first case.", "Tau: Two bakers wanted it, and one of them won."}},
		{Key: "oven_shelf", Lines: []string{"Ship: Then the Claimant kept it as a fee.", "Riva: So nobody ever baked with it again."}},
		{Key: "bakers", Lines: []string{"Baker: Please take it away again.", "Baker: We only stopped fighting when it was gone."}},
		{Key: "wedding", Lines: []string{"Other baker: He means that he was wrong.", "Baker: I mean that we got married."}},
		{Key: "courtyard", Lines: []string{"Old Oven: Is this home?", "Riva: It used to be."}},
		{Key: "dough", Lines: []string{"Baker: Now my kitchen fights over which oven is best.", "Tau: Let us through, we only want to talk to him."}},
	}}
	echoArrival = Scene{Key: "echo", Slides: []Slide{
		{Key: "cave", Lines: []string{"Ship: Nobody ever gets an answer in these caves.", "Ship: They lost their echo in Case 233."}},
		{Key: "empty", Beaten: "kitchen", Lines: []string{"The crate is open, and nothing falls out.", "Riva: Hello?"}},
		{Key: "bridge", Lines: []string{"Echo: Yes, I would love to marry you.", "Old woman: That is my own voice from years ago."}},
		{Key: "railing", Lines: []string{"Old woman: He asked me from the hill up there.", "Old woman: I said yes, and nothing came back."}},
		{Key: "uphill", Beaten: "kitchen", Lines: []string{"Riva: He never heard it, the echo was gone.", "Tau: Then we bring it back, and he will."}},
		{Key: "loud", Lines: []string{"Old woman: It is shy and only answers to noise.", "Tau: We can be very loud."}},
	}}
)

// Both crates find a home, but only one of them where it came from.
var (
	ovenHome = Scene{Key: "oven_home", After: "kitchen", Slides: []Slide{
		{Key: "window", Lines: []string{"Tau: Would you like to have him back?", "Baker: No, and for once she agrees with me."}},
		{Key: "pot", Lines: []string{"Tau: Would you like to live with them?", "Old Oven: Yes, very much."}},
		{Key: "yardwall", Beaten: "crystal", Lines: []string{"Riva: They both told you the truth.", "Tau: Then I do not know what to do."}},
		{Key: "cheeks", Lines: []string{"Bellows: Who here is cold?"}},
		{Key: "warm", Beaten: "crystal", Lines: []string{"Nana Flake: August sleeps on Mondays, so he can stay.", "Old Oven: They all stand very close to me."}},
		{Key: "sled", Lines: []string{"Baker: We visit him every Sunday.", "Other baker: He likes mine better."}},
		{Key: "case1", Lines: []string{"Case 1, one oven.", "Returned to somebody else."}},
	}}
	echoHome = Scene{Key: "echo_home", After: "crystal", Slides: []Slide{
		{Key: "bench44", Beaten: "kitchen", Lines: []string{"Tau: You waited all this time?", "Old man: I thought no answer was an answer."}},
		{Key: "hills", Lines: []string{"Old man: Would you like to marry me?", "Echo: Would you like to marry me?"}},
		{Key: "answer", Lines: []string{"Old woman: Yes, I would love to.", "Echo: Yes, I would love to."}},
		{Key: "answer", Lines: []string{"Old woman: You thanked us all, and no echo came."}},
		{Key: "lantern"},
		{Key: "ask_echo", Beaten: "kitchen", Lines: []string{"Tau: What would you like to say first?"}, Button: "Ask the echo"},
		{Key: "ask_echo", Beaten: "kitchen", Stands: 2 * time.Second},
		{Key: "ask_echo", Beaten: "kitchen", Lines: []string{"Echo: Good evening, how are you?"}},
		{Key: "case233", Lines: []string{"Case 233, one echo.", "Returned, returned."}},
	}}
	roundsVisits = []Scene{ovenHome, echoHome}
)

// deliveries come on board after the first and after the second crate, whichever that is.
// They are about the parcel for Riva, see boardParcel.
var deliveries = []Scene{
	{Key: "ironing", Slides: []Slide{{Key: "ironing", Beaten: "crystal"}}},
	{Key: "wall", Slides: []Slide{
		{Key: "unpacked", Lines: []string{"Tau: Soup recipes?", "Riva: No, that parcel, and I know what is in it."}},
		{Key: "unpacked", Lines: []string{"Riva: It is the wall between your room and mine."}},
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
		{Key: "crates", Lines: []string{"Emil: Which one shall we take first?"}},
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
		{Key: "act7_loaves", World: "rounds", Lines: []string{"Riva: The bakers sent two loaves, one from each."}, When: lostAt("oven", "kitchen")},
		{Key: "act8_night", World: "rounds", Lines: []string{"Ship: Somebody down there still says good night."}, When: lostAt("echo", "crystal")},
		{Key: "act7_asked", World: "rounds", Lines: []string{"Tau: I never asked them what the oven was for.", "Riva: You were busy bowing."}, When: told("oven")},
		{Key: "act7_mother", World: "rounds", Lines: []string{"Riva: The Foundry Mother wrote to the oven.", "Tau: She calls him Sir."}, When: since("kitchen")},
		{Key: "act8_twice", World: "rounds", Lines: []string{"Tau: Good night.", "Ship: Good night, good night."}, When: since("crystal")},
		{Key: "act8_waved", World: "rounds", Lines: []string{"Riva: I waved at the cave today.", "Tau: Did it wave back?"}, When: told("echo")},
	}
	roundsMornings = []lineOfDay{
		{Key: "morning_burned", World: "rounds", Lines: []string{"Other baker: These are the loaves that he burned."}, When: since("kitchen")},
		{Key: "morning_apples", World: "rounds", Lines: []string{"Ship: The old man sent apples, and so did his wife."}, When: since("crystal")},
	}
)

// lostAt fits after a lost run, as long as the player knows an area and has not won there.
func lostAt(scene, area string) func(*Profile) bool {
	return func(p *Profile) bool { return p.LostInARow > 0 && p.has(scene) && !p.beaten(area) }
}
