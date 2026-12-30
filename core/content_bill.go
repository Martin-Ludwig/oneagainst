package core

import "time"

// All names, texts and numbers of the first act of the fifth saga: a bill for a childhood, and
// a move that one can take from a foe. The rules are in pinch.go and bill.go.

const (
	GoldFrom = 67 // percent of a big move, from there on it can be taken
	CardHits = 14 // damage that a taken move adds to the next pressed skill

	tagFirst = 4 * time.Second
	tagEvery = 10 * time.Second
	TagStays = 8 * time.Second
	TagCosts = 1
	tagGives = 2

	bowsEvery = 7 * time.Second // the Repossessor
	BowsFor   = 2 * time.Second
	takesMost = 2 // energy

	shinyTakes = 67 // percent of the damage of costly skills while he shines
	DullNeeds  = 4  // a pressed skill counts once, a costly one twice
	DullFor    = 8 * time.Second
	dullMore   = 25 // percent
	PolishFor  = 2 * time.Second

	JoltStops = 1500 * time.Millisecond // the arm, between two thirds and one third
	JoltNeeds = 2                       // costly hits
	armFaster = 12                      // percent, below a third

	stolenKey = "moves_stolen"
	taggedKey = "tags_paid"
	pinchSeen = "pinch_seen" // opens the page of the guide
	tagSeen   = "tag_seen"

	textNotNoticed      = "Baron Magpie: Lovely. He has not noticed a thing."
	textPriceOnIt       = "Riva: He's put a price on that skill. Use it anyway, and you get the energy back."
	textSuitsMe         = "The Repossessor: It suits me. Many thanks."
	textFreshlyPolished = "Uncle Carat: I am freshly polished. Expensive things slide off me until I am scratched."
	textAnotherNinety   = "Uncle Carat: That scratch adds another ninety."
	textGotTheChain     = "Emil: We've got the chain, all of us. Hurry up!"
	textTakeAgain       = "Baron Magpie: Again! Take something else from it!"
)

var guidePinch = guideText{"pinch", "The Pinch", "Hit a foe in the gold part of a big move, and your weapon carries a copy of that move."}

var guideTags = guideText{"tags", "Price tags", "A skill with a tag costs 1 energy more, and it gives back 2 when it hits."}

// The skills of the bosses are plain, their rules make the difference.
var repossessorSkills = []*Skill{
	{ID: "repossessor_many_thanks", Name: "Many Thanks", Slot: Auto, Color: "#7888A0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Many Thanks", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "repossessor_everything_must_go", Name: "Everything Must Go", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Everything Must Go", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var uncleCaratSkills = []*Skill{
	{ID: "carat_ring_finger", Name: "Ring Finger", Slot: Auto, Color: "#A8D8E8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Ring Finger", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "carat_ninety_coins", Name: "Ninety Coins", Slot: Free, Color: "#FFFFFF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Ninety Coins", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var armSkills = []*Skill{
	{ID: "arm_poke", Name: "Poke", Slot: Auto, Color: "#D8A848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Poke", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "arm_lift_it_please", Name: "Lift It, Please", Slot: Free, Color: "#FFF0C0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Lift It, Please", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	dropScrapcat = kindOf("neon", "scrapcat").strong(13)
	dropCrate    = kindOf("parcel", "crate").strong(12)
	ledgerGun    = kindOf("drop", "price_gun").strong(16)
	ledgerStack  = kindOf("alley", "paper_stack").strong(16)
	ledgerClip   = kindOf("square", "clip").strong(16)
)

// billDropOpening comes before the first trip there.
var billDropOpening = Scene{Key: "watch_the_gold", Slides: []Slide{
	{Key: "bill_watch_the_gold", Lines: []string{
		"Baron Magpie: Watch the bar. When it turns gold, hit him, and his move is yours.",
		"Tau: Isn't that stealing?",
		"Baron Magpie: It is only stealing if somebody notices.",
	}},
}}

var billAreas = []Area{
	{Set: setByID("drop"), Opening: billDropOpening, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Under the Spoons", "Under the Pianos"}, Line: "Helmet Maker: Spoons fall on the left. On the right it's pianos."},
		Supplies: 9, Stages: 10, Gold: 54, Guests: []EnemyKind{dropScrapcat, dropCrate}, Words: []string{
			"The Repossessor: Good day. I am here on behalf of the lady upstairs. Many thanks for your hat, sir.",
			"Tau: But that's my hat.",
			"The Repossessor: The Baron owes her money. His friends count as his things, so I may start with you.",
			"Riva: We're on our way to talk to her about that.",
			"The Repossessor: You are welcome to go up as soon as I have emptied your pockets.",
			"Tau: And if we don't want that?",
			"The Repossessor: Then I say thank you in advance, and I take them all the same.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Repossessor")},
			{"pinch", counted(stolenKey, 10, "Steal 10 moves")},
			{"drifted", onlyRoad("Always take the way under the pianos")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("ledger"), Opening: billEveryWall, After: "drop", Trick: newPriceTags, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Paid Side", "Unpaid Side"}, Line: "Baron Magpie: That street is cheaper. This one charges for looking."},
		Supplies: 9, Stages: 10, Gold: 55, Guests: []EnemyKind{ledgerGun, ledgerStack, ledgerClip}, Words: []string{
			"Uncle Carat: That is far enough. Nobody sees her without paying at the gate.",
			"Baron Magpie: This is Uncle Carat. He guards the books, and he polishes himself.",
			"Tau: We'd like to read the Baron's page. Then we'll know what she wants from him.",
			"Uncle Carat: The books are none of your business, and you have scratched my street. That is ninety coins.",
			"Riva: We've only been standing on it.",
			"Uncle Carat: Standing is ten more. You can pay it, or I can take it out of you.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Uncle Carat")},
			{"paid", counted(taggedKey, 15, "Hit with 15 tagged skills")},
			{"drifted", onlyRoad("Always take the Unpaid Side")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var billFinale = Area{
	Set: &Set{
		ID: "appraisal", Name: "The Appraisal", Place: "The Scale", Color: "#D8A848", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "grab_arm", Name: "The Long Arm", HP: 285, Power: 17, Pause: 450 * time.Millisecond},
	},
	After: "ledger", Stages: 1, Gold: 24, Duel: true, Also: []func() Trick{newPriceTags, newKnot},
	Words: []string{
		"A voice: Lift it, please.",
		"Tau: That's our home. You can't take it for something he ate when he was three.",
		"Mr. Tare: The bill is open, and the arm takes whatever weighs the most. I only read the scale.",
		"Riva: Everybody, hold on to the anchor chain. We'll stop that arm.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("The Long Arm")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(28 * time.Second))},
	},
}

var billNights = map[string][]Night{
	"drop": {
		{
			Name:     "Raining forks",
			Foes:     []EnemyKind{kindOf("drop", "tin_helmet"), kindOf("drop", "tin_helmet"), dropCrate, kindOf("drop", "price_gun")},
			Champion: kindOf("drop", "tin_helmet").as("Oldest Hard Hat", 165, "basic_blade", "drop_piano", "basic_guard"),
		},
		{
			Name:     "Special offer",
			Foes:     []EnemyKind{kindOf("drop", "price_gun"), dropScrapcat, kindOf("drop", "price_gun"), dropCrate},
			Champion: dropScrapcat.as("Richest Scrapcat", 155, "basic_jab", "drop_shower", "basic_kick"),
		},
	},
	"ledger": {
		{
			Name:     "Small letters",
			Foes:     []EnemyKind{kindOf("ledger", "fine_print"), kindOf("ledger", "fine_print"), ledgerClip, ledgerGun},
			Champion: kindOf("ledger", "fine_print").as("Smallest Print", 150, "basic_jab", "ledger_interest", "basic_kick"),
		},
		{
			Name:     "Family visit",
			Foes:     []EnemyKind{ledgerStack, ledgerClip, ledgerStack, kindOf("ledger", "fine_print")},
			Champion: ledgerStack.as("Tallest Stack", 170, "basic_blade", "ledger_handprint", "basic_heavy"),
		},
	},
}

// billTale holds nothing up.
var billTale = Tale{
	{"quick_fingers", "Baron Magpie", "Take six moves for me, my friend. Say sorry quietly while you do it.", countUp(stolenKey, 6, "drop", "Steal 6 moves", "moves"), Reward{Gold: 780, Supplies: 6},
		[]string{"Baron Magpie: The gate to Ledger Lane only opens for people with quick fingers. Mine shake today."},
		[]string{"Baron Magpie: Six, and nobody noticed. I have never been so proud of a person who says please."}},
	{"forks_back", "Helmet Maker", "Could you get my forks back? That lot picked up everything that fell.", beatFoes(20, "drop"), Reward{Gold: 780, Supplies: 6},
		[]string{"Helmet Maker: I hammer helmets out of forks. If you knock those people over, the forks fall out."},
		[]string{"Helmet Maker: That's sixty forks. Now it can rain soup, for all I care."}},
	{"use_what_we_charge", "Fine Print", "Please use what we charge you for.", countUp(taggedKey, 8, "ledger", "Hit with 8 tagged skills", "tags"), Reward{Gold: 800, Supplies: 6},
		[]string{"Fine Print: People see a tag, and then they put the skill away. Nobody reads that they get it back."},
		[]string{"Fine Print: You still have not read me, but you have paid eight times. That is almost the same."}},
	{"since_may", "Door Holder", "Could you clear the way to my door? I've been holding it open since May.", winFights(15, "ledger"), Reward{Gold: 800, Supplies: 6},
		[]string{"Door Holder: It's twopence for each person who goes through. But nobody can get past that crowd."},
		[]string{"Door Holder: They're coming through again. You held it for me in the meantime, so we're even."}},
}

var billSpots = []Spot{
	{Key: "nestship", Name: "Tiebreaker", At: Point{52, 344}},
	{Key: "helmetstand", Name: "Helmet Stand", At: Point{136, 348}, Host: true, Lines: []string{"Helmet Maker: One size fits all. It doesn't fit anybody well."}, News: []Hearsay{
		{"drop", []string{"Helmet Maker: The Repossessor came past, and he wasn't wearing anybody's hat. He even said good morning."}},
		{"appraisal", []string{"Helmet Maker: I saw your ship go up. If it ever falls down again, I've got a very big helmet."}},
	}},
	{Key: "free_spoons", Name: "Spoons", At: Point{216, 332}, Stop: &Stop{
		Before: "drop", At: Point{216, 312}, Touch: Point{216, 300}, Gold: 150,
		Hint:  "A bucket full of spoons",
		Text:  "On the side it says: They are free, but do not tell anybody.",
		Later: "Now it says: One coin.", When: since("drop"),
	}},
	{Key: "drop", From: "helmetstand", At: Point{300, 336}, Way: []Point{{216, 332}}},
	{Key: "tea_stains", Name: "Page", At: Point{372, 308}, Stop: &Stop{
		Before: "ledger", At: Point{372, 288}, Touch: Point{372, 280}, Supplies: 5,
		Hint:  "A page with tea stains",
		Text:  "The stains were charged as well.",
		Later: "The cup is on the next page.", When: since("ledger"),
	}},
	{Key: "ledger", From: "drop", At: Point{452, 332}, Way: []Point{{372, 308}}},
	{Key: "appraisal", From: "ledger", At: Point{540, 316}},
}

var billAchievements = []Achievement{
	{Key: "foes", Name: "Known in Town", Text: "Meet 250 foes in Nestborough", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Clean Fingers", Text: "Finish 300 moves perfectly in Nestborough", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Pocket Lint", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Good Customer", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Full Drawer", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Paid in Full", Text: "Finish every challenge of this world", count: challengesDone},
}

var billFinds = []Part{
	{Key: "returned_gifts", Area: "drop", Name: "Returned gifts", Clue: "There are fourteen parcels in here. The price on each of them is crossed out three times.",
		Lines: []string{"The Repossessor: Your hat, sir. Her office is at the end of Ledger Lane. Please do not tell her that you won."}},
	{Key: "barons_page", Area: "ledger", Name: "The Baron's page", Clue: "Hatched on time. The egg is to be paid back.",
		Lines: []string{"Uncle Carat: Go on, then, read it. It is the wall on the left. It is also the wall on the right."}},
}

var billVisits = []Scene{
	{Key: "nobodys_parcels", After: "drop", Slides: []Slide{
		{Key: "bill_fourteen_parcels", Lines: []string{
			"Tau: Baron, are those parcels yours?",
			"Baron Magpie: They are nobody's. Please close the lid.",
		}},
	}},
	{Key: "page_two", After: "ledger", Slides: []Slide{
		{Key: "bill_page_two", Lines: []string{
			"Tau: She started writing before you could walk.",
			"Baron Magpie: Walking is on page two. I fell over a lot, and she charged me for the floor.",
		}},
	}},
}

var (
	billArrival = Scene{Key: "the_bill", Slides: []Slide{
		{Key: "bill_gold_envelope", Button: "Open it", Lines: []string{
			"Emil: It's so heavy that the basket's got a dent.",
			"Baron Magpie: Do not open it. I know what is inside, and I would like to finish my egg first.",
		}},
		{Key: "bill_rolls_out", Stands: 2 * time.Second},
		{Key: "bill_lullabies", Lines: []string{
			"On the invoice: Meals, 1,204. Lullabies, 11. Looking up when he came home, once.",
			"Emil: Who counts lullabies?",
			"Baron Magpie: My grandmother. She kept a book about me, from the egg onwards. Now she wants it paid.",
			"Riva: All of it?",
			"Baron Magpie: The number did not fit on the page, so she used the back as well.",
		}},
		{Key: "bill_head_in_the_basket", Lines: []string{
			"Tau: Can you pay it?",
			"Baron Magpie: No. And when somebody cannot pay, she takes whatever they love the most.",
			"Riva: Then we'll go and talk to her before she takes anything.",
		}},
		{Key: "bill_nestborough", Lines: []string{"Baron Magpie: This is Nestborough, where I grew up. Please wear a hat."}},
	}}
	billEveryWall = Scene{Key: "every_wall", Slides: []Slide{
		{Key: "bill_every_wall", Lines: []string{
			"Riva: All the walls are covered in writing. It says who held a door open for whom, and what it cost.",
			"Baron Magpie: Everybody here has a page. Mine is the long one.",
		}},
	}}
	billMeeting = Scene{Key: "i_weigh_things", Slides: []Slide{
		{Key: "bill_the_curtain", Lines: []string{
			"Tau: Good morning. We'd like to talk to the Baron's grandmother about this bill.",
		}},
		{Key: "bill_mr_tare", Lines: []string{"Mr. Tare: She does not discuss prices. I am Mr. Tare. I weigh things, and she decides."}},
		{Key: "bill_one_ship", Lines: []string{
			"Mr. Tare: One ship, dented, loved by fifteen people. I have never read out a higher number.",
			"Baron Magpie: Oh no.",
			"Riva: What does that mean?",
			"Baron Magpie: It means that nothing I have is worth more. So that is what she is going to take.",
		}},
	}}
	billEnding = Scene{Key: "part_payment", Slides: []Slide{
		{Key: "bill_we_won", Lines: []string{
			"Emil: We won!",
			"Tau: Careful, the salt's still on it.",
		}},
		{Key: "bill_second_claw", Stands: 3 * time.Second},
		{Key: "bill_in_the_cabinet", Lines: []string{"Ship: I can see all of you from up here. It is quite warm. Please do not hurry on my account."}},
		{Key: "bill_receipt", Lines: []string{
			"On the receipt: One home, received as part payment.",
			"Riva: Part payment?",
		}},
		{Key: "bill_none_of_it_will_do", Lines: []string{
			"Tau: Why have you got no money? You sold a whole summer once.",
			"Baron Magpie: I spent it. There is one parcel in there for each of you.",
			"Riva: Why didn't you give them to us?",
			"Baron Magpie: I worked out what you are worth to me, and then I saw what I had bought. None of it will do.",
		}},
		{Key: "bill_not_yet", Lines: []string{
			"Emil: May I have mine anyway?",
			"Baron Magpie: No. Not yet.",
		}},
		{Key: "bill_no_logbook", Lines: []string{"One table, fifteen friends, no ship."}},
	}}
	billAfter = Scene{Key: "after_the_number", Slides: []Slide{
		{Key: "bill_the_number", Lines: []string{"Mr. Tare: I wrote a number this morning. I no longer think that it was right."}},
	}}
)

// billWorld is all of the place.
var billWorld = World{
	ID: "nestborough", Name: "Nestborough", Areas: billAreas, Finale: billFinale, Spots: billSpots,
	After: "saynothing", Rank: 44, Arrival: billArrival, Meeting: billMeeting, Ending: billEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: billTale, Aims: Aims{
		Fly: "Take the bill back",
		Each: []string{
			"Take the bill back",
			"Read the Baron's page",
		},
		Fight: "Speak to his grandmother",
		Done:  "Find a place to hide",
	}, Achievements: billAchievements,
}

var (
	billEvenings = []lineOfDay{
		{Key: "act34_price_tag", World: "nestborough", Lines: []string{
			"Riva: Somebody's put a price tag on our table.",
			"Tau: Then let's eat on the expensive side.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["drop"] > 0 && !p.beaten("appraisal") }},
		{Key: "act34_supper_costs", World: "nestborough", Lines: []string{
			"Baron Magpie: What does supper cost here?",
			"Tau: You ask that every night.",
			"Baron Magpie: And you never tell me. I do not sleep well because of it.",
		}, When: since("drop"), Soon: true},
		{Key: "act34_your_page", World: "nestborough", Lines: []string{
			"Riva: What would she have written on your page?",
			"Tau: Soup, mostly. And one broken window.",
		}, When: since("ledger"), Soon: true},
	}
	billMornings = []lineOfDay{
		{Key: "morning_helmet_held", World: "nestborough", Lines: []string{"Helmet Maker: This fell on me in the night, so it's yours. The helmet held."}},
	}
)

// billAct is all of it.
var billAct = Act{
	World: billWorld,
	Gems: []Gem{
		{Set: setByID("drop"), Stone: "Heliodor", Talk: "It's as yellow as the last sun on a roof.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("ledger"), Stone: "Bronzite", Talk: "It shines like an old door handle.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"drop":   "Baron Magpie: Half a sandwich. That is two coins. No, with the note it is three.",
		"ledger": "Baron Magpie: The note is worth more than the tin. Do not tell him, or he will charge.",
	},
	Rare:   []string{"drop_piano", "ledger_handprint"},
	Nights: billNights,
	Bosses: map[string]Master{
		"drop":      {Moves: repossessorSkills, Trick: newRepossessor},
		"ledger":    {Moves: uncleCaratSkills, Trick: newUncleCarat},
		"appraisal": {Moves: armSkills, Trick: newLongArm},
	},
	Finds:  billFinds,
	Visits: billVisits,
	Outfits: []outfit{
		{scene: billArrival.Key, figure: "hero_nest"},
		{scene: billArrival.Key, figure: "partner_nest", hers: true},
		{scene: billDropOpening.Key, figure: "hero_hat"},
		{scene: billEveryWall.Key, figure: "hero_bigbow"},
		{scene: billEveryWall.Key, figure: "partner_sash", hers: true},
	},
	Voices:   []string{"Helmet Maker", "Door Holder", "Mr. Tare", "On the invoice", "On the receipt", "A voice"},
	Evenings: billEvenings,
	Mornings: billMornings,
	Gossip: []Hearsay{
		{"drop", []string{"Smith: Somebody up there throws good iron away. I'd take it all, and the baby would like the forks."}},
		{"appraisal", []string{"Lookout: I looked for your ship last night, and I only found a lamp. It was a very small one."}},
	},
	Last:   addition{Scene: billAfter, In: billEnding.Key, Lead: "This was that night, in front of the highest cabinet."},
	Region: "Golden Branches", Planet: Planet{Key: "nestborough", Veil: "large"},
	Guide: []lesser{
		{guidePinch, pinchSeen, "follow"},
		{guideTags, tagSeen, "energy"},
	},
}
