package core

import "time"

// All names, texts and numbers of the end of the seventh saga: a minute that will not end, and
// everything at once. The rules are in twelve.go, the Jump is in jump.go and Borrowed time in borrow.go.

const (
	minuteTwiceKey = "minute_twice" // what one of three minutes is saved under, never rename it

	HoldEvery = 2 // costly hits, or one perfect one, until Eleven Fifty-Nine is held

	PushEvery = 5 * time.Second // the Pile
	PushStops = 2 * time.Second // two of a kind behind each other stumble

	rushAlone   = 5 * time.Second // like the first time
	MomentLasts = 6 * time.Second // breakfast, rain, the landing

	lastHeldKey = "minute_held"
	stumbleKey  = "pile_stumbled"

	textHandAgain        = "Riva: The hand's jumping again."
	textMindTheThird     = "Riva: That's borrowed time. Mind the third one."
	textTwelveToGo       = "Nearly: Twelve to go. I'm counting for you, it's good practice."
	textOneNotNervous    = "Nearly: One. I'm not nervous."
	textLookedAtMe       = "Eleven Fifty-Nine: You looked at me just then. I felt it."
	textSomebodyBehindMe = "Eleven Fifty-Nine: Is there somebody behind me? No? Good."
	textNoImSorry        = "The Pile: Sorry. No, I'm sorry. No, I am."
	textStillMyTurn      = "The Pile: Who's talking? Is it still my turn?"
	textRushAndNow       = "Rush Hour: Now. And now."
	textBothNow          = "Tau and Riva: Now."
	textThatWednesday    = "Miller: That Wednesday's mine. Thank you, I'll carry it myself."
	textBreakfastToo     = "Fenna: And the breakfast's coming with me."
	textTakeTheLanding   = "Old Captain: I'll take the landing. I've done a few of those."
	textOnlyOneMinute    = "Riva: There's only one minute left."
)

// The skills of the bosses are plain, their rules make the difference.
var elevenfiftynineSkills = []*Skill{
	{ID: "eleven_fifty_nine_tick", Name: "Tick", Slot: Auto, Color: "#9098C8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tick", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "eleven_fifty_nine_nearly_over", Name: "Nearly Over", Slot: Free, Color: "#F0F0F8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Nearly Over", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var thepileSkills = []*Skill{
	{ID: "the_pile_me_first", Name: "Me First", Slot: Auto, Color: "#C09868", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Me First", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "the_pile_everybody_first", Name: "Everybody First", Slot: Free, Color: "#F0E0B8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Everybody First", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var rushhourSkills = []*Skill{
	{ID: "rush_hour_now", Name: "Now", Slot: Auto, Color: "#E07848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Now", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "rush_hour_everything_now", Name: "Everything Now", Slot: Free, Color: "#80C8E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Everything Now", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	lateThought  = kindOf("backmeadow", "second_thought").strong(11)
	lateEgg      = kindOf("millworks", "egg_timer").strong(11)
	latePolisher = kindOf("clockwork", "polisher").strong(11)
	pileJar      = kindOf("cuckoohouse", "jam_jar").strong(11)
	pileSpring   = kindOf("millworks", "loose_spring").strong(11)
	pileCrate    = kindOf("parcel", "crate").strong(11)
)

var twelveAreas = []Area{
	{Set: setByID("lastminute"), Trick: newCountdown, Also: []func() Trick{newKnot, newJump}, Hails: []string{"Snooze: I'm nearly up. Give me five more minutes."}, After: "notmet", Rank: 67,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Wedding", "The Rain"}, Line: "Nearly: Left is somebody's wedding. On the right it only rains."},
		Supplies: 9, Stages: 10, Gold: 86, Guests: []EnemyKind{lateThought, lateEgg, latePolisher}, Words: []string{
			"Eleven Fifty-Nine: I am the last minute of Thursday. Please do not push, I am not going anywhere.",
			"Nearly: You only have to end. Then it's midnight, and that's where I come in.",
			"Eleven Fifty-Nine: Everybody waits for the one after me. Nobody has ever told me that I was a nice one.",
			"Riva: So you're staying until somebody does.",
			"Eleven Fifty-Nine: Yes. If I end, I am gone, and nobody will remember that I was here.",
			"Tau: Then show us what you've got. We'll remember every second of it.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Eleven Fifty-Nine")},
			{"held", counted(lastHeldKey, 5, "Hold her 5 times before a jump")},
			{"drifted", onlyRoad("Always take the rain")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("timepile"), Trick: newCountdown, Also: []func() Trick{newKnot, newBorrow}, Hails: []string{"Leftover Minute: Do I belong to you? Or to you? Or to him?"}, After: "lastminute",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"On the Left", "On the Right"}, Line: "Leftover Minute: I'd go right. Or was that yesterday?"},
		Supplies: 9, Stages: 10, Gold: 87, Guests: []EnemyKind{pileJar, pileSpring, pileCrate}, Words: []string{
			"The Pile: Me first. No, me. I was here before any of you.",
			"Tau: You've all got a home to go to. We'd like to help you find it.",
			"The Pile: Yes, please. Which way? And who goes first?",
			"Riva: Whoever's at the front. You'll have to stand in a line.",
			"The Pile: What's a line? Does it hurt? I'm not going behind him. I'm not going behind her.",
			"Riva: Then we'll show you what a line is.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Pile")},
			{"stumble", counted(stumbleKey, 4, "Make 4 pairs of moves stumble")},
			{"drifted", onlyRoad("Always take the way on the right")},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(60 * time.Second))},
		}},
}

var twelveFinale = Area{
	Set: &Set{
		ID: "rushhour", Name: "Twelve", Place: "The Clock Room", Color: "#E07848", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "rush_hour", Name: "Rush Hour", HP: 500, Power: 15, Pause: 450 * time.Millisecond},
	},
	After: "timepile", Stages: 1, Gold: 40, Duel: true, Won: TextVictory, Also: []func() Trick{newKnot}, Opening: twelveMindTheCake,
	Words: []string{
		"Rush Hour: You two again? One after the other? I haven't got time for one after the other!",
		"Tau: All these people downstairs are waiting for a minute that's stuck in you.",
		"Rush Hour: Then let me out! Everything, now!",
		"Riva: Not everything. One thing. Tau, are you ready?",
		"Tau: No. Are you?",
		"Riva: No. Let's go.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Rush Hour")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(33 * time.Second))},
	},
}

var twelveNights = map[string][]Night{
	"lastminute": {
		{
			Name:     "Five more minutes",
			Foes:     []EnemyKind{kindOf("lastminute", "snooze"), kindOf("lastminute", "snooze"), lateThought, latePolisher},
			Champion: kindOf("lastminute", "snooze").as("Deepest Snooze", 185, "basic_blade", "lastminute_five", "basic_guard"),
		},
		{
			Name:     "Done and still ringing",
			Foes:     []EnemyKind{lateEgg, kindOf("lastminute", "snooze"), lateEgg, lateThought},
			Champion: lateEgg.as("Hardest Egg", 170, "basic_jab", "lastminute_alarm", "basic_heavy"),
		},
	},
	"timepile": {
		{
			Name:     "Looking for an owner",
			Foes:     []EnemyKind{kindOf("timepile", "leftover_minute"), kindOf("timepile", "leftover_minute"), pileCrate, pileSpring},
			Champion: kindOf("timepile", "leftover_minute").as("Oldest Minute", 165, "basic_jab", "timepile_snow", "basic_kick"),
		},
		{
			Name:     "Lids and no jars",
			Foes:     []EnemyKind{pileJar, kindOf("timepile", "leftover_minute"), pileJar, pileCrate},
			Champion: pileJar.as("Lidless Jar", 180, "basic_blade", "cuckoohouse_lid", "basic_heavy"),
		},
	},
}

// twelveTale holds nothing up.
var twelveTale = Tale{
	{"wake_the_others", "Snooze", "Could you wake the others? They've been in bed since Thursday.", beatFoes(20, "lastminute"), Reward{Gold: 1280, Supplies: 6},
		[]string{"Snooze: I'd do it myself, but I'm still lying down. Twenty of them, and I'll put one foot on the floor."},
		[]string{"Snooze: They're all up. I'll join them in five minutes, and this time I mean it."}},
	{"nobody_is_listening", "Egg Timer", "I was finished many Thursdays ago. Could you tell somebody?", winFights(15, "lastminute"), Reward{Gold: 1280, Supplies: 6},
		[]string{"Egg Timer: There's so much noise in this tower. When you win, it's quiet for a moment, and I could ring."},
		[]string{"Egg Timer: Somebody heard me. The egg was hard, but she ate it anyway."}},
	{"they_were_humming", "Leftover Minute", "Would you win a few fights near me? I might recognise a face.", winFights(15, "timepile"), Reward{Gold: 1300, Supplies: 6},
		[]string{"Leftover Minute: I only know that I was in a kitchen. Whoever it was, they were humming."},
		[]string{"Leftover Minute: She came up the stairs humming, and I knew straight away. I'm going home with Foundry Mother."}},
}

var twelveSpots = []Spot{
	{Key: "meadow_behind_a_door", Name: "Door", From: "notmet", At: Point{292, 208}, Hidden: true, Stop: &Stop{
		Before: "lastminute", At: Point{292, 192}, Touch: Point{292, 204}, Gold: 150,
		Hint:  "A door that opens on a meadow",
		Text:  "It is raining there, and somebody is getting married.",
		Later: "Now it opens on a broom cupboard.", When: since("lastminute"),
	}},
	{Key: "lastminute", From: "notmet", At: Point{216, 236}, Way: []Point{{292, 208}}},
	{Key: "tea_since_thursday", Name: "Tea", From: "lastminute", At: Point{144, 212}, Hidden: true, Stop: &Stop{
		Before: "timepile", At: Point{144, 200}, Touch: Point{140, 212}, Supplies: 5,
		Hint:  "A cup of tea, still hot",
		Text:  "It has been hot since Thursday.",
		Later: "Somebody has finally drunk it.", When: since("timepile"),
	}},
	{Key: "timepile", From: "lastminute", At: Point{232, 148}, Way: []Point{{144, 212}}},
	{Key: "rushhour", From: "timepile", At: Point{312, 116}, Hidden: true},
}

var twelveFinds = []Part{
	{Key: "nightcap", Area: "lastminute", Name: "Nightcap", Clue: "It has been waiting for midnight, so that somebody can wear it.",
		Lines: []string{
			"Eleven Fifty-Nine: I will go when it is time. But please look at me while I do.",
			"Nearly: I will. I've never looked forward to anybody so much.",
		}},
	{Key: "minute_with_a_name", Area: "timepile", Name: "A minute with a name on it", Clue: "It says \"Miller\", and it smells of Wednesday.",
		Lines: []string{
			"The Pile: After you. No, please, after you.",
			"Tau: That's it. That's what a line is.",
		}},
}

var twelveVisits = []Scene{
	{Key: "twelve", After: "rushhour", Slides: []Slide{
		{Key: "twelve_a_nice_one", Lines: []string{
			"Eleven Fifty-Nine: That was a nice one, was it not?",
			"Tau: That was the longest one we ever had.",
		}},
		{Key: "twelve_the_hands_touch", Stands: 3 * time.Second},
		{Key: "twelve_the_little_door_opens", Button: "Call"},
		{Key: "twelve_twelve", Lines: []string{"Nearly: Twelve."}},
		{Key: "twelve_lanterns", Stands: 3 * time.Second},
		{Key: "twelve_lights_go_on", Stands: 4 * time.Second},
		{Key: "twelve_one_claps", Stands: 2 * time.Second},
		{Key: "twelve_you_call_beautifully", Lines: []string{
			"Auntie Once: Good evening. I do not think we have met. Is that my last minute you have there?",
			"Nearly: It was. I'm finished with it now.",
			"Auntie Once: You call beautifully. Do you do it often?",
			"Nearly: Every night, from tomorrow.",
		}},
		{Key: "twelve_going_to_bed", Lines: []string{"Miller: Eleven fifty-eight. Eleven fifty-nine. Twelve. And now I'm going to bed."}},
	}},
	{Key: "friday", After: "rushhour", Slides: []Slide{
		{Key: "twelve_by_itself", Lines: []string{"Emil: It came off by itself."}},
		{Key: "twelve_may_i", Lines: []string{
			"Riva: I'd like to do something with your bowl. May I?",
			"Tau: There it is.",
		}},
		{Key: "twelve_a_line_of_gold", Stands: 3 * time.Second},
		{Key: "twelve_there_it_is", Lines: []string{"Tau: There it is."}},
		{Key: "twelve_seventeen_bowls", Lines: []string{
			"Riva: It's Friday, so there's soup for everybody.",
			"Auntie Once: Good morning. I do not think we have met.",
		}},
		{Key: "twelve_miss_them_a_bit", Lines: []string{
			"Tau: All those Thursdays, just the two of us. I'll miss them a bit.",
			"Riva: There's one next week. I can wait for it again.",
		}},
		{Key: "twelve_one_minute_twice", Asks: minuteTwiceKey, Choices: []string{"The landing", "The first breakfast", "The feast"}, Lines: []string{"Emil: If you could have one minute twice, which one would you take?"}},
		{Key: "twelve_more_salt", Lines: []string{
			"Emil: And would you do anything differently?",
			"Tau: Only the soup on that first morning. It needed more salt.",
			"Riva: I was just turning round to get it.",
		}},
		{Key: "twelve_logbook", Lines: []string{"It is Friday. Nobody is missing anything."}},
	}},
	{Key: "salt_on_the_left", After: "rushhour", Evening: true, Slides: []Slide{ // why it always stands there, see act1_salt
		{Key: "twelve_old_kitchen", Button: "Push the salt to the left", Lines: []string{"Nearly: Tonight the mill door goes to your old kitchen. It's only this once, and nobody's in."}},
		{Key: "twelve_salt_moved", Stands: 3 * time.Second},
	}},
}

var (
	twelveArrival = Scene{Key: "time_we_dont", Slides: []Slide{
		{Key: "twelve_raining_on_the_third_floor", Lines: []string{
			"The Timekeeper: There is breakfast on my stairs, and on the third floor it is raining.",
			"Riva: Last time we went in one after the other.",
			"Tau: This time we don't.",
		}},
		{Key: "twelve_stopped_it_once", Lines: []string{
			"The Timekeeper: I stopped this clock once, with your engine. I am not proud of it. Today I did not touch it.",
			"Tau: Thursday's last minute is up there. It has to finish, and then it's Friday.",
		}},
		{Key: "twelve_never_looked_behind", Lines: []string{
			"The Timekeeper: There is a small door in my clock. I never looked behind it, not once in forty years.",
			"Nearly: I was behind it. When it struck twelve at last, I was still breathing in.",
		}},
		{Key: "twelve_the_old_key", Stands: 3 * time.Second},
		{Key: "twelve_i_shall_listen", Lines: []string{"The Timekeeper: Go up. This time I shall listen."}},
	}}
	twelveMindTheCake = Scene{Key: "mind_the_cake", Slides: []Slide{
		{Key: "twelve_mind_the_cake", Lines: []string{
			"Rush Hour: Hello! Sorry! Hello! Mind the cake!",
			"Nearly: I have to get to that little door. Then I can call it.",
		}},
	}}
	twelveEnding = Scene{Key: "both_came_at_once", Slides: []Slide{
		{Key: "twelve_both_came_at_once", Lines: []string{"Rush Hour: Oh. You both came at once. Nobody's ever done that for me."}},
		{Key: "twelve_a_step_with_an_umbrella", Stands: 3 * time.Second},
	}}
	twelveAfter = Scene{Key: "after_seven_courses", Slides: []Slide{
		{Key: "twelve_seven_courses", Lines: []string{"On the card: Seven courses. Tonight, for one guest."}},
	}}
)

var (
	twelveEvenings = []lineOfDay{
		{Key: "act57_one_minute_to_soup", World: "littledoor", Lines: []string{
			"Tau: Is it late now, or is it early?",
			"Riva: It's one minute to soup.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["lastminute"] > 0 && !p.beaten("rushhour") }},
		{Key: "act57_claps_very_loudly", World: "littledoor", Lines: []string{
			"Nearly: Do you think that anybody will come and listen?",
			"Riva: We'll be there. And Tau claps very loudly.",
		}, When: since("lastminute"), Soon: true},
		{Key: "act57_holding_hands", World: "littledoor", Lines: []string{
			"Tau: They were standing in a line when we left. A real one.",
			"Riva: Two of them were holding hands.",
		}, When: since("timepile"), Soon: true},
	}
	twelveMornings = []lineOfDay{
		{Key: "morning_just_after_midnight", World: "littledoor", Lines: []string{"Miller: This came out of the oven just after midnight. I'd missed saying that."}, When: since("rushhour")},
	}
)

// twelveAct is all of it.
var twelveAct = Act{
	Sequel: &Sequel{
		World: "littledoor", Area: "lastminute", Last: "rushhour", From: "lastminute", Scene: twelveArrival,
		Each: []string{
			"Get up the tower",
			"Bring some order to the gear room",
			"Make it midnight",
		}, Home: twelveEnding, Done: "It is Friday", Gentle: true,
	},
	Areas: append(twelveAreas, twelveFinale),
	Spots: twelveSpots,
	Host:  twelveTale,
	Gems: []Gem{
		{Set: setByID("lastminute"), Stone: "Barite", Talk: "It's a lot heavier than it looks.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("timepile"), Stone: "Enstatite", Talk: "Some of it fell from the sky.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"lastminute": "Snooze: Smells good. I'll have some later.",
		"timepile":   "Leftover Minute: Was I a lunch, by any chance? That bread looks familiar.",
	},
	Rare:   []string{"lastminute_twelve", "timepile_luggage"},
	Nights: twelveNights,
	Bosses: map[string]Master{
		"lastminute": {Moves: elevenfiftynineSkills, Trick: newElevenFiftyNine},
		"timepile":   {Moves: thepileSkills, Trick: newThePile},
		"rushhour":   {Moves: rushhourSkills, Trick: newOneMinute},
	},
	Souvenirs: []Souvenir{ // the minute that they would take twice
		{"twice_landing", "friday", minuteTwiceKey, "the landing"}, {"twice_breakfast", "friday", minuteTwiceKey, "the first breakfast"}, {"twice_feast", "friday", minuteTwiceKey, "the feast"},
	},
	Finds:    twelveFinds,
	Visits:   twelveVisits,
	Voices:   []string{"Eleven Fifty-Nine", "The Pile", "On the card"},
	Evenings: twelveEvenings,
	Mornings: twelveMornings,
	Gossip: []Hearsay{
		{"rushhour", []string{"Smith: It's Friday, and your boots are ready. The baby slept through all of midnight."}},
		{"rushhour", []string{"Trader: Friday's a bad day for business. Everybody's outside, looking at it for free."}},
		{"rushhour", []string{"Swimmer: I've had my lesson! I can keep my cap on until next Friday!"}},
	},
	Last: addition{Scene: twelveAfter, In: twelveEnding.Key, Lead: "This was that night, under the galley door."},
}
