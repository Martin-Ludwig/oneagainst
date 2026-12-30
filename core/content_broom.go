package core

import "time"

// All names, texts and numbers of the seventh act of the sixth saga: a very big broom, and
// somebody who does not know what is under it. The rules are in broom.go.

const (
	sweepFirst  = 4 * time.Second
	sweepEvery  = 7 * time.Second
	sweepShows  = 3 * time.Second         // the shadow
	sweepWindow = 1500 * time.Millisecond // before it lands
	sweepHits   = 200                     // percent for a costly hit in that time, which bends a bristle
	sweepStops  = time.Second             // what the heroes load is gone, and their bar stands
	bentToSkip  = 2                       // bristles

	bristleKey = "bristles_bent"

	textFirstTheShadow   = "Speck: First comes the shadow, and then the wind. Hit it before the wind!"
	textDidSomethingMove = "Fenna: Did something move down there?"
)

// The skills of the bosses are plain, their rules make the difference.
var broomSkills = []*Skill{
	{ID: "broom_stray_bristle", Name: "Stray Bristle", Slot: Auto, Color: "#C8A058", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Stray Bristle", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "broom_dust_storm", Name: "Dust Storm", Slot: Free, Color: "#E8E0D0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Dust Storm", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	floorBristle = kindOf("forest", "bristle").strong(10)
	floorBunny   = kindOf("rug", "dust_bunny").strong(10)
	floorPebbler = kindOf("earth", "pebbler").strong(10)
)

var broomAreas = []Area{
	{Set: setByID("floor"), Also: []func() Trick{newKnot}, Hails: []string{"Splinter: I've been lying flat all my life. Today I'm standing up."}, After: "coach", Rank: 58,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Along the Board", "Across the Board"}, Line: "Splinter: Along the board it's fast. Across it, there's me."},
		Supplies: 9, Stages: 10, Gold: 73, Guests: []EnemyKind{floorBristle, floorBunny, floorPebbler}, Words: []string{
			"Speck: Here it comes again. There are still thirty people in Match Street!",
			"Tau: Fenna! Stop! There's a town here!",
			"Riva: She can't hear you. To her you're a crumb.",
			"Tau: Then we'll have to stop the broom.",
			"Riva: Aim at the bristles, not at her. She mustn't know that she was in a fight.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Broom")},
			{"bristle", counted(bristleKey, 2, "Bend 2 bristles")},
			{"drifted", onlyRoad("Always take the way across the board")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var broomNights = map[string][]Night{
	"floor": {
		{
			Name:     "Second sweep",
			Foes:     []EnemyKind{kindOf("floor", "splinter"), kindOf("floor", "splinter"), floorBristle, floorPebbler},
			Champion: kindOf("floor", "splinter").as("Tallest Splinter", 160, "basic_jab", "floor_board", "basic_heavy"),
		},
		{
			Name:     "Everybody runs",
			Foes:     []EnemyKind{floorBunny, kindOf("floor", "splinter"), floorBunny, floorPebbler},
			Champion: floorBunny.as("Fastest Bunny", 150, "basic_jab", "floor_gust", "basic_kick"),
		},
	},
}

// broomTale holds nothing up.
var broomTale = Tale{
	{"keep_a_gap_free", "Old Small", "Would you keep one of the gaps free? Some of us can't run so fast.", beatFoes(20, "floor"), Reward{Gold: 1080, Supplies: 6},
		[]string{"Old Small: Everybody's pushing in at the front. I've got nine grandmothers standing at the back."},
		[]string{"Old Small: They're all in. We counted the noses twice, and one of them was a button."}},
}

var broomSpots = []Spot{
	{Key: "small_red_thread", Name: "Thread", From: "coach", At: Point{611, 292}, Hidden: true, Stop: &Stop{
		Before: "floor", At: Point{611, 280}, Touch: Point{608, 292}, Gold: 150,
		Hint:  "A small red thread",
		Text:  "Tau: That's from my scarf.",
		Later: "The thread is gone, and so is the broom.", When: since("floor"),
	}},
	{Key: "floor", From: "coach", At: Point{584, 220}, Way: []Point{{611, 292}}},
}

var broomFinds = []Part{
	{Key: "bent_bristle", Area: "floor", Name: "Bent bristle", Clue: "It would make a very long needle.",
		Lines: []string{
			"Speck: It's down! And she thinks that it was the wind.",
			"Riva: Good. Let her think that.",
		}},
}

var (
	broomArrival = Scene{Key: "were_down_here", Slides: []Slide{
		{Key: "broom_were_down_here", Lines: []string{
			"Emil: There's nothing here, only crumbs.",
			"Tau: Emil! We're down here!",
		}},
		{Key: "broom_a_huge_ear", Stands: 3 * time.Second},
		{Key: "broom_wall_of_bristles", Lines: []string{
			"Fenna: I'll sweep the floor first, so that nobody treads on them. Then we'll lift the stove out.",
			"Riva: She's doing it so that she doesn't step on us.",
			"Speck: That's very kind of her. That was the baker's house.",
		}},
		{Key: "broom_into_the_gaps", Lines: []string{"Speck: Everybody into the gaps between the boards!"}},
	}}
	broomEnding = Scene{Key: "from_his_scarf", After: "floor", Slides: []Slide{
		{Key: "broom_falls_like_a_tree", Stands: 3 * time.Second},
		{Key: "broom_from_taus_scarf", Lines: []string{"Fenna: That's from Tau's scarf. They really are in there."}},
		{Key: "broom_a_tear", Stands: 3 * time.Second},
		{Key: "broom_only_seen_their_boots", Lines: []string{
			"Speck: Your giant's crying.",
			"Tau: She thinks that something's happened to us.",
			"Speck: I didn't know that they do that. We've only ever seen their boots.",
		}},
		{Key: "broom_little_at_sunrise", Lines: []string{"Fenna: Little's coming at sunrise on Sunday. He can lift the stove out in one go."}},
		{Key: "broom_no_roof_no_street", Lines: []string{
			"Old Small: If they take the stove away, there's no wall, no roof and no street.",
			"Tau: They're not doing it to hurt you. They're doing it for us.",
			"Old Small: I believe you, lad. The roof will be gone all the same.",
		}},
		{Key: "broom_little_finger", Stands: 3 * time.Second},
		{Key: "broom_logbook", Lines: []string{"Nobody was hurt. The street has to be found again."}},
	}}
	broomAfter = Scene{Key: "after_practising_with_eggs", Slides: []Slide{
		{Key: "broom_practising_with_eggs", Lines: []string{"Little: I've been practising with eggs."}},
	}}
)

var (
	broomEvenings = []lineOfDay{
		{Key: "act48_second_verse", World: "oldsun", Lines: []string{
			"Tau: Fenna sings when she sweeps.",
			"Riva: And she always gets the second verse wrong.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["floor"] > 0 && !p.beaten("floor") }},
		{Key: "act48_always_so_loud", World: "oldsun", Lines: []string{
			"Harbour Child: Is she always so loud?",
			"Tau: Only when she misses somebody.",
		}, When: since("floor"), Soon: true},
	}
)

// broomAct is all of it.
var broomAct = Act{
	Sequel: &Sequel{
		World: "oldsun", Area: "floor", From: "floor", Scene: broomArrival,
		Aim: "Get everybody off the street", Home: broomEnding, Done: "Be on the stove before Sunday", Gentle: true,
	},
	Areas: broomAreas,
	Spots: broomSpots,
	Host:  broomTale,
	Gems: []Gem{
		{Set: setByID("floor"), Stone: "Goshenite", Talk: "It's as clear as a floor after sweeping.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"floor": "Old Small: We slept in that tin last night, all thirty of us. The bread's a very good pillow.",
	},
	Rare:   []string{"floor_plank"},
	Nights: broomNights,
	Bosses: map[string]Master{
		"floor": {Moves: broomSkills, Trick: newBroom},
	},
	Finds:    broomFinds,
	Voices:   []string{"Speck", "Little"},
	Evenings: broomEvenings,
	Gossip:   []Hearsay{},
	Last:     addition{Scene: broomAfter, In: broomEnding.Key, Lead: "This was that night, on the other side."},
}
