package core

import "time"

// All names, texts and numbers of the third act of the seventh saga: a harbour full of water,
// a seat in the last row, and one drop. The rules are in plank.go.

const (
	turnHigh  = 20 // percent faster, for both sides
	turnHeros = 50 // percent, costly moves at low tide
	turnFoes  = 25 // percent

	tableHits  = 3 // costly hits until the next move is crossed out
	TableStops = 3 * time.Second
	tableTwice = 2 // corrections until only the strength is on it

	PassTakes   = 1200 * time.Millisecond // a bucket on its way through the row
	BucketEvery = 6 * time.Second         // below a third
	BucketShows = 1500 * time.Millisecond
	BucketStops = time.Second

	crossedKey = "table_crossed_out"
	bothTides  = "fights_in_both_tides" // the smaller of the two counts
	turnSeen   = "tide_turns_seen"

	textTideTurns      = "Tau: The tide turns every time we beat somebody here. So we always know what's next."
	textNotOnMe        = "The Tide Table: Wait. That was not on me."
	textHowMuchItHurts = "The Tide Table: From now on I only say how much it is going to hurt."
	textPassItOn       = "The Bucket Chain: Pass it on. Pass it on. Ouch."
	textStayingLow     = "Riva: It's low tide now, and it's staying low."
	textThrowWhatever  = "The Bucket Chain: Throw whatever you're holding."
)

var guideFullHarbour = guideText{"fullharbour", "The full harbour", "The tide turns with every foe you beat. High tide loads faster, low tide makes costly moves hit harder."}

// The skills of the bosses are plain, their rules make the difference.
var tidetableSkills = []*Skill{
	{ID: "tide_table_low_number", Name: "Low Number", Slot: Auto, Color: "#4890B0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Low Number", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "tide_table_high_water", Name: "High Water", Slot: Free, Color: "#F0E8C8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "High Water", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var loudestgullSkills = []*Skill{
	{ID: "loudest_gull_peck", Name: "Peck", Slot: Auto, Color: "#E8E8F0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Peck", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "loudest_gull_good_seats", Name: "Good Seats", Slot: Free, Color: "#F0A040", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Good Seats", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var bucketchainSkills = []*Skill{
	{ID: "bucket_chain_pass_it_on", Name: "Pass It On", Slot: Auto, Color: "#8890A0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Pass It On", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "bucket_chain_eight_buckets", Name: "Eight Buckets", Slot: Free, Color: "#80C0E0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Eight Buckets", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	harbourDeckhand = kindOf("storm", "deckhand").strong(11)
	harbourMudling  = kindOf("earth", "mudling").strong(11)
	seatsGull       = kindOf("fullharbour", "ticket_gull").strong(11)
	seatsBuoy       = kindOf("fullharbour", "lifebuoy").strong(11)
	seatsTicket     = kindOf("illusion", "ticket_man").strong(11)
)

// plankFullharbourOpening comes before the first trip there.
var plankFullharbourOpening = Scene{Key: "closer_to_the_edge", Slides: []Slide{
	{Key: "plank_closer_to_the_edge", Lines: []string{
		"Lifebuoy: Hold on, I'm going to save you!",
		"Tau: We're standing on land.",
		"Lifebuoy: Then come a bit closer to the edge, please.",
	}},
}}

// plankFrontseatsOpening comes before the first trip there.
var plankFrontseatsOpening = Scene{Key: "in_front_of_a_spoon", Slides: []Slide{
	{Key: "plank_in_front_of_a_spoon", Lines: []string{
		"Young Tau: Good morning, everybody!",
		"Tau: And now I bow. I practised that in front of a spoon.",
		"Riva: I could hardly see it. There was water in my helmet, and it smelled of fish.",
	}},
	{Key: "plank_i_also_accept_bread", Lines: []string{"Ticket Gull: Tickets, please. I also accept bread."}},
}}

var plankAreas = []Area{
	{Set: setByID("fullharbour"), Trick: newEbb, Also: []func() Trick{newKnot}, Opening: plankFullharbourOpening, After: "shifts", Rank: 62,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Pier", "The Wet Way"}, Line: "Ticket Gull: Take the pier for a view. The wet way costs one roll."},
		Supplies: 9, Stages: 10, Gold: 79, Guests: []EnemyKind{harbourDeckhand, harbourMudling}, Words: []string{
			"The Tide Table: High water at six, low water at noon. There is nothing on me about two visitors.",
			"Tau: I'm the one who wins case 288 at noon. I'd like to lose it instead.",
			"The Tide Table: You win at noon. It is printed on me, and I have never been wrong.",
			"Riva: He loses to me at cards every evening. It could happen.",
			"The Tide Table: If one number changes, then all of them are wrong. Go home before you spoil my afternoon.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Tide Table")},
			{"plan", counted(crossedKey, 4, "Cross out 4 moves of the Tide Table")},
			{"drifted", onlyRoad("Always take the wet way")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("frontseats"), Trick: newEbb, Also: []func() Trick{newKnot}, Opening: plankFrontseatsOpening, After: "fullharbour",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Row Nine", "Row One"}, Line: "Lifebuoy: Row one gets splashed. I'd be there in seconds."},
		Supplies: 9, Stages: 10, Gold: 80, Guests: []EnemyKind{seatsGull, seatsBuoy, seatsTicket}, Words: []string{"Loudest Gull: These are the good seats! Whoever sits here has to shout!"}, Challenges: []Challenge{
			{bossKey, beatNamed("Loudest Gull")},
			{"tides", counted(bothTides, 8, "Win 8 fights in each tide")},
			{"drifted", onlyRoad("Always take row one")},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(60 * time.Second))},
		}},
}

var plankFinale = Area{
	Set: &Set{
		ID: "bucketchain", Name: "The Bucket Chain", Place: "The Beach", Color: "#8890A0", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "the_bucket_chain", Name: "The Bucket Chain", HP: 370, Power: 13, Pause: 450 * time.Millisecond},
	},
	After: "frontseats", Stages: 1, Gold: 34, Duel: true, Won: TextVictory, Trick: newEbb, Also: []func() Trick{newKnot}, Opening: plankWholeSea,
	Words: []string{
		"The Bucket Chain: Excuse us. One sea, to be gone by this evening. It goes to the Depot.",
		"Tau: We don't want it back. We'd only like to keep one drop.",
		"The Bucket Chain: Every drop's been counted, and every drop's been signed for.",
		"Riva: Who's going to miss one?",
		"The Bucket Chain: We would. We've never lost one. So please step away from the water.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("The Bucket Chain")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(28 * time.Second))},
	},
}

var plankNights = map[string][]Night{
	"fullharbour": {
		{
			Name:     "Lifeguard practice",
			Foes:     []EnemyKind{kindOf("fullharbour", "lifebuoy"), kindOf("fullharbour", "lifebuoy"), harbourDeckhand, kindOf("fullharbour", "ticket_gull")},
			Champion: kindOf("fullharbour", "lifebuoy").as("Keenest Buoy", 175, "basic_blade", "fullharbour_raincape", "basic_guard"),
		},
		{
			Name:     "Bread on the pier",
			Foes:     []EnemyKind{kindOf("fullharbour", "ticket_gull"), harbourMudling, kindOf("fullharbour", "ticket_gull"), kindOf("fullharbour", "lifebuoy")},
			Champion: kindOf("fullharbour", "ticket_gull").as("Gull in Charge", 155, "basic_jab", "fullharbour_plank", "basic_kick"),
		},
	},
	"frontseats": {
		{
			Name:     "A full house",
			Foes:     []EnemyKind{seatsGull, seatsTicket, seatsBuoy, kindOf("frontseats", "bucket")},
			Champion: seatsGull.as("Second Loudest", 155, "basic_jab", "frontseats_bread", "basic_kick"),
		},
		{
			Name:     "It begins to drip",
			Foes:     []EnemyKind{kindOf("frontseats", "bucket"), kindOf("frontseats", "bucket"), seatsTicket, seatsBuoy},
			Champion: kindOf("frontseats", "bucket").as("Heaviest Bucket", 180, "basic_blade", "frontseats_bucket", "basic_heavy"),
		},
	},
}

// plankTale holds nothing up.
var plankTale = Tale{
	{"clear_the_pier", "Ticket Gull", "You want a seat? Then clear the pier, at both tides.", countUp(bothTides, 8, "fullharbour", "Beat 8 foes in each tide", "foes"), Reward{Gold: 1180, Supplies: 6},
		[]string{"Ticket Gull: They're all sitting on my numbers. I can't sell row nine if nobody can see it."},
		[]string{"Ticket Gull: Row nine, on the left. Please watch out for the bread."}},
	{"win_near_the_edge", "Lifebuoy", "Could you win near the edge? I'd like to practise saving people.", winFights(15, "fullharbour"), Reward{Gold: 1180, Supplies: 6},
		[]string{"Lifebuoy: Whoever loses usually falls in. I only need one, but it might take a few tries."},
		[]string{"Lifebuoy: I got one. He was dry, but he still said thank you."}},
	{"half_full_or_empty", "Bucket", "Am I half full or half empty? They all keep bumping into me.", beatFoes(20, "frontseats"), Reward{Gold: 1180, Supplies: 6},
		[]string{"Bucket: Every time one of them runs past, I slosh. Chase twenty away, and I'll have a proper look."},
		[]string{"Bucket: I've had a look. I'm half full, and there's a shrimp in me."}},
}

var plankSpots = []Spot{
	{Key: "return_the_bottle", Name: "Bottle", From: "shifts", At: Point{504, 172}, Hidden: true, Stop: &Stop{
		Before: "fullharbour", At: Point{504, 156}, Touch: Point{512, 164}, Gold: 150,
		Hint:  "A bottle in the water",
		Text:  "The note says \"Please return the bottle\".",
		Later: "Somebody has returned the bottle.", When: since("fullharbour"),
	}},
	{Key: "fullharbour", From: "shifts", At: Point{436, 204}, Way: []Point{{504, 172}}},
	{Key: "back_in_a_minute", Name: "Chair", From: "fullharbour", At: Point{360, 180}, Hidden: true, Stop: &Stop{
		Before: "frontseats", At: Point{360, 164}, Touch: Point{360, 168}, Supplies: 5,
		Hint:  "A chair with a coat on it",
		Text:  "On the coat it says \"Back in a minute\".",
		Later: "The coat is still waiting.", When: since("frontseats"),
	}},
	{Key: "frontseats", From: "fullharbour", At: Point{292, 208}, Way: []Point{{360, 180}}},
	{Key: "bucketchain", From: "frontseats", At: Point{204, 152}, Hidden: true},
}

var plankFinds = []Part{
	{Key: "case_poster", Area: "fullharbour", Name: "Case poster", Clue: "It says \"One side will win. We bring our own buckets.\"",
		Lines: []string{
			"The Tide Table: Go on, then. The numbers will not change.",
			"Tau: One of them will.",
		}},
	{Key: "happy_minute", Area: "frontseats", Name: "A happy minute", Clue: "It was under the captain's chair.",
		Lines: []string{"Ticket Gull: Somebody was very happy in that chair. I tore his ticket, so I remember."}},
}

var plankVisits = []Scene{
	{Key: "the_last_row", After: "frontseats", Slides: []Slide{
		{Key: "plank_best_day_of_his_life", Lines: []string{
			"Old Captain: Look at that lad. He's having the best day of his life.",
			"Tau: He's about to win your sea.",
			"Old Captain: I know. I've got eyes.",
		}},
		{Key: "plank_waiting_for_a_tide", Lines: []string{
			"Old Captain: I've won plenty of these myself. Today I'm sitting down for one, and it's wonderful.",
			"Tau: But all the water will be gone.",
			"Old Captain: Then I'll wait for it. I'm good at waiting for a tide. Now hush, he's nearly there.",
		}},
		{Key: "plank_put_it_down", Button: "Put it down"},
		{Key: "plank_everybody_claps", Stands: 2 * time.Second},
		{Key: "plank_hed_have_hated_it", Lines: []string{
			"Riva: You didn't do it.",
			"Tau: No. He'd have hated it.",
		}},
	}},
}

var (
	plankArrival = Scene{Key: "case_288_today", Slides: []Slide{
		{Key: "plank_how_much_water", Lines: []string{
			"Riva: This is Low Tide, before anybody called it that. Look how much water there is.",
			"On a sign: Case 288 today. Bring a hat.",
		}},
		{Key: "plank_if_i_lose_today", Lines: []string{
			"Tau: I won this one. That's why they lost their sea.",
			"Riva: They've got it back now. You brought it back yourself.",
			"Tau: But they sat on dry sand for years first. If I lose today, that never happens.",
		}},
		{Key: "plank_one_wet_board", Lines: []string{
			"Tau: One wet board on the ramp, and I'll slip and lose.",
			"Riva: We came to pick up a minute, Tau.",
			"Tau: We can do both.",
		}},
	}}
	plankWholeSea = Scene{Key: "whole_sea_into_boxes", Slides: []Slide{
		{Key: "plank_whole_sea_into_boxes", Lines: []string{"Riva: So that's how they got a whole sea into boxes."}},
	}}
	plankEnding = Scene{Key: "one_drop_left_behind", Slides: []Slide{
		{Key: "plank_did_anybody_count", Lines: []string{"The Bucket Chain: We're one short. Did anybody count?"}},
		{Key: "plank_a_drop_on_the_sand", Button: "Pick it up"},
		{Key: "plank_where_to_put_a_drop", Button: "Let go", Lines: []string{
			"Tau: I don't know where else to put a drop.",
			"Riva: Somebody's going to find it there.",
		}},
		{Key: "plank_somebody_did", Lines: []string{"Tau: Somebody did."}},
		{Key: "plank_shoes_off", Lines: []string{
			"Old Captain: So that's where it went. I knew I'd been happy somewhere, and I couldn't think where.",
			"Tau: You lost your sea that day.",
			"Old Captain: I did. And then I took my shoes off, and I walked home on the sand.",
		}},
		{Key: "plank_logbook", Lines: []string{"Case 288 is still won. We left one drop behind, on purpose."}},
	}}
	plankAfter = Scene{Key: "after_tomorrow_then", Slides: []Slide{
		{Key: "plank_tomorrow_then", Lines: []string{"Nearly: Well. Tomorrow, then."}},
	}}
)

var (
	plankEvenings = []lineOfDay{
		{Key: "act52_shoes_full_of_sea", World: "backstage", Lines: []string{
			"Riva: Your shoes are still full of sea.",
			"Tau: I'm keeping a little of it. It was a good sea.",
		}, When: func(p *Profile) bool {
			return p.LostInARow > 0 && p.Trips["fullharbour"] > 0 && !p.beaten("bucketchain")
		}},
		{Key: "act52_im_trying_to_win", World: "backstage", Lines: []string{
			"Riva: You wanted to lose today. You lose to me every evening, and you've never once tried to.",
			"Tau: That's different. When we play cards I'm trying to win.",
		}, When: since("fullharbour"), Soon: true},
		{Key: "act52_id_brought_a_board", World: "backstage", Lines: []string{
			"Tau: The captain wasn't sad at all.",
			"Riva: Did you want him to be?",
			"Tau: No. But I'd brought a board.",
		}, When: since("bucketchain"), Soon: true},
	}
	plankMornings = []lineOfDay{
		{Key: "morning_only_bit_it_once", World: "backstage", Lines: []string{"Ticket Gull: You dropped this. I only bit it once."}, When: since("fullharbour")},
	}
)

// plankAct is all of it.
var plankAct = Act{
	Sequel: &Sequel{
		World: "backstage", Area: "fullharbour", Last: "bucketchain", From: "fullharbour", Scene: plankArrival,
		Each: []string{
			"Get to the ring before case 288 begins",
			"Find a seat in the last row",
			"Save one drop of the sea",
		}, Home: plankEnding, Done: "Bring the captain his minute", Gentle: true,
	},
	Areas: append(plankAreas, plankFinale),
	Spots: plankSpots,
	Host:  plankTale,
	Gems: []Gem{
		{Set: setByID("fullharbour"), Stone: "Lazulite", Talk: "It's as blue as a full harbour.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("frontseats"), Stone: "Phenakite", Talk: "Everybody mistakes it for something else.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"fullharbour": "Lifebuoy: I saved this one. It was floating very well by itself.",
		"frontseats":  "Ticket Gull: It hasn't got a ticket, so I'm keeping the crust.",
	},
	Rare:   []string{"fullharbour_wave", "frontseats_bucket"},
	Nights: plankNights,
	Bosses: map[string]Master{
		"fullharbour": {Moves: tidetableSkills, Trick: newTideTable},
		"frontseats":  {Moves: loudestgullSkills, Trick: newLoudestGull},
		"bucketchain": {Moves: bucketchainSkills, Trick: newBucketChain},
	},
	Finds:    plankFinds,
	Visits:   plankVisits,
	Voices:   []string{"Ticket Gull", "On a sign", "Young Tau"},
	Evenings: plankEvenings,
	Mornings: plankMornings,
	Gossip: []Hearsay{
		{"bucketchain", []string{"Swimmer: The captain walked into the water with his shoes on. He said he knows how to dry them!"}},
	},
	Last: addition{Scene: plankAfter, In: plankEnding.Key, Lead: "This was that night, beside a mill wheel."},
	Guide: []lesser{
		{guideFullHarbour, turnSeen, "haste"},
	},
}
