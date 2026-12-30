package core

import "time"

// All names, texts and numbers of the seventh act of the seventh saga: one chair, a cake, and
// something that two people could do all along. The rules are in first.go, cherry.go and atonce.go.

const (
	firstTwice = 2  // times as hard, for the heroes
	firstFoe   = 50 // percent more, for the foe

	lineFirst  = 4 * time.Second // the First Rule
	lineEvery  = 10 * time.Second
	lineMore   = 25 // percent, line one for free moves and line two for costly ones
	lineHeals  = 1  // HP every five seconds, line three
	LineWet    = 4 * time.Second
	lineSmears = 2 // pressed skills while it is wet

	cheerFast  = 12 // percent
	cheersMost = 3  // changes of side until they are hoarse
	HoarseFor  = 3 * time.Second

	forgetEvery = 15 * time.Second // Auntie Once

	onceSparks = 12 // At Once
	onceLasts  = 30 * time.Second
	onceBasic  = 50 // percent of its damage that Riva's basic attack keeps meanwhile
	onceEnergy = 1  // more at the start of every fight

	starKey   = "stars_used"
	wetKey    = "lines_smudged"
	hoarseKey = "crowd_hoarse"
	starSeen  = "star_seen"
	sparkSeen = "at_once"

	TextAtOnce            = "At Once"
	textSparks            = "%d of %d sparks"
	textSecondsLeft       = "%d seconds left"
	textSecondLeft        = "1 second left"
	textTauAway           = "Tau is not at the ring"
	textRivaAway          = "Riva is not at the ring"
	textFirstTime         = "Emil: Nobody's ever had a fight here before. The first time you do something counts double."
	textFreeMovesHurt     = "The First Rule: Free moves hurt more. I say so."
	textCostlyMovesHurt   = "The First Rule: Costly moves hurt more. That one is mine, too."
	textNotDryYet         = "The First Rule: That was not dry yet."
	textAlwaysOnThatSide  = "The Crowd: We were always on that side."
	textSomeWater         = "The Crowd: Has anybody got some water? And a cushion?"
	textWhatDoesThisOneDo = "Auntie Once: Oh, what does this one do?"
	textFullOfSurprises   = "Auntie Once: You are full of surprises."
	textMindTheChalk      = "Auntie Once: Please, not one step further. Mind the chalk."
)

var guideFirstTime = guideText{"firsttime", "The first time", "A costly skill hits twice as hard the first time in a fight. The star shows which are still new. Foes do it, too."}

var guideAtOnce = guideText{"atonce", "At Once", "Every change between a skill of Tau's and one of Riva's gives a spark. With 12 you both act at once."}

var guideHandshake = guideText{"handshake", "The handshake", "Every fight starts with 1 energy more."}

// The skills of the bosses are plain, their rules make the difference.
var firstruleSkills = []*Skill{
	{ID: "first_rule_point_one", Name: "Point One", Slot: Auto, Color: "#F0E8D8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Point One", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "first_rule_final_word", Name: "Final Word", Slot: Free, Color: "#4868A0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Final Word", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var crowdSkills = []*Skill{
	{ID: "the_crowd_boo", Name: "Boo", Slot: Auto, Color: "#A86848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Boo", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "the_crowd_forty_hands", Name: "Forty Hands", Slot: Free, Color: "#F0D890", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Forty Hands", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var auntieagainSkills = []*Skill{
	{ID: "auntie_once_again_splish_again", Name: "Splish Again", Slot: Auto, Color: "#E88838", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Splish Again", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "auntie_once_again_have_we_met", Name: "Have We Met", Slot: Free, Color: "#A8D8E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Have We Met", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	villageChalk = kindOf("lecture", "chalk").strong(11)
	villageGnome = kindOf("basic", "gnome").strong(11)
	rowChalk     = kindOf("lecture", "chalk").strong(11)
	rowPebbler   = kindOf("earth", "pebbler").strong(11)
)

// cherryVillagebeforeOpening comes before the first trip there.
var cherryVillagebeforeOpening = Scene{Key: "more_of_the_same", Slides: []Slide{
	{Key: "cherry_more_of_the_same", Lines: []string{
		"Chalk: I've just drawn a line. What do you think goes on the other side of it?",
		"Tau: More of the same?",
		"Chalk: No, that can't be right. There has to be a difference.",
	}},
}}

// cherryFirstrowOpening comes before the first trip there.
var cherryFirstrowOpening = Scene{Key: "benches_for_the_cake", Slides: []Slide{
	{Key: "cherry_benches_for_the_cake", Lines: []string{"Tau: They only wanted to have a party here. The benches were for the cake."}},
	{Key: "cherry_everybody_sits_down", Lines: []string{"Bench: Everybody sits down now. I mean it in a friendly way."}},
}}

var cherryAreas = []Area{
	{Set: setByID("villagebefore"), Also: []func() Trick{newKnot, newFirstTime}, Opening: cherryVillagebeforeOpening, After: "sleepingship", Rank: 66,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"After the Cake", "After the Noise"}, Line: "Rolling Pin: The cake went left. I'd follow the cake."},
		Supplies: 9, Stages: 10, Gold: 84, Guests: []EnemyKind{villageChalk, villageGnome}, Words: []string{
			"The First Rule: Stop, please. I am a rule. One has to win, and one has to lose.",
			"Tau: Who says that?",
			"The First Rule: I do. I was written down this morning. They were quarrelling, and it had to end somehow.",
			"Riva: If your ink's still wet, somebody can cross you out.",
			"The First Rule: That is why I am in a hurry. Once I am dry, everybody will believe me.",
			"Tau: They will. For four hundred cases.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The First Rule")},
			{"wet", counted(wetKey, 2, "Smudge 2 lines of the First Rule")},
			{"drifted", onlyRoad("Always take the way after the noise")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("firstrow"), Also: []func() Trick{newKnot, newFirstTime}, Opening: cherryFirstrowOpening, After: "villagebefore",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"On the Left", "Under the Bunting"}, Line: "Bunting: Go under me on the right. I'm a bit tangled there."},
		Supplies: 9, Stages: 10, Gold: 85, Guests: []EnemyKind{rowChalk, rowPebbler}, Words: []string{
			"The Crowd: Quiet, it's starting. We want to see who wins.",
			"Tau: Nobody has to win. They only want the same chair, and we've brought another one.",
			"The Crowd: Another chair? Then there's nothing to look at.",
			"Riva: There are four benches here. You could simply move over a bit.",
			"The Crowd: We were here first. And you're blocking our view, so go away or join in.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Crowd")},
			{"hoarse", counted(hoarseKey, 2, "Shout the Crowd hoarse twice")},
			{"drifted", onlyRoad("Always take the way under the bunting")},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(52 * time.Second))},
		}},
}

var cherryFinale = Area{
	Set: &Set{
		ID: "notmet", Name: "We Have Not Met", Place: "The Chalk Ring", Color: "#A8D8E8", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "auntie_once_again", Name: "Auntie Once", HP: 390, Power: 20, Pause: 450 * time.Millisecond},
	},
	After: "firstrow", Stages: 1, Gold: 36, Duel: true, Won: TextVictory, Also: []func() Trick{newKnot, newFirstTime}, Opening: cherryTheOneWithTheEars,
	Words: []string{
		"Auntie Once: Good evening. I do not think we have met. Is that a cake over there?",
		"Tau: Yes. We've got a second chair for them. If they get it, nobody ever has to fight about anything.",
		"Auntie Once: That is a kind thought. Have you asked the little one?",
		"Tau: There's no time. It's about to start.",
		"Auntie Once: It is his morning, and you want to take it away from him. I am sorry, dear, I cannot let you.",
		"Riva: She's got a point, Tau.",
		"Tau: I know. But look how small he is.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Auntie Once")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(27 * time.Second))},
	},
}

var cherryNights = map[string][]Night{
	"villagebefore": {
		{
			Name:     "Which side is which",
			Foes:     []EnemyKind{villageChalk, kindOf("villagebefore", "rolling_pin"), villageChalk, kindOf("villagebefore", "bunting")},
			Champion: villageChalk.as("Straightest Line", 160, "basic_jab", "villagebefore_line", "basic_kick"),
		},
		{
			Name:     "Bunting season",
			Foes:     []EnemyKind{kindOf("villagebefore", "bunting"), kindOf("villagebefore", "bunting"), villageGnome, kindOf("villagebefore", "rolling_pin")},
			Champion: kindOf("villagebefore", "bunting").as("Longest Bunting", 165, "basic_jab", "villagebefore_ribbon", "basic_heavy"),
		},
	},
	"firstrow": {
		{
			Name:     "Please be seated",
			Foes:     []EnemyKind{kindOf("firstrow", "bench"), kindOf("firstrow", "bench"), rowPebbler, kindOf("firstrow", "cheer")},
			Champion: kindOf("firstrow", "bench").as("Front Bench", 190, "basic_blade", "firstrow_seat", "basic_guard"),
		},
		{
			Name:     "Too early to cheer",
			Foes:     []EnemyKind{kindOf("firstrow", "cheer"), rowChalk, kindOf("firstrow", "cheer"), kindOf("firstrow", "bench")},
			Champion: kindOf("firstrow", "cheer").as("Hoarsest Cheer", 160, "basic_jab", "firstrow_cheer", "basic_kick"),
		},
	},
}

// cherryTale holds nothing up.
var cherryTale = Tale{
	{"how_many_want_cake", "Rolling Pin", "Could you find out how many of them want cake? I only made one.", countUp(starKey, 20, "villagebefore", "Use 20 skills for the first time in a fight", "skills"), Reward{Gold: 1260, Supplies: 6},
		[]string{"Rolling Pin: People get hungry when they see something new. Show them twenty things, and I'll count."},
		[]string{"Rolling Pin: All of them want some. I'd worked that out already, but nobody asked me."}},
	{"one_big_knot", "Bunting", "Would you untangle me? The party's at noon, and I'm one big knot.", winFights(15, "villagebefore"), Reward{Gold: 1260, Supplies: 6},
		[]string{"Bunting: I've got caught on everybody's hats. Whenever one of them falls over, I get a metre back."},
		[]string{"Bunting: Now I'm hanging straight, and it feels terribly formal."}},
	{"is_he_smiling", "Emil", "Could you see whether that young man over there is smiling?", beatFoes(20, "firstrow"), Reward{Gold: 1280, Supplies: 6},
		[]string{"Emil: There are so many hats in front of him. If there were twenty fewer, you could see his face."},
		[]string{"Emil: Not even once? Then I've remembered it wrong, all these years."}},
}

var cherrySpots = []Spot{
	{Key: "well_without_bucket", Name: "Well", From: "sleepingship", At: Point{611, 292}, Hidden: true, Stop: &Stop{
		Before: "villagebefore", At: Point{611, 280}, Touch: Point{608, 292}, Gold: 150,
		Hint:  "A well without a bucket",
		Text:  "Something in there is swimming round and round.",
		Later: "Someone in the well says \"Good evening\".", When: since("villagebefore"),
	}},
	{Key: "villagebefore", From: "sleepingship", At: Point{584, 220}, Way: []Point{{611, 292}}},
	{Key: "hat_keeps_a_seat", Name: "Hat", From: "villagebefore", At: Point{504, 172}, Hidden: true, Stop: &Stop{
		Before: "firstrow", At: Point{504, 156}, Touch: Point{512, 164}, Supplies: 5,
		Hint:  "A hat on the last bench",
		Text:  "It is keeping a seat for somebody tall.",
		Later: "The hat has moved over a little.", When: since("firstrow"),
	}},
	{Key: "firstrow", From: "villagebefore", At: Point{436, 204}, Way: []Point{{504, 172}}},
	{Key: "notmet", From: "firstrow", At: Point{360, 180}, Hidden: true},
}

var cherryFinds = []Part{
	{Key: "blank_door_sign", Area: "villagebefore", Name: "Blank door sign", Clue: "Nobody lives at number one yet.",
		Lines: []string{
			"The First Rule: I am still wet at one corner.",
			"Riva: Then leave that corner open. Somebody's going to need it.",
		}},
	{Key: "slice_of_cake", Area: "firstrow", Name: "Slice of cake", Clue: "Somebody kept it for the one who lost.",
		Lines: []string{"The Crowd: We could have moved over a little. There would've been room."}},
}

var cherryVisits = []Scene{
	{Key: "at_once", After: "notmet", Slides: []Slide{
		{Key: "cherry_which_of_you_starts", Lines: []string{
			"Auntie Once: What a lovely greeting. Which of you starts it?",
			"Tau: She does.",
			"Riva: He does.",
		}},
		{Key: "cherry_they_look_at_their_fists", Stands: 2 * time.Second},
		{Key: "cherry_you_both_did", Lines: []string{"Auntie Once: That is odd. To me it looked as if you both did."}},
		{Key: "cherry_take_turns", Lines: []string{
			"Tau: We do this before every fight.",
			"Riva: And then we go in and take turns.",
		}},
		{Key: "cherry_the_spark_stays", Button: "At once"},
		{Key: "cherry_both_move", Stands: 3 * time.Second},
	}},
	{Key: "up_here", After: "notmet", Slides: []Slide{
		{Key: "cherry_up_here", Lines: []string{
			"Nearly: Shall I fill it for you now?",
			"Emil: No, thank you. That one I keep up here.",
		}},
		{Key: "cherry_rest_of_the_cake", Stands: 2 * time.Second},
		{Key: "cherry_logbook", Lines: []string{"Case 1, seen from the back. One seat was free."}},
	}},
}

var (
	cherryArrival = Scene{Key: "never_a_case_one", Slides: []Slide{
		{Key: "cherry_never_able_to_fill", Lines: []string{
			"Nearly: I've never been able to fill this one. When I got there, somebody was already holding on to it.",
			"Emil: That was me, I think.",
		}},
		{Key: "cherry_there_was_cake", Lines: []string{
			"Emil: It was the morning after that supper with the pudding. There was cake, and there was one chair.",
			"Emil: I was sitting on it, and somebody else thought it was his. I was very small, even for a dormouse.",
		}},
		{Key: "cherry_a_second_chair", Lines: []string{
			"Tau: Then we take them a second chair. Nobody has to fight, and there's never a case 1.",
			"Emil: And no case 2, either?",
			"Tau: Not a single one.",
		}},
		{Key: "cherry_every_wall", Lines: []string{
			"Riva: I'm saying it first this time, before it eats me up. Without the cases we never meet.",
			"Tau: Then I'll knock on every wall I can find.",
		}},
		{Key: "cherry_the_other_end", Stands: 3 * time.Second},
		{Key: "cherry_this_ones_free", Lines: []string{"Nearly: This one's free. I don't do that any more."}},
		{Key: "cherry_no_name", Lines: []string{"Emil: It hasn't got a name. Nobody ever asked for one."}},
	}}
	cherryTheOneWithTheEars = Scene{Key: "the_one_with_the_ears", Slides: []Slide{
		{Key: "cherry_the_one_with_the_ears", Lines: []string{"Emil: That's me. The one with the ears."}},
	}}
	cherryEnding = Scene{Key: "is_this_seat_taken", Slides: []Slide{
		{Key: "cherry_the_chair_in_his_hand", Button: "Stop it", Other: "Ask him"},
		{Key: "cherry_do_you_want_it", Lines: []string{"Tau: Emil, it's your morning. Do you want it to go differently?"}},
		{Key: "cherry_opened_my_drawer", Lines: []string{
			"Emil: I'd have kept my chair. That would've been nice, and I'd still be sitting on it.",
			"Emil: But you two would never have met. And nobody would ever have come and opened my drawer.",
		}},
		{Key: "cherry_everybody_cheers", Stands: 2 * time.Second},
		{Key: "cherry_he_isnt_sitting_down", Lines: []string{"Emil: He's got the chair now, and he isn't sitting down. I never noticed that."}},
		{Key: "cherry_is_this_seat_taken", Lines: []string{
			"Emil: Is this seat taken?",
			"Young Emil: No. Nobody's ever asked me that before.",
			"Emil: I know. Would you like the piece with the cherry?",
		}},
		{Key: "cherry_cake_together", Stands: 3 * time.Second},
		{Key: "cherry_the_worst_minute", Lines: []string{
			"Riva: So that's why the jar stayed empty. Emil was holding on to this minute himself.",
			"Tau: He held on to it for all those years, and it was the worst minute he had.",
			"Riva: Maybe it wasn't only that. Look at him.",
		}},
	}}
	cherryAfter = Scene{Key: "after_wobble", Slides: []Slide{
		{Key: "cherry_wobble", Lines: []string{"A young man: There. Now it doesn't wobble any more."}},
	}}
)

var (
	cherryEvenings = []lineOfDay{
		{Key: "act56_folding_chair", World: "littledoor", Lines: []string{
			"Tau: I've brought the folding chair back.",
			"Riva: Good. Emil's sitting on mine.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["villagebefore"] > 0 && !p.beaten("notmet") }},
		{Key: "act56_a_longer_one", World: "littledoor", Lines: []string{
			"Emil: I still know that rule by heart. \"One has to win, and one has to lose.\"",
			"Riva: Then we'll write a longer one.",
		}, When: since("villagebefore"), Soon: true},
		{Key: "act56_nice_one_by_one", World: "littledoor", Lines: []string{
			"Tau: They were nice people, one by one.",
			"Emil: They still are. I know some of their children.",
		}, When: since("firstrow"), Soon: true},
		{Key: "act56_put_his_paw_on_it", World: "littledoor", Lines: []string{
			"Riva: You put the chair down today, without anybody asking you to.",
			"Tau: Emil asked. He put his paw on it.",
		}, When: since("notmet"), Soon: true},
	}
	cherryMornings = []lineOfDay{
		{Key: "morning_rather_old_cake", World: "littledoor", Lines: []string{"Emil: I've brought some cake home. It's rather old by now, but it was very fresh then."}, When: since("firstrow")},
	}
)

// cherryAct is all of it.
var cherryAct = Act{
	Sequel: &Sequel{
		World: "littledoor", Area: "villagebefore", Last: "notmet", From: "villagebefore", Scene: cherryArrival,
		Each: []string{
			"See how it all began",
			"Bring a second chair in time",
			"Reach the table with the cake",
		}, Home: cherryEnding, Done: "Help the lost minutes at the tower", Gentle: true,
	},
	Areas: append(cherryAreas, cherryFinale),
	Spots: cherrySpots,
	Host:  cherryTale,
	Gems: []Gem{
		{Set: setByID("villagebefore"), Stone: "Cuprite", Talk: "It's as red as the very first ribbon.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("firstrow"), Stone: "Diopside", Talk: "Hold it to the light, there's a star in it.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"villagebefore": "Rolling Pin: Who baked that? It wasn't me, but it isn't bad.",
		"firstrow":      "Bench: Please sit down before you open it.",
	},
	Rare:   []string{"villagebefore_pin", "firstrow_hats"},
	Nights: cherryNights,
	Bosses: map[string]Master{
		"villagebefore": {Moves: firstruleSkills, Trick: newFirstRule},
		"firstrow":      {Moves: crowdSkills, Trick: newTheCrowd},
		"notmet":        {Moves: auntieagainSkills, Trick: newAuntieAgain},
	},
	Finds:    cherryFinds,
	Visits:   cherryVisits,
	Voices:   []string{"Rolling Pin", "Young Emil", "A young man"},
	Evenings: cherryEvenings,
	Mornings: cherryMornings,
	Gossip: []Hearsay{
		{"notmet", []string{"Lookout: I've put a second chair up here on my platform. I don't know who it's for yet."}},
	},
	Last: addition{Scene: cherryAfter, In: cherryEnding.Key, Lead: "This was that evening, beside a table that wobbled."},
	Guide: []lesser{
		{guideFirstTime, starSeen, "rage"},
		{guideAtOnce, sparkSeen, "haste"},
		{guideHandshake, sparkSeen, "energy"},
	},
}
