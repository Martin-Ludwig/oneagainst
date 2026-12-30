package core

import "time"

// All names and texts of the sixth act of the fifth saga: a plan, told by somebody who leaves
// out the bad parts, and a talk at night. The rules are in told.go.

const (
	toldSpeed = 2 // the bars of both sides, and the hero hits so much harder

	// What is said at the ring while the Baron tells it.
	TextPlanWinning = "Baron Magpie: No, no. That is not how the story goes. You are winning."

	textThereHeGoes = "Baron Magpie: You see? There he goes."
)

// The skills of the bosses are plain, their rules make the difference.
var toldCaratSkills = []*Skill{
	{ID: "told_tiny_slap", Name: "Tiny Slap", Slot: Auto, Color: "#A8D8E8", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tiny Slap", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "told_ring_too_big", Name: "Ring Too Big", Slot: Free, Color: "#FFFFFF", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Ring Too Big", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var toldFinale = Area{
	Set: &Set{
		Enemies: []EnemyKind{
			{ID: "told_porter", Name: "Night Porter", HP: 650, Power: 18, Pause: 600 * time.Millisecond, Skills: []string{"basic_jab", "basic_heavy"}},
			{ID: "told_rope", Name: "Velvet Rope", HP: 650, Power: 18, Pause: 600 * time.Millisecond, Skills: []string{"basic_jab", "basic_heavy"}},
			{ID: "told_applause", Name: "Applause", HP: 650, Power: 18, Pause: 600 * time.Millisecond, Skills: []string{"basic_jab", "basic_heavy"}},
		},
		ID: "toldplan", Name: "The Plan", Place: "The Plan", Color: "#F0D070", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "told_carat", Name: "Tiny Uncle Carat", HP: 595, Power: 14, Pause: 450 * time.Millisecond},
	},
	After: "pier", Rank: 49, Stages: 4, InOrder: true, Told: true, Trick: newTelling,
	Gold: 30, Duel: true, Won: TextVictory, // the uncle in the plan does not get away
	Words: []string{
		"Baron Magpie: Then my uncle comes in. He is tiny, and he is afraid of me.",
		"Uncle Carat: Please do not hurt me, dear nephew. You were always the clever one.",
		"Riva: Would he really say that?",
		"Baron Magpie: Who is telling this story?",
		"Uncle Carat: I guard the ship, but I am going to fall over in a moment.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Tiny Uncle Carat")},
	},
}

// toldAsides are what the friends say before each of the first three fights.
var toldAsides = [][]string{
	[]string{
		"Emil: What if there are two guards?",
		"Baron Magpie: Then the second one is asleep.",
	},
	[]string{
		"Fenna: Have they got bells?",
		"Baron Magpie: Not a single one.",
	},
	[]string{
		"Riva: And where's your grandmother?",
		"Baron Magpie: In bed with a cold.",
	},
}

var toldNights = map[string][]Night{}

// toldTale holds nothing up.
var toldTale = Tale{}

var toldSpots = []Spot{
	{Key: "toldplan", From: "nursery", At: Point{504, 248}},
}

var toldFinds = []Part{}

var (
	toldArrival = Scene{Key: "how_we_steal_it", Slides: []Slide{
		{Key: "told_fifteen_heads", Lines: []string{
			"Baron Magpie: Is everybody sitting comfortably? Then I will tell you how we steal our ship.",
			"Fenna: I'm sitting on Emil.",
			"Baron Magpie: Good. First, we walk in as if we owned the place.",
		}},
		{Key: "told_one_missing", Lines: []string{
			"Emil: There's one missing on the way back.",
			"Baron Magpie: Then I cannot draw. Shall we go on?",
		}},
	}}
	toldEnding = Scene{Key: "one_plan", Slides: []Slide{
		{Key: "told_everybody_claps", Lines: []string{"Baron Magpie: And then we simply walk out, and everybody claps."}},
		{Key: "told_ship_and_cake", Stands: 2 * time.Second},
		{Key: "told_i_was_hungry", Lines: []string{
			"Riva: In your plan nobody gets caught.",
			"Baron Magpie: That is why I like it.",
			"Tau: Where did the cake come from?",
			"Baron Magpie: I was hungry.",
		}},
		{Key: "told_the_heap", Stands: 2 * time.Second},
		{Key: "told_new_dents", Lines: []string{
			"Riva: The horse has got new dents.",
			"Tau: I've been practising a bit. I didn't want to wake anybody.",
			"Riva: It's because of the zero, isn't it?",
			"Tau: I know that it was only a joke.",
			"Riva: It was a bad one. I laughed because I'd got the big number, and I didn't look at your face.",
			"Tau: I thought that if I got a bit better, you'd have a reason to keep me.",
			"Riva: I've got one. You save me the corner of the bread, and you've never once mentioned it.",
			"Tau: I could still get better at dancing.",
			"Riva: Yes. Please do.",
		}},
		{Key: "told_all_the_buttons", Stands: 3 * time.Second},
		{Key: "told_receipt", Lines: []string{"One plan. It has a cake in it."}},
	}}
	toldAfter = Scene{Key: "after_no_price", Slides: []Slide{
		{Key: "told_no_price", Lines: []string{"Baron Magpie: No price on this one. And no price on this one, either."}},
	}}
)

var (
	toldEvenings = []lineOfDay{
		{Key: "act39_close_your_eyes", World: "nestborough", Lines: []string{
			"Baron Magpie: In my plan there is cake after this.",
			"Tau: We've got bread, if you close your eyes.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.beaten("pier") && !p.beaten("toldplan") }},
	}
)

// toldAct is all of it.
var toldAct = Act{
	Sequel: &Sequel{
		World: "nestborough", Area: "toldplan", From: "toldplan", Scene: toldArrival,
		Aim: "Listen to the Baron's plan", Home: toldEnding, Done: "Get some sleep before the big night", Gentle: true,
	},
	Areas:  []Area{toldFinale},
	Spots:  toldSpots,
	Host:   toldTale,
	Gems:   []Gem{},
	Tins:   map[string]string{},
	Rare:   []string{},
	Nights: toldNights,
	Bosses: map[string]Master{
		"toldplan": {Moves: toldCaratSkills},
	},
	Finds:    toldFinds,
	Evenings: toldEvenings,
	Gossip: []Hearsay{
		{"toldplan", []string{"Miller: Your Baron ordered a cake, and he paid for it before I'd even made the dough. Is he all right?"}},
	},
	Last: addition{Scene: toldAfter, In: toldEnding.Key, Lead: "This was that night, under the table."},
}
