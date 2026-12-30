package core

import "time"

// All names, texts and numbers of the fifth act of the fourth saga: a guest who does not fit
// through the door. The rules are in giant.go.

const (
	wavesEvery  = 9 * time.Second // his big move
	wavesFor    = 3 * time.Second
	TickleHits  = 3 // costly moves, below half
	TickleHolds = 2 * time.Second

	wavesKey = "waves_stopped"

	textChurch = "Little: I'm sorry about the church. I only waved."
	textThumb  = "Little: Not under the thumb, please. That tickles."
)

// The skills of the bosses are plain, their rules make the difference.
var littleSkills = []*Skill{
	{ID: "little_one_finger", Name: "One Finger", Slot: Auto, Color: "#D8A878", Spark: "#FFF8E8", Stages: []Move{
		{Name: "One Finger", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "little_little_wave", Name: "Little Wave", Slot: Free, Color: "#F0E0C0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Little Wave", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	tallApe   = kindOf("wild", "ape").strong(17)
	tallGnome = kindOf("basic", "gnome").strong(17)
)

var giantAreas = []Area{
	{Set: setByID("tallorder"), After: "lamps", Rank: 37, Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Sleeve", "The Elbow"}, Line: "Baker: Along the sleeve, please. The elbow's steep and moves."},
		Supplies: 9, Stages: 10, Gold: 47, Guests: []EnemyKind{tallApe, tallGnome}, Words: []string{
			"Riva: All right, Little. You keep still, and we push you through the door.",
			"Little: Oh, is this wrestling? Nobody's ever wrestled with me. They always say that I'd win.",
			"Tau: It's more like pushing.",
			"Little: May I push back? Only with one hand, and only a little.",
			"Riva: How little is that?",
			"Little: I waved at somebody once, and they had to build a new church. I'll be careful.",
			"Tau: Then let's try it. If we get you moving, we'll get you in.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Little")},
			{"church", counted(wavesKey, 3, "Stop 3 waves and save the church")},
			{"drifted", onlyRoad("Always take the Elbow")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var giantNights = map[string][]Night{
	"tallorder": {
		{
			Name:     "One size",
			Foes:     []EnemyKind{kindOf("tallorder", "shoehorn"), kindOf("tallorder", "shoehorn"), tallGnome, kindOf("tallorder", "doorstep")},
			Champion: kindOf("tallorder", "shoehorn").as("Longest Shoehorn", 155, "basic_blade", "tallorder_thumb", "basic_kick"),
		},
		{
			Name:     "Front row",
			Foes:     []EnemyKind{kindOf("tallorder", "doorstep"), kindOf("tallorder", "doorstep"), tallApe, kindOf("tallorder", "shoehorn")},
			Champion: kindOf("tallorder", "doorstep").as("Proudest Doorstep", 165, "basic_jab", "tallorder_door", "basic_guard"),
		},
	},
}

// giantTale holds nothing up.
var giantTale = Tale{
	{"quiet_street", "Baker", "Could you keep the street quiet? When it tickles, he sneezes.", beatFoes(10, "tallorder"), Reward{Gold: 660, Supplies: 6},
		[]string{"Baker: It's the shoehorns. They run up and down his sleeve and try to fit things in."},
		[]string{"Baker: He sneezed anyway. The cake's in the next village now, and they say that it's very good."}},
}

var giantSpots = []Spot{
	{Key: "ear_ladder", Name: "Ladder", From: "lamps", At: Point{344, 212}, Hidden: true, Stop: &Stop{
		Before: "tallorder", At: Point{344, 196}, Touch: Point{344, 192}, Supplies: 5,
		Hint:  "A ladder up to an ear",
		Text:  "People climb up in the evening and whisper good night.",
		Later: "There is a second ladder now, a small one.", When: since("tallorder"),
	}},
	{Key: "tallorder", From: "lamps", At: Point{256, 180}, Way: []Point{{344, 212}}},
}

var giantFinds = []Part{
	{Key: "pocket_fluff", Area: "tallorder", Name: "Pocket fluff", Clue: "It is as large as a scarf, and it is very warm.",
		Lines: []string{"Little: That was lovely. Can we do it again when I'm in?"}},
}

var (
	giantArrival = Scene{Key: "high_street", Slides: []Slide{
		{Key: "giant_bakery", Lines: []string{
			"Baker: Please don't wake him. He's the high street.",
			"Tau: Who is he?",
			"Baker: That's Little. When he sneezes, we move the market to Friday.",
		}},
		{Key: "giant_hats_fly", Lines: []string{
			"Little: Good morning. I'm sorry about the hats.",
			"Tau: Good morning. Have you seen a tall man with a rucksack?",
			"Little: I see everybody from up here. But hardly anybody ever says hello.",
		}},
		{Key: "giant_invited", Lines: []string{
			"Tau: Would you like to come and have supper with us?",
			"Little: I'd love to. May I bring two chairs? One's never enough.",
		}},
		{Key: "giant_measured", Lines: []string{
			"Riva: He doesn't fit. Not even the finger does.",
			"Tau: I've got a plan. It needs all the butter in the village.",
		}},
		{Key: "giant_sleeves_up", Lines: []string{"Doorstep: We've never had a guest who was pushed. I'll hold the door."}},
	}}
	giantEnding = Scene{Key: "does_not_fit", Slides: []Slide{
		{Key: "giant_arm_in_the_hatch", Lines: []string{
			"Ship: He fits, if we count the arm as a guest.",
			"Emil: The butter's all gone. So this is as far in as he gets.",
			"Tau: I'm sorry, Little. I promised you a chair.",
			"Little: Don't be. Has anybody got a table? I've got a hand free.",
		}},
		{Key: "giant_table_on_his_hand", Lines: []string{"Little: I like the window. It's like a tiny play, and you're all in it."}},
		{Key: "giant_stretches", Lines: []string{
			"Little: I can stretch out here, and I couldn't in there. But I really liked it.",
			"Tau: Then we'll leave the window open for you.",
		}},
		{Key: "giant_pocket", Button: "Climb in"},
		{Key: "giant_candle", Lines: []string{
			"On the note: It is warm in here, and I do not think that he noticed me.",
			"Little: I did notice. I held very still, so that he could sleep.",
			"Riva: You should've told him.",
			"Little: Then he'd have said sorry and left.",
		}},
		{Key: "giant_laurel_leaf", Lines: []string{"Little: I thought that was a hair."}},
		{Key: "giant_the_door_didnt", Lines: []string{
			"Tau: The plan didn't work.",
			"Riva: He had supper with us. I'd say the plan worked and the door didn't.",
		}},
		{Key: "giant_logbook", Lines: []string{
			"One giant, one window.",
			"He came to supper.",
		}},
	}}
	giantAfter = Scene{Key: "after_key_in_the_sky", Slides: []Slide{
		{Key: "giant_long_ladder", Lines: []string{"Colonel Latch: It fits. Madam does not need to know that yet."}},
	}}
)

var (
	giantEvenings = []lineOfDay{
		{Key: "act28_good_plan", World: "tracks", Lines: []string{
			"Ship: There is butter on the hatch again.",
			"Tau: It was a very good plan.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["tallorder"] > 0 && !p.beaten("tallorder") }},
		{Key: "act28_butter", World: "tracks", Lines: []string{
			"Emil: I've got butter on my collar.",
			"Ship: I have butter on my chimney.",
			"Riva: I've found a spoon. It was in the butter.",
		}, When: since("tallorder"), Soon: true},
	}
	giantMornings = []lineOfDay{
		{Key: "morning_on_the_roof", World: "tracks", Lines: []string{"Little: I packed you a small lunch. It's on the roof, because it didn't fit anywhere else."}, When: since("tallorder")},
	}
)

// giantAct is all of it.
var giantAct = Act{
	Sequel: &Sequel{
		World: "tracks", Area: "tallorder", From: "tallorder", Scene: giantArrival,
		Aim: "Invite a giant to supper", Home: giantEnding, Done: "Follow the tracks", Gentle: true,
	},
	Areas: giantAreas,
	Spots: giantSpots,
	Host:  giantTale,
	Gems: []Gem{
		{Set: setByID("tallorder"), Stone: "Amazonite", Talk: "It's named after a river.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"tallorder": "This is for somebody large. I packed eleven.",
	},
	Rare:   []string{"tallorder_thumb"},
	Nights: giantNights,
	Bosses: map[string]Master{
		"tallorder": {Moves: littleSkills, Trick: newLittle},
	},
	Finds:    giantFinds,
	Voices:   []string{"Baker", "On the note"},
	Evenings: giantEvenings,
	Mornings: giantMornings,
	Gossip: []Hearsay{
		{"tallorder", []string{"Trader: I sold all my butter in one morning. I should've asked for double."}},
	},
	Last: addition{Scene: giantAfter, In: giantEnding.Key, Lead: "This was that night, high above the clouds."},
}
