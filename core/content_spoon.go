package core

import "time"

// All names, texts and numbers of the first act of the sixth saga: a harbour behind the stove,
// and somebody in the pocket. The rules are in pocket.go and spoon.go.

const (
	emberBurns  = 2 * time.Second // the first hit of every fight
	dotHeals    = 2               // HP after every fight won
	bobbinSaves = 1               // change for the shared move
	tackPricks  = 2               // HP, for a foe that hits
	hushWakes   = 10              // HP, once in a run

	stepsEvery = 3               // fights
	stepAfter  = 4 * time.Second // and the foe has loaded half of its move
	stepFoe    = 33              // percent of the bar
	stepHero   = 10              // percent
	stepGives  = 1               // energy

	lampEvery = 2 // foes, and one for every foe that falls while it burns

	clampFirst = 4 * time.Second // the Dockmaster
	clampEvery = 10 * time.Second
	clampShows = 1500 * time.Millisecond
	ClampStays = 8 * time.Second
	ClampNeeds = 2   // other pressed skills
	clampMore  = 200 // percent, once

	matches      = 6 // Lord Matchbox
	matchEvery   = 4 * time.Second
	matchMore    = 33 // percent, for his next move
	darkSlower   = 20 // percent
	darkSofter   = 25 // percent
	windowsLeast = 2

	RollEvery = 6 * time.Second // the Wheel
	RollShows = 1500 * time.Millisecond
	rollHits  = 4                       // HP
	rollStops = 1500 * time.Millisecond // the piece for armor
	rollLater = time.Second             // a costly hit
	ropesMost = 4
	ropeSlows = 10 // percent

	stepKey    = "steps_from_above"
	lampKey    = "lamps_lit"
	WindowsKey = "match_windows" // lit on the map, the best result stays
	biteSeen   = "ember_bites"
	stepSeen   = "step_seen"
	lampSeen   = "lamp_seen"

	TextPocket     = "Pocket"
	textTakeAlong  = "Take"
	textIsInPocket = "Already in the pocket"

	textThatsTheWeather = "Speck: Hold on to something! That's the weather."
	textLeftFootFirst   = "Riva: That's Fenna. She always puts her left foot down first."
	textTheBaker        = "Speck: Look, that's the baker! I'd forgotten that he's got a moustache."
	textStaysAtThePier  = "The Dockmaster: That one stays at the pier."
	textNeverLetGo      = "The Dockmaster: I've never let go of anything in my life."
	textOnlyBiteOnce    = "Ember: I only bite once."
	textICountMyMatches = "Lord Matchbox: I count my matches while I talk, and I never get it wrong."
	textGotALight       = "Lord Matchbox: Excuse me. Has anybody got a light?"
	textIllHoldItBack   = "Riva: I'll hold it back for a moment. You hit it."
	textOneMoreKick     = "Baron Magpie: One more kick, to be on the safe side?"
	textItIsLukewarm    = "Baron Magpie: No, it is lukewarm. That will do."
	textRopes           = "Speck: Ropes! All of you!"
)

var guidePocket = guideText{"pocket", "The Pocket", "One Small can travel with you. Each helps in a different way. Choose before the run."}

var guideSteps = guideText{"steps", "Steps", "When somebody walks past up there, all bars slip back a bit. The foe's slips back further."}

var guideLamps = guideText{"lamps", "Lamps", "A lamp comes on when a burning foe falls, and after every second foe."}

// The skills of the bosses are plain, their rules make the difference.
var dockmasterSkills = []*Skill{
	{ID: "dockmaster_pinch", Name: "Pinch", Slot: Auto, Color: "#8898A8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Pinch", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "dockmaster_tie_up", Name: "Tie Up", Slot: Free, Color: "#F0D090", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Tie Up", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var matchboxSkills = []*Skill{
	{ID: "matchbox_sparks", Name: "Sparks", Slot: Auto, Color: "#D85838", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Sparks", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "matchbox_bright_speech", Name: "Bright Speech", Slot: Free, Color: "#FFE090", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Bright Speech", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var wheelSkills = []*Skill{
	{ID: "wheel_rattle", Name: "Rattle", Slot: Auto, Color: "#B08848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Rattle", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "wheel_downhill", Name: "Downhill", Slot: Free, Color: "#E8D8B0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Downhill", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	harbourWick  = kindOf("fire", "wick").strong(11)
	harbourFly   = kindOf("storm", "sparkfly").strong(11)
	matchGuard   = kindOf("sootport", "pepper_guard").strong(11)
	matchEgg     = kindOf("gangway", "tea_egg").strong(11)
	matchLighter = kindOf("shadow", "lamplighter").strong(11)
)

// spoonSootportOpening comes before the first trip there.
var spoonSootportOpening = Scene{Key: "exactly_what_a_giant", Slides: []Slide{
	{Key: "spoon_no_lamp", Lines: []string{
		"Pepper Guard: You haven't got a lamp. So the giants sent you.",
		"Tau: No, we've only come for a spoon.",
		"Pepper Guard: That's exactly what a giant would say.",
	}},
}}

// spoonMatchOpening comes before the first trip there.
var spoonMatchOpening = Scene{Key: "that_is_a_fine", Slides: []Slide{
	{Key: "spoon_two_and_no_lamp", Lines: []string{
		"Lamp Reader: Two people and no lamp. That's a fine.",
		"Riva: Why does everybody here have to pay for light?",
		"Lamp Reader: Because the sun's gone out, and the Countess hasn't.",
	}},
}}

var spoonAreas = []Area{
	{Set: setByID("sootport"), Also: []func() Trick{newKnot}, Trick: newSteps, Opening: spoonSootportOpening,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Pier", "The Puddle"}, Line: "Speck: The pier's quick. The puddle's got a crate in it."},
		Supplies: 9, Stages: 10, Gold: 64, Guests: []EnemyKind{harbourWick, harbourFly}, Words: []string{
			"Speck: That's the Dockmaster. He ties up everything that lands here, and then he doesn't let go of it.",
			"The Dockmaster: Nobody gets into town. Whatever comes from outside belongs to the giants, and they kick.",
			"Tau: What do they kick?",
			"The Dockmaster: Everything. So I tie up strangers, and then nothing can happen.",
			"Riva: We'd like to walk into town, please.",
			"The Dockmaster: And I'd like to sleep at night. Hold still, this only pinches.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Dockmaster")},
			{"steps", counted(stepKey, 5, "Fight through 5 steps from above")},
			{"drifted", onlyRoad("Always take the puddle")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("match"), Also: []func() Trick{newKnot}, Trick: newLamps, Opening: spoonMatchOpening, After: "sootport",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Lit Side", "Dark Side"}, Line: "Speck: Lit side or dark side? The dark side's cheaper."},
		Supplies: 9, Stages: 10, Gold: 65, Guests: []EnemyKind{matchGuard, matchEgg, matchLighter}, Words: []string{
			"Speck: Lord Matchbox sells the only light we've got. He does it for the Countess.",
			"Lord Matchbox: Good evening! One match costs one week of work. It is a fair price for a whole minute.",
			"Tau: And what if somebody can't pay?",
			"Lord Matchbox: Then it stays dark. People save a great deal of money that way.",
			"Riva: You've got a whole hat full of them. Give this street some light.",
			"Lord Matchbox: Give? I do not know that word, and I shall not learn it from somebody without a lamp.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Lord Matchbox")},
			{"lamps", counted(lampKey, 20, "Light 20 lamps")},
			{"drifted", onlyRoad("Always take the dark side")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var spoonFinale = Area{
	Set: &Set{
		ID: "kick", Name: "The Kick", Place: "The Old Sun", Color: "#B08848", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "the_wheel", Name: "The Wheel", HP: 295, Power: 16, Pause: 450 * time.Millisecond},
	},
	After: "match", Stages: 1, Gold: 28, Duel: true, Also: []func() Trick{newKnot}, Opening: spoonOnlyTall,
	Words: []string{
		"Harbour Child: That's my school down there.",
		"Riva: Then it's not getting that far.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("The Wheel")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(26 * time.Second))},
	},
}

var spoonNights = map[string][]Night{
	"sootport": {
		{
			Name:     "A lamp in a window",
			Foes:     []EnemyKind{kindOf("sootport", "harbour_pin"), kindOf("sootport", "harbour_pin"), harbourWick, kindOf("sootport", "pepper_guard")},
			Champion: kindOf("sootport", "harbour_pin").as("Careful Pin", 150, "basic_jab", "sootport_knot", "basic_kick"),
		},
		{
			Name:     "A child waves",
			Foes:     []EnemyKind{kindOf("sootport", "pepper_guard"), harbourFly, kindOf("sootport", "pepper_guard"), kindOf("sootport", "harbour_pin")},
			Champion: kindOf("sootport", "pepper_guard").as("Biggest Sneeze", 165, "basic_blade", "sootport_pepper", "basic_guard"),
		},
	},
	"match": {
		{
			Name:     "Reading day",
			Foes:     []EnemyKind{kindOf("match", "lamp_reader"), kindOf("match", "lamp_reader"), matchLighter, matchGuard},
			Champion: kindOf("match", "lamp_reader").as("Chief Reader", 165, "basic_jab", "match_lit", "basic_heavy"),
		},
		{
			Name:     "Tea in the cathedral",
			Foes:     []EnemyKind{matchEgg, matchGuard, matchEgg, kindOf("match", "lamp_reader")},
			Champion: matchEgg.as("Holy Tea Egg", 175, "basic_blade", "match_box", "basic_heavy"),
		},
	},
}

// spoonTale holds nothing up.
var spoonTale = Tale{
	{"turn_my_spoon", "Speck", "Could you clear the pier? I can't turn my spoon round in the crowd.", beatFoes(20, "sootport"), Reward{Gold: 960, Supplies: 6},
		[]string{"Speck: They all stand there because they're afraid of the dark end. Chase twenty of them into town."},
		[]string{"Speck: She turns round in one go now! I did it four times, just for fun."}},
	{"giant_with_a_face", "Harbour Child", "Can you draw me a giant with a face? Mine only ever have boots.", winFights(12, "sootport"), Reward{Gold: 960, Supplies: 6},
		[]string{"Harbour Child: You have to win some fights first. My mum says that people who win can draw what they like."},
		[]string{"Harbour Child: He looks a bit worried. I'll put him over my bed, so that he isn't alone."}},
	{"my_own_front_door", "Old Small", "Would you light ten lamps? I'd like to see my own front door again.", countUp(lampKey, 10, "match", "Light 10 lamps", "lamps"), Reward{Gold: 980, Supplies: 6},
		[]string{"Old Small: I painted it before the sun went out. I have been guessing at the colour ever since."},
		[]string{"Old Small: So it's green. I've been telling people that it was blue."}},
	{"read_my_lamp", "Lamp Reader", "Could you read my own lamp for me? I'm scared of the number.", winFights(15, "match"), Reward{Gold: 980, Supplies: 6},
		[]string{"Lamp Reader: I can only do it when nobody's fighting in my street. Give me fifteen quiet corners."},
		[]string{"Lamp Reader: It says zero. I've been sitting in the dark for a year, to save money that I didn't owe."}},
}

var spoonSpots = []Spot{
	{Key: "stoveflap", Name: "Small Door", At: Point{52, 344}},
	{Key: "freshbox", Name: "The Fallen Box", At: Point{136, 348}, Host: true, Lines: []string{"Shopkeeper: It fell out of the sky this morning, so it's fresh."}},
	{Key: "ticket_ladle", Name: "Ladle", At: Point{216, 332}, Stop: &Stop{
		Before: "sootport", At: Point{216, 312}, Touch: Point{216, 300}, Gold: 150,
		Hint:  "A soup ladle with a ticket booth",
		Text:  "The sign says: Leaving tomorrow.",
		Later: "The sign says: Leaving tomorrow, really.", When: since("sootport"),
	}},
	{Key: "sootport", From: "freshbox", At: Point{300, 336}, Way: []Point{{216, 332}}},
	{Key: "warm_crack", Name: "Crack", At: Point{372, 308}, Stop: &Stop{
		Before: "match", At: Point{372, 288}, Touch: Point{372, 280}, Supplies: 5,
		Hint:  "A crack in the iron wall",
		Text:  "Something enormous is sleeping behind it, and it keeps the street warm.",
		Later: "It turned over in the night, and three houses moved.", When: since("match"),
	}},
	{Key: "match", From: "sootport", At: Point{452, 332}, Way: []Point{{372, 308}}},
	{Key: "kick", From: "match", At: Point{540, 316}},
}

var spoonAchievements = []Achievement{
	{Key: "foes", Name: "Low Company", Text: "Meet 250 foes behind the stove", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Pinpoint", Text: "Finish 300 moves perfectly behind the stove", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "By a Crumb", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Good Lodger", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Full Cutlery", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Part of the Kitchen", Text: "Finish every challenge of this world", count: challengesDone},
}

var spoonFinds = []Part{
	{Key: "toothpick", Area: "sootport", Name: "Toothpick", Clue: "It has only been used once.",
		Lines: []string{
			"The Dockmaster: I let go, and nothing fell over. I'm going to need a moment.",
			"Speck: Take your time. We're walking into town.",
		}},
	{Key: "price_list", Area: "match", Name: "Price list", Clue: "One match for one week. Returns are not possible, because of the fire.",
		Lines: []string{
			"Lord Matchbox: You gave them away. Who is going to pay for tomorrow?",
			"Speck: Nobody had to pay when we still had the sun.",
			"Tau: Where is it?",
			"Speck: That big round thing up there. It went out when I was little, and nobody knows why.",
		}},
}

var spoonVisits = []Scene{
	{Key: "which_pocket", After: "sootport", Slides: []Slide{
		{Key: "spoon_hazelnut", Button: "Knock", Lines: []string{
			"Ember: I live in here. It's nice, but I've seen all of it.",
			"Riva: Do you want to come with us?",
			"Ember: Yes! Which pocket's free?",
			"Tau: Not my left one. There's something in there already.",
			"Riva: Then take mine. It's warm.",
		}},
		{Key: "spoon_keep_it_buttoned", Lines: []string{"Speck: Keep it buttoned. They fall out when you run."}},
	}},
	{Key: "cold_soup", After: "kick", Slides: []Slide{
		{Key: "spoon_no_reason_yet", Lines: []string{
			"Riva: Could the stove stay where it is on Sunday?",
			"Inspector Stamp: Gladly. Give me a reason, and I will write it on the form.",
			"Riva: I can't tell you the reason yet.",
			"Inspector Stamp: Then I cannot write it down yet.",
		}},
		{Key: "spoon_like_it_cold", Lines: []string{
			"Baron Magpie: The soup is cold again.",
			"Tau: I've started to like it cold.",
		}},
	}},
}

var (
	spoonArrival = Scene{Key: "it_ought_to", Slides: []Slide{
		{Key: "spoon_six_in_the_morning", Lines: []string{
			"Tau: It's six in the morning. What woke you up?",
			"Riva: Nothing. That's what's so strange about it. It feels as if something ought to.",
		}},
		{Key: "spoon_note_on_the_stove", Lines: []string{"On the note: On Sunday the stove will be moved, so that somebody can clean behind it."}},
		{Key: "spoon_there_goes_my", Lines: []string{
			"Riva: There goes my teaspoon. I've been blaming you for nine of those.",
			"Tau: I've been eating with a fork for a year, just to be safe.",
		}},
		{Key: "spoon_flap", Button: "Knock", Lines: []string{
			"Ship: Somebody lives there. You never asked.",
			"Riva: We won't fit through that door.",
			"Ship: I can make a door larger, or a guest smaller. I would rather keep the wall.",
		}},
		{Key: "spoon_table_grows", Stands: 3 * time.Second},
		{Key: "spoon_two_spoons_tall", Lines: []string{
			"Speck: You can stop crouching! You're only two spoons tall.",
			"Tau: Good morning. Who are you?",
			"Speck: I'm Captain Speck, and that's my ship you've been following. Keep your voice down, people are scared.",
		}},
		{Key: "spoon_new_boat", Asks: "boat_name", Choices: []string{"Mostly Dry", "Long Weekend", "Not a Fork"}, Lines: []string{"Speck: This one hasn't got a name yet. You're new here, so you can pick one. That's how we do it."}},
	}}
	spoonOnlyTall = Scene{Key: "only_tall", Slides: []Slide{
		{Key: "spoon_only_tall", Lines: []string{
			"Harbour Child: Are they giants?",
			"Speck: No, they're only tall.",
		}},
		{Key: "spoon_give_it_a_kick", Lines: []string{
			"Baron Magpie: The soup has gone cold again. Would somebody give the stove a kick?",
		}},
		{Key: "spoon_holding_hands", Lines: []string{"Speck: Everybody down!"}},
		{Key: "spoon_iron_sky", Stands: 3 * time.Second},
	}}
	spoonEnding = Scene{Key: "a_hundred_kicks", Slides: []Slide{
		{Key: "spoon_in_front_of_the_door", Lines: []string{"Harbour Child: Now I've got to go to school."}},
		{Key: "spoon_the_kickers", Lines: []string{
			"Old Small: The Kickers always do that when their soup is cold.",
			"Tau: Who are the Kickers?",
			"Old Small: The giants in the kitchen. My father was afraid of them, and so was his.",
		}},
		{Key: "spoon_not_now", Lines: []string{"Riva: Not now. There are children here."}},
		{Key: "spoon_that_was_us", Lines: []string{
			"Tau: That was us. I've kicked that stove a hundred times, and I thought it was only a stove.",
			"Riva: And on Sunday they're going to move it.",
		}},
		{Key: "spoon_before_sunday", Lines: []string{
			"Old Small: Please don't tell any giant that we're here.",
			"Tau: But they'd be careful. They're nice.",
			"Old Small: First they would want to look, and then they'd lift the roof off.",
			"Riva: Then we'll wait until you say so. But they have to know before Sunday. Promise me that.",
			"Old Small: Before Sunday, then.",
		}},
		{Key: "spoon_from_up_there", Lines: []string{
			"Speck: I heard that. So you're from up there, both of you.",
			"Tau: Are you angry with us?",
			"Speck: I'll tell you when I've finished being surprised.",
		}},
		{Key: "spoon_he_nods", Stands: 3 * time.Second},
		{Key: "spoon_three_ways", Lines: []string{
			"Speck: The sun had a handle once, or so they say. Old Dot saw it. She lives across the sea.",
			"Farmer Small: And we could use somebody tall for the harvest.",
			"On an envelope: The Countess expects you for tea.",
		}},
		{Key: "spoon_logbook", Lines: []string{"One kick stopped. It was about a hundred kicks too late."}},
	}}
	spoonAfter = Scene{Key: "after_put_the_kettle_on", Slides: []Slide{
		{Key: "spoon_put_the_kettle_on", Lines: []string{"Countess Crumb: Two tall strangers, and they are asking about the sun. Put the kettle on."}},
	}}
)

// spoonWorld is all of the place.
var spoonWorld = World{
	ID: "stove", Name: "Behind the Stove", Areas: spoonAreas, Finale: spoonFinale, Spots: spoonSpots,
	After: "notforsale", Rank: 52, Arrival: spoonArrival, Ending: spoonEnding,
	Table: "spoon_matchbox_table", Blanket: halfABlanket, Host: spoonTale, Aims: Aims{
		Fly: "Riva: There's something living behind our stove. Shall we go and look?",
		Each: []string{
			"Follow the spoon",
			"Find out why it is so dark",
		},
		Fight: "Meet the town under the old sun",
		Done:  "Ask who remembers the sun",
	}, Achievements: spoonAchievements,
}

var (
	spoonEvenings = []lineOfDay{
		{Key: "act42_lake_today", World: "stove", Lines: []string{
			"Riva: The soup's a lake today.",
			"Tau: Then I'll eat from the shore.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["sootport"] > 0 && !p.beaten("kick") }},
		{Key: "act42_push_the_drawer", World: "stove", Lines: []string{
			"Tau: Can you push the drawer shut? It's cold.",
			"Riva: And who opens it in the morning?",
			"Tau: Leave it open.",
		}, When: since("sootport"), Soon: true},
		{Key: "act42_until_he_snores", World: "stove", Lines: []string{
			"Ember: Shall I stay on tonight?",
			"Riva: Only until he starts to snore.",
		}, When: since("match"), Soon: true},
		{Key: "act42_how_often", World: "stove", Lines: []string{
			"Tau: How often have I kicked it, do you think?",
			"Riva: Do you want me to work it out?",
			"Tau: No. But I should know.",
		}, When: since("kick"), Soon: true},
	}
	spoonMornings = []lineOfDay{
		{Key: "morning_out_of_the_sky", World: "stove", Lines: []string{"Harbour Child: This fell out of the sky last night. I guarded it until you woke up."}},
	}
)

// spoonAct is all of it.
var spoonAct = Act{
	World: spoonWorld,
	Gems: []Gem{
		{Set: setByID("sootport"), Stone: "Dumortierite", Talk: "It's harbour blue. The harbour's extra.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("match"), Stone: "Vesuvianite", Talk: "Named after a volcano. It's still asleep.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"sootport": "Speck: That's not somebody's lunch. That's a house, with a sofa in it.",
		"match":    "Ember: I'd love to read the note, but I'd set it on fire.",
	},
	Rare:   []string{"sootport_pepper", "match_box"},
	Nights: spoonNights,
	Bosses: map[string]Master{
		"sootport": {Moves: dockmasterSkills, Trick: newDockmaster},
		"match":    {Moves: matchboxSkills, Trick: newLordMatchbox},
		"kick":     {Moves: wheelSkills, Trick: newWheel},
	},
	Finds:  spoonFinds,
	Visits: spoonVisits,
	Smalls: []Small{
		{smallEmber, "Ember", "The first hit of every fight burns the foe for 2 seconds.", spoonVisits[0].Key},
	},
	Voices:   []string{"Speck", "Harbour Child", "Old Small", "Farmer Small", "Ember", "Countess Crumb", "On the note", "On an envelope", "Shopkeeper"},
	Evenings: spoonEvenings,
	Mornings: spoonMornings,
	Gossip: []Hearsay{
		{"sootport", []string{"Smith: You two smell of burnt matches. The baby sneezed when you walked past."}},
		{"kick", []string{"Trader: Somebody asked me for a single match. I've never sold anything that small before."}},
	},
	Last:   addition{Scene: spoonAfter, In: spoonEnding.Key, Lead: "This was at the same time, in a bright house."},
	Region: "Small Skies", Planet: Planet{Key: "stove", Veil: "plain"},
	Guide: []lesser{
		{guidePocket, spoonVisits[0].Key, "follow"},
		{guideSteps, stepSeen, "slow"},
		{guideLamps, lampSeen, "burn"},
	},
}
