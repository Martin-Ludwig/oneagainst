package core

import "time"

// All names, texts and numbers of the third act of the third saga: a town in which
// everybody praises everything. It is the second place on the Smooth Road. Its rules are in
// sugar.go.

const (
	bakingContest = "baking"          // the finale
	whatTheyThink = "what_they_think" // the request that opens it

	// Every foe pays compliments, except the Portrait.
	praiseFirst = 1500 * time.Millisecond
	praiseEvery = 5 * time.Second
	praiseGood  = 20 // percent more damage of whoever is praised for their strength
	praiseSlow  = 15 // and so much slower
	praiseQuick = 15 // the same the other way round
	praiseWeak  = 15
	praiseTurns = 2 // so many pressed skills turn a compliment down, or a perfect one

	glossFirst = 3 * time.Second
	glossEvery = 9 * time.Second
	glossLasts = 4500 * time.Millisecond
	glossSkill = 30 // percent more
	glossBasic = 50 // percent less

	tideOfLayer  = 50 // percent more for big moves of both
	stampOfLayer = 50 // percent less for them
	lastLayer    = 50 // percent that its bar runs slower

	BakeNeed   = 24
	BakeTaste  = 5 // after so many the Baker tries it
	bakeTastes = 2 * time.Second
	bakeAhead  = 2  // so far in front he waits
	bakeWaits  = 70 // percent that he is slower then

	refusedKey = "refused"
	praisedKey = "praised_wins"
	betterKey  = "better_cake"
	flawless   = "perfect_ingredients"

	praiseKey = "compliment" // was heard once, opens the page of the guide
	turnedKey = "turned_down"

	textHitHarder  = "Riva: You hit harder now, but you've got slower."
	textReallyNot  = "Tau: Thank you, but I'm really not."
	textNoPaint    = "Portrait: I've run out of paint, so now we all look like ourselves."
	textBadWeek    = "The Cake: I'm sorry about that layer, it was a bad week."
	textFirstLayer = "The Cake: This is my first layer, and there's no soap in it."
	textTakeTime   = "Baker: Take your time. I want to see what you do with the butter."
	textIdEatYours = "Baker: I was faster, but yours is the one I'd eat."
)

// layersOf are the percents of its HP at which the layers of the Seventh Layer end, from the
// top. The second, the fourth and the sixth have a rule.
var layersOf = [...]int{90, 70, 60, 40, 30, 10, 0}

var guidePraise = guideText{"compliments", "Compliments", "A compliment makes one thing better and another one worse. Finish a skill perfectly to turn it down, or use two skills."}

var portraitSkills = []*Skill{
	{ID: "portrait_brush", Name: "Brush", Slot: Auto, Color: "#B898E0", Spark: "#FFF4D8", Stages: []Move{
		{Name: "Brush", Time: 850 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "portrait_varnish", Name: "Varnish", Slot: Free, Color: "#F4D070", Spark: "#FFFFF0", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Varnish", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var layerSkills = []*Skill{
	{ID: "layer_crumb", Name: "Crumb", Slot: Auto, Color: "#ECC09C", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Crumb", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "layer_slice", Name: "Big Slice", Slot: Free, Color: "#8CD0C8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Big Slice", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// bakerSkills hurt nobody. The first is one ingredient and the second two.
var bakerSkills = []*Skill{
	{ID: "baker_knead", Name: "Knead", Slot: Auto, Color: "#ECC09C", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Knead", Time: 1125 * time.Millisecond},
	}},
	{ID: "baker_recipe", Name: "Old Recipe", Slot: Free, Color: "#F4D070", Spark: "#FFFFF0", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Old Recipe", Time: 2250 * time.Millisecond, Big: true},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	avenueLabel    = kindOf("mail", "label").strong(26)
	avenueYesBird  = kindOf("hedge", "yesbird").strong(27)
	bakeryApplause = kindOf("avenue", "applause").strong(24)
	bakeryDumpling = kindOf("kitchen", "dumpling").strong(24)
	bakeryToast    = kindOf("fire", "toast").strong(24)
)

// sugarAreas lie on the Smooth Road, see its sequel.
var sugarAreas = []Area{
	{Set: setByID("avenue"), Trick: newCompliments, After: "pass", Rank: 26, Opening: sugarArrival,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Flower Side", "Shouting Side"}, Line: "Townsfolk: Both sides are lovely. That side is lovely and loud."},
		Supplies: 9, Stages: 10, Gold: 38, Guests: []EnemyKind{avenueLabel, avenueYesBird}, Words: []string{
			"Portrait: Chin up. A little more to the left. There, you're beautiful.",
			"Tau: You've made me taller than I am.",
			"Portrait: Everybody's taller in my pictures. I painted the whole town nicer than it was, and people cried.",
			"Riva: And then?",
			"Portrait: Now they only look at my picture. When a roof fell in, they said it was fine in the painting.",
			"Tau: We'd like to ask them to look out of the window.",
			"Portrait: Then nobody would need my picture any more, so I can't let you do that. Now hold still, both of you.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Portrait")},
			{"refuse", counted(refusedKey, 10, "Turn down 10 compliments")},
			{"drifted", onlyRoad("Always take the Shouting Side")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("bakery"), Trick: newCompliments, After: "avenue",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Past the Shelves", "Past the Ovens"}, Line: "Baker: The ovens are quicker, but they're hot, and so are the cooks."},
		Supplies: 9, Stages: 10, Gold: 38, Guests: []EnemyKind{bakeryApplause, bakeryDumpling, bakeryToast}, Words: []string{
			"The Cake: Oh, visitors. Please don't come any closer. I'm so sorry about the smell.",
			"Riva: The cake can talk.",
			"The Cake: I've had two years to learn. I'm mostly soap by now, they cheer for every slice, and I feel awful.",
			"Tau: Does the baker know?",
			"The Cake: Every evening he asks me how I taste. I always say lovely, because I can't bring myself to tell him.",
			"Tau: If we try a piece, we can tell him. Just a small one from the edge.",
			"The Cake: You'd have to start at the top, and there's a candle in that layer. I can't let you eat that.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Seventh Layer")},
			{"praise", counted(praisedKey, 5, "Win 5 fights while praised")},
			{"noheal", winWithHeals(5)},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(75 * time.Second))},
		}},
	{Set: &Set{
		ID: bakingContest, Name: "The Baking Contest", Place: "The Market Square", Color: "#ECC09C", Spark: "#FFF8E8",
		Boss: EnemyKind{ID: "baker", Name: "The Baker", HP: 100, Power: 100, Pause: 380 * time.Millisecond},
	}, After: "bakery", Quest: whatTheyThink, Stages: 1, Gold: 14, Duel: true, Opening: sugarPlate, Words: []string{
		"Baker: I've waited two years for somebody to say that. Now bake against me, and show me how it's done.",
	}, Challenges: []Challenge{
		{bossKey, finishTheCake()},
		{"better", counted(betterKey, 1, "Bake a better cake than the Baker")},
		{"flawless", hard(countedOnce(flawless, 5, "Add 5 perfect ingredients in one contest"))},
	}},
}

// finishTheCake is reached in both cases, because the Baker is happy either way.
func finishTheCake() Goal {
	g := beatBoss("The Baker")
	g.Text = "Bake a cake against the Baker"
	return g
}

var sugarNights = map[string][]Night{
	"avenue": {
		{
			Name:     "Standing ovation",
			Foes:     []EnemyKind{kindOf("avenue", "applause"), kindOf("avenue", "applause"), kindOf("avenue", "bouquet"), avenueYesBird},
			Champion: kindOf("avenue", "applause").as("Longest Applause", 140, "avenue_popper", "avenue_curtsy", "basic_heavy"),
		},
		{
			Name:     "Birthday",
			Foes:     []EnemyKind{kindOf("avenue", "bouquet"), kindOf("avenue", "bouquet"), avenueLabel, kindOf("avenue", "applause")},
			Champion: kindOf("avenue", "bouquet").as("Biggest Bouquet", 145, "basic_jab", "avenue_bow", "basic_guard"),
		},
	},
	"bakery": {
		{
			Name:     "Bitter batch",
			Foes:     []EnemyKind{kindOf("bakery", "bitter_almond"), kindOf("bakery", "bitter_almond"), bakeryToast, bakeryApplause},
			Champion: kindOf("bakery", "bitter_almond").as("Most Honest Almond", 145, "basic_jab", "bakery_floor", "basic_kick"),
		},
		{
			Name:     "Leftovers",
			Foes:     []EnemyKind{bakeryDumpling, bakeryDumpling, bakeryToast, kindOf("bakery", "bitter_almond")},
			Champion: bakeryDumpling.as("Day-Old Dumpling", 140, "bakery_pin", "bakery_bubbles", "basic_heavy"),
		},
	},
}

// sugarTale is the gate to the finale: at last somebody asks what people really think.
var sugarTale = Tale{
	{whatTheyThink, "Bitter Almond", "Could you ask them what they really think of me?", landCostly(40, "bakery"), Reward{Gold: 560, Supplies: 6}, []string{
		"Bitter Almond: They tell me I'm lovely, and then they hide me behind the flour. I'd like to know why.",
	}, []string{
		"Tau: They say you're bitter, and that one of you can spoil a whole cake.",
		"Bitter Almond: Finally. Did they say anything else?",
		"Riva: That a tiny bit of you is what's missing in it.",
		"Bitter Almond: You see? They'd never have told me that part without the first one. Go and tell the baker, too.",
	}},
}

// sugarSpots take the place of the shut one behind the tunnel.
var sugarSpots = []Spot{
	{Key: "roadbend", Name: "Statue", From: "pass", At: Point{380, 224}, Hidden: true, Stop: &Stop{
		Before: "avenue", At: Point{388, 330}, Touch: Point{388, 340}, Gold: 150,
		Hint:  "A statue of everybody",
		Text:  "On the base: Equally beautiful.",
		Later: "Somebody drew the real noses.", When: since(bakingContest),
	}},
	{Key: "avenue", From: "pass", At: Point{396, 256}, Way: []Point{{292, 188}, {352, 184}, {380, 224}}},
	{Key: "prizes", Name: "Shelf", From: "avenue", At: Point{444, 284}, Hidden: true, Stop: &Stop{
		Before: "bakery", At: Point{484, 330}, Touch: Point{484, 340}, Supplies: 5,
		Hint:  "A shelf of prizes",
		Text:  "Best cake, best cake, best soap.",
		Later: "The newest prize is for modesty.", When: wentTo("bakery"),
	}},
	{Key: "bakery", From: "avenue", At: Point{492, 256}, Way: []Point{{444, 284}}, Hidden: true},
	{Key: bakingContest, From: "bakery", At: Point{448, 168}, Way: []Point{{484, 204}}, Hidden: true},
	{Key: "roadend", Name: "Far down the road", From: "bakery", At: Point{556, 144}, Way: []Point{{516, 224}, {520, 184}}, Soon: true},
}

var sugarFinds = []Part{
	{Key: "sketch", Area: "avenue", Name: "Sketch", Clue: "The town, a little crooked and much prettier.",
		Lines: []string{
			"Portrait: This is how the town really looks. It's my best picture, and I never dared to show it.",
			"Tau: I like this one better. You can see that somebody lives behind that crooked window.",
		}},
	{Key: "first_recipe", Area: "bakery", Name: "First recipe", Clue: "On the card: Flour, eggs, butter. No soap.",
		Lines: []string{
			"The Cake: Tell them how I really taste. I can bear it now.",
			"Riva: Your bottom layer was good.",
			"The Cake: That one is from before the soap. I was hoping somebody would get down to it.",
		}},
}

var (
	sugarArrival = Scene{Key: "sugarloaf", Slides: []Slide{
		{Key: "sugar_dents", Lines: []string{
			"Townsfolk: What a lovely ship, and what lovely dents.",
			"Ship: Those are scratches.",
			"Townsfolk: Lovely scratches.",
		}},
		{Key: "sugar_armful", Lines: []string{
			"Tau: They clapped because I sat down.",
			"Riva: And before that?",
			"Tau: Because I stood up.",
		}},
		{Key: "sugar_everybodys_cake", Lines: []string{
			"Townsfolk: Everybody loves our cake. It has won every prize there is.",
			"Riva: Who else took part?",
			"Townsfolk: What a lovely question.",
			"Riva: Then why is nobody eating it?",
		}},
		{Key: "sugar_no_sleep", Lines: []string{
			"Baker: Come in here, quick, before they clap. Two years ago I dropped the soap in the dough.",
			"Tau: That can happen.",
			"Baker: They cheered. They said it was my best. So I put in more, and I've made it worse every day since.",
			"Riva: What's in it now?",
			"Baker: You don't want to know. There's a candle in it.",
		}},
		{Key: "sugar_medals", Lines: []string{
			"Riva: Why don't you tell them?",
			"Baker: I did tell them. They said I was too modest, and they gave me a medal for it. It's that one up there.",
		}},
		{Key: "sugar_in_the_way", Lines: []string{
			"Tau: Excuse me, we'd like to tell you something about the cake.",
			"Townsfolk: Nobody says anything bad about our cake. We'd much rather wrestle you.",
			"Tau: Then I'm afraid we'll have to wrestle until you listen.",
		}},
	}}
	// sugarPlate comes before the contest. The slices grow until somebody says the word.
	sugarPlate = Scene{Key: "first_slice", Slides: []Slide{
		{Key: "sugar_first_slice", Lines: []string{
			"Baker: The first slice goes to our guest. Good luck.",
			"The whole square holds its breath and its forks.",
		}, Button: "Terrible", Other: "Delicious", Again: []Look{
			{"sugar_larger", "Townsfolk: He loves it, bring him another slice."},
			{"sugar_largest", "The next slice is bigger."},
		}},
		{Key: "sugar_hug", Lines: []string{
			"Tau: This is terrible.",
			"Baker: Say that again.",
			"Tau: It's terrible. I'm sorry. It tastes of soap.",
			"Baker: Thank you. And what else is wrong with it?",
			"Tau: I think I bit into the candle.",
		}},
	}}
	sugarEnding = Scene{Key: "terrible_at_last", Slides: []Slide{
		{Key: "sugar_all_at_once", Lines: []string{
			"Townsfolk: It needs cinnamon.",
			"Townsfolk: It needs less of everything.",
			"Old woman: My grandmother used butter.",
			"Townsfolk: Your grandmother burnt hers every single time.",
			"Old woman: She did, and in all these years nobody has dared to tell me.",
		}},
		{Key: "sugar_lullaby", Lines: []string{
			"Riva: Where did you learn that song?",
			"Agreeable: You are right, it is pretty.",
			"Riva: That's not what I asked.",
		}},
		{Key: "sugar_empty_bowl", Lines: []string{
			"Riva: They sing that to the baby in Highbough.",
			"Tau: Maybe it's one that everybody knows.",
			"Riva: I don't know it.",
		}},
		{Key: "sugar_logbook", Lines: []string{"One cake, two years.", "Terrible, at last."}},
	}}
	afterSugar = Scene{Key: "after_painted_over", Slides: []Slide{
		{Key: "sugar_painted_over", Lines: []string{
			"Portrait: I painted over the hand in this one. It was much too big for the ship.",
			"Portrait: Nobody ever asked me whose it was.",
		}},
	}}
)

var (
	sugarEvenings = []lineOfDay{
		{Key: "act18_soup", World: "smooth", Lines: []string{
			"Riva: And what's wrong with my soup?",
			"Tau: It's a very warm soup.",
			"Riva: Tau.",
		}, When: since(bakingContest), Soon: true},
		{Key: "act18_burnt", World: "smooth", Lines: []string{"Baker: I saved you the burnt one. At least you know what's wrong with it."},
			When: func(p *Profile) bool { return p.LostInARow > 0 && wentTo("avenue")(p) && !p.beaten(bakingContest) }},
		{Key: "act18_tall", World: "smooth", Lines: []string{
			"Emil: A lady told me I'm wonderfully tall.",
			"Tau: How did that feel?",
			"Emil: Nice. Then I walked into a door frame.",
		}, When: func(p *Profile) bool { return wentTo("avenue")(p) && !p.beaten(bakingContest) }},
	}
	sugarMornings = []lineOfDay{
		{Key: "morning_cake", World: "smooth", Lines: []string{"Baker: This one's only a little bad. Tell me which part."}, When: since(bakingContest)},
	}
)

// sugarAct is all of it.
var sugarAct = Act{
	Sequel: &Sequel{
		World: "smooth", Area: "avenue", Last: bakingContest, From: "avenue", Scene: sugarArrival,
		Aim: "Find somebody who tells the truth", Each: []string{"Find somebody who tells the truth", "See what is in the cake", "Try the cake"},
		Home: sugarEnding, Done: "Sugarloaf says what it thinks",
	},
	Areas: sugarAreas,
	Spots: sugarSpots,
	Host:  sugarTale,
	Gems: []Gem{
		{Set: setByID("avenue"), Stone: "Rhodonite", Talk: "It's pink, and pink costs extra.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("bakery"), Stone: "Alabaster", Talk: "I licked this one to check, so it's cheaper.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"avenue": "They told me it was the finest tin ever found, and they hadn't opened it.",
		"bakery": "It was behind the soap, where the flour goes.",
	},
	Rare:      []string{"avenue_toss", "bakery_layers"},
	Souvenirs: []Souvenir{{"medal", sugarEnding.Key, "", ""}},
	Nights:    sugarNights,
	Bosses: map[string]Master{
		"avenue":      {Moves: portraitSkills, Trick: newPortrait},
		"bakery":      {Moves: layerSkills, Trick: newSeventhLayer},
		bakingContest: {Moves: bakerSkills, Trick: newBakingContest},
	},
	Finds:    sugarFinds,
	Voices:   []string{"Townsfolk", "Portrait", "The Cake"},
	Outfits:  []outfit{{scene: sugarEnding.Key, figure: "hero_bow"}},
	Evenings: sugarEvenings,
	Mornings: sugarMornings,
	Gossip: []Hearsay{
		{bakingContest, []string{"Miller: I told my dough it was too wet, and it rose all night to prove me wrong."}},
	},
	Last:  addition{Scene: afterSugar, In: sugarEnding.Key, Lead: "This was in Sugarloaf, after everybody had gone home."},
	Guide: []lesser{{guidePraise, praiseKey, "ribbon"}},
}
