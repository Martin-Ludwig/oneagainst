package core

import "time"

// All names, texts and numbers of the third act of the fifth saga: a ball at which nobody may
// know their price. The rules are in ball.go.

const (
	HatNeeds  = 2 // coins, before somebody can win it
	HatTips   = 5 // with this coin it falls on whoever threw it
	coinHits  = 8 // damage to a foe for every coin
	coinCosts = 1 // HP for a hero for every coin
	tipCosts  = 5 // HP, when it falls on a hero

	buttonsMost = 5 // that he presses into her hand
	buttonsKey  = "buttons_given"
	buttonsBack = "one_plan" // the scene in which she gives them back

	OffendedAfter = 6 * time.Second // the Wallflower
	offendedSpeed = 12              // percent
	BidderThrows  = 2

	hatKey  = "hats_won"
	fullKey = "full_hats_won"
	hatSeen = "hat_seen"

	textCoinInTheHat  = "Riva: Every big hit throws a coin into that hat."
	textWinTheHat     = "Tau: Then let's win the hat."
	textItWobbles     = "Riva: One more, and it falls on somebody."
	textWasntHoping   = "The Wallflower: I was only standing there. I wasn't hoping."
	textElevenHundred = "The Highest Bidder: Eleven hundred, against myself."
)

var guideHat = guideText{"hat", "The hat", "Hits that cost energy throw coins into the hat. Steal a move or finish one perfectly, and all of it hits the foe."}

// The skills of the bosses are plain, their rules make the difference.
var wallflowerSkills = []*Skill{
	{ID: "wallflower_no,_thanks", Name: "No, Thanks", Slot: Auto, Color: "#C88898", Spark: "#FFF8E8", Stages: []Move{
		{Name: "No, Thanks", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "wallflower_i_lead", Name: "I Lead", Slot: Free, Color: "#F0E0C8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "I Lead", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var bidderSkills = []*Skill{
	{ID: "bidder_fifty_more", Name: "Fifty More", Slot: Auto, Color: "#4888A0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Fifty More", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "bidder_going,_going", Name: "Going, Going", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Going, Going", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	ballCostume   = kindOf("costumes", "costume").strong(11)
	ballUsher     = kindOf("mesmer", "usher").strong(11)
	galleryDance  = kindOf("cheapfloor", "dance_card").strong(10)
	galleryMonkey = kindOf("illusion", "mirror_monkey").strong(10)
	galleryRabbit = kindOf("illusion", "hat_rabbit").strong(10)
)

var ballAreas = []Area{
	{Set: setByID("cheapfloor"), Trick: newHat, Also: []func() Trick{newKnot}, Hails: []string{"Canapé: At this ball you hit somebody to ask for a dance."},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Kitchen", "The Dance Floor"}, Line: "Usher: The kitchen's cosy. The dance floor kicks."},
		Supplies: 9, Stages: 10, Gold: 56, Guests: []EnemyKind{ballCostume, ballUsher}, Words: []string{
			"The Wallflower: No, thank you.",
			"Tau: I haven't asked you anything yet.",
			"The Wallflower: I know. Nobody ever does. I've been standing at these stairs for nine balls.",
			"Riva: We need to get up to the gallery. Would you let us through?",
			"The Wallflower: Nobody goes up until somebody's asked me to dance. I decided that tonight.",
			"Tau: Then may I have this one?",
			"The Wallflower: Only if you mean it. And I should warn you, I lead.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Wallflower")},
			{"hat", counted(hatKey, 25, "Win the hat 25 times")},
			{"drifted", onlyRoad("Always take the Dance Floor")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("gallery"), Trick: newHat, Also: []func() Trick{newKnot}, Opening: ballMusic, After: "cheapfloor",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Small Stairs", "Big Stairs"}, Line: "Canapé: The small stairs. On the big ones everybody bids."},
		Supplies: 9, Stages: 10, Gold: 57, Guests: []EnemyKind{galleryDance, galleryMonkey, galleryRabbit}, Words: []string{
			"The Highest Bidder: Nine hundred. That is what I am worth tonight. Nine hundred and fifty.",
			"Riva: Who's bidding against you?",
			"The Highest Bidder: I am. Every year I buy myself, so that the price does not drop.",
			"Tau: We only want to know who has the keys to the cabinet.",
			"The Highest Bidder: I know who. But if I told you for nothing, I would be worth nothing.",
			"Riva: Then we'll fight you for it.",
			"The Highest Bidder: A thousand says that you lose!",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Highest Bidder")},
			{"spill", counted(fullKey, 3, "Win the hat 3 times with 4 coins in it")},
			{"drifted", onlyRoad("Always take the Big Stairs")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var ballNights = map[string][]Night{
	"cheapfloor": {
		{
			Name:     "First dance",
			Foes:     []EnemyKind{kindOf("cheapfloor", "canape"), kindOf("cheapfloor", "canape"), ballUsher, kindOf("cheapfloor", "dance_card")},
			Champion: kindOf("cheapfloor", "canape").as("Finest Canapé", 150, "basic_jab", "cheapfloor_shoes", "basic_kick"),
		},
		{
			Name:     "Wrong names",
			Foes:     []EnemyKind{kindOf("cheapfloor", "dance_card"), ballUsher, kindOf("cheapfloor", "dance_card"), ballCostume},
			Champion: kindOf("cheapfloor", "dance_card").as("Fullest Card", 160, "basic_blade", "cheapfloor_waltz", "basic_heavy"),
		},
	},
	"gallery": {
		{
			Name:     "Candlelight",
			Foes:     []EnemyKind{kindOf("gallery", "chandelier_arm"), kindOf("gallery", "chandelier_arm"), galleryDance, galleryMonkey},
			Champion: kindOf("gallery", "chandelier_arm").as("Brightest Arm", 165, "basic_blade", "gallery_chandelier", "basic_heavy"),
		},
		{
			Name:     "Hat trick",
			Foes:     []EnemyKind{galleryMonkey, galleryRabbit, galleryMonkey, kindOf("gallery", "chandelier_arm")},
			Champion: galleryRabbit.as("Proudest Rabbit", 155, "basic_jab", "gallery_fan", "basic_kick"),
		},
	},
}

// ballTale holds nothing up.
var ballTale = Tale{
	{"win_the_hat", "Dance Card", "Would you win the hat for me? I can't dance with all of them.", countUp(hatKey, 10, "cheapfloor", "Win the hat 10 times", "hats"), Reward{Gold: 820, Supplies: 6},
		[]string{"Dance Card: Whoever loses the hat has to sit out a dance. Ten of those, and I can breathe again."},
		[]string{"Dance Card: Every single line is free. I think I'll write my own name in first."}},
	{"may_they_dance", "Costume 212", "Could you ask twenty guests if they'd dance with me?", beatFoes(20, "gallery"), Reward{Gold: 820, Supplies: 6},
		[]string{"Costume 212: At this ball you ask by hitting. I've only got sleeves, so you'd have to do it for me."},
		[]string{"Costume 212: Four of them said yes. I've only got two sleeves, so we did it in turns."}},
}

var ballSpots = []Spot{
	{Key: "favourboat", Name: "Post Boat", At: Point{52, 344}},
	{Key: "noticewall", Name: "The Wall", At: Point{136, 348}, Host: true, Lines: []string{"Emil: The plan's pinned up beside the door. The Baron has drawn himself a bit bigger again."}, News: []Hearsay{
		{"gallery", []string{"Emil: We've got the guest list now, so I've crossed it out. I liked that one, because there were snacks."}},
	}},
	{Key: "lost_tags", Name: "Tags", At: Point{216, 328}, Stop: &Stop{
		Before: "cheapfloor", At: Point{216, 308}, Touch: Point{216, 300}, Gold: 150,
		Hint:  "A pile of lost price tags",
		Text:  "Nobody comes back for them.",
		Later: "One guest has taken his off.", When: since("cheapfloor"),
	}},
	{Key: "cheapfloor", From: "noticewall", At: Point{300, 336}, Way: []Point{{216, 328}}},
	{Key: "warm_chair", Name: "Chair", At: Point{376, 304}, Stop: &Stop{
		Before: "gallery", At: Point{376, 284}, Touch: Point{376, 276}, Supplies: 5,
		Hint:  "A chair behind the curtain",
		Text:  "It is warm, and there is a cold cup of tea beside it.",
		Later: "The cup is gone.", When: since("gallery"),
	}},
	{Key: "gallery", From: "cheapfloor", At: Point{460, 324}, Way: []Point{{376, 304}}},
}

var ballAchievements = []Achievement{
	{Key: "foes", Name: "Busy Evening", Text: "Meet 250 foes during three favours", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Neat Work", Text: "Finish 300 moves perfectly during three favours", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Just in Time", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "One Favour Done", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Tools of the Trade", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "No Fee", Text: "Finish every challenge of this world", count: challengesDone},
}

var ballFinds = []Part{
	{Key: "dance_card", Area: "cheapfloor", Name: "Torn dance card", Clue: "Every line says: Maybe later.",
		Lines: []string{"The Wallflower: That was lovely. Go on up. If anybody asks, I'm going to say that we danced twice."}},
	{Key: "peacock_receipt", Area: "gallery", Name: "Receipt for a peacock", Clue: "He bought himself, for the ninth year.",
		Lines: []string{"The Highest Bidder: Sold. It is on the seating plan. That old lady has it, the one who likes to dance."}},
}

var ballVisits = []Scene{
	{Key: "three_of_her_roots", After: "cheapfloor", Slides: []Slide{
		{Key: "ball_not_my_money", Lines: []string{"Baron Magpie: She would not take my money. She said that it was her pleasure. What does that mean?"}},
		{Key: "ball_three_roots", Lines: []string{
			"Tau: I stepped on three of her roots.",
			"Riva: She counted that as dancing.",
		}},
	}},
}

var (
	ballArrival = Scene{Key: "three_favours", Slides: []Slide{
		{Key: "ball_plan_on_the_wall", Lines: []string{
			"Baron Magpie: We are going to steal the ship back. I have pinned up what we need.",
			"Riva: You mean that we break into your grandmother's house.",
			"Baron Magpie: I would call it a visit without an invitation.",
			"Tau: Do we know the way in?",
			"Baron Magpie: No. We do not know who has the keys, we cannot open the lock, and a ship is hard to hide.",
			"Emil: Apart from that it's a good plan.",
		}},
		{Key: "ball_one_branch", Lines: []string{"Baron Magpie: My grandmother gives this ball every year. Nobody has a name here, only a price."}},
		{Key: "ball_tag_on_the_back", Lines: []string{
			"Tau: What does mine say?",
			"Baron Magpie: Nobody is allowed to tell you. You have to guess it from how they treat you.",
		}},
		{Key: "ball_they_bow", Lines: []string{
			"Riva: They're being very polite to me.",
		}},
		{Key: "ball_they_step_back", Lines: []string{
			"Tau: They've all stepped back. Is that good?",
			"Baron Magpie: It is unusual.",
		}},
	}}
	ballMusic = Scene{Key: "worse_music", Slides: []Slide{
		{Key: "ball_worse_music", Lines: []string{"Riva: The music's worse up here."}},
	}}
	ballEnding = Scene{Key: "zero", After: "gallery", Slides: []Slide{
		{Key: "ball_old_lady", Lines: []string{
			"Old Lady: You look like somebody who says yes.",
			"Tau: Yes.",
		}},
		{Key: "ball_which_first", Lines: []string{
			"Old Lady: Are they all yours? Which of them would you miss first?",
			"Tau: All of them. I couldn't put them in order.",
			"Old Lady: And the one with the waistcoat? Does he eat properly?",
			"Tau: Twice, usually. He says that the second time is free.",
		}},
		{Key: "ball_zero", Lines: []string{"Old Lady: How interesting. It says zero."}},
		{Key: "ball_ninety_thousand", Lines: []string{
			"Riva: Mine says ninety thousand.",
			"Riva: I could buy a whole street, and they'd throw you in for free.",
		}},
		{Key: "ball_laughs_too_short", Stands: 3 * time.Second},
		{Key: "ball_low_bow", Stands: 2 * time.Second},
		{Key: "ball_seating_plan", Lines: []string{
			"Baron Magpie: The seating plan. It says that my grandmother has the keys herself.",
			"Tau: I never took that.",
			"Baron Magpie: No. Somebody put it there. That is her handwriting.",
		}},
		{Key: "ball_she_wants_us", Lines: []string{
			"Riva: So she knows about us, and she wants us to come.",
			"Baron Magpie: Then you should not go. Or you should go without me.",
		}},
		{Key: "ball_the_ladder", Stands: 3 * time.Second},
		{Key: "ball_receipt", Lines: []string{
			"One guest list. The keys are with his grandmother.",
			"She has been expecting us.",
		}},
	}}
	ballAfter = Scene{Key: "after_forty_years", Slides: []Slide{
		{Key: "ball_breast_pocket", Lines: []string{"Mr. Tare: I have waited forty years to write that number."}},
	}}
)

// ballWorld is all of the place.
var ballWorld = World{
	ID: "favours", Name: "Three Favours", Areas: ballAreas, Spots: ballSpots,
	After: "nursery", Rank: 46, Arrival: ballArrival,
	Table: "hatchlight", Blanket: halfABlanket, Host: ballTale, Aims: Aims{
		Fly: "Get into the ball without a name",
		Each: []string{
			"Get into the ball without a name",
			"Find out who has the keys",
		},
		Done: "Ask for the next favour",
	}, Achievements: ballAchievements,
}

var (
	ballEvenings = []lineOfDay{
		{Key: "act36_bow_in_the_soup", World: "favours", Lines: []string{
			"Riva: Your bow's in the soup, Tau.",
			"Tau: It was hungrier than I was.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["cheapfloor"] > 0 && !p.beaten("gallery") }},
		{Key: "act36_like_a_lamp", World: "favours", Lines: []string{
			"Baron Magpie: Do I look expensive?",
			"Fenna: You look like a lamp. I mean that in a good way.",
		}, When: until("gallery"), Soon: true},
		{Key: "act36_round_number", World: "favours", Lines: []string{
			"Emil: What did yours say, Tau?",
			"Tau: It was a round number.",
		}, When: since("gallery"), Soon: true},
		{Key: "act36_drying_spoons", World: "favours", Lines: []string{
			"Riva: You're very quiet.",
			"Tau: I'm only drying the spoons.",
		}, When: since("gallery")},
	}
)

// ballAct is all of it.
var ballAct = Act{
	World: ballWorld,
	Gems: []Gem{
		{Set: setByID("cheapfloor"), Stone: "Kunzite", Talk: "It's pink at night and paler every day.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("gallery"), Stone: "Benitoite", Talk: "It sparkles more than it should.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"cheapfloor": "Baron Magpie: He sends bread to a ball. That is what I call style. Three coins.",
		"gallery":    "Baron Magpie: Hide that sandwich, or somebody up here will bid on it.",
	},
	Rare:   []string{"cheapfloor_waltz", "gallery_chandelier"},
	Nights: ballNights,
	Bosses: map[string]Master{
		"cheapfloor": {Moves: wallflowerSkills, Trick: newWallflower},
		"gallery":    {Moves: bidderSkills, Trick: newHighestBidder},
	},
	Finds:    ballFinds,
	Visits:   append(ballVisits, ballEnding),
	Voices:   []string{"Old Lady"},
	Evenings: ballEvenings,
	Gossip: []Hearsay{
		{"gallery", []string{"Trader: I went to that ball once. I was worth four coins, and it was a good year for me."}},
	},
	Last:   addition{Scene: ballAfter, In: ballEnding.Key, Lead: "This was later, when the hall was empty."},
	Region: "Golden Branches", Planet: Planet{Key: "favours", Veil: "ring"},
	Guide: []lesser{
		{guideHat, hatSeen, "energy"},
	},
}
