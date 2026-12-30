package core

import "time"

// All names, texts and numbers of the second act of the fourth saga: somebody who builds in
// peace. The next acts go on with the same map. The rules are in bottle.go.

const (
	buildsFirst = 3 * time.Second // Finnick reaches for the rope
	buildsEvery = 5 * time.Second // from the end of one part to the next
	BuildsFor   = 2500 * time.Millisecond
	reachesFor  = time.Second // before that he shows it
	PartsOfShip = 3
	crossForce  = 25 // percent more of his next move, if somebody disturbs him

	finishedKey = "ship_finished"

	textHoldingRope  = "Finnick: Not while I'm holding the rope."
	textNearlyAlmost = "Finnick: One more rope, and then I'm nearly almost done."
	textItsFinished  = "Finnick: Oh. It's finished. Now I've got time for you."
)

// The skills of the bosses are plain, their rules make the difference.
var finnickSkills = []*Skill{
	{ID: "finnick_snip", Name: "Snip", Slot: Auto, Color: "#D88858", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Snip", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "finnick_out_you_go", Name: "Out You Go", Slot: Free, Color: "#F0D8A8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Out You Go", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	bottleDeckhand = kindOf("storm", "deckhand").strong(17)
	bottleClip     = kindOf("square", "clip").strong(17)
)

var bottleAreas = []Area{
	{Set: setByID("bottleneck"), Also: []func() Trick{newKnot},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Left Rail", "Right Rail"}, Line: "Deckhand: The deck's sticky on the left. On the right it's angry."},
		Supplies: 9, Stages: 10, Gold: 45, Guests: []EnemyKind{bottleDeckhand, bottleClip}, Words: []string{
			"Finnick: That was the mast. It took me since spring to get it to stand up.",
			"Tau: I'm so sorry. I did wait a whole breath before I knocked.",
			"Riva: I told him to wait longer.",
			"Finnick: I've only got a few ropes to go, and then it's done. I've had a few ropes to go for eleven years.",
			"Tau: We could help you put it up again. And we're looking for a scout.",
			"Finnick: No help, please, and no questions. The last one who helped glued himself to the anchor.",
			"Finnick: Either you keep very still, or I'm putting you out with the sawdust.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Finnick")},
			{"patience", counted(finishedKey, 1, "Let Finnick finish his ship")},
			{"drifted", onlyRoad("Always take the Right Rail")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var bottleNights = map[string][]Night{
	"bottleneck": {
		{
			Name:     "Open glue",
			Foes:     []EnemyKind{kindOf("bottleneck", "glue_pot"), kindOf("bottleneck", "glue_pot"), bottleDeckhand, kindOf("bottleneck", "tweezers")},
			Champion: kindOf("bottleneck", "glue_pot").as("Stickiest Pot", 155, "basic_blade", "bottleneck_plaster", "basic_guard"),
		},
		{
			Name:     "Small parts",
			Foes:     []EnemyKind{kindOf("bottleneck", "tweezers"), kindOf("bottleneck", "tweezers"), bottleClip, kindOf("bottleneck", "glue_pot")},
			Champion: kindOf("bottleneck", "tweezers").as("Finest Tweezers", 145, "basic_jab", "bottleneck_anchor", "basic_heavy"),
		},
	},
}

// bottleTale holds nothing up.
var bottleTale = Tale{
	{"clear_the_deck", "Deckhand", "Could you clear the deck? I've signed on, and I don't fit inside.", beatFoes(10, "bottleneck"), Reward{Gold: 640, Supplies: 6},
		[]string{"Deckhand: There's one cabin left, and it's full of glue and pegs. If they're gone, I can lie down."},
		[]string{"Deckhand: I've got the cabin now. My feet stay outside, but they like the view."}},
}

var bottleSpots = []Spot{
	{Key: "trackship", Name: "Tiebreaker", At: Point{52, 340}},
	{Key: "reststop", Name: "Rest Stop", At: Point{140, 352}, Host: true, Lines: []string{"Emil: Whoever walks past can leave a note here. I've put the kettle on for them."}, News: []Hearsay{
		{"bottleneck", []string{"Deckhand: The captain of my ship is a crab, and he has never been at sea. I like him."}},
	}},
	{Key: "big_cork", Name: "Cork", At: Point{220, 344}, Stop: &Stop{
		Before: "bottleneck", At: Point{220, 324}, Touch: Point{220, 324}, Gold: 150,
		Hint:  "The cork lies beside the bottle",
		Text:  "He says that he will put it in last, from the inside.",
		Later: "He has thought about it again, and now there is a door.", When: since("bottleneck"),
	}},
	{Key: "bottleneck", From: "reststop", At: Point{296, 316}, Way: []Point{{220, 344}}},
}

var bottleAchievements = []Achievement{
	{Key: "foes", Name: "On the Way", Text: "Meet 250 foes along the tracks", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Light Steps", Text: "Finish 300 moves perfectly along the tracks", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Thin Ice", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "A Good Guest", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Nothing Left Behind", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Every Footprint", Text: "Finish every challenge of this world", count: challengesDone},
}

var bottleFinds = []Part{
	{Key: "tiny_sail", Area: "bottleneck", Name: "Tiny sail", Clue: "It is hemmed on both sides, with eleven stitches.",
		Lines: []string{"Tau: It would fit on my thumb. Whoever sewed this must have needed a whole winter for it."}},
}

var (
	bottleArrival = Scene{Key: "somebody_knocks", Slides: []Slide{
		{Key: "bottle_two_stools", Lines: []string{
			"Ship: The tracks stop here, and then they go on. He must have sat here for a whole afternoon.",
			"Riva: There's somebody in the bottle. He's building a ship.",
			"Tau: Then he's seen our scout. Let's ask him.",
		}},
		{Key: "bottle_the_builder", Button: "Knock", Lines: []string{
			"Riva: Wait until he looks up.",
			"Tau: How long will that take?",
		}},
		{Key: "bottle_mast_falls", Lines: []string{"Tweezers: It's been eleven years, and today somebody knocks."}},
	}}
	bottleEnding = Scene{Key: "almost_done", After: "bottleneck", Slides: []Slide{
		{Key: "bottle_best_visit", Lines: []string{
			"Finnick: Your scout sat on that stool all afternoon. He never said a word, and he didn't touch anything.",
			"Finnick: That's the best visit I've ever had.",
			"Tau: Would you like to come and have supper with us?",
		}},
		{Key: "bottle_next_one", Lines: []string{
			"Finnick: That's kind of you, but I've just started on this one.",
			"Tau: Aren't you lonely in there?",
			"Finnick: When would I be? I've got forty ropes to tie.",
		}},
		{Key: "bottle_until_evening", Lines: []string{"Tau stays until the evening, and he never asks when it will be finished."}},
		{Key: "bottle_our_ship", Lines: []string{
			"Riva: Is that our ship in there?",
			"Finnick: I only build what I can see from here. You went past eleven years ago, and I liked the chimney.",
		}},
		{Key: "bottle_in_his_light", Lines: []string{
			"Tau: I really thought he'd come.",
			"Riva: He was happy, Tau. We were just standing in his light.",
		}},
		{Key: "bottle_logbook", Lines: []string{
			"One ship in a bottle.",
			"He is busy, and he likes it.",
		}},
	}}
	bottleAfter = Scene{Key: "after_two_stools", Slides: []Slide{
		{Key: "bottle_stool_at_night", Lines: []string{"Finnick: You can sit down again, if you like. I won't look up."}},
	}}
)

// bottleWorld is all of the place.
var bottleWorld = World{
	ID: "tracks", Name: "The Tracks", Areas: bottleAreas, Spots: bottleSpots,
	After: "ridge", Rank: 34, Arrival: bottleArrival,
	Table: "hatchlight", Blanket: halfABlanket, Host: bottleTale, Aims: Aims{
		Fly:  "Follow the tracks",
		Each: []string{"Ask the builder about the scout"},
		Done: "Follow the tracks",
	}, Achievements: bottleAchievements,
}

var (
	bottleEvenings = []lineOfDay{
		{Key: "act25_sawdust", World: "tracks", Lines: []string{
			"Tau: There's sawdust in the butter.",
			"Riva: Then it'll finally hold the bread together.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("bottleneck") }},
		{Key: "act25_again", World: "tracks", Lines: []string{
			"Tau: He's worked on it for eleven years, and now he starts all over again.",
			"Riva: You've fixed our tap four times this month, and you whistled every time.",
		}, When: since("bottleneck")},
	}
	bottleMornings = []lineOfDay{
		{Key: "morning_dont_float", World: "tracks", Lines: []string{"Finnick: I found these while I was looking for a rope. They don't float."}, When: since("bottleneck")},
	}
)

// bottleAct is all of it.
var bottleAct = Act{
	World: bottleWorld,
	Gems: []Gem{
		{Set: setByID("bottleneck"), Stone: "Labradorite", Talk: "Tilt it, and you'll see a whole sea.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"bottleneck": "This is for the one who builds. He forgets to eat.",
	},
	Rare:   []string{"bottleneck_cork"},
	Nights: bottleNights,
	Bosses: map[string]Master{
		"bottleneck": {Moves: finnickSkills, Trick: newShipwright},
	},
	Finds:    bottleFinds,
	Visits:   []Scene{bottleEnding},
	Voices:   []string{"Tau", "Tweezers"},
	Evenings: bottleEvenings,
	Mornings: bottleMornings,
	Gossip: []Hearsay{
		{"bottleneck", []string{"Smith: Finnick's ordered nails as thin as an eyelash. The baby sneezed, and now I'm making them again."}},
	},
	Last:   addition{Scene: bottleAfter, In: bottleEnding.Key, Lead: "This was that night, beside the bottle."},
	Region: "Quiet Stars", Planet: Planet{Key: "tracks", Veil: "small"},
}
