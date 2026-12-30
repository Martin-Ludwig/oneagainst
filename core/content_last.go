package core

import "time"

// All names, texts and numbers of the sixth act of the third saga: a ship that is always
// right. The map belongs to the two acts after it as well. The rules are in last.go.

const (
	// On board only half of what a hit does above this counts, and in the last fight already
	// above the lower number.
	correctsAbove = 40
	correctsLast  = 30

	wordEvery = 10 * time.Second // the Dictionary opens at a skill
	WordFree  = 5 * time.Second

	pointsEvery = 10 * time.Second
	PointsStays = 5 * time.Second
	GlassesOff  = 3 * time.Second
	OtherSkills = 2 // so many others knock the glasses off as well

	lastWordAt    = 1.0 / 3 // of her HP
	LastWordWaits = 5 * time.Second
	lastAnswers   = 2

	correctedKey = "corrected" // was seen once, opens the page of the guide
	smallKey     = "won_uncorrected"
	glassesKey   = "glasses_off"

	textCorrected   = "Actually: That was too much. I have corrected it."
	textManySmall   = "Riva: So in here, a lot of small hits are better than one big one."
	textInterject   = "Dictionary: Ouch. That is an interjection, and I meant it."
	textMyGlasses   = "Pointer: Where are my glasses? Please do not point."
	textWrongSide   = "Actually: That was a good hit, but from the wrong side."
	textNeverLost   = "Actually: I have never lost an argument."
	textYouAreRight = "You are right"
	textYouAreWrong = "You are wrong"
	textCorrect     = "Actually: Correct, and you could have said so sooner."
	textMyReasons   = "Actually: I am not, and I have a list of reasons."
	textWhyNobody   = "Actually: And that is why nobody"
)

var guideCorrection = guideText{"correction", "Correction", "On this ship, whatever your hit does above 40 is cut in half."}

// The skills of the bosses are plain, their rules make the difference.
var dictionarySkills = []*Skill{
	{ID: "dictionary_turn_the_page", Name: "Turn the Page", Slot: Auto, Color: "#A86C4C", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Turn the Page", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "dictionary_long_entry", Name: "Long Entry", Slot: Free, Color: "#F4E4C0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Long Entry", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var pointerSkills = []*Skill{
	{ID: "pointer_tap_tap", Name: "Tap Tap", Slot: Auto, Color: "#B88C5C", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tap Tap", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "pointer_hard_question", Name: "Hard Question", Slot: Free, Color: "#F0F0F0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Hard Question", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var figureheadSkills = []*Skill{
	{ID: "actually_red_note", Name: "Red Note", Slot: Auto, Color: "#D86058", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Red Note", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "actually_raised_finger", Name: "Raised Finger", Slot: Free, Color: "#F4E4C0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Raised Finger", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	deckChair     = kindOf("noon", "deck_chair").strong(24)
	deckTape      = kindOf("square", "tape_measure").strong(24)
	lectureNote   = kindOf("deck", "footnote").strong(23)
	lectureBird   = kindOf("hedge", "yesbird").strong(23)
	lectureRaised = kindOf("hall", "raised_hand").strong(17)
)

// lastAreas are on board of the third ship.
var lastAreas = []Area{
	{Set: setByID("deck"), Trick: newCorrection,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Sunny Side", "Windy Side"}, Line: "Actually: The sunny side is warmer by exactly four degrees."},
		Supplies: 9, Stages: 10, Gold: 42, Guests: []EnemyKind{deckChair, deckTape}, Words: []string{
			"Dictionary: Halt. That is a verb. It means that you stop now.",
			"Tau: Good afternoon. We'd only like to talk to this ship.",
			"Dictionary: People who talk make mistakes. On this deck I check every word first.",
			"Riva: Is that why the cabins are empty?",
			"Dictionary: The guests left before I was finished with them. One said \"irregardless\" and ran.",
			"Tau: What happens if we get a word wrong?",
			"Dictionary: You stay until it is right. You have made two mistakes already, so I cannot let you through.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Dictionary")},
			{"small", counted(smallKey, 5, "Win 5 fights without a corrected hit")},
			{"drifted", onlyRoad("Always take the Windy Side")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("lecture"), After: "deck", Trick: newCorrection,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Front Row", "Back Row"}, Line: "Pointer: Those who sit at the back get harder questions."},
		Supplies: 9, Stages: 10, Gold: 42, Guests: []EnemyKind{lectureNote, lectureBird, lectureRaised}, Words: []string{
			"Pointer: You there, with the arm. First question: what is behind me?",
			"Riva: A blackboard.",
			"Pointer: Wrong. A lesson. Second question: who is always right?",
			"Tau: Nobody is, I think.",
			"Pointer: Wrong again. The ship is. I have been pointing at her for twenty years.",
			"Pointer: Third question: where is everybody?",
			"Riva: They left, because of the second question.",
			"Tau: We'd like to tell her that. Could you show us the way?",
			"Pointer: If you are right, I have spent twenty years pointing at a mistake.",
			"Pointer: That cannot be the answer. Sit down, you are not going anywhere.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Pointer")},
			{"glasses", counted(glassesKey, 3, "Knock off the Pointer's glasses 3 times")},
			{"noheal", winWithHeals(5)},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(70 * time.Second))},
		}},
}

// lastWord is where the voice of the ship comes from.
var lastWord = Area{
	Set: &Set{
		ID: "lastword", Name: "The Last Word", Place: "The Bow", Color: "#D86058", Spark: "#FFF4E8",
		Boss: EnemyKind{ID: "actually", Name: "Actually", HP: 330, Power: 31, Pause: 450 * time.Millisecond},
	},
	After: "lecture", Stages: 1, Gold: 17, Duel: true, Trick: newLastCorrection,
	Won: "She is out of words",
	Words: []string{
		"Actually: You have come to tell me something. People do that. It takes me one minute to correct them.",
		"Riva: And after that nobody talks to you any more.",
		"Actually: That is correct.",
		"Tau: We've got an empty chair at our table. You could sit there and be right.",
		"Actually: I had two hundred and four guests, and I was right every time. That is what I am for.",
		"Actually: If I am wrong just once, what would anybody need me for?",
		"Riva: We'd still want you there. Come on, we'll prove it.",
		"Actually: Nobody has ever won an argument with me.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("Actually")},
		{"noheal", winWithHeals(2)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(28 * time.Second))},
	},
}

var lastNights = map[string][]Night{
	"deck": {
		{
			Name:     "Sunny side",
			Foes:     []EnemyKind{deckChair, deckChair, kindOf("deck", "life_ring"), kindOf("deck", "footnote")},
			Champion: deckChair.as("Most Patient Chair", 150, "basic_blade", "deck_sun", "basic_heavy"),
		},
		{
			Name:     "Small print",
			Foes:     []EnemyKind{kindOf("deck", "footnote"), kindOf("deck", "footnote"), deckTape, kindOf("deck", "life_ring")},
			Champion: kindOf("deck", "footnote").as("Longest Footnote", 145, "deck_word", "deck_footnote", "basic_kick"),
		},
	},
	"lecture": {
		{
			Name:     "First lesson",
			Foes:     []EnemyKind{kindOf("lecture", "chalk"), kindOf("lecture", "chalk"), lectureRaised, lectureNote},
			Champion: kindOf("lecture", "chalk").as("Squeakiest Chalk", 145, "basic_jab", "lecture_chalk", "basic_heavy"),
		},
		{
			Name:     "Oral exam",
			Foes:     []EnemyKind{lectureBird, lectureRaised, lectureBird, kindOf("lecture", "chalk")},
			Champion: lectureBird.as("Quietest Yes-Bird", 145, "basic_jab", "lecture_answer", "basic_guard"),
		},
	},
}

// lastTale holds nothing up.
var lastTale = Tale{
	{"some_noise", "Deck Chair", "Could you make some noise? I'd like it to sound as if we had guests.", beatFoes(20, "deck"), Reward{Gold: 600, Supplies: 6},
		[]string{"Deck Chair: I've stood here for eleven years, just in case somebody wants to sit down."},
		[]string{"Deck Chair: Somebody sat on me today. It was an accident, but I enjoyed it."}},
	{"read_me", "Footnote", "Would you read me out loud, all the way down?", landCostly(40, "lecture"), Reward{Gold: 620, Supplies: 6},
		[]string{"Footnote: Everybody stops at the little star. I'm what the star is for."},
		[]string{"Footnote: You had to bend down to read me, and you did."}},
}

// lastSpots are the left one of three ships. The two others are still shut.
var lastSpots = []Spot{
	{Key: "threeship", Name: "Tiebreaker", At: Point{116, 326}},
	{Key: "roundtable", Name: "The Round Table", At: Point{192, 352}, Host: true, Lines: []string{"Emil: I've laid five places. She says that four would be correct."}, News: []Hearsay{
		{"deck", []string{"Deck Chair: Somebody asked if this seat is taken. I nearly fell over."}},
		{"lastword", []string{"Actually: This table is not quite round. I am sitting at it anyway."}},
	}},
	{Key: "chess", Name: "Chess", At: Point{200, 140}, Stop: &Stop{
		Before: "deck", At: Point{204, 148}, Touch: Point{236, 172}, Gold: 150,
		Hint:  "A game of chess, half played",
		Text:  "White has won. It was explained to Black.",
		Later: "Somebody has set up the pieces again.", When: wentTo("deck"),
	}},
	{Key: "deck", From: "roundtable", At: Point{132, 128}, Way: []Point{{168, 262}, {200, 140}}},
	{Key: "blackboard", Name: "Blackboard", At: Point{232, 104}, Stop: &Stop{
		Before: "lecture", At: Point{228, 96}, Touch: Point{218, 90}, Supplies: 5,
		Hint:  "One question on the blackboard",
		Text:  "Any questions? Below it somebody has written: No.",
		Later: "The no has been wiped away.", When: since("lastword"),
	}},
	{Key: "lecture", From: "deck", At: Point{284, 120}, Way: []Point{{232, 104}}},
	{Key: "lastword", At: Point{408, 116}, Way: []Point{{356, 112}}},
	{Key: "corridor", Name: "Our corridor", From: "threeship", At: Point{340, 324}, Way: []Point{{244, 338}, {284, 342}}, Soon: true},
	{Key: "concord", Name: "A white ship", From: "threeship", At: Point{432, 330}, Way: []Point{{380, 306}}, Soon: true},
}

// lastAchievements count for all three acts on this map.
var lastAchievements = []Achievement{
	{Key: "foes", Name: "Full Table", Text: "Meet 250 foes on the three ships", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Without Being Asked", Text: "Finish 300 moves perfectly on the three ships", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Barely Convinced", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "A Fair Point", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "All Opinions", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Agreed, for Once", Text: "Finish every challenge of this world", count: challengesDone},
}

var lastFinds = []Part{
	{Key: "guest_book", Area: "deck", Name: "Guest book", Clue: "In the guest book: I had a lovly time. (lovely)",
		Lines: []string{"Dictionary: One guest did write to us. I corrected his letter, and he never came back for it."}},
	{Key: "bent_pointer", Area: "lecture", Name: "Bent pointer", Clue: "It points at itself now, and it seems relieved.",
		Lines: []string{
			"Pointer: You have passed. I did not expect that, and I wrote the test.",
			"Pointer: She is at the very front. She always is.",
		}},
}

var lastVisits = []Scene{
	{Key: "lovly", After: "deck", Slides: []Slide{
		{Key: "last_lovly", Lines: []string{
			"Tau: He only wanted to say that he had a lovely time.",
			"Riva: And all he got back was a red mark.",
		}},
	}},
}

var (
	lastArrival = Scene{Key: "third_ship", Slides: []Slide{
		{Key: "last_pointed_ship", Lines: []string{
			"Ship: Is that one of us?",
			"Actually: I am the third, counted from the left. My name is Actually.",
		}},
		{Key: "last_into_the_wind", Lines: []string{
			"Tau: What a beautiful ship you are.",
			"Actually: The word is symmetrical. But thank you.",
		}},
		{Key: "last_cabins", Lines: []string{
			"Riva: There are two hundred cabins in here, and not one guest.",
			"Actually: Two hundred and four, to be exact.",
			"Tau: Why did they all leave?",
			"Actually: Every one of them was wrong about something, and I told them so.",
			"Actually: One was wrong about the way to the exit. It took him two days.",
		}},
		{Key: "last_bowl", Lines: []string{
			"Emil: Come over to our ship. We're having soup.",
			"Actually: That is a stew. And I am busy being right.",
			"Emil: With who?",
			"Actually: With whom.",
		}},
		{Key: "last_sleeve", Lines: []string{
			"Riva: Nobody's eaten with her for years.",
			"Tau: She must be very lonely.",
			"Riva: If you tell her that, she'll correct it.",
			"Riva: Let's go in and find where her voice comes from. I'd like to ask her properly, to her face.",
		}},
	}}
	// lastEnding tells about the soup, which the whole saga has waited for.
	lastEnding = Scene{Key: "last_word", Slides: []Slide{
		{Key: "last_open_doors", Stands: 2 * time.Second},
		{Key: "last_finger_sinks", Lines: []string{
			"Riva: We've got soup, and it's too salty. Could you help us?",
			"Actually: It needs a potato.",
			"Tau: Would you come and show us how much of one?",
		}},
		{Key: "last_porthole", Lines: []string{
			"Actually: Half a potato, peeled. It soaks up some of the soup, and the salt goes with it.",
			"Actually: Then you add water, which is what really helps.",
			"Riva: You're right about that.",
		}},
		{Key: "last_steaming_pot", Lines: []string{"Actually: I have nothing to add."}},
		{Key: "last_two_at_the_pot", Lines: []string{
			"Riva: So my soup was too salty. All this time.",
			"Tau: A little.",
			"Riva: You knew, and you still asked for seconds?",
			"Tau: I was afraid you'd stop cooking.",
			"Riva: I was waiting for you to say something. I thought you couldn't taste it any more.",
			"Tau: I could taste it.",
			"Riva: Every evening?",
			"Tau: Every evening. I like the evenings.",
		}},
		{Key: "last_soup_queue", Lines: []string{
			"Inspector Stamp: I always took you for decoration.",
			"Footnote: Most people do. They never read down here.",
		}},
		{Key: "last_logbook", Lines: []string{"Two hundred and four cabins.", "One is taken."}},
		{Key: "last_cabin_117", Stands: 2 * time.Second},
	}}
	afterLast = Scene{Key: "after_place_cards", Slides: []Slide{
		{Key: "last_place_cards", Lines: []string{
			"Agreeable: One chair is for the magpie, and one is for the inspector.",
			"Agreeable: If they all agree with each other, nobody will ever have to go home.",
		}},
	}}
)

// threeShips is the world of this act and of the two after it.
var threeShips = World{
	ID: "ships", Name: "Three Ships", Areas: lastAreas, Finale: lastWord, Spots: lastSpots,
	After: "furnace", Rank: 30, Arrival: lastArrival, Ending: lastEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: lastTale, Aims: Aims{
		Fly:   "Bring a pencil to the third ship",
		Each:  []string{"Find out why nobody lives on this ship", "Find the ship's voice"},
		Fight: "Get her to come to dinner",
		Done:  "Somebody lives in cabin 117",
	}, Achievements: lastAchievements,
}

var (
	lastEvenings = []lineOfDay{
		{Key: "act21_word", World: "ships", Lines: []string{"Ship: My sister has a word for how tonight went. I did not ask her for it."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("lastword") }},
		{Key: "act21_hat", World: "ships", Lines: []string{
			"Emil: She corrected my hat.",
			"Tau: What was wrong with it?",
			"Emil: She says it's a lid.",
		}, When: until("lastword"), Soon: true},
		{Key: "act21_tomorrow", World: "ships", Lines: []string{
			"Riva: I looked up \"tomorrow\" in that book.",
			"Tau: What does it say?",
			"Riva: It says I should be more patient.",
		}, When: since("deck")},
	}
	lastMornings = []lineOfDay{
		{Key: "morning_seven_things", World: "ships", Lines: []string{"Actually: Here are seven things for your trip. You will forget one of them."}},
	}
)

// lastAct is all of it.
var lastAct = Act{
	World: threeShips,
	Gems: []Gem{
		{Set: setByID("deck"), Stone: "Pyrite", Talk: "It isn't gold, and she told everybody.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("lecture"), Stone: "Calcite", Talk: "It shows everything twice, but not the price.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"deck":    "It was in cabin 117, with a note that says I'm late.",
		"lecture": "It was the right answer to question four.",
	},
	Rare:   []string{"deck_strike", "lecture_chalk"},
	Nights: lastNights,
	Bosses: map[string]Master{
		"deck":     {Moves: dictionarySkills, Trick: newDictionary},
		"lecture":  {Moves: pointerSkills, Trick: newPointer},
		"lastword": {Moves: figureheadSkills, Trick: newFigurehead},
	},
	Finds:    lastFinds,
	Visits:   lastVisits,
	Voices:   []string{"Actually", "Dictionary", "Pointer", "Deck Chair", "Footnote"},
	Evenings: lastEvenings,
	Mornings: lastMornings,
	Gossip: []Hearsay{
		{"deck", []string{"Miller: I've always spelt it \"bred\", and it rises anyway."}},
		{"lastword", []string{"Smith: Your third ship counted my rivets, and I was one short. The baby had it."}},
	},
	Last:      addition{Scene: afterLast, In: lastEnding.Key, Lead: "This was that same evening, at a very long table."},
	Souvenirs: []Souvenir{{"half_pencil", lastEnding.Key, "", ""}},
	Outfits:   []outfit{{scene: lastEnding.Key, figure: "partner_slate", hers: true}},
	Region:    "Quiet Stars", Planet: Planet{Key: "ships", Veil: "small"},
	Guide: []lesser{{guideCorrection, correctedKey, "check"}},
}
