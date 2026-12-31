package core

import "time"

// All names, texts and numbers of the second act of the eighth saga: the only soup that still
// tastes of anything, and a critic. The rules are in stars.go.

const (
	StarsMost  = 5
	starMore   = 4  // percent for every star
	starsBurst = 50 // percent, for the next costly hit at five stars
	starsAfter = 2

	NoteLies    = 4 * time.Second // the Critic looks for his notebook
	noteTaken   = 25              // percent
	CriticEvery = 7 * time.Second // a review takes a star

	starsKey  = "five_stars"
	starsSeen = "stars_seen"
	starsLost = "stars_lost"

	textGivingUsMarks = "Tau: Somebody's giving us marks."
	textSeenThatOne   = "Riva: He's seen that one before. Show him something else."
	textMyNotebook    = "The Critic: My notebook. Nobody look inside, please."
	textOneDrop       = "The Critic: One drop fell on my tongue. It was an accident."
)

var guideStars = guideText{"stars", "Five stars", "A different skill each time earns a star, and stars make you hit harder. The same skill twice costs one."}

// The skills of the bosses are plain, their rules make the difference.
var thecriticSkills = []*Skill{
	{ID: "the_critic_sniff", Name: "Sniff", Slot: Auto, Color: "#686078", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Sniff", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "the_critic_bad_review", Name: "Bad Review", Slot: Free, Color: "#F0E8D0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Bad Review", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	queueRing = kindOf("concord", "napkin_ring").strong(10)
	queuePot  = kindOf("sleepingship", "soup_pot").strong(10)
)

var ladleAreas = []Area{
	{Set: setByID("queueup"), Trick: newStars, Also: []func() Trick{newKnot}, Opening: ladleOneAtATime, After: "somebodytoeatit", Rank: 69,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Round the Mast", "Along the Rail"}, Line: "Soup Pot: Round the mast it's quicker. By the rail they push."},
		Supplies: 9, Stages: 10, Gold: 90, Guests: []EnemyKind{queueRing, queuePot}, Words: []string{
			"The Critic: No stars. I have closed forty-one kitchens, and this pot will be number forty-two.",
			"Emil: But it's the only soup left that has any taste.",
			"The Critic: Precisely. And it tastes like this.",
			"Tau: We complain about this soup every day. We're allowed to, it's ours. You're not.",
			"The Critic: I have never tasted anything that I would want a second time. Somebody has to tell people.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Critic")},
			{"stars", counted(starsKey, 6, "Earn five stars 6 times")},
			{"drifted", onlyRoad("Always take the way along the rail")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var ladleNights = map[string][]Night{
	"queueup": {
		{
			Name:     "Everybody has a spoon",
			Foes:     []EnemyKind{kindOf("queueup", "second_spoon"), kindOf("queueup", "second_spoon"), queueRing, kindOf("queueup", "bread_heel")},
			Champion: kindOf("queueup", "second_spoon").as("Luckiest Spoon", 175, "basic_jab", "queueup_bowl", "basic_kick"),
		},
		{
			Name:     "Something to dip",
			Foes:     []EnemyKind{kindOf("queueup", "bread_heel"), kindOf("queueup", "bread_heel"), queuePot, queueRing},
			Champion: kindOf("queueup", "bread_heel").as("Hardest Heel", 180, "basic_blade", "queueup_bread", "basic_heavy"),
		},
	},
}

// ladleTale holds nothing up.
var ladleTale = Tale{
	{"when_the_first_spoon_falls", "Second Spoon", "Would you win a few? I'm only used when the first one falls.", winFights(10, "queueup"), Reward{Gold: 1320, Supplies: 6},
		[]string{"Second Spoon: Whenever somebody loses, the whole table shakes. One day the first spoon will slip."},
		[]string{"Second Spoon: He fell, and they picked me up! I've been in the soup, and it's as bad as he said."}},
}

var ladleSpots = []Spot{
	{Key: "a_chair_in_the_queue", Name: "Chair", From: "somebodytoeatit", At: Point{611, 292}, Hidden: true, Stop: &Stop{
		Before: "queueup", At: Point{611, 272}, Touch: Point{604, 288}, Gold: 150,
		Hint: "A chair in the middle of the queue",
		Text: "There is a note on it, and it says \"I'm third\".",
	}},
	{Key: "queueup", From: "somebodytoeatit", At: Point{584, 220}, Way: []Point{{611, 292}}},
}

var ladleFinds = []Part{
	{Key: "page_from_a_notebook", Area: "queueup", Name: "Page from a notebook", Clue: "It says \"dreadful\". That is crossed out, and then it says \"dreadful\" again.",
		Lines: []string{
			"The Critic: It is dreadful.",
			"The Critic: Excuse me. I did not say that you could take my bowl away.",
		}},
}

var (
	ladleArrival = Scene{Key: "the_only_soup", Slides: []Slide{
		{Key: "ladle_i_can_taste_it", Lines: []string{
			"Emil: I can taste it. It tastes the way it always does.",
			"Tau: I was afraid of that.",
		}},
		{Key: "ladle_because_of_my_soup", Lines: []string{
			"Emil: Are they all here because of my soup?",
			"Riva: It's the only soup for miles that tastes of anything.",
			"Tau: Please let him have this, everybody.",
		}},
		{Key: "ladle_could_i_have_some_more", Lines: []string{"Trader: It's awful. Could I have some more?"}},
		{Key: "ladle_a_very_long_nose", Lines: []string{"Emil: Who's that? And why is he writing?"}},
		{Key: "ladle_the_pot", Button: "Guard the pot"},
	}}
	ladleOneAtATime = Scene{Key: "one_at_a_time", Slides: []Slide{
		{Key: "ladle_one_at_a_time", Lines: []string{
			"Napkin Ring: One at a time, please. And a bit closer together.",
			"Riva: We work here.",
			"Napkin Ring: Everybody who wants to jump the queue says that.",
		}},
	}}
	ladleEnding = Scene{Key: "nobody_asked_for_mine", After: "queueup", Slides: []Slide{
		{Key: "ladle_everybody_eats", Button: "Ladle"},
		{Key: "ladle_nobody_asked_for_mine", Lines: []string{
			"Emil: Why does mine still taste of something, when hardly anything else does?",
			"Riva: They only took the best of everything.",
			"Emil: Oh. And nobody asked for mine.",
		}},
		{Key: "ladle_emil_stirs", Stands: 3 * time.Second},
		{Key: "ladle_not_that_polite", Lines: []string{
			"Tau: I've eaten your soup every day since you took over the pot. Did you think that I had to?",
			"Emil: I thought that you were being polite.",
			"Riva: He isn't that polite.",
		}},
		{Key: "ladle_a_bay_leaf", Lines: []string{
			"Trader: What's that spice in there?",
			"Emil: I don't know. I never put one in.",
		}},
		{Key: "ladle_logbook", Lines: []string{"One soup, no stars, and a very long queue."}},
		{Key: "ladle_the_second_course", Stands: 2 * time.Second},
	}}
	ladleAfter = Scene{Key: "after_so_quiet_in_there", Slides: []Slide{
		{Key: "ladle_so_quiet_in_there", Lines: []string{"The Critic: \"The Silver Dome. All perfect. I left after the soup, because it was so quiet in there.\""}},
	}}
)

var (
	ladleEvenings = []lineOfDay{
		{Key: "act59_the_spoon_stands_up", World: "sevencourses", Lines: []string{
			"Riva: Emil's kept you some from the bottom of the pot.",
			"Tau: I can tell. The spoon's standing up in it.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["queueup"] > 0 && !p.beaten("queueup") }},
		{Key: "act59_a_third_bowl", World: "sevencourses", Lines: []string{
			"Emil: That critic asked for a third bowl.",
			"Tau: And what did he write about it?",
			"Emil: Nothing. He was holding the spoon.",
		}, When: since("queueup"), Soon: true},
	}
	ladleMornings = []lineOfDay{
		{Key: "morning_a_small_fee", World: "sevencourses", Lines: []string{"Trader: They queued all night, and they left you this. I only took a small fee."}, When: since("queueup")},
	}
)

// ladleAct is all of it.
var ladleAct = Act{
	Sequel: &Sequel{
		World: "sevencourses", Area: "queueup", From: "queueup", Scene: ladleArrival,
		Aim: "Keep a bad soup open", Home: ladleEnding, Done: "Bring back two more courses", Gentle: true,
	},
	Areas: ladleAreas,
	Spots: ladleSpots,
	Host:  ladleTale,
	Gems: []Gem{
		{Set: setByID("queueup"), Stone: "Petalite", Talk: "It's as clear as very thin soup.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"queueup": "Trader: Dip the bread in, then. It can't get any worse.",
	},
	Rare:   []string{"queueup_pot"},
	Nights: ladleNights,
	Bosses: map[string]Master{
		"queueup": {Moves: thecriticSkills, Trick: newCritic},
	},
	Finds:    ladleFinds,
	Voices:   []string{"The Critic"},
	Evenings: ladleEvenings,
	Mornings: ladleMornings,
	Gossip: []Hearsay{
		{"queueup", []string{"Trader: He tried my apples and wrote \"possible\". I'm having that painted on the stall."}},
	},
	Last: addition{Scene: ladleAfter, In: ladleEnding.Key, Lead: "This was that night, under a lantern."},
	Guide: []lesser{
		{guideStars, starsSeen, "follow"},
	},
}
