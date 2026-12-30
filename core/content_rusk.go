package core

import "time"

// All names, texts and numbers of the third act of the sixth saga: a harvest that falls from
// the table. The rules are in rusk.go.

const (
	liftFirst = 4 * time.Second // King Ant
	liftEvery = 5500 * time.Millisecond
	liftHolds = 2500 * time.Millisecond
	throwHits = 11 // damage before his power, half a big move
	dropHits  = 18 // damage to himself, for a costly hit while he lifts
	liftsRiva = 3  // the third one, and whoever is thrown lands on him

	dropKey = "things_dropped"

	textPutMeDown     = "Riva: Put me down. I'm working."
	textHeavierCheese = "King Ant: We have lifted cheese that was heavier than you."
)

// The skills of the bosses are plain, their rules make the difference.
var antKingSkills = []*Skill{
	{ID: "antking_six_hundred", Name: "Six Hundred", Slot: Auto, Color: "#A04830", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Six Hundred", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "antking_carry_home", Name: "Carry Home", Slot: Free, Color: "#F0D898", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Carry Home", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	crumbsClip  = kindOf("square", "clip").strong(11)
	crumbsSprig = kindOf("forest", "sprig").strong(11)
)

var ruskAreas = []Area{
	{Set: setByID("crumbs"), Also: []func() Trick{newKnot}, Opening: ruskBeetle, After: "whirl", Rank: 54,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Beetle Road", "The Other Road"}, Line: "Raisin: Left is safe for beetles. I'm a beetle, by the way."},
		Supplies: 9, Stages: 10, Gold: 67, Guests: []EnemyKind{crumbsClip, crumbsSprig}, Words: []string{
			"Farmer Small: That's King Ant. He came aboard after some picnic, and now he takes every crumb that falls.",
			"King Ant: Six hundred of us have had no breakfast. The last roll in this land is ours, crumbs included.",
			"Tau: But the farmers have to eat as well.",
			"King Ant: We know you. We and the crumbs remember you as taller.",
			"Riva: You could share it.",
			"King Ant: We shared a blanket once, and it was exhausting. Today we carry it home, or you do.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("King Ant")},
			{"drop", counted(dropKey, 3, "Make King Ant drop 3 things")},
			{"drifted", onlyRoad("Always take the other road")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

var ruskNights = map[string][]Night{
	"crumbs": {
		{
			Name:     "Breakfast is late",
			Foes:     []EnemyKind{kindOf("crumbs", "raisin"), kindOf("crumbs", "raisin"), crumbsSprig, kindOf("crumbs", "crust")},
			Champion: kindOf("crumbs", "raisin").as("Bravest Beetle", 150, "basic_jab", "crumbs_spread", "basic_kick"),
		},
		{
			Name:     "Toast day",
			Foes:     []EnemyKind{kindOf("crumbs", "crust"), crumbsClip, kindOf("crumbs", "crust"), kindOf("crumbs", "raisin")},
			Champion: kindOf("crumbs", "crust").as("Darkest Crust", 180, "basic_blade", "crumbs_loaf", "basic_guard"),
		},
	},
}

// ruskTale holds nothing up.
var ruskTale = Tale{
	{"off_my_field", "Farmer Small", "Could you keep them off my field? They step on all we've got.", beatFoes(20, "crumbs"), Reward{Gold: 1000, Supplies: 6},
		[]string{"Farmer Small: Twenty would do it. Then we can sweep up what's left before the ants wake up."},
		[]string{"Farmer Small: They only trod on the parsley, and nobody likes the parsley. Don't tell him."}},
	{"an_hour_off", "Clip", "I hold two farms together. Could you give me an hour off?", winFights(10, "crumbs"), Reward{Gold: 1000, Supplies: 6},
		[]string{"Clip: They stop arguing when there's a fight to watch. So win a few, and make them long ones."},
		[]string{"Clip: They shook hands! I had an hour off, and I didn't know what to do with my arms."}},
}

var ruskSpots = []Spot{
	{Key: "oldest_leg", Name: "Names", From: "whirl", At: Point{360, 180}, Hidden: true, Stop: &Stop{
		Before: "crumbs", At: Point{360, 164}, Touch: Point{360, 168}, Gold: 150,
		Hint:  "Names cut into a table leg",
		Text:  "The oldest one says: This table leg is the oldest.",
		Later: "Below it somebody has cut, very small: Tau was here.", When: since("crumbs"),
	}},
	{Key: "crumbs", From: "whirl", At: Point{292, 208}, Way: []Point{{360, 180}}},
}

var ruskFinds = []Part{
	{Key: "sugar_cube", Area: "crumbs", Name: "Sugar cube", Clue: "It is enough for one winter, or for one cup of tea.",
		Lines: []string{
			"Farmer Small: What if we cut the crumbs up, and you carry them?",
			"King Ant: That is fair. We have the legs for it.",
		}},
}

var (
	ruskArrival = Scene{Key: "sad_sky", Slides: []Slide{
		{Key: "rusk_oldest_table_leg", Lines: []string{
			"Farmer Small: Welcome to our table leg. It's the oldest of the four.",
			"Speck: That's what all four of them say.",
		}},
		{Key: "rusk_empty_fields", Lines: []string{
			"Farmer Small: It rains crumbs every morning, and we live on them all day. But nothing's come down today.",
			"Tau: Has nobody had breakfast?",
		}},
		{Key: "rusk_two_empty_chairs", Lines: []string{
			"Farmer Small: Two of the chairs are empty. I think the sky's sad.",
			"Riva: Tau, those are our chairs. They're waiting for us.",
		}},
	}}
	ruskBeetle = Scene{Key: "im_a_beetle", Slides: []Slide{
		{Key: "rusk_im_a_beetle", Lines: []string{
			"Raisin: Don't eat me. I'm a beetle.",
			"Tau: You're a raisin.",
			"Raisin: Who told you?",
		}},
	}}
	ruskEnding = Scene{Key: "the_generous", After: "crumbs", Slides: []Slide{
		{Key: "rusk_just_a_small_one", Lines: []string{"Emil: I'll just have a small one while we wait. I'll stay on the edge."}},
		{Key: "rusk_snowing_crumbs", Stands: 3 * time.Second},
		{Key: "rusk_monument", Lines: []string{
			"Farmer Small: That's him. He sits on the edge so that the crumbs fall down to us.",
			"Tau: That's Emil.",
			"Farmer Small: We call him the Generous. My children say goodnight to him.",
			"Riva: He sits there because he thinks he's in the way.",
			"Tau: He's got no idea.",
		}},
		{Key: "rusk_nobody_wanted_to_start", Lines: []string{
			"Emil: Nobody wanted to start without you.",
			"Tau: You did.",
			"Emil: Only with a small one. I'm sorry about the crumbs.",
			"Tau: Please don't be.",
		}},
		{Key: "rusk_all_wound_up", Lines: []string{
			"Bobbin: May I come with you? It's so quiet on the farm that I'm all wound up.",
			"Riva: There's room in my pocket.",
			"Bobbin: Good. Then I'll hold the loose end.",
		}},
		{Key: "rusk_logbook", Lines: []string{"It rains crumbs because Emil sits on the edge."}},
	}}
	ruskAfter = Scene{Key: "after_counted_that_hill", Slides: []Slide{
		{Key: "rusk_counted_that_hill", Lines: []string{"King Ant: We have counted that hill. Yesterday it had its head at the other end."}},
	}}
)

var (
	ruskEvenings = []lineOfDay{
		{Key: "act44_crusty_side", World: "stove", Lines: []string{
			"Riva: There's one crumb for the two of us.",
			"Tau: I'll take the crusty side.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["crumbs"] > 0 && !p.beaten("crumbs") }},
		{Key: "act44_that_hill", World: "stove", Lines: []string{
			"Speck: That hill wasn't there last winter.",
			"Riva: Walk softly on it. He only notices later.",
		}, When: since("crumbs"), Soon: true},
	}
	ruskMornings = []lineOfDay{
		{Key: "morning_rained_rolls", World: "stove", Lines: []string{"Farmer Small: It rained rolls this morning. This half's yours."}, When: since("crumbs")},
	}
)

// ruskAct is all of it.
var ruskAct = Act{
	Sequel: &Sequel{
		World: "stove", Area: "crumbs", From: "crumbs", Scene: ruskArrival,
		Aim: "Help with the harvest", Home: ruskEnding, Done: "Look for the handle of the sun", Gentle: true,
	},
	Areas: ruskAreas,
	Spots: ruskSpots,
	Host:  ruskTale,
	Gems: []Gem{
		{Set: setByID("crumbs"), Stone: "Magnesite", Talk: "It's white and it crumbles. Don't eat it.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"crumbs": "Farmer Small: Half a loaf! We could retire on that, all four table legs of us.",
	},
	Smalls: []Small{{smallBobbin, "Bobbin", "You strike together after one switch less.", ruskEnding.Key}},
	Rare:   []string{"crumbs_loaf"},
	Nights: ruskNights,
	Bosses: map[string]Master{
		"crumbs": {Moves: antKingSkills, Trick: newKingAnt},
	},
	Finds:    ruskFinds,
	Voices:   []string{"Bobbin"},
	Evenings: ruskEvenings,
	Mornings: ruskMornings,
	Gossip: []Hearsay{
		{"crumbs", []string{"Miller: Your Emil bought twelve rolls, and he looked so guilty that I gave him a thirteenth."}},
	},
	Last: addition{Scene: ruskAfter, In: ruskEnding.Key, Lead: "This was that night, under the table."},
}
