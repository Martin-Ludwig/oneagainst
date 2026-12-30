package core

import "time"

// All names, texts and numbers of the second act of the seventh saga: a minute beside a furnace,
// and a very good hiding place. The rules are in scarf.go.

const (
	shovelEvery  = 2500 * time.Millisecond // Overtime
	shovelFast   = 5                       // percent for each
	ShovelsMost  = 5
	shovelLater  = 500 * time.Millisecond // a costly hit
	WhistleStops = 4 * time.Second

	whistleKey = "overtime_whistled"

	textOneMoreThing  = "Overtime: One more thing. And then one more thing."
	textEndOfTheShift = "Overtime: Oh. Was that the end of the shift?"
)

// The skills of the bosses are plain, their rules make the difference.
var overtimeSkills = []*Skill{
	{ID: "overtime_hiss_of_steam", Name: "Hiss of Steam", Slot: Auto, Color: "#C87848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Hiss of Steam", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "overtime_one_more_thing", Name: "One More Thing", Slot: Free, Color: "#F0E0C8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "One More Thing", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	shiftsOffcut   = kindOf("slag", "offcut").strong(14)
	shiftsSlagback = kindOf("fire", "slagback").strong(14)
)

var scarfAreas = []Area{
	{Set: setByID("shifts"), Also: []func() Trick{newKnot}, Opening: scarfNoCard, After: "goodevening", Rank: 61,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Past the Canteen", "Past the Furnace"}, Line: "Lunch Pail: Go past the canteen. Nobody there shares anything."},
		Supplies: 9, Stages: 10, Gold: 78, Guests: []EnemyKind{shiftsOffcut, shiftsSlagback}, Words: []string{
			"Lunch Pail: That's Overtime. She's supposed to blow the whistle when work's over, but she forgot.",
			"Overtime: Attention, please. I see two people here and no cards. Here are two shovels.",
			"Riva: We don't work here. We only want that shiny thing by the furnace.",
			"Overtime: Nobody picks anything up during working hours.",
			"Tau: When does work finish?",
			"Overtime: As soon as I whistle. One more thing has to be done first. And after that, one more thing.",
			"Riva: Then we'll have to get that whistle out of her.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Overtime")},
			{"whistle", counted(whistleKey, 2, "Make Overtime blow her whistle twice")},
			{"drifted", onlyRoad("Always take the way past the furnace")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var scarfNights = map[string][]Night{
	"shifts": {
		{
			Name:     "Pay day",
			Foes:     []EnemyKind{kindOf("shifts", "punch_card"), kindOf("shifts", "punch_card"), shiftsSlagback, kindOf("shifts", "lunch_pail")},
			Champion: kindOf("shifts", "punch_card").as("Holiest Card", 160, "basic_jab", "shifts_shovel", "basic_kick"),
		},
		{
			Name:     "Lunch break",
			Foes:     []EnemyKind{kindOf("shifts", "lunch_pail"), shiftsOffcut, kindOf("shifts", "lunch_pail"), kindOf("shifts", "punch_card")},
			Champion: kindOf("shifts", "lunch_pail").as("Heaviest Pail", 180, "basic_blade", "shifts_lunch", "basic_guard"),
		},
	},
}

// scarfTale holds nothing up.
var scarfTale = Tale{
	{"guard_my_sandwich", "Lunch Pail", "Would you guard my cheese sandwich? Everybody here is hungry.", beatFoes(20, "shifts"), Reward{Gold: 1160, Supplies: 6},
		[]string{"Lunch Pail: I've counted twenty of them with that look in their eyes. Please keep them off my lid."},
		[]string{"Lunch Pail: It's still whole. I only smelled it once."}},
}

var scarfSpots = []Spot{
	{Key: "box_named_smith", Name: "Bench", From: "goodevening", At: Point{611, 292}, Hidden: true, Stop: &Stop{
		Before: "shifts", At: Point{611, 280}, Touch: Point{608, 292}, Gold: 150,
		Hint:  "A lunch box with a name on it",
		Text:  "It says \"Smith\", and it is very full.",
		Later: "Now it is empty, and somebody has washed it.", When: since("shifts"),
	}},
	{Key: "shifts", From: "goodevening", At: Point{584, 220}, Way: []Point{{611, 292}}},
}

var scarfFinds = []Part{
	{Key: "dropped_minute", Area: "shifts", Name: "The dropped minute", Clue: "It is warm, and somebody is humming in it.",
		Lines: []string{
			"Overtime: There is a whistle on me. I had forgotten that I have one, so I am going home.",
			"Lunch Pail: Does that mean I'm going to be opened now?",
		}},
}

var scarfVisits = []Scene{
	{Key: "the_good_bowl", After: "shifts", Slides: []Slide{
		{Key: "scarf_where_is_my_bowl", Lines: []string{
			"Tau: Where's my bowl?",
			"Riva: That's the one. I fixed the crack.",
		}},
		{Key: "scarf_a_red_dot", Lines: []string{
			"Tau: That crack was how I knew it was mine.",
			"Riva: I know. So I painted a red dot on it instead.",
		}},
		{Key: "scarf_very_carefully", Stands: 2 * time.Second},
		{Key: "scarf_on_friday", Lines: []string{
			"Riva: Is something wrong with it?",
			"Tau: No. It's very well done. I'll tell you on Friday.",
		}},
		{Key: "scarf_pot_lid", Stands: 3 * time.Second},
	}},
}

var (
	scarfArrival = Scene{Key: "before_you_turn_up", Slides: []Slide{
		{Key: "scarf_melted_sandwich", Lines: []string{
			"Riva: This is the day when you first came here. The early shift hasn't finished yet.",
			"Tau: I remember. It was so hot that my sandwich melted.",
		}},
		{Key: "scarf_there_is_our_minute", Lines: []string{"Riva: There's our minute. We pick it up, and we're gone before you turn up."}},
		{Key: "scarf_i_know_those_steps", Lines: []string{"Tau: I know those steps. That's me. I never lift my feet."}},
	}}
	scarfNoCard = Scene{Key: "youre_a_delivery", Slides: []Slide{
		{Key: "scarf_youre_a_delivery", Lines: []string{
			"Punch Card: You have no card, so there's no reason for you to be here.",
			"Riva: We're only picking something up.",
			"Punch Card: Then you're a delivery, and you're late.",
		}},
	}}
	scarfEnding = Scene{Key: "a_very_good_hiding_place", After: "shifts", Slides: []Slide{
		{Key: "scarf_not_in_there", Lines: []string{
			"Riva: Not in there, Tau.",
			"Tau: It's a very good hiding place.",
		}},
		{Key: "scarf_the_mould", Button: "Hide"},
		{Key: "scarf_lid_is_shut", Stands: 2 * time.Second},
		{Key: "scarf_as_tall_as_me", Lines: []string{"Young Tau: Look at that. A cake tin as tall as me, with a scarf."}},
		{Key: "scarf_two_eyes", Stands: 3 * time.Second},
		{Key: "scarf_really_nice", Lines: []string{
			"Riva: You looked straight at yourself.",
			"Tau: I remember that. I thought it was a really nice scarf.",
		}},
		{Key: "scarf_with_the_potatoes", Lines: []string{
			"Foundry Mother: That's my song. I've only had the first half of it for days, and it's been driving me mad.",
			"Tau: It fell down right next to you.",
			"Foundry Mother: Then stay for the second half. It's the part with the potatoes.",
		}},
		{Key: "scarf_logbook", Lines: []string{"One minute returned. One scarf admired, by its owner."}},
	}}
	scarfAfter = Scene{Key: "after_inside_there_was", Slides: []Slide{
		{Key: "scarf_inside_there_was", Lines: []string{
			"Miller: And then my mother opened the oven, and inside it there was...",
			"Miller: That's funny. I've told you this a hundred times.",
		}},
	}}
)

var (
	scarfEvenings = []lineOfDay{
		{Key: "act51_first_time_i_was_here", World: "backstage", Lines: []string{
			"Riva: There's coal dust on your nose.",
			"Tau: That's from the first time I was here.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["shifts"] > 0 && !p.beaten("shifts") }},
		{Key: "act51_soot_in_my_ears", World: "backstage", Lines: []string{
			"Riva: Have you still got soot in your ears?",
			"Tau: Say that again, please. I've got soot in my ears.",
		}, When: since("shifts"), Soon: true},
	}
	scarfMornings = []lineOfDay{
		{Key: "morning_who_to_thank", World: "backstage", Lines: []string{"Smith: I've found my old lunch box. Somebody washed it years ago, and I never knew who to thank."}, When: since("shifts")},
	}
)

// scarfAct is all of it.
var scarfAct = Act{
	Sequel: &Sequel{
		World: "backstage", Area: "shifts", From: "shifts", Scene: scarfArrival,
		Aim: "Pick up the minute by the furnace", Home: scarfEnding, Done: "Bring it to the one who hums", Gentle: true,
	},
	Areas: scarfAreas,
	Spots: scarfSpots,
	Host:  scarfTale,
	Gems: []Gem{
		{Set: setByID("shifts"), Stone: "Tektite", Talk: "It was hot once, and then it flew.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"shifts": "Lunch Pail: Oh, a colleague. He's half empty, poor thing.",
	},
	Rare:   []string{"shifts_whistle"},
	Nights: scarfNights,
	Bosses: map[string]Master{
		"shifts": {Moves: overtimeSkills, Trick: newOvertime},
	},
	Finds:    scarfFinds,
	Visits:   scarfVisits,
	Voices:   []string{"Lunch Pail", "Young Tau"},
	Evenings: scarfEvenings,
	Mornings: scarfMornings,
	Gossip: []Hearsay{
		{"shifts", []string{"Lookout: I slept right through Thursday. Then I woke up, and it was Thursday."}},
	},
	Last: addition{Scene: scarfAfter, In: scarfEnding.Key, Lead: "This was that evening, at a bedside."},
}
