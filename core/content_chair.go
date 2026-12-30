package core

import "time"

// All names, texts and numbers of the last act of the fourth saga: half a sandwich, a very
// quiet scene and a very loud fight. The rules are in chair.go.

const (
	trackWithin = time.Second // after a move of the foe
	TracksSlow  = 5           // tracks on the Eraser until it slows down
	eraserSlow  = 25          // percent
	WipesEvery  = 8 * time.Second
	WipesShows  = time.Second
	wipesMost   = 15 // HP, and never more than half of the last hit

	greenFaster = 25 // percent, the first hat
	greenSofter = 20 // percent
	HornEvery   = 6 * time.Second
	bobbleSoft  = 50 // percent
	BobbleEvery = 6 * time.Second

	locksEvery  = 10 * time.Second // the Colonel
	LocksFor    = 6 * time.Second
	lockShorter = 2 * time.Second // for every costly hit
	SlideNeeds  = 2               // costly hits below two thirds
	slideHits   = 25
	slideStops  = 1500 * time.Millisecond
	lastFaster  = 12 // percent, below a third

	callsMost  = 3
	benchQuiet = 10 * time.Second // on the bench
	backShown  = 3 * time.Second
	dentsFew   = 20 // tins, below that nobody counts them
	dentsKey   = "chair_dents"

	tracksKey = "tracks_left"
	bigHitKey = "costly_moves"
	quietSeen = "silence_seen"

	TextShowEverything = "Show everything"

	textWatchHands    = "Riva: Watch their hands. You don't need the words."
	textARabbit       = "The Eraser: There was a rabbit here. It was a small one."
	textSignHere      = "The Reflection: Sign here, please. Don't look at my face."
	textOnlyHums      = "Now it only hums."
	textLoudEverybody = "Emil: Loud, everybody! He asked for it!"
	textThatOneShut   = "Colonel Latch: That one is shut now."
	textWholeSlope    = "Lookout: Now! The whole slope's coming down!"
	textNeonAlley     = "Tau: That's Neon Alley."
	textMyChimney     = "Smith: And that's my chimney."
)

// What the ship says about the dents, with the real number of tins.
const (
	textDents    = "Ship: I have %d small dents beside my hatch. I took them for hail."
	textFewDents = "Ship: I have small dents beside my hatch, one for each day. I took them for hail."
)

// tinNotes lie in the tins after the end, one after the other and then from the beginning.
var tinNotes = [...]string{
	"Wim: Mustard next time?",
	"Wim: Your roof has a very good view. I hope you don't mind.",
	"Wim: I like it when you two argue about the soup.",
	"Wim: Please tell the dog that his back half is fine.",
	"Wim: I've eaten mine. Did you eat yours?",
	"Wim: There's no reason for this one. I was just passing.",
}

var guideSilence = guideText{"silence", "Silence", "In the snow the names and numbers disappear. You can bring them back in the options."}

// The skills of the bosses are plain, their rules make the difference.
var eraserSkills = []*Skill{
	{ID: "eraser_rub", Name: "Rub", Slot: Auto, Color: "#A8B8D0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Rub", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "eraser_clean_sweep", Name: "Clean Sweep", Slot: Free, Color: "#F4F8FF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Clean Sweep", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var reflectionSkills = []*Skill{
	{ID: "reflection_tip_of_the_hat", Name: "Tip of the Hat", Slot: Auto, Color: "#88A8B8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tip of the Hat", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "reflection_post_horn_call", Name: "Post Horn Call", Slot: Free, Color: "#E8E0C0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Post Horn Call", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var latchSkills = []*Skill{
	{ID: "latch_key_rattle", Name: "Key Rattle", Slot: Auto, Color: "#E0E8F4", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Key Rattle", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "latch_shut_and_locked", Name: "Shut and Locked", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Shut and Locked", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	whiteLamplighter = kindOf("shadow", "lamplighter").strong(16)
	whiteHare        = kindOf("frost", "snowhare").strong(16)
	windowsPhantom   = kindOf("ritual", "phantom").strong(16)
	windowsOwl       = kindOf("shadow", "soot_owl").strong(16)
)

var chairAreas = []Area{
	{Set: setByID("whitepage"), Hush: NoNames, Also: []func() Trick{newKnot, newTracks}, Opening: chairOwnTrack, After: "ringroom", Rank: 43,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"White", "Deeper White"}, Line: "Lamplighter: It's all white. That way's just a bit deeper."},
		Supplies: 9, Stages: 10, Gold: 51, Guests: []EnemyKind{whiteLamplighter, whiteHare}, Words: []string{
			"The Eraser: There was a track here a moment ago. I've made it nice and flat.",
			"Riva: That was the one we were following.",
			"The Eraser: People follow tracks, and then they get lost. If there aren't any, nobody goes anywhere.",
			"Tau: But our friend's out there, and now we don't know the way.",
			"The Eraser: Then stay here, that's the safest. I'll go over yours as well.",
			"Riva: Please don't. We need them to get back.",
			"The Eraser: I've got to. I do every stretch twice.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Eraser")},
			{"tracks", counted(tracksKey, 40, "Leave 40 tracks")},
			{"drifted", onlyRoad("Always take Deeper White")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("windows"), Hush: NoNumbers, Also: []func() Trick{newKnot, newCosts}, Midway: Midway{After: 5, Scene: chairFromOutside}, After: "whitepage",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Along the Wall", "In the Light"}, Line: "Riva: Along the wall it's dark. In the light they see us."},
		Supplies: 9, Stages: 10, Gold: 52, Guests: []EnemyKind{windowsPhantom, windowsOwl}, Words: []string{
			"The Reflection: Good evening, sir, madam. Parcel for you? Or is it the green hat today?",
			"Tau: Wim? Is that you?",
			"The Reflection: I'm what he shows people at the window. There's a hat for each visit, so nobody has to ask.",
			"Riva: I had 399 of those. We'd like to see him without one.",
			"The Reflection: Nobody's ever wanted that. If they saw him, they might say that he can go.",
			"Tau: We won't say that.",
			"The Reflection: Everybody says that. I'm keeping the hats on.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Reflection")},
			{"big", counted(bigHitKey, 40, "Land 40 moves that cost energy")},
			{"drifted", onlyRoad("Always take the way in the light")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var chairFinale = Area{
	Set: &Set{
		ID: "saynothing", Name: "Say Nothing", Place: "The Bench", Color: "#A8C0E8", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "colonel_latch", Name: "Colonel Latch", HP: 380, Power: 17, Pause: 450 * time.Millisecond},
	},
	Also: []func() Trick{newKnot}, After: "windows", Stages: 1, Gold: 22, Duel: true, Opening: chairSayNothing,
	Words: []string{
		"Emil: We've been here for an hour. Nobody's said a word. I'm very proud of them.",
		"Wim: You can be loud now.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Colonel Latch")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(31 * time.Second))},
	},
}

var chairNights = map[string][]Night{
	"whitepage": {
		{
			Name:     "Fresh snow",
			Foes:     []EnemyKind{kindOf("whitepage", "snowdrift"), kindOf("whitepage", "snowdrift"), whiteHare, kindOf("whitepage", "footprint")},
			Champion: kindOf("whitepage", "snowdrift").as("Deepest Drift", 165, "basic_blade", "whitepage_out", "basic_guard"),
		},
		{
			Name:     "Lost and walking",
			Foes:     []EnemyKind{kindOf("whitepage", "footprint"), whiteLamplighter, kindOf("whitepage", "footprint"), kindOf("whitepage", "snowdrift")},
			Champion: whiteLamplighter.as("Kindest Lamp", 155, "basic_jab", "whitepage_track", "basic_heavy"),
		},
	},
	"windows": {
		{
			Name:     "Bright rooms",
			Foes:     []EnemyKind{kindOf("windows", "curtain"), kindOf("windows", "curtain"), windowsOwl, kindOf("windows", "window_seat")},
			Champion: kindOf("windows", "curtain").as("Heaviest Curtain", 160, "basic_blade", "windows_glass", "basic_heavy"),
		},
		{
			Name:     "One seat free",
			Foes:     []EnemyKind{kindOf("windows", "window_seat"), windowsPhantom, kindOf("windows", "window_seat"), kindOf("windows", "curtain")},
			Champion: kindOf("windows", "window_seat").as("Warmest Seat", 170, "basic_jab", "windows_half", "basic_guard"),
		},
	},
}

// chairTale holds nothing up.
var chairTale = Tale{
	{"make_a_path", "Footprint", "Could you make some more of us? I'm the only one here.", countUp(tracksKey, 20, "whitepage", "Leave 20 tracks", "tracks"), Reward{Gold: 740, Supplies: 6},
		[]string{"Footprint: Hit right after they do, and you leave a deep one. Twenty of us would be a path."},
		[]string{"Footprint: We're a path now. People ask us for directions."}},
	{"wave_for_me", "Phantom", "Could you wave to my guests for me? I'm too nervous.", beatFoes(20, "windows"), Reward{Gold: 760, Supplies: 6},
		[]string{"Phantom: The curtains keep closing in front of them. If you hold those off, they can see me wave."},
		[]string{"Phantom: They waved back. All of them. I had to sit down for a moment."}},
}

var chairSpots = []Spot{
	{Key: "nothing_here", Name: "Nothing", From: "oneroom", At: Point{508, 160}, Hidden: true, Stop: &Stop{
		Before: "whitepage", At: Point{508, 140}, Touch: Point{508, 140}, Gold: 150,
		Hint:  "There is nothing here at all",
		Text:  "It is very well kept.",
		Later: "You find your own track from yesterday.", When: wentTo("whitepage"),
	}},
	{Key: "whitepage", From: "oneroom", At: Point{424, 152}, Way: []Point{{508, 160}}},
	{Key: "sill_crumbs", Name: "Window", From: "whitepage", At: Point{344, 180}, Hidden: true, Stop: &Stop{
		Before: "windows", At: Point{344, 164}, Touch: Point{344, 168}, Supplies: 5,
		Hint:  "A window with crumbs on the sill",
		Text:  "The crumbs are on the outside.",
		Later: "Somebody has put a cup beside them.", When: since("saynothing"),
	}},
	{Key: "windows", From: "whitepage", At: Point{264, 152}, Way: []Point{{344, 180}}},
	{Key: "saynothing", From: "windows", At: Point{180, 116}, Way: []Point{{220, 124}}, Hidden: true},
}

var chairFinds = []Part{
	{Key: "one_long_track", Area: "whitepage", Name: "One long track", Clue: "It goes up to a window, and it stops there.",
		Lines: []string{"The Eraser: That's a good path you've made. I think I'll leave it."}},
	{Key: "his_notebook", Area: "windows", Name: "Notebook", Clue: "I know what everybody likes to eat.",
		Lines: []string{"The Reflection: He writes everything down in there, and he has never shown it to anybody."}},
}

var chairVisits = []Scene{
	{Key: "every_window", After: "whitepage", Slides: []Slide{
		{Key: "chair_every_window", Lines: []string{"Tau: It goes to the next window, and to the next. He's looked in at every one of them."}},
	}},
	{Key: "no_trumpet", After: "windows", Slides: []Slide{
		{Key: "chair_foggy_window", Stands: 3 * time.Second},
		{Key: "chair_last_page", Lines: []string{"Nobody has asked me what I like. I am not cross about it."}},
		{Key: "chair_no_trumpet", Lines: []string{
			"Riva: No trumpet this time.",
			"Tau: No trumpet. And I'm taking the sandwich.",
		}},
	}},
}

var (
	chairArrival = Scene{Key: "lunch", Slides: []Slide{
		{Key: "chair_old_tin", Button: "Open it"},
		{Key: "chair_half_a_sandwich", Lines: []string{
			"Tau: There's half a cheese sandwich in here. It's only ever half.",
			"Riva: Who eats the other half?",
		}},
		{Key: "chair_all_the_tins", Stands: 3 * time.Second},
		{Key: "chair_cut_in_the_middle", Lines: []string{
			"Tau: Somebody's had a bite here. But this side's been cut, right down the middle.",
			"Tau: He packed for two. Every day.",
		}},
		{Key: "chair_dents", Lines: []string{"Ship: I have 214 small dents beside my hatch. I took them for hail."}},
		{Key: "chair_corner", Button: "Hold it there"},
		{Key: "chair_it_fits", Lines: []string{
			"Riva: The corner fits. It fits every single one of them.",
			"Tau: He knocked.",
		}},
		{Key: "chair_silence", Stands: 3 * time.Second},
		{Key: "chair_so_quietly", Lines: []string{
			"Riva: And he knocked so quietly that he could say he hadn't.",
			"Tau: Let's go and find him. And this time we don't call.",
		}},
	}}
	chairOwnTrack = Scene{Key: "own_track", Slides: []Slide{
		{Key: "chair_own_track", Lines: []string{
			"Riva: There's no path here, and there are no signs. There's nothing at all.",
			"Tau: Then we make our own track.",
		}},
	}}
	chairFromOutside = Scene{Key: "from_outside", Slides: []Slide{
		{Key: "chair_our_kitchen", Lines: []string{
			"Riva: That's our kitchen. I can see my spoon.",
			"Tau: It looks so warm from here.",
			"Riva: You can't hear anything, though. You'd think that nobody in there was missing you.",
		}},
	}}
	chairSayNothing = Scene{Key: "say_nothing", Slides: []Slide{
		{Key: "chair_untied", Lines: []string{"Riva: So that nothing rustles."}},
		{Key: "chair_the_bench", Button: "Call him", Stands: 2 * time.Second, Leave: benchQuiet, Back: "chair_steps_back"},
		{Key: "chair_shares_his_bread", Stands: 10 * time.Second},
		{Key: "chair_hatch_shut", Lines: []string{
			"Aunt Winter: Oh. It is shut.",
			"Aunt Winter: I am on the wrong side of it.",
		}},
		{Key: "chair_salute", Lines: []string{
			"Colonel Latch: The sky is locked, madam. Everybody is in, as reported.",
			"Aunt Winter: I am out here. Open it, please.",
			"Colonel Latch: That cannot be, madam. My list says that you are in.",
		}},
		{Key: "chair_never_gave_it_back", Lines: []string{
			"Riva: It isn't only her. Highbough is locked, and Neon Alley is. Nobody can get home.",
			"Colonel Latch: Nobody can get lost, either. An open door is a mistake, and I do not make mistakes.",
			"Tau: Then we'll have to open it ourselves.",
			"Colonel Latch: You may try. I have the key, and I have never given one back.",
		}},
		{Key: "chair_he_looks_round", Button: "Now"},
	}}
	chairEnding = Scene{Key: "the_other_half", Slides: []Slide{
		{Key: "chair_down_the_hill", Lines: []string{"Colonel Latch: You will all be cold. I was right, and I shall write that down."}},
		{Key: "chair_small_t", Stands: 3 * time.Second},
		{Key: "chair_other_half", Lines: []string{"Wim: You can sit here, if you like. It's quite nice outside."}},
		{Key: "chair_four_on_a_bench", Lines: []string{
			"Aunt Winter: One winter there was a footprint at my door. Somebody had stood there, and then gone away.",
			"Aunt Winter: I was only setting the table. I never found out who it was.",
			"Riva: Maybe they only wanted to look at the light for a bit.",
		}},
		{Key: "chair_one_shoe", Stands: 3 * time.Second},
		{Key: "chair_cocoa", Lines: []string{
			"Aunt Winter: I have kept a cup for them ever since.",
			"Wim: What's in it?",
			"Aunt Winter: Cocoa.",
			"Wim: That sounds nice.",
		}},
		{Key: "chair_not_hungry", Lines: []string{
			"Tau: I never finished your sandwiches. I didn't know that they were for us.",
			"Wim: I thought you didn't like cheese.",
			"Tau: I thought you weren't hungry.",
		}},
		{Key: "chair_he_laughs", Stands: 2 * time.Second},
		{Key: "chair_bad_at_staying", Lines: []string{
			"Tau: Would you like to come in?",
			"Wim: I'm good at arriving, and I'm bad at staying. When a door closes behind me, I want to be out again.",
			"Wim: But I like to hear you all in there. That's why I always took so long on the step.",
			"Emil: I only ever use the edge of my chair. It helps to know that you could get up.",
		}},
		{Key: "chair_little_roof", Lines: []string{
			"Tau: This one's yours. There's soup, whether you come in or not.",
			"Wim: And nobody minds if I'm gone in the morning?",
			"Riva: Take your bowl with you, then. And bring it back.",
		}},
		{Key: "chair_he_counts", Lines: []string{
			"Aunt Winter: I cannot sleep, dear. There may be somebody outside.",
			"Wim: There is. It's me. I'm up anyway, so I can count them for you.",
		}},
		{Key: "chair_knock", Stands: 3 * time.Second},
		{Key: "chair_woolly_hat", Stands: 3 * time.Second},
		{Key: "chair_two_hands", Stands: 3 * time.Second},
		{Key: "chair_logbook", Lines: []string{
			"One chair, outside.",
			"It was warm.",
		}},
	}}
	chairAfter = Scene{Key: "after_gold_edge", Slides: []Slide{
		{Key: "chair_invoice", Lines: []string{
			"On the invoice: For one childhood. To be paid on arrival.",
			"Baron Magpie: I cannot pay this, my friends. Not even with a discount.",
		}},
	}}
)

var (
	chairEvenings = []lineOfDay{
		{Key: "act33_hear_the_soup", World: "quietside", Lines: []string{
			"Riva: It's so quiet that I can hear the soup.",
			"Tau: What does it say?",
			"Riva: That it's ready.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["whitepage"] > 0 && !p.beaten("saynothing") }},
		{Key: "act33_in_a_circle", World: "quietside", Lines: []string{
			"Riva: We walked in a circle today.",
			"Tau: I know. I recognised my own boots.",
		}, When: since("whitepage"), Soon: true},
	}
	chairMornings = []lineOfDay{
		{Key: "morning_one_glove", World: "quietside", Lines: []string{"Ship: Somebody swept my step last night, and left one glove on it."}, When: since("whitepage")},
	}
)

// chairAct is all of it.
var chairAct = Act{
	Sequel: &Sequel{
		World: "quietside", Area: "whitepage", Last: "saynothing", From: "whitepage", Scene: chairArrival,
		Each: []string{
			"Look for his door",
			"Follow the one long track",
			"Go on, and be very quiet",
		}, Home: chairEnding, Done: "Keep the soup warm", Gentle: true,
	},
	Areas: append(chairAreas, chairFinale),
	Spots: chairSpots,
	Host:  chairTale,
	Gems: []Gem{
		{Set: setByID("whitepage"), Stone: "Azurite", Talk: "It's as blue as the sky used to be.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("windows"), Stone: "Apophyllite", Talk: "It splits as flat as a window.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"whitepage": "This is for two.",
		"windows":   "This is for whoever is looking in.",
	},
	Rare:   []string{"whitepage_out", "windows_trumpet"},
	Nights: chairNights,
	Bosses: map[string]Master{
		"whitepage":  {Moves: eraserSkills, Trick: newEraser},
		"windows":    {Moves: reflectionSkills, Trick: newReflection},
		"saynothing": {Moves: latchSkills, Trick: newLatch},
	},
	Finds:    chairFinds,
	Visits:   chairVisits,
	Voices:   []string{"Wim", "On the invoice"},
	Evenings: chairEvenings,
	Mornings: chairMornings,
	Gossip: []Hearsay{
		{"windows", []string{"Smith: That scout's got three hats, and not one of them's warm. I'd have lined them for him."}},
		{"saynothing", []string{"Lookout: I can see everything again. I can even see a man on your roof."}},
		{"saynothing", []string{"Smith: The anvil's back in its place. The baby waved to it all the way down the hill."}},
	},
	Last: addition{Scene: chairAfter, In: chairEnding.Key, Lead: "This was the next morning, at breakfast."},
	Guide: []lesser{
		{guideSilence, quietSeen, "sleep"},
	},
}
