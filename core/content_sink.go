package core

import "time"

// All names, texts and numbers of the second act of the sixth saga: a sea of dishwater and a
// lighthouse. The rules are in sink.go.

const (
	drainFirst = 4 * time.Second
	DrainEvery = 8 * time.Second
	drainShows = 2 * time.Second
	drainTakes = 1  // energy from each, but never the last one
	flowMore   = 25 // percent, for the next costly hit of the heroes

	gulpAt       = 3 // basic hits: the first one lands, the Sponge swallows the other two
	gulpSlower   = 5 // percent for every one
	GulpsToSpill = 4
	SpillLoads   = 2 * time.Second
	spillBack    = 25 // damage to himself

	plugFirst  = 4 * time.Second // the Plug
	plugShows  = 1500 * time.Millisecond
	PlugStands = 10 * time.Second
	PlugSits   = 8 * time.Second
	plugMore   = 40 // percent, while he stands
	PlugDrains = 3 * time.Second
	PlugNeeds  = 2 // costly hits

	currentKey  = "current_ridden"
	standingKey = "beaten_standing"
	drainSeen   = "drain_seen"

	textThatsTheDrain = "Speck: That's the drain! It pulls a bit of energy out of everybody."
	textNowItPushes   = "Speck: And now it pushes. Hit them while the water's with you!"
	textFryingPan     = "The Sponge: The frying pan said that I smell. That was in March."
	textSoaksIn       = "The Sponge: Small hits soak in. After four of those, I have to wring myself out."
	textMakeHimSit    = "Speck: The sea's running out! Make him sit down!"
	textMissingMeYet  = "The Plug: Are they missing me yet?"
)

var guideDrain = guideText{"drain", "The drain", "Every eight seconds it takes 1 energy from each fighter. After that your next costly hit does a quarter more."}

// The skills of the bosses are plain, their rules make the difference.
var spongeSkills = []*Skill{
	{ID: "sponge_wet_hug", Name: "Wet Hug", Slot: Auto, Color: "#E8C848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Wet Hug", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "sponge_wring_out", Name: "Wring Out", Slot: Free, Color: "#A8D8E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Wring Out", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var plugSkills = []*Skill{
	{ID: "plug_bump", Name: "Bump", Slot: Auto, Color: "#586070", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Bump", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "plug_get_up", Name: "Get Up", Slot: Free, Color: "#A8D8E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Get Up", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	platesRing    = kindOf("concord", "napkin_ring").strong(10)
	platesMudling = kindOf("earth", "mudling").strong(10)
	whirlBubble   = kindOf("plates", "soap_bubble").strong(10)
	whirlDeckhand = kindOf("storm", "deckhand").strong(10)
	whirlFisher   = kindOf("frost", "ice_fisher").strong(10)
)

var sinkAreas = []Area{
	{Set: setByID("plates"), Trick: newDrain, Also: []func() Trick{newKnot}, Opening: sinkYourShip, After: "kick", Rank: 53,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Round the Plate", "Over the Plate"}, Line: "Speck: Round the plate it's calm. Over it, there's gravy."},
		Supplies: 9, Stages: 10, Gold: 65, Guests: []EnemyKind{platesRing, platesMudling}, Words: []string{
			"Speck: We've got to get past the Sponge. Behind him there's only one more bit of sea, and then Dot's island.",
			"The Sponge: The giants press me flat every single day, and then they put me back in the wet corner.",
			"Tau: I'm sorry. How do you feel?",
			"The Sponge: Nobody has ever asked me that.",
			"Riva: And now you're going to tell him, aren't you?",
			"The Sponge: I have soaked up everything for years. It all has to come out now, and you are in the way.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Sponge")},
			{"current", counted(currentKey, 25, "Ride the current 25 times")},
			{"drifted", onlyRoad("Always take the way over the plate")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("whirl"), Trick: newDrain, Also: []func() Trick{newKnot}, Opening: sinkScrubbed, After: "plates",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Left Round", "Right Round"}, Line: "Deckhand: Left is wet. Right is wet, and it spins."},
		Supplies: 9, Stages: 10, Gold: 66, Guests: []EnemyKind{whirlBubble, whirlDeckhand, whirlFisher}, Words: []string{
			"Speck: He sits on the drain. If he gets up, our whole sea runs out, and the towns with it.",
			"The Plug: I have held this sea for eleven years, and nobody has ever said thank you. Today I am leaving.",
			"Riva: You can't leave. People live on this water.",
			"The Plug: Then they should have thought of that. I am getting up now.",
			"Tau: Couldn't we talk about it?",
			"The Plug: I have been talking for eleven years. You will have to make me sit down.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Plug")},
			{"standing", counted(standingKey, 1, "Beat the Plug while he stands")},
			{"drifted", onlyRoad("Always take the way on the right")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

var sinkNights = map[string][]Night{
	"plates": {
		{
			Name:     "Fenna washes up",
			Foes:     []EnemyKind{kindOf("plates", "fork_pirate"), kindOf("plates", "fork_pirate"), platesRing, kindOf("plates", "soap_bubble")},
			Champion: kindOf("plates", "fork_pirate").as("Pirate Aunt", 165, "basic_blade", "plates_wave", "basic_heavy"),
		},
		{
			Name:     "Lukewarm and still",
			Foes:     []EnemyKind{kindOf("plates", "soap_bubble"), platesMudling, kindOf("plates", "soap_bubble"), kindOf("plates", "fork_pirate")},
			Champion: kindOf("plates", "soap_bubble").as("Proudest Bubble", 145, "basic_jab", "plates_foam", "basic_guard"),
		},
	},
	"whirl": {
		{
			Name:     "Foam up to the roof",
			Foes:     []EnemyKind{kindOf("whirl", "bottle_brush"), kindOf("whirl", "bottle_brush"), whirlBubble, whirlFisher},
			Champion: kindOf("whirl", "bottle_brush").as("Stiffest Brush", 175, "basic_blade", "whirl_scrub", "basic_heavy"),
		},
		{
			Name:     "Madame Hush washes up",
			Foes:     []EnemyKind{whirlDeckhand, whirlFisher, whirlBubble, kindOf("whirl", "bottle_brush")},
			Champion: whirlDeckhand.as("Second Mate", 160, "basic_jab", "whirl_spin", "basic_heavy"),
		},
	},
}

// sinkTale holds nothing up.
var sinkTale = Tale{
	{"win_us_a_ship", "Fork Pirate", "Could you win us a ship? We've only got the hooks.", beatFoes(20, "plates"), Reward{Gold: 980, Supplies: 6},
		[]string{"Fork Pirate: Whoever loses here swims home and leaves his boat. Twenty losers, and we're in business."},
		[]string{"Fork Pirate: It's a saucer, but we're calling it a cruiser."}},
	{"floating_by_mistake", "Napkin Ring", "Would you pull me out? I'm floating out here by mistake.", winFights(12, "plates"), Reward{Gold: 980, Supplies: 6},
		[]string{"Napkin Ring: Win your fights near me, please. Whenever somebody falls in, a wave takes me closer to land."},
		[]string{"Napkin Ring: Thank you. I was about to rescue you, just so you know."}},
	{"hat_first", "Deckhand", "Could you show me how to hit with the current? I go in hat first.", countUp(currentKey, 12, "whirl", "Hit 12 times with the current", "hits"), Reward{Gold: 1000, Supplies: 6},
		[]string{"Deckhand: I'm looking for a ship of a normal size, but I'd settle for staying on my feet."},
		[]string{"Deckhand: My hat went down the drain, and I'm still standing. That's a good trade."}},
	{"proper_scrub", "Bottle Brush", "Would you send twenty of them my way? They need a proper scrub.", beatFoes(20, "whirl"), Reward{Gold: 1000, Supplies: 6},
		[]string{"Bottle Brush: They won't sit still for me. After a fight with you they're too tired to run."},
		[]string{"Bottle Brush: They sparkle, and they're furious. It's been a good day."}},
}

var sinkSpots = []Spot{
	{Key: "spoon_photo", Name: "Photo", From: "kick", At: Point{611, 292}, Hidden: true, Stop: &Stop{
		Before: "plates", At: Point{611, 280}, Touch: Point{608, 292}, Gold: 150,
		Hint:  "A photo of eight people on a spoon",
		Text:  "It says: The Admiral was rowing, and we held on tight.",
		Later: "They have booked again for next year.", When: since("plates"),
	}},
	{Key: "plates", From: "kick", At: Point{584, 220}, Way: []Point{{611, 292}}},
	{Key: "soaking_pan", Name: "Pan", From: "plates", At: Point{504, 172}, Hidden: true, Stop: &Stop{
		Before: "whirl", At: Point{504, 156}, Touch: Point{512, 164}, Supplies: 5,
		Hint:  "A frying pan on the horizon",
		Text:  "It has been soaking since last month.",
		Later: "Somebody has scratched one corner clean.", When: since("whirl"),
	}},
	{Key: "whirl", From: "plates", At: Point{436, 204}, Way: []Point{{504, 172}}},
}

var sinkFinds = []Part{
	{Key: "bottle_cap", Area: "plates", Name: "Bottle cap", Clue: "It still smells of lemon.",
		Lines: []string{
			"The Sponge: That was good. I feel ten pounds lighter.",
			"Tau: I'll ask you again tomorrow.",
			"The Sponge: Then you may go through. Mind the whirl, it is in a mood today.",
		}},
	{Key: "fishing_hook", Area: "whirl", Name: "Fishing hook", Clue: "It is a paper clip on a string, and it is still waiting for a teaspoon.",
		Lines: []string{
			"Speck: Thank you for holding our sea.",
			"The Plug: Say that again, please. And slowly.",
		}},
}

var (
	sinkArrival = Scene{Key: "thats_the_sea", Slides: []Slide{
		{Key: "sink_mind_your_head", Lines: []string{
			"Tau: That's our sink.",
			"Speck: That's the sea. Mind your head, there's a sail.",
		}},
		{Key: "sink_giants_are_nice", Lines: []string{
			"Tau: Giants are really quite nice, you know. They cook soup for each other.",
			"Speck: I believe you. And then they do the washing-up, and we lose a boat.",
		}},
		{Key: "sink_washing_up", Lines: []string{
			"Riva: Somebody's doing the washing-up.",
			"Tau: They mean well.",
		}},
	}}
	sinkYourShip = Scene{Key: "hand_over_your_ship", Slides: []Slide{
		{Key: "sink_hand_over", Lines: []string{
			"Fork Pirate: Hand over your ship!",
			"Speck: Where's your own?",
			"Fork Pirate: We don't talk about that.",
		}},
	}}
	sinkScrubbed = Scene{Key: "not_scrubbed", Slides: []Slide{
		{Key: "sink_not_scrubbed", Lines: []string{
			"Bottle Brush: You haven't been scrubbed.",
			"Tau: I had a bath in the soup.",
			"Bottle Brush: I can see that.",
		}},
	}}
	sinkEnding = Scene{Key: "the_lighthouse", After: "whirl", Slides: []Slide{
		{Key: "sink_come_in", Button: "Knock", Lines: []string{"Dot: Come in, it's open. I'm too old to get up for people."}},
		{Key: "sink_with_a_squeak", Lines: []string{
			"Tau: They say that you've seen the sun.",
			"Dot: Every morning at six. It came up with a squeak, first red and then gold.",
		}},
		{Key: "sink_it_had_a_handle", Lines: []string{
			"Tau: Suns don't squeak.",
			"Dot: Ours did. It had a handle.",
		}},
		{Key: "sink_a_hand", Lines: []string{
			"Dot: One day a hand came down and took the handle out. After that it stayed dark.",
			"Speck: Where did the hand go with it?",
			"Dot: Over the rug, towards the big drawer. I waved, but it didn't see me.",
		}},
		{Key: "sink_coming_with_you", Lines: []string{"Dot: I'm coming with you. I want to hear that squeak once more before I sit down again."}},
		{Key: "sink_crumb_on_your_chin", Lines: []string{"Dot: You've got a crumb on your chin."}},
		{Key: "sink_logbook", Lines: []string{"The sun had a handle. Somebody took it."}},
	}}
	sinkAfter = Scene{Key: "after_small_round_hole", Slides: []Slide{
		{Key: "sink_small_round_hole", Lines: []string{"Riva holds a lamp up to the stove. There is a small round hole in it."}},
	}}
)

var (
	sinkEvenings = []lineOfDay{
		{Key: "act43_foam_in_my_ear", World: "stove", Lines: []string{
			"Tau: I've got foam in my ear.",
			"Riva: Leave it in. It suits you.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["plates"] > 0 && !p.beaten("whirl") }},
		{Key: "act43_smell_of_lemon", World: "stove", Lines: []string{
			"Speck: You smell of lemon.",
			"Tau: Is that bad?",
			"Speck: It's clean. I'll get used to it.",
		}, When: since("plates"), Soon: true},
		{Key: "act43_just_wake_up", World: "stove", Lines: []string{
			"Dot: Who wakes everybody up in your house?",
			"Tau: Riva does.",
			"Riva: And nothing wakes me. I just wake up.",
		}, When: since("whirl"), Soon: true},
	}
	sinkMornings = []lineOfDay{
		{Key: "morning_half_a_noodle", World: "stove", Lines: []string{"Speck: The tide washed this up, and half a noodle. I've eaten the noodle."}, When: since("plates")},
	}
)

// sinkAct is all of it.
var sinkAct = Act{
	Sequel: &Sequel{
		World: "stove", Area: "plates", Last: "whirl", From: "plates", Scene: sinkArrival,
		Each: []string{
			"Sail across the sink to find Dot",
			"Keep the sea in the sink",
		}, Home: sinkEnding, Done: "Look for the handle of the sun", Gentle: true,
	},
	Areas: sinkAreas,
	Spots: sinkSpots,
	Host:  sinkTale,
	Gems: []Gem{
		{Set: setByID("plates"), Stone: "Chrysocolla", Talk: "It's the green of a pot nobody washes.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("whirl"), Stone: "Andalusite", Talk: "It's got two colours. I charge for both.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"plates": "Speck: That tin floats. So now it's a ferry.",
		"whirl":  "Riva: The bread's soaked, but the note's dry. He must've known.",
	},
	Smalls: []Small{{smallDot, "Dot", "Heal 2 after every fight you win.", sinkEnding.Key}},
	Rare:   []string{"plates_wave", "whirl_scrub"},
	Nights: sinkNights,
	Bosses: map[string]Master{
		"plates": {Moves: spongeSkills, Trick: newSponge},
		"whirl":  {Moves: plugSkills, Trick: newPlug},
	},
	Finds:    sinkFinds,
	Voices:   []string{"Dot"},
	Evenings: sinkEvenings,
	Mornings: sinkMornings,
	Gossip: []Hearsay{
		{"whirl", []string{"Lookout: I can hear somebody singing at your sink, all the way from up here. The second verse is wrong."}},
	},
	Last: addition{Scene: sinkAfter, In: sinkEnding.Key, Lead: "This was that night, in the big kitchen."},
	Guide: []lesser{
		{guideDrain, drainSeen, "energy"},
	},
}
