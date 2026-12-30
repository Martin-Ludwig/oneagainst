package core

import "time"

// All names, texts and numbers of the second act of the fifth saga: a nursery in which everything
// has a price. The rules are in piggy.go.

const (
	coinsInside = 10
	coinFaster  = 5  // percent for every coin that is out
	coinFastest = 30 // percent
	lightMore   = 50 // percent more damage in the last quarter

	coinsKey = "clink_empty"

	textDontGuess = "Clink: I'm full of something, but don't guess. All right, guess."
)

// The skills of the bosses are plain, their rules make the difference.
var clinkSkills = []*Skill{
	{ID: "clink_clink", Name: "Clink", Slot: Auto, Color: "#E8A0B0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Clink", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "clink_full_weight", Name: "Full Weight", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Full Weight", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	nurseryHopper = kindOf("basic", "hopper").strong(13)
	nurseryCuckoo = kindOf("clockwork", "cuckoo_bird").strong(13)
)

var piggyAreas = []Area{
	{Set: setByID("nursery"), Also: []func() Trick{newKnot}, Opening: piggyHalt, After: "appraisal", Rank: 45,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Under the Bed", "On the Bed"}, Line: "Tin Soldier: Under the bed, please. On the bed there's a war."},
		Supplies: 9, Stages: 10, Gold: 55, Guests: []EnemyKind{nurseryHopper, nurseryCuckoo}, Words: []string{
			"Clink: So you've come at last. I've been standing here with all your savings for twenty years.",
			"Baron Magpie: That is Clink, my piggy bank. We did not part on good terms.",
			"Clink: You never shook me. Not once. Every child shakes its piggy bank to hear if there's something in it.",
			"Baron Magpie: I knew what was in it. I had written it down.",
			"Riva: Is there more in there than coins?",
			"Clink: There might be. I'm not going to tell you. You'd have to shake me very hard.",
			"Tau: I think it'd like us to.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Clink")},
			{"empty", counted(coinsKey, 1, "Shake every coin out of Clink")},
			{"drifted", onlyRoad("Always take the way on the bed")},
			{"perfects", perfectsInARow(9)},
			{"noheal", winWithHeals(4)},
		}},
}

var piggyNights = map[string][]Night{
	"nursery": {
		{
			Name:     "Playtime",
			Foes:     []EnemyKind{kindOf("nursery", "tin_soldier"), kindOf("nursery", "jack_in_the_box"), nurseryHopper, nurseryCuckoo},
			Champion: kindOf("nursery", "tin_soldier").as("Bravest Soldier", 165, "basic_blade", "nursery_horse", "basic_guard"),
		},
		{
			Name:     "Past bedtime",
			Foes:     []EnemyKind{kindOf("nursery", "jack_in_the_box"), nurseryCuckoo, kindOf("nursery", "jack_in_the_box"), kindOf("nursery", "tin_soldier")},
			Champion: kindOf("nursery", "jack_in_the_box").as("Oldest Joke", 155, "basic_jab", "nursery_lid", "basic_heavy"),
		},
	},
}

// piggyTale holds nothing up.
var piggyTale = Tale{
	{"toys_off_the_bed", "Emil", "Could you clear the toys off my bed? They're having a parade.", beatFoes(12, "nursery"), Reward{Gold: 800, Supplies: 6},
		[]string{"Emil: I tried asking them nicely. A soldier told me that my knees are out of line."},
		[]string{"Emil: It's quiet now. I've got the edge of the bed, and that's the part I like."}},
}

var piggySpots = []Spot{
	{Key: "door_frame", Name: "Marks", From: "appraisal", At: Point{611, 292}, Hidden: true, Stop: &Stop{
		Before: "nursery", At: Point{611, 280}, Touch: Point{608, 292}, Gold: 150,
		Hint:  "Marks on the door frame",
		Text:  "Beside each of them there is a height, and beside each height there is a fee.",
		Later: "The last one has a discount.", When: since("nursery"),
	}},
	{Key: "nursery", From: "appraisal", At: Point{584, 220}, Way: []Point{{611, 292}}},
}

var piggyFinds = []Part{
	{Key: "golden_thread", Area: "nursery", Name: "Golden thread", Clue: "It rolled out last, from under all the coins.",
		Lines: []string{"Clink: There. That was under all the money. I kept it for you, and you never asked."}},
}

var piggyVisits = []Scene{
	{Key: "fifteen_in_a_room", After: "nursery", Slides: []Slide{
		{Key: "piggy_same_thread", Lines: []string{
			"Riva: It's the same thread. That button was sewn on in this room.",
			"Baron Magpie: By whom? That is the most expensive thread in town, and it is only a wooden button.",
			"Riva: It's crooked, too. Somebody was in a hurry, or it was dark.",
			"Baron Magpie: I went to bed with a hole in my waistcoat, and I woke up with a button. Nobody ever charged me.",
		}},
		{Key: "piggy_one_thing", Lines: []string{
			"Fenna: This pile has to go outside, or we can't shut the door. We can keep one thing from it.",
			"Baron Magpie: None of it is worth anything.",
			"Fenna: Then it doesn't matter what it costs. Which one do you like?",
		}},
		{Key: "piggy_the_pile", Asks: "kept_from_the_pile", Choices: []string{"The mitten", "The bent spoon", "The silent bell"}},
		{Key: "piggy_good_night", Lines: []string{"Emil: Good night, ship."}},
		{Key: "piggy_light_blinks_1", Stands: 1500 * time.Millisecond},
		{Key: "piggy_light_blinks", Stands: 1500 * time.Millisecond},
		{Key: "piggy_receipt", Lines: []string{
			"One room, fifteen people.",
			"Nobody laughed.",
		}},
	}},
	{Key: "room_for_bo", After: "nursery", When: elsewhere, Slides: []Slide{
		{Key: "piggy_room_for_bo", After: senderKey, Lines: []string{"Bo: It was empty, so there was room for me."}},
	}},
}

var (
	piggyArrival = Scene{Key: "a_place_nobody_looks", Slides: []Slide{
		{Key: "piggy_in_the_gutter", Lines: []string{
			"Riva: You said that you knew a place where nobody looks.",
			"Baron Magpie: I do. I would rather sleep on this branch.",
			"Emil: The table wouldn't.",
		}},
		{Key: "piggy_small_door", Button: "Knock", Lines: []string{"Baron Magpie: Please do not look at it too closely. It is only small."}},
		{Key: "piggy_best_room", Lines: []string{
			"Fenna: This was yours? It's the best room I've ever been in.",
			"Tau: Why does the horse say eleven coins?",
			"Baron Magpie: So that I knew what I was using up. I only rode it on Sundays.",
		}},
	}}
	piggyHalt = Scene{Key: "halt", Slides: []Slide{
		{Key: "piggy_halt", Lines: []string{
			"Tin Soldier: Halt. I'm guarding this room until he comes back.",
			"Baron Magpie: I am back.",
			"Tin Soldier: He was smaller. Anybody can say that.",
		}},
	}}
	piggyAfter = Scene{Key: "after_their_lamp", Slides: []Slide{
		{Key: "piggy_their_lamp", Lines: []string{"Ship: Thank you. I can see their lamp from here."}},
	}}
)

var (
	piggyEvenings = []lineOfDay{
		{Key: "act35_nobody_lost", World: "nestborough", Lines: []string{"Emil: I slept on Fenna, and Fenna slept on the anchor. So nobody could get lost."}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["nursery"] > 0 && !p.beaten("nursery") }},
		{Key: "act35_edge_of_the_bed", World: "nestborough", Lines: []string{
			"Emil: I've got the edge of the bed.",
			"Fenna: And I've got the edge of Emil.",
		}, When: since("nursery"), Soon: true},
		{Key: "act35_breathe_in", World: "nestborough", Lines: []string{"Madame Hush: Would everybody breathe in, please? I should like to turn over."}, When: since("nursery")},
	}
	piggyMornings = []lineOfDay{
		{Key: "morning_only_breakfast", World: "nestborough", Lines: []string{"Jack-in-the-Box: Surprise! It's only breakfast."}, When: since("nursery")},
	}
)

// piggyAct is all of it.
var piggyAct = Act{
	Sequel: &Sequel{
		World: "nestborough", Area: "nursery", From: "nursery", Scene: piggyArrival,
		Aim: "Follow the Baron, and do not laugh", Home: piggyVisits[0], Done: "Three jobs are pinned to the wall", Gentle: true,
	},
	Areas: piggyAreas,
	Spots: piggySpots,
	Host:  piggyTale,
	Gems: []Gem{
		{Set: setByID("nursery"), Stone: "Chrysoprase", Talk: "It's as green as the apple you didn't get.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"nursery": "Baron Magpie: Do not ask me what this one costs. I am at home, I am not working.",
	},
	Rare:   []string{"nursery_horse"},
	Nights: piggyNights,
	Bosses: map[string]Master{
		"nursery": {Moves: clinkSkills, Trick: newPiggy},
	},
	Finds:    piggyFinds,
	Visits:   piggyVisits[1:],
	Voices:   []string{"Bo"},
	Evenings: piggyEvenings,
	Mornings: piggyMornings,
	Gossip: []Hearsay{
		{"nursery", []string{"Trader: I sell piggy banks. Not one of them has ever complained to me, and now I wonder."}},
	},
	Last: addition{Scene: piggyAfter, In: piggyVisits[0].Key, Lead: "This was that night, in the highest nest."},
}

// elsewhere reports whether the Post Boat has taken them to one of the old maps.
func elsewhere(p *Profile) bool {
	id := p.Here().ID
	return id != "nestborough" && id != "favours"
}
