package core

import "time"

// All names, texts and numbers of the third act of the fourth saga: a night train in which
// everybody sleeps. The rules are in carriage.go.

const (
	InTheCar   = 3  // sleepers
	sleepCosts = 1  // sleepers that a costly move of either side wakes
	sleepForce = 25 // percent more damage of the next costly skill while all of them sleep
	hissStops  = 800 * time.Millisecond

	doorShutFor  = 5 * time.Second
	doorOpenFor  = 3 * time.Second
	doorOpenHurt = 50          // percent of the damage while it stands open
	doorShakes   = time.Second // before every change

	BusyFor  = 5 * time.Second // the Conductor looks after three who are awake
	busyHurt = 50              // percent more damage meanwhile

	asleepKey = "won_while_asleep"
	awakeKey  = "all_three_awake"
	sleepSeen = "sleepers_seen"

	textListenFirst  = "On his card: Listen first."
	textEverybodyShh = "Everybody: Shh."
	textThatWasMe    = "The Door: Sorry, that was me. And that was me as well."
	textDodges       = "On his card: I can dodge you until all three of them wake up."
	textSinceTuesday = "On his card: I've heard you coming since Tuesday."
	textTunnel       = "On his card: Tunnel. You can be as loud as you like now."
)

var guideSleepers = guideText{"sleepers", "Sleepers", "A skill that costs energy wakes one of three sleepers. While all three sleep, you see what the foe does next, and your next strong skill hits harder."}

// The skills of the bosses are plain, their rules make the difference.
var squeakyDoorSkills = []*Skill{
	{ID: "squeaky_creak", Name: "Creak", Slot: Auto, Color: "#A87848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Creak", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "squeaky_wide_open", Name: "Wide Open", Slot: Free, Color: "#E8D0A0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Wide Open", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var conductorSkills = []*Skill{
	{ID: "conductor_ticket_snip", Name: "Ticket Snip", Slot: Auto, Color: "#486890", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Ticket Snip", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "conductor_last_stop", Name: "Last Stop", Slot: Free, Color: "#F0E0A8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Last Stop", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	carfourSlipper = kindOf("corridor", "slipper").strong(17)
	carfourOwl     = kindOf("shadow", "soot_owl").strong(17)
	carnineTrolley = kindOf("carfour", "tea_trolley").strong(16)
	carnineMask    = kindOf("carfour", "sleep_mask").strong(16)
	carnineCuckoo  = kindOf("clockwork", "cuckoo_bird").strong(16)
)

var carriageAreas = []Area{
	{Set: setByID("carfour"), After: "bottleneck", Rank: 35, Trick: newPassengers, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Aisle", "Luggage Rack"}, Line: "On his card: The aisle, please. The luggage rack bites."},
		Supplies: 9, Stages: 10, Gold: 45, Guests: []EnemyKind{carfourSlipper, carfourOwl}, Words: []string{
			"The Door: Please don't come through here. I squeak.",
			"Tau: We only want to get to car nine. We'll be very quick.",
			"The Door: That's worse. When I'm in a hurry, they hear me all the way up to the engine.",
			"Riva: How often does somebody go through?",
			"The Door: Never. I've stayed shut for six years, and everybody has slept so well.",
			"Tau: Our friend's back there, and he hasn't got a hat.",
			"The Door: I'm sorry about his hat. But I've got forty-one people asleep, and I won't wake them.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Squeaky Door")},
			{"asleep", counted(asleepKey, 10, "Win 10 fights while all three sleep")},
			{"drifted", onlyRoad("Always take the Luggage Rack")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("carnine"), Quest: "let_them_sleep", After: "carfour", Trick: newPassengers, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Sleepers' Side", "Talkers' Side"}, Line: "On his card: Left for sleepers. On the right they talk."},
		Supplies: 9, Stages: 10, Gold: 46, Guests: []EnemyKind{carnineTrolley, carnineMask, carnineCuckoo}, Words: []string{
			"On his card: You two are the loudest people I've ever had on this train.",
			"Tau: I only whispered.",
			"On his card: You whisper with your whole scarf.",
			"Riva: We won't stay. We just want to see if our friend's all right.",
			"On his card: He paid for a seat where nobody asks him that. Everybody here did.",
			"On his card: If I let you through, it isn't a quiet train any more. So please get off at the next stop.",
			"Tau: But then we'll lose him.",
			"On his card: Yes. I'm sorry. I'll be gentle, and I'll be quiet.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Conductor")},
			{"awake", counted(awakeKey, 5, "Wake all three 5 times near the Conductor")},
			{"drifted", onlyRoad("Always take the Talkers' Side")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var carriageNights = map[string][]Night{
	"carfour": {
		{
			Name:     "Tea service",
			Foes:     []EnemyKind{kindOf("carfour", "tea_trolley"), kindOf("carfour", "tea_trolley"), carfourSlipper, kindOf("carfour", "sleep_mask")},
			Champion: kindOf("carfour", "tea_trolley").as("Shyest Trolley", 150, "basic_jab", "carfour_oil", "basic_heavy"),
		},
		{
			Name:     "Honeymoon",
			Foes:     []EnemyKind{carfourSlipper, carfourSlipper, kindOf("carfour", "sleep_mask"), carfourOwl},
			Champion: carfourSlipper.as("Left and Right", 145, "basic_jab", "carfour_slippers", "basic_kick"),
		},
	},
	"carnine": {
		{
			Name:     "Deep sleep",
			Foes:     []EnemyKind{kindOf("carnine", "snore"), kindOf("carnine", "snore"), carnineMask, carnineTrolley},
			Champion: kindOf("carnine", "snore").as("Deepest Snore", 160, "basic_blade", "carnine_express", "basic_guard"),
		},
		{
			Name:     "Half past three",
			Foes:     []EnemyKind{carnineCuckoo, carnineCuckoo, kindOf("carnine", "snore"), carnineMask},
			Champion: carnineCuckoo.as("Quietest Cuckoo", 145, "basic_jab", "carnine_brake", "basic_heavy"),
		},
	},
}

// carriageTale holds nothing up.
var carriageTale = Tale{
	{"let_them_sleep", "Conductor", "Win six fights, and let all three of them sleep through it.", countUp(asleepKey, 6, "carfour", "Win 6 fights while all three sleep", "fights"), Reward{Gold: 650, Supplies: 6},
		[]string{"On his card: If you can manage that, I'll believe that you can walk through car nine."},
		[]string{"On his card: Six fights, and one of them even snored. You may go through."}},
	{"squeaky_wheels", "Conductor", "Please get my trolleys back. They've run off to the end of the train.", winFights(15, "carnine"), Reward{Gold: 660, Supplies: 6},
		[]string{"On his card: They ran away because they squeak and are ashamed of it. They only come back if they lose."},
		[]string{"On his card: They're all back. I've put slippers on their wheels."}},
}

var carriageSpots = []Spot{
	{Key: "loud_list", Name: "List", From: "bottleneck", At: Point{372, 344}, Hidden: true, Stop: &Stop{
		Before: "carfour", At: Point{372, 324}, Touch: Point{372, 324}, Gold: 150,
		Hint:  "A list of forbidden sounds",
		Text:  "Trumpets, crisps and good news.",
		Later: "Somebody has added: Tau.", When: wentTo("carfour"),
	}},
	{Key: "carfour", From: "bottleneck", At: Point{448, 312}, Way: []Point{{372, 344}}},
	{Key: "two_pillows", Name: "Passenger", From: "carfour", At: Point{524, 332}, Hidden: true, Stop: &Stop{
		Before: "carnine", At: Point{524, 312}, Touch: Point{524, 324}, Supplies: 5,
		Hint:  "A passenger with two pillows",
		Text:  "One of them is for whoever sits down beside him.",
		Later: "The seat reserved for W. is warm again.", When: since("carnine"),
	}},
	{Key: "carnine", From: "carfour", At: Point{584, 264}, Way: []Point{{524, 332}}},
}

var carriageFinds = []Part{
	{Key: "hinge_pin", Area: "carfour", Name: "Hinge pin", Clue: "It has been polished by thousands of careful hands.",
		Lines: []string{
			"Riva: Try it now.",
			"The Door: I moved, and I didn't hear a thing. Would you mind if I did that again?",
		}},
	{Key: "window_seat", Area: "carnine", Name: "Window seat", Clue: "The sign says \"Reserved for W.\" There are crumbs of cheese on the table.",
		Lines: []string{
			"Tau: He got off because we got on.",
			"Riva: Maybe. Or maybe it was his stop.",
		}},
}

var carriageVisits = []Scene{
	{Key: "she_opens_and_shuts", After: "carfour", Slides: []Slide{
		{Key: "carriage_oiled_hinge", Lines: []string{
			"Tau: She's been opening and closing ever since.",
			"Riva: So would I.",
		}},
	}},
}

var (
	carriageArrival = Scene{Key: "no_whistle", Slides: []Slide{
		{Key: "carriage_dark_train", Lines: []string{
			"Ship: That train did not say hello. It made no sound at all.",
			"Tau: The tracks stop right at the platform. He must have got on.",
		}},
		{Key: "carriage_upside_down", Lines: []string{
			"On his card: Tickets, please. And no paper bags.",
			"Riva: Two tickets, please. We're looking for a tall man with a rucksack.",
			"On his card: Car nine, the window seat. He asked me to keep people away from him.",
			"On his card: So I'll have to keep you away as well.",
		}},
		{Key: "carriage_scarves", Lines: []string{
			"Tau: Are they all running away from something?",
			"On his card: Mostly from trumpets.",
			"Riva: That reminds me of a mountain.",
		}},
	}}
	carriageEnding = Scene{Key: "count_the_windows", Slides: []Slide{
		{Key: "carriage_warm_cushion", Stands: 2 * time.Second},
		{Key: "carriage_emergency_brake", Lines: []string{"Colonel Latch: The train has stopped, and everybody is safe. I have already written that down."}},
		{Key: "carriage_hold_the_train", Lines: []string{
			"Aunt Winter: You poor things, out here in the cold at this hour. I have a bed for each of you.",
			"On his card: Nobody here is cold.",
			"Aunt Winter: They are only too polite to say so.",
		}},
		{Key: "carriage_hand_on_mouth", Lines: []string{
			"Riva: Don't shout. Listen to her for a moment.",
			"Aunt Winter: Thirty-nine, forty, forty-one. And one is missing.",
		}},
		{Key: "carriage_whisper", Lines: []string{
			"Tau: She's counting them, to see if they're all there.",
			"Tau: Aunt Winter? You can count them through the window. Then they can stay where they are.",
		}},
		{Key: "carriage_paw_on_glass", Stands: 3 * time.Second},
		{Key: "carriage_warm_hands", Lines: []string{"Aunt Winter: This one has warm hands. Very well, then. But I will come and count again."}},
		{Key: "carriage_wave", Lines: []string{
			"On his card: Nobody's ever whispered that well on my train.",
			"Tau: Would you like to come to supper one day?",
			"On his card: Fourteen people and a trumpet? No, thank you. But I'd like to go past and wave.",
			"Tau: Then I'll write down when we're quiet.",
		}},
		{Key: "carriage_locks_a_street", Lines: []string{
			"Colonel Latch: The train is a success. On the way home I shall lock one street in Midnight.",
			"Riva: That's Neon Alley. The last tram goes through there.",
		}},
		{Key: "carriage_two_on_thursday", Lines: []string{
			"Riva: I'm cooking for two on Thursday.",
			"Tau: That's nice. Who's coming?",
		}},
		{Key: "carriage_logbook", Lines: []string{
			"One train, and nobody was cold.",
			"We may wave when it goes past.",
		}},
	}}
	carriageAfter = Scene{Key: "after_window_seat", Slides: []Slide{
		{Key: "carriage_round_table", Lines: []string{"On his card: He draws the same picture every night, and he never finishes the last chair."}},
	}}
)

var (
	carriageEvenings = []lineOfDay{
		{Key: "act26_whisper", World: "tracks", Lines: []string{
			"Riva: Why are we whispering? We're at home.",
			"Tau: I forgot to stop.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["carfour"] > 0 && !p.beaten("carnine") }},
		{Key: "act26_sorry", World: "tracks", Lines: []string{
			"Riva: I like that door.",
			"Tau: Because it squeaks?",
			"Riva: Because it says sorry straight away. I always need three days.",
		}, When: since("carfour")},
	}
	carriageMornings = []lineOfDay{
		{Key: "morning_night_train", World: "tracks", Lines: []string{"Ship: The night train went past, and somebody put this on our step."}, When: since("carnine")},
	}
)

// carriageAct is all of it.
var carriageAct = Act{
	Sequel: &Sequel{
		World: "tracks", Area: "carfour", Last: "carnine", From: "carfour", Scene: carriageArrival,
		Each: []string{
			"Take the night train",
			"Look at the window seat",
		}, Home: carriageEnding, Done: "Follow the tracks past the last village", Gentle: true,
	},
	Areas: carriageAreas,
	Spots: carriageSpots,
	Host:  carriageTale,
	Gems: []Gem{
		{Set: setByID("carfour"), Stone: "Jet", Talk: "It's old wood. That's why it's so light.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("carnine"), Stone: "Smoky Quartz", Talk: "It looks like a window at night.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"carfour": "This is for the lady in seat six. It does not crunch.",
		"carnine": "This is for the conductor. I left the paper off.",
	},
	Rare:   []string{"carfour_rack", "carnine_express"},
	Nights: carriageNights,
	Bosses: map[string]Master{
		"carfour": {Moves: squeakyDoorSkills, Trick: newSqueakyDoor},
		"carnine": {Moves: conductorSkills, Trick: newConductor},
	},
	Finds:     carriageFinds,
	Visits:    carriageVisits,
	Voices:    []string{"Tau", "The Door", "On his card"},
	Souvenirs: []Souvenir{{"timetable", carriageEnding.Key, "", ""}},
	Evenings:  carriageEvenings,
	Mornings:  carriageMornings,
	Gossip: []Hearsay{
		{"carnine", []string{"Lookout: A train went by last night. I saw it, but I couldn't hear it, so I counted it twice."}},
	},
	Last: addition{Scene: carriageAfter, In: carriageEnding.Key, Lead: "This was that night, in car nine."},
	Guide: []lesser{
		{guideSleepers, sleepSeen, "sleep"},
	},
}
