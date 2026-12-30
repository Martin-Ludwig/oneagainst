package core

import "time"

// All names, texts and numbers of the fourth act of the sixth saga: a court in a sewing
// basket, where every foe has a title. The rules are in titles.go.

const (
	unmovedFoe   = 10 // Shield at the start
	unmovedHero  = 6
	servedMore   = 25              // percent, for the first costly hit
	punctualFast = 10              // percent
	wellFedEvery = 4 * time.Second // the foe
	wellFedHeals = 2               // HP, the hero with every costly hit

	titlesOfTheDuke = 3  // he loses one at every quarter of his HP, or by a stolen move
	bareFaster      = 33 // percent
	bareSofter      = 33 // percent

	snipFirst = 4 * time.Second // Madam Pinking
	snipEvery = 8 * time.Second
	snipShows = time.Second
	snipLoads = 50          // percent of the time
	snipHits  = 75          // percent of the damage
	snipStops = time.Second // she snaps at nothing

	titleUnmoved  = "The Unmoved"
	titleServed   = "The Twice Served"
	titlePunctual = "The Punctual"
	titleWellFed  = "The Well Fed"

	titleKey  = "won_with_a_title"
	snipKey   = "snipped_hits"
	costlyKey = "costly_hits"
	titleSeen = "title_seen"

	textItSuitsYou  = "Riva: It suits you, Your Unmovedness. You can keep it for one more fight."
	textItPinchedMe = "Duke Bodkin: Keep it. It always pinched me anyway."
	textAllThereIs  = "Duke Bodkin: So this is all there is of me. I am thin, but I am very quick."
	textCutItShort  = "Riva: She's cut it short. It comes faster now, but it's weaker."
	textMuchTooQui  = "Madam Pinking: You are much too qui-"
)

var guideTitles = guideText{"titles", "Titles", "Every foe here has a title that makes it stronger. Beat the foe, and the title is yours for the next fight."}

// The skills of the bosses are plain, their rules make the difference.
var bodkinSkills = []*Skill{
	{ID: "bodkin_prick", Name: "Prick", Slot: Auto, Color: "#C0C8D8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Prick", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "bodkin_family_business", Name: "Family Business", Slot: Free, Color: "#D8B0C8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Family Business", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var pinkingSkills = []*Skill{
	{ID: "pinking_snippet", Name: "Snippet", Slot: Auto, Color: "#784868", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Snippet", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "pinking_cut_it_off", Name: "Cut It Off", Slot: Free, Color: "#F0E0E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Cut It Off", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	pinsLabel     = kindOf("mail", "label").strong(10)
	pinsPatchwork = kindOf("neon", "patchwork").strong(10)
	ribbonsNeedle = kindOf("pins", "needle_guard").strong(11)
	ribbonsTape   = kindOf("square", "tape_measure").strong(11)
	ribbonsUsher  = kindOf("mesmer", "usher").strong(11)
)

var titleAreas = []Area{
	{Set: setByID("pins"), Trick: newTitles, Also: []func() Trick{newKnot}, Hails: []string{"Needle Guard: I've only got one eye, but it's enough to see your shoes."}, After: "crumbs", Rank: 55,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Front Stairs", "Back Stairs"}, Line: "Label: The front stairs have dukes. The back has pins."},
		Supplies: 9, Stages: 10, Gold: 68, Guests: []EnemyKind{pinsLabel, pinsPatchwork}, Words: []string{
			"Duke Bodkin: What a lovely coat. It hides you so well. I am her brother, and I look after her guests.",
			"Tau: Thank you. We're expected for tea.",
			"Duke Bodkin: You are. Your weapons are not. Nobody walks up to my sister with something sharp in his hand.",
			"Riva: You're a needle.",
			"Duke Bodkin: I am family. Leave them with me, or I shall have to be very unpleasant and then apologise.",
			"Tau: We'd rather keep them. The last time we handed something in, it took us ages to get it back.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Duke Bodkin")},
			{"titles", counted(titleKey, 20, "Win 20 fights with a title")},
			{"drifted", onlyRoad("Always take the back stairs")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("ribbons"), Trick: newTitles, Also: []func() Trick{newKnot}, Opening: titleYouMay, After: "pins",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Silk", "The Velvet"}, Line: "Usher: The silk's quicker, sir. The velvet's more polite."},
		Supplies: 9, Stages: 10, Gold: 69, Guests: []EnemyKind{ribbonsNeedle, ribbonsTape, ribbonsUsher}, Words: []string{
			"Madam Pinking: I am her maid. Whoever bows to the Countess gets a candle. You have not bowed.",
			"Riva: What happens to the people outside who don't bow?",
			"Madam Pinking: They have no candle. It is very simple, and it keeps the hall nice and quiet.",
			"Tau: I don't mind bowing. I'm quite good at it.",
			"Riva: We don't bow to somebody who makes people sit in the dark.",
			"Madam Pinking: Then you are not guests, and I cut off whatever hangs out.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Madam Pinking")},
			{"snip", counted(snipKey, 4, "Hit with 4 snipped skills")},
			{"drifted", onlyRoad("Always take the velvet")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var titleNights = map[string][]Night{
	"pins": {
		{
			Name:     "Fresh titles",
			Foes:     []EnemyKind{kindOf("pins", "needle_guard"), kindOf("pins", "needle_guard"), pinsLabel, kindOf("pins", "hook_and_eye")},
			Champion: kindOf("pins", "needle_guard").as("Needle the Second", 155, "basic_jab", "pins_thimble", "basic_kick"),
		},
		{
			Name:     "A couple's quarrel",
			Foes:     []EnemyKind{kindOf("pins", "hook_and_eye"), pinsPatchwork, kindOf("pins", "hook_and_eye"), kindOf("pins", "needle_guard")},
			Champion: kindOf("pins", "hook_and_eye").as("Oldest Couple", 175, "basic_blade", "pins_cushion", "basic_heavy"),
		},
	},
	"ribbons": {
		{
			Name:     "Too much bowing",
			Foes:     []EnemyKind{kindOf("ribbons", "ribbon"), kindOf("ribbons", "ribbon"), ribbonsUsher, ribbonsNeedle},
			Champion: kindOf("ribbons", "ribbon").as("Deepest Bow", 160, "basic_jab", "ribbons_bow", "basic_heavy"),
		},
		{
			Name:     "Fitting day",
			Foes:     []EnemyKind{ribbonsTape, kindOf("ribbons", "ribbon"), ribbonsTape, ribbonsUsher},
			Champion: ribbonsTape.as("Strictest Tape", 165, "basic_jab", "ribbons_shears", "basic_heavy"),
		},
	},
}

// titleTale holds nothing up.
var titleTale = Tale{
	{"wear_my_titles", "Label", "Could you wear my titles for a bit, to see if they fit anybody?", countUp(titleKey, 12, "pins", "Win 12 fights with a title", "fights"), Reward{Gold: 1020, Supplies: 6},
		[]string{"Label: I write them all day, and then dukes wear them. Win twelve fights in one, and see if it itches."},
		[]string{"Label: You wore them well. One of them was upside down, but that's how fashion starts."}},
	{"room_to_dance", "Hook and Eye", "We'd like to dance. Could you win us a bit of room?", winFights(15, "pins"), Reward{Gold: 1020, Supplies: 6},
		[]string{
			"Hook: We've been married for forty years.",
			"Eye: And in all that time nobody's cleared the floor for us.",
		},
		[]string{
			"Hook: That was wonderful. I was leading.",
			"Eye: You were not.",
		}},
	{"tie_up_politely", "Ribbon", "Would you help me tie up twenty of them? Politely, of course.", beatFoes(20, "ribbons"), Reward{Gold: 1040, Supplies: 6},
		[]string{"Ribbon: They have to hold still for a bow, and they only do that when they're lying down."},
		[]string{"Ribbon: They look like presents. The Countess unwrapped one, and she wasn't pleased."}},
	{"stretch_a_little", "Tape Measure", "Could you stretch for me? I'd like to know how tall you are.", countUp(costlyKey, 30, "ribbons", "Hit with 30 costly skills", "hits"), Reward{Gold: 1040, Supplies: 6},
		[]string{"Tape Measure: You're longest when you swing something big. Thirty of those, and I'll have a good average."},
		[]string{"Tape Measure: Two spoons, exactly. Speck told me that at the start, but I wanted to be sure."}},
}

var titleSpots = []Spot{
	{Key: "one_biscuit", Name: "Thimble", From: "crumbs", At: Point{216, 236}, Hidden: true, Stop: &Stop{
		Before: "pins", At: Point{216, 220}, Touch: Point{216, 224}, Gold: 150,
		Hint:  "A thimble, upside down",
		Text:  "Somebody keeps one biscuit in it.",
		Later: "Now there are two biscuits in it, and a napkin.", When: since("pins"),
	}},
	{Key: "pins", From: "crumbs", At: Point{144, 212}, Way: []Point{{216, 236}}},
	{Key: "turquoise_thread", Name: "Thread", From: "pins", At: Point{232, 148}, Hidden: true, Stop: &Stop{
		Before: "ribbons", At: Point{232, 132}, Touch: Point{232, 136}, Supplies: 5,
		Hint:  "Turquoise thread, sorted by length",
		Text:  "The tag says: For the weather, with our respect.",
		Later: "Riva: So that's who's been tidying it all these years.", When: since("ribbons"),
	}},
	{Key: "ribbons", From: "pins", At: Point{312, 124}, Way: []Point{{152, 132}, {232, 148}}},
}

var titleFinds = []Part{
	{Key: "thimble_vest", Area: "pins", Name: "Thimble vest", Clue: "It was made to be poked.",
		Lines: []string{
			"Duke Bodkin: That was a lovely fight. I shall deny it, of course.",
			"Tau: May we go in now?",
			"Duke Bodkin: She has been watching you since the gate. Do try the biscuits.",
		}},
	{Key: "guest_list", Area: "ribbons", Name: "Guest list", Clue: "The names are on the left. On the right it says what each of them owes her.",
		Lines: []string{
			"Madam Pinking: The Countess will see you now, but not",
			"Tau: But not what?",
		}},
}

var (
	titleArrival = Scene{Key: "tea_is_at_four", Slides: []Slide{
		{Key: "title_tea_is_at_four", Button: "Open it", Lines: []string{"On the card: Tea is at four. Please come alone, and please be impressed."}},
		{Key: "title_sewing_basket", Lines: []string{
			"Tau: Isn't that your sewing basket?",
			"Riva: Yes. I left it tidy, and now it's even tidier.",
			"Speck: Everybody who bows to her gets a candle. That's why it's so bright in there.",
		}},
		{Key: "title_hard_biscuits", Lines: []string{
			"Label: You can't go in without a title. They'd give you the hard biscuits.",
			"Tau: Where do we get one?",
			"Label: From somebody who's got one now. You'll have to take it off them.",
		}},
	}}
	titleYouMay = Scene{Key: "you_may_later", Slides: []Slide{
		{Key: "title_you_may_later", Lines: []string{
			"Tau: Good afternoon. We'd like to speak to the Coun-",
			"Madam Pinking: You may. Later.",
		}},
	}}
	titleEnding = Scene{Key: "the_tea", After: "ribbons", Slides: []Slide{
		{Key: "title_fewer_pins", Lines: []string{
			"Countess Crumb: Do sit down. That chair has fewer pins than the other one.",
			"Countess Crumb: I hear that you met my brother. He is a darling, and he will stab you in the back.",
		}},
		{Key: "title_so_dark_outside", Lines: []string{"Tau: May I ask you something? Why is it so dark outside?"}},
		{Key: "title_they_stop_chewing", Lines: []string{"Countess Crumb: Is it dark? I would not know. I always have a candle."}},
		{Key: "title_two_titles", Lines: []string{
			"Countess Crumb: I would like to give you two titles, a room, and as much light as you want.",
			"Riva: And what do you want from us?",
			"Countess Crumb: You are tall, so people will believe you. Tell them that the giants are dangerous.",
		}},
		{Key: "title_the_rest_as_well", Lines: []string{
			"Tau: They did kick the sky. That's true.",
			"Countess Crumb: You see? I am only asking you to say what everybody saw.",
			"Tau: But then I'd have to tell them the rest as well. They didn't know that anybody lives here.",
			"Countess Crumb: Nobody buys a candle because of the rest.",
		}},
		{Key: "title_unusual_ring", Lines: []string{"Riva: That's an unusual ring. Where did you find it?"}},
		{Key: "title_one_candle_out", Stands: 3 * time.Second},
		{Key: "title_screw_from_a_handle", Lines: []string{
			"Riva: That isn't a ring. It's the screw from a handle.",
			"Speck: Then she knows what happened to our sun.",
			"Tau: And she's been selling candles ever since.",
		}},
		{Key: "title_logbook", Lines: []string{"Tea with a Countess. The biscuits were good, and that was all."}},
	}}
	titleAfter = Scene{Key: "after_the_big_drawer", Slides: []Slide{
		{Key: "title_the_big_drawer", Lines: []string{"Countess Crumb: Nobody is to go near the big drawer. Do you hear me? Nobody."}},
	}}
)

var (
	titleEvenings = []lineOfDay{
		{Key: "act45_four_holes", World: "stove", Lines: []string{
			"Tau: My chair's a button.",
			"Riva: Mine's got four holes. Sit down carefully.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["pins"] > 0 && !p.beaten("ribbons") }},
		{Key: "act45_a_pin_fell", World: "stove", Lines: []string{
			"Tau: I was The Unmoved today.",
			"Riva: You jumped when a pin fell down.",
			"Tau: It was a big pin.",
		}, When: since("pins"), Soon: true},
		{Key: "act45_both_are_true", World: "stove", Lines: []string{
			"Tau: She was right about the kicking.",
			"Riva: Yes. And she sells candles to people who are sitting in the dark. Both are true.",
		}, When: since("ribbons"), Soon: true},
	}
	titleMornings = []lineOfDay{
		{Key: "morning_back_by_friday", World: "stove", Lines: []string{"On the card: This is a gift. Please pay it back by Friday."}, When: since("pins")},
	}
)

// titleAct is all of it.
var titleAct = Act{
	Sequel: &Sequel{
		World: "stove", Area: "pins", Last: "ribbons", From: "pins", Scene: titleArrival,
		Each: []string{
			"Go to tea with the Countess",
			"Get past her maid",
		}, Home: titleEnding, Done: "Look for the handle of the sun", Gentle: true,
	},
	Areas: titleAreas,
	Spots: titleSpots,
	Host:  titleTale,
	Gems: []Gem{
		{Set: setByID("pins"), Stone: "Epidote", Talk: "It's the green that never matches.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("ribbons"), Stone: "Pietersite", Talk: "It looks like a ribbon in a storm.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"pins":    "Label: I hereby name this tin the Half Loaf of Honour.",
		"ribbons": "Riva: Somebody's eaten one corner, very politely, and left a napkin.",
	},
	Rare:   []string{"pins_cushion", "ribbons_shears"},
	Nights: titleNights,
	Bosses: map[string]Master{
		"pins":    {Moves: bodkinSkills, Trick: newBodkin},
		"ribbons": {Moves: pinkingSkills, Trick: newPinking},
	},
	Finds:    titleFinds,
	Voices:   []string{"On the card", "Hook", "Eye"},
	Evenings: titleEvenings,
	Mornings: titleMornings,
	Gossip: []Hearsay{
		{"pins", []string{"Smith: I can't find my thimble anywhere. The baby says it's gone to a party, and I'm starting to believe it."}},
	},
	Last: addition{Scene: titleAfter, In: titleEnding.Key, Lead: "This was that night, without a candle."},
	Guide: []lesser{
		{guideTitles, titleSeen, "shield"},
	},
}
