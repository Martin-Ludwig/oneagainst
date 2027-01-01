package core

import (
	"maps"
	"time"
)

// All names, texts and numbers of the first world of the second saga: the two bring a whole
// month back to a place that has learned to live without it. content.go puts it together
// with the others.

const (
	heapHurts   = 24 // HP
	carrotHeals = 12
	// CarrotsAtFirst is how many the foe has in its coat.
	CarrotsAtFirst = 5

	whistleEvery  = 3500 * time.Millisecond
	whistleRaised = 700 * time.Millisecond // before it is blown one sees it coming
	whistleCue    = time.Second
	heroOffTurn   = 0.6 // times the damage
	heroOnCue     = 1.5
	foeOffTurn    = 0.5

	stitchEvery  = time.Second
	stitchHolds  = 13
	knitStitches = 3

	LidSteps      = 12
	gustEvery     = 6 * time.Second
	gustHurtsHero = 3
	gustHurtsFoe  = 8
	nanaPushes    = 2 * time.Second
	summerPushes  = 5 * time.Second
	summerSteps   = 2

	// TextAugust is the name of the bar once the lid is open.
	TextAugust = "August"

	textHeap         = "Sir Shovel: Hear ye, my heap of snow is not steady yet."
	textLastLayer    = "Sir Shovel: I shall add another layer, for the honoured guests."
	textBite         = "The Nose Dealer: Don't shake me while I'm eating."
	textEatsStock    = "The Nose Dealer: Careful, or my noses fall off. Then I have to sell them at half price."
	textWhistle      = "The Lifeguard: Rule 4, you may only go after a whistle."
	textNoRunning    = "The Lifeguard: Rule 1, no running, not even in a fight."
	textThreeRows    = "Nana Flake: Three rows of knitting and it's a scarf."
	textBehindMe     = "Nana Flake: Everybody behind me, lambs, hold hands."
	textPushTogether = "Nana Flake: You two lambs, push together with me."
)

// lidKey is how it is saved that the lid was seen flying open.
const lidKey = "words/lid"

// shovelPile is what only Sir Shovel can do.
var shovelPile = &Skill{ID: "shovel_pile", Name: "Snow Pile", Slot: Free, Loose: true, Color: "#B8DCF8", Spark: "#FFFFFF", Cooldown: 8 * time.Second, Stages: []Move{
	{Name: "Snow Pile", Time: 2400 * time.Millisecond, Energy: -2, Big: true, Cast: true, Effects: []Effect{{Do: doApply, Status: Shield, Amount: 30, To: bySelf}}},
}}

// dealerSkills are what a rabbit does that lives on carrots and sells them.
var dealerSkills = []*Skill{
	{ID: "dealer_kick", Name: "Hind Legs", Slot: Free, Color: "#D8B490", Spark: "#FFF0D8", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Hind Legs", Time: time.Second, Energy: -4, Big: true, Effects: []Effect{{Do: doDamage, Amount: 24}}},
	}},
	{ID: "dealer_carrot", Name: "Carrot", Slot: Heal, Loose: true, Color: "#FF9A3C", Spark: "#FFE8C0", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Carrot", Time: 1800 * time.Millisecond, Energy: -1, Big: true, Cast: true, Effects: []Effect{{Do: doHeal, Amount: 45}}},
	}},
}

// nana is right, and that is why she cannot be beaten.
var nana = EnemyKind{ID: "nana", Name: "Nana Flake", HP: 190, Power: 55, Pause: 500 * time.Millisecond, own: nanaSkills, knits: true}

// nanaSkills are all done with needles and wool.
var nanaSkills = []*Skill{
	jab("nana_needle", "Needle", "#C8D8F0", "#FFFFFF", 700, 7),
	{ID: "nana_knit", Name: "Knit", Slot: Free, Knits: true, Color: "#E8D0F8", Spark: "#FFFFFF", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Knit", Time: 4 * time.Second, Big: true, Cast: true, Effects: []Effect{{Do: doGainEnergy, Amount: 1}}},
	}},
	{ID: "nana_sleeves", Name: "Sleeves Up", Slot: Free, Color: "#F0A878", Spark: "#FFF0D8", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Sleeves Up", Time: 1500 * time.Millisecond, Energy: -4, Big: true, Effects: []Effect{{Do: doDamage, Amount: 24}}},
	}},
	{ID: "nana_mitten", Name: "Mitten", Slot: Free, Color: "#F07078", Spark: "#FFE0E0", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Mitten", Time: 800 * time.Millisecond, Energy: -2, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 8}, {Do: doApply, Status: Slow, Amount: 3, To: byFoe}}},
	}},
}

func init() {
	shovel, dealer, guard := &setByID("doors").Boss, &setByID("noses").Boss, &setByID("july").Boss
	shovel.heaps, shovel.own = true, []*Skill{shovelPile}
	dealer.nibbles, dealer.own = true, dealerSkills
	guard.whistles = true
}

// snowForks look the same in all areas, but no two areas split in the same places.
func snowForks(line string, before ...int) Forks {
	return Forks{Before: before, Names: [2]string{"Cleared", "Drifted"}, Line: line}
}

// augustAreas lead to a house that is warm.
var augustAreas = []Area{
	{Set: setByID("doors"), After: "drawer", Forks: snowForks("Emil: Sorry, you'll find better parcels on the drifted road.", 3, 6, 8), Supplies: 9, Stages: 10, Gold: 30, Opening: doorsOpening, Guests: []EnemyKind{
		kindOf("frost", "snowhare").strong(30), kindOf("fire", "wick").strong(31), kindOf("frost", "penguin").strong(30),
	}, Words: []string{
		"Sir Shovel: Hear ye, hear ye. This road is swept from end to end, for the guests.",
		"Tau: When are they coming?",
		"Sir Shovel: They wrote that they would come when it is warm.",
		"Sir Shovel: I have swept it every morning since. Nobody shall walk on it before they do.",
		"Riva: How long have you been sweeping?",
		"Sir Shovel: So long that I have worn out four shovel handles, alas.",
		"Tau: We just need to take a crate to town. We'd walk right at the edge.",
		"Sir Shovel: In those boots? Then if you want to use this road, you must fight me for it, alas.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Sir Shovel")},
		{"drifted", onlyDrifted()},
		{"perfects", perfectsInARow(5)},
		{"healthy", winHealthy(70)},
		{"time", hard(winWithin(65 * time.Second))},
	}},
	{Set: setByID("noses"), After: "doors", Quest: "nose", Forks: snowForks("Emil: That drift over there smells of lunch.", 2, 6, 9), Supplies: 9, Stages: 10, Gold: 30, Opening: nosesOpening, Guests: []EnemyKind{
		kindOf("frost", "ice_fisher").strong(29), kindOf("frost", "snowhare").strong(30),
	}, Words: []string{
		"The Nose Dealer: I've got straight noses and crooked ones. I sell them to the snow people, for ten each.",
		"The Nose Dealer: So you brought that warm crate. Now the noses fall off. I've sold sixty since yesterday.",
		"Tau: Then it's good for business.",
		"The Nose Dealer: But have you seen their faces, friend? They're melting.",
		"The Nose Dealer: If your August gets out, there won't be anybody left to wear a nose.",
		"Tau: You're right, and we never even asked you.",
		"Riva: So tell us where the crate would be safe.",
		"The Nose Dealer: Do I look like I give things away? If you beat me, I'll tell you who to ask.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Nose Dealer")},
		{"hungry", Goal{Text: "Stop a bite of the Nose Dealer", reached: func(r *Run) bool { return r.Hero.Deeds.Bites >= 1 }}},
		{"unhurt", unhurtFight()},
		{"noheal", hard(winWithHeals(3))},
		{"stops", stopBigMoves(3)},
	}},
	{Set: setByID("july"), After: "noses", Quest: "footprints", Forks: snowForks("Emil: Sorry, a parcel got lost in the deep snow.", 4, 6, 8), Supplies: 9, Stages: 10, Gold: 30, Opening: julyOpening, Guests: []EnemyKind{
		kindOf("noses", "sunshade"), kindOf("frost", "frozen_sailor").strong(30), kindOf("earth", "pebbler").strong(31),
	}, Words: []string{
		"The Lifeguard: Rule 1, no running. Rule 2, nobody slips while I watch.",
		"Tau: We'll walk.",
		"Riva: We need somewhere to put a summer, and that glass house looks like it would do.",
		"The Lifeguard: It would, and I guard the key.",
		"Tau: Then may we have it?",
		"The Lifeguard: Some people brought a stove here on a cart once. They only wanted to see if it worked.",
		"The Lifeguard: Rule 3, careless guests melt children.",
		"Tau: Did they?",
		"The Lifeguard: One boy lost an ear. He says it's quieter now.",
		"The Lifeguard: So I made thirteen rules. Nobody gets past the second. For the key, you must beat me.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Lifeguard")},
		{"whistle", Goal{Text: "Land 3 moves right after a whistle", reached: func(r *Run) bool { return r.Hero.Deeds.Cued >= 3 }}},
		{"perfects", perfectsInARow(5)},
		{"healthy", winHealthy(50)},
		{"time", hard(winWithin(65 * time.Second))},
	}},
}

// firstOfAugust is the evening on the market when the crate no longer holds.
var firstOfAugust = Area{
	Set: &Set{
		ID: "thaw", Name: "The First of August", Place: "The First of August", Color: "#FFC868", Spark: "#FFF6D8",
		Boss: nana,
	},
	After: "july", Quest: "towel", Stages: 1, Gold: 12, Duel: true, Lid: true,
	Won: "The lid is shut", Lost: "Have a rest. I will sit on the lid.",
	Challenges: []Challenge{
		{bossKey, Goal{Text: "Shut the lid", reached: (*Run).won}},
		{"scarf", winBeforeScarf()},
		{"lid", shutWithin(8 * time.Second)},
		{"noheal", winWithHeals(1)},
		{"time", hard(winWithin(20 * time.Second))},
	},
}

// augustNights are what else goes on in the snow.
var augustNights = map[string][]Night{
	"doors": {
		{
			Name:     "Post day",
			Foes:     []EnemyKind{kindOf("doors", "letterbox"), kindOf("doors", "letterbox"), kindOf("frost", "snowhare").strong(30), kindOf("frost", "penguin").strong(30)},
			Champion: kindOf("doors", "letterbox").as("Fullest Letterbox", 130, "basic_blade", "doors_mat", "basic_heavy"),
		},
		{
			Name:     "Candle walk",
			Foes:     []EnemyKind{kindOf("fire", "wick").strong(31), kindOf("fire", "wick").strong(31), kindOf("frost", "snowhare").strong(30), kindOf("doors", "letterbox")},
			Champion: kindOf("fire", "wick").strong(31).as("Most Polite Wick", 145, "fire_gloves", "doors_knock", "fire_flash"),
		},
	},
	"noses": {
		{
			Name:     "Sneezing season",
			Foes:     []EnemyKind{kindOf("noses", "pepper_mill"), kindOf("noses", "pepper_mill"), kindOf("frost", "snowhare").strong(30), kindOf("noses", "sunshade")},
			Champion: kindOf("noses", "pepper_mill").as("Loudest Sneeze", 135, "noses_tag", "noses_pepper", "basic_heavy"),
		},
		{
			Name:     "Shade sale",
			Foes:     []EnemyKind{kindOf("noses", "sunshade"), kindOf("noses", "sunshade"), kindOf("frost", "ice_fisher").strong(29), kindOf("noses", "pepper_mill")},
			Champion: kindOf("noses", "sunshade").as("Widest Sunshade", 130, "basic_jab", "noses_haggle", "noses_drop"),
		},
	},
	"july": {
		{
			Name:     "Beach games",
			Foes:     []EnemyKind{kindOf("july", "beach_ball"), kindOf("july", "beach_ball"), kindOf("earth", "pebbler").strong(31), kindOf("noses", "sunshade")},
			Champion: kindOf("july", "beach_ball").as("Highest Ball", 145, "july_volley", "basic_kick", "july_flop"),
		},
		{
			Name:     "Shore parade",
			Foes:     []EnemyKind{kindOf("frost", "frozen_sailor").strong(30), kindOf("frost", "frozen_sailor").strong(30), kindOf("noses", "sunshade"), kindOf("july", "beach_ball")},
			Champion: kindOf("frost", "frozen_sailor").strong(30).as("Sailor on Holiday", 130, "basic_blade", "july_snap", "basic_heavy"),
		},
	},
}

func init() { maps.Copy(nights, augustNights) }

// augustTale is told by three who hang their notes on the promenade.
var augustTale = Tale{
	{"nose", "Little one", "Please bring me a nose that stays on.", walkForks(9, "doors"), Reward{Gold: 280, Supplies: 5}, []string{
		"Little one: My nose fell off again! I sneezed, and it went down the hill, and it was my good one!",
		"Little one: Please bring me a nose that stays on.",
	}, []string{"Little one: Is it crooked? I love it! Everyone else's is straight!"}},
	{"footprints", "Sir Shovel", "Clear the market path, because guests may come.", beatFoes(20, "noses"), Reward{Gold: 300, Supplies: 5}, []string{
		"Sir Shovel: Hear ye. The market path must be cleared, for guests may come. They wrote that they would.",
		"Sir Shovel: I would do it, but I am guarding two footprints.",
	}, []string{"Sir Shovel: Hear ye, a guest came. It was a small one with a bag, and it left such fine footprints."}},
	{"towel", "The Lifeguard", "Rule 7, no towels left lying about in July.", haltThem(15, "july"), Reward{Gold: 320, Supplies: 5}, []string{
		"The Lifeguard: Rule 7, no towels left lying about in July.",
		"The Lifeguard: I have found nine this week. Put a stop to it, before somebody slips on one.",
	}, []string{"The Lifeguard: The towel with the anchor was mine. I broke rule 7 myself, how embarrassing."}},
	{"scarf", "Nana Flake", "Ask who still needs a scarf in this heat.", winRuns(1, "kitchen"), Reward{Gold: 340, Supplies: 5}, []string{
		"Nana Flake: That oven of yours sits in the sun all day and says it's fine. People who say that never are.",
		"Nana Flake: Ask who still needs a scarf in this heat, lamb.",
	}, []string{"Nana Flake: All my lambs said yes, and so did the oven. Its scarf has got a tassel."}},
}

// augustSpots lead from the ship along the promenade over the hills to the beach and
// back to the market.
var augustSpots = []Spot{
	{Key: "snowbank", Name: "Tiebreaker", At: Point{76, 300}},
	{Key: "promenade", Name: "Promenade", At: Point{152, 292}, Host: true, Lines: []string{"Little one: We sweep our snow. What do you do with yours?"}, News: []Hearsay{
		{"doors", []string{"Little one: Sir Shovel smiled, did you see it?"}},
		{"noses", []string{"Little one: Do you have a nose just for Sundays?"}},
		{"july", []string{"Little one: What does a palm tree do all day?"}},
		{"thaw", []string{"Nana Flake: Come in, lambs, and shut the door."}},
		{"kitchen", []string{"Little one: The oven's warm, so we're careful near it."}},
		{"kitchen", []string{"Bellows: The oven and I take turns."}},
		{"crystal", []string{"Nana Flake: I told a cave to dress warmly."}},
	}},
	{Key: "doormat", Name: "Doormat", At: Point{184, 252}, Stop: &Stop{
		Before: "doors", At: Point{220, 252}, Touch: Point{228, 246}, Gold: 70,
		Hint: "A doormat lies in the snow",
		Text: "On the mat: Please wipe off your summer.",
		More: []string{"On the back: Welcome."},
	}},
	{Key: "doors", At: Point{196, 164}, Way: []Point{{184, 252}}},
	{Key: "towels", Name: "Towels", At: Point{268, 156}, Stop: &Stop{
		Before: "noses", At: Point{276, 128}, Touch: Point{284, 146}, Supplies: 4,
		Hint: "Towels lie in a neat row",
		Text: "They are frozen and very well folded.",
		More: []string{"On the smallest one: Reserved until August."},
	}},
	{Key: "noses", At: Point{368, 200}, Way: []Point{{268, 156}}},
	{Key: "parlour", Name: "Ice cream parlour", At: Point{452, 196}, Stop: &Stop{
		Before: "july", At: Point{456, 170}, Touch: Point{456, 182}, Gold: 120,
		Hint: "Steam comes out of the window",
		Text: "They sell hot soup in a cone.",
		More: []string{"Little one: Can you eat it before it freezes?"},
	}},
	{Key: "july", At: Point{544, 224}, Way: []Point{{452, 196}}},
	{Key: "silver", Name: "Silver line", At: Point{508, 284}, Stop: &Stop{
		Before: "thaw", At: Point{492, 304}, Touch: Point{476, 300}, Supplies: 5,
		Hint: "Something shiny crosses the road",
		Text: "It is still a little wet.",
		More: []string{"It leads to every letterbox in town."},
	}},
	{Key: "thaw", At: Point{392, 316}, Way: []Point{{508, 284}}},
}

// augustAchievements are the long goals there.
var augustAchievements = []Achievement{
	{Key: "foes", Name: "Warm Welcome", Text: "Greet 250 foes in the snow", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Swept Clean", Text: "Finish 300 moves perfectly in Whitecap", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Thin Ice", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Summer Guest", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Every Pocket Full", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Nobody Melted", Text: "Finish every challenge of this world", count: challengesDone},
}

// augustFinds lead to the house. A stamp falls before anybody looks at them, so that
// every area ends with a hope. Only the last one ends with the lid.
var augustFinds = []Part{
	{Key: "postcards", Area: "doors", Name: "Postcards", Clue: "On every card: We will come back when it is warm.",
		Lines: []string{
			"Sir Shovel: You may pass, honoured guests. You are the first in years.",
			"Tau: But we've ruined your road.",
			"Sir Shovel: Those are the first footprints I have ever had. I shall sweep around them.",
		},
		Before: Scene{Key: "stamp1", Slides: []Slide{{Key: "stamp1", Lines: []string{"The first stamp falls into the snow."}}}}},
	{Key: "mitten", Area: "noses", Name: "Red mitten", Clue: "This mitten paid for noses for the little ones.",
		Lines: []string{
			"The Nose Dealer: Ask the Lifeguard about a warm house.",
			"Tau: What do we owe you?",
			"The Nose Dealer: Nothing, and stop looking at my mitten.",
		},
		Before: Scene{Key: "stamp2", Slides: []Slide{{Key: "stamp2", Lines: []string{"The second stamp comes off with a small pop."}}}}},
	{Key: "glasskey", Area: "july", Name: "Glass key", Clue: "Rule 13: Somebody has to stay with the snow people.",
		Lines: []string{
			"The Lifeguard: Rule 13 says careful guests get the key.",
			"Tau: Has anybody ever got as far as rule 13?",
			"The Lifeguard: I had to look it up.",
		}},
}

var augustVisits = []Scene{
	{Key: "stamp3", After: "july", Slides: []Slide{{Key: "stamp3", Lines: []string{"The last stamp lets go, and the lid jumps up."}}}},
}

// The openings say who waits there and what the two want from them.
var (
	doorsOpening = Scene{Key: "doorsteps", Slides: []Slide{
		{Key: "doorsteps", Lines: []string{
			"Little one: The road goes through all our doors. In at the front, out at the back!",
			"Tau: Doesn't that bother anyone?",
			"Little one: No, that's how we see each other. Here we wrestle to say hello. Do you?",
		}},
	}}
	nosesOpening = Scene{Key: "carrots", Slides: []Slide{
		{Key: "carrots", Lines: []string{
			"Little one: The Nose Dealer knows every house here. He's been in all of them, with his tray.",
			"Riva: Let's ask him which house is warm.",
			"Little one: He'll want a carrot for telling you, even though he always says he doesn't.",
		}},
	}}
	julyOpening = Scene{Key: "beach", Slides: []Slide{
		{Key: "beach", Lines: []string{
			"Little one: It has been July here for years. We're not allowed closer than this line.",
			"Tau: Who drew the line?",
			"Little one: The Lifeguard. He moves it when we grow!",
			"Riva: Look, it's all green inside that glass house.",
		}},
	}}
)

var (
	// augustArrival ends with a crate that nobody may open.
	augustArrival = Scene{Key: "august", Slides: []Slide{
		{Key: "shelf_emil", Lines: []string{
			"Ship: Everything the 399 cases took away is in the Depot. Somebody ought to bring it back.",
			"Emil: I know every shelf, if that's any help. I had rather a lot of time.",
			"Riva: Where do we start?",
			"Emil: Sorry, may I? Perhaps start with this one, because it's warm.",
		}},
		{Key: "calendar", Lines: []string{
			"Ship: This crate holds one whole August. Thirty-one days, slightly used.",
			"Ship: Without it, Whitecap has only had winter.",
		}},
		{Key: "waving", Lines: []string{
			"Little one: You're the first visitors we ever had!",
			"Tau: We brought you your summer back.",
		}},
		{Key: "waving", Lines: []string{
			"Little one: What's a summer?",
			"Tau: It's when it's warm, and there are crickets, and you can lie in the grass.",
			"Little one: What's grass?",
		}, Button: "Open the crate"},
		{Key: "nose", Lines: []string{
			"A warm wind comes out, and a cricket sings.",
			"Little one: That tickles. Why is it tickling?",
			"Little one: My nose fell off.",
		}},
		{Key: "crate", Lines: []string{
			"Tau: Shut it. Shut it, quickly.",
			"Riva: It won't shut, the hinge is off.",
			"Riva: They're made of snow, Tau. They can't have a summer here, they'd melt.",
			"Tau: I was so sure they'd be pleased.",
			"Riva: We should've asked first.",
		}},
		{Key: "post_bell", Lines: []string{
			"Postmaster Snail: Good day. This summer has been opened too early.",
			"Postmaster Snail: The post was late once, by one day. It has never been early.",
			"Emil is gone, and one drawer is not quite shut.",
		}},
		{Key: "stamps", Lines: []string{
			"Postmaster Snail: Stamped parcels may not leave town. Nor may what is inside them.",
			"Postmaster Snail: Three stamps will hold the lid shut for a while.",
		}},
		{Key: "drop", Lines: []string{
			"Riva: These stamps can't take the heat. Give it a day, and the first one's off.",
			"Tau: And then?",
			"Riva: Then it's August here, and everybody melts.",
			"Tau: So the crate needs a warm house before the stamps come off.",
		}},
	}}
	// boardParcel comes after the first run there. What is in it, a later act tells.
	boardParcel = Scene{Key: "board", Slides: []Slide{
		{Key: "board", Lines: []string{
			"Tau: There's a parcel here for you.",
			"Riva: Is there a name on it?",
			"Tau: Only yours.",
			"Riva: That can wait, the summer can't.",
		}},
	}}
	// wetMarket comes before the first fight there.
	wetMarket = Scene{Key: "wet", Slides: []Slide{
		{Key: "wet", Lines: []string{
			"Nana Flake: You seem nice, lamb, but that is a terrible box. It'll melt every child here.",
			"Tau: I know. We didn't ask, and I'm sorry.",
			"Nana Flake: I've knitted for all of them. Sixty scarves, and not one of them has ever been too warm.",
		}},
		{Key: "wet", Lines: []string{
			"Tau: We know a house where it could stay. It's glass, and it's got a key.",
			"Nana Flake: And how would you get it there? Through the market, past the children, with that lid?",
		}},
		{Key: "wet", Lines: []string{
			"Riva: Then help us close it.",
			"Nana Flake: First I'm going to stop you two, because you brought it. Then I'll put the kettle on.",
		}},
	}}
	glassEnding = Scene{Key: "glass", Slides: []Slide{
		{Key: "ask", Lines: []string{
			"Tau: This time I'll ask first.",
			"Tau: Would you like to have an August?",
		}, Button: "Hold out the mitten"},
		{Key: "mittens", Lines: []string{"Nana Flake: A small one, please, and behind glass."}},
		{Key: "glass", Lines: []string{
			"August moves into the glass house. The palm tree gets a neighbour, and the cricket gets a flower pot.",
			"Little one: Now I can wave at the summer!",
			"Little one: It waved back, or maybe that was just the wind.",
		}},
		{Key: "letters", Lines: []string{"Ship: I wrote to everybody on the postcards. I said that it is warm now, in one place, on six days a week."}},
		{Key: "visitors", Lines: []string{
			"Visitor: I wrote that I'd come back when it got warm, and you waited here the whole time.",
			"Nana Flake: It was only a very long July.",
			"Visitor: You've gone all white.",
			"Nana Flake: So have you, lamb.",
		}},
		{Key: "snail_note", Lines: []string{
			"Postmaster Snail: The August is not as it was, so it does not count as delivered.",
			"Tau: But look how happy they are.",
		}},
		{Key: "snail_leaves", Lines: []string{
			"Postmaster Snail: The form has no box for that.",
			"He looks for one for quite a while.",
		}},
		{Key: "patch", Lines: []string{
			"Nana Flake: You bowed so nicely in the ring back then, lamb. And after that it was winter here.",
			"Tau: I didn't know.",
			"Nana Flake: I know, lamb. You looked far too happy. Now hold still, I'm sewing a red stitch on you.",
		}},
		{Key: "case101", Lines: []string{"Case 101, one August.", "Returned, behind glass."}},
	}}
)

// august is the whole world.
var august = World{
	ID: "august", Name: "Whitecap", Areas: augustAreas, Finale: firstOfAugust, Spots: augustSpots,
	After: "drawer", Rank: 15, Arrival: augustArrival, Meeting: wetMarket, Ending: glassEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: augustTale, Aims: Aims{
		Fly:   "Fly to Whitecap",
		Find:  "Find a warm house for August",
		Fight: "Close the crate",
		Done:  "August has a house",
	}, Achievements: augustAchievements,
}

// augustEvenings and augustMornings are what is said on board while it snows.
var (
	augustEvenings = []lineOfDay{
		{Key: "act6_socks", World: "august", Lines: []string{"Riva: Your socks are on the crate, nice and warm."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("thaw") }},
		{Key: "act6_supper", World: "august", Lines: []string{
			"Emil: I've never had supper before midnight. In the drawer it was always rather late.",
			"Riva: Then have it twice today.",
			"Emil: May I?",
		}},
		{Key: "act6_vest", World: "august", Lines: []string{
			"Emil: This vest has a pocket for every address.",
			"Riva: And for every screw.",
			"Emil: Sorry, I think I've just posted one of your screws.",
		}},
		{Key: "act6_warm", World: "august", Lines: []string{
			"Riva: A little one asked me what warm is.",
			"Tau: What did you say?",
			"Riva: I said I'd ask you.",
			"Tau: It's how you feel when you sit next to the oven.",
		}, When: since("doors")},
		{Key: "act6_bread", World: "august", Lines: []string{"Riva: I wrote NOT A PARCEL on the bread.", "Emil: I had already found a shelf for it."}, When: since("noses")},
		{Key: "act6_bell", World: "august", Lines: []string{
			"Emil: A bell rang, sorry, I hid in my drawer.",
			"Tau: That was the soup.",
			"Emil: The soup has a bell?",
			"Riva: Since Tuesday. I didn't know that it would scare you.",
		}, When: since("july")},
		{Key: "act6_asked", World: "august", Lines: []string{
			"Riva: You asked her before you did anything.",
			"Tau: It was harder than the fight. In a fight I know what comes next.",
		}, When: since("thaw")},
	}
	augustMornings = []lineOfDay{
		{Key: "morning_snowball", World: "august", Lines: []string{"Little one: I put a snowball in your fridge as a present."}},
		{Key: "morning_road", World: "august", Lines: []string{"Sir Shovel has cleared the road to the hatch."}, When: since("doors")},
	}
)
