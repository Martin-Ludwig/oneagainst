package core

import "time"

// All names, texts and numbers of the sixth act of the seventh saga: a night on the old ship and
// one knock on a wall. The rules are in knock.go.

const (
	windowStays = 12 * time.Second // a window that a costly hit has lit
	windowMore  = 10               // percent for each, both ways
	windowsMost = 3
	windowStops = 2 * time.Second // both stand still while somebody turns over

	wokeNobodyKey = "nobody_woken"

	textWokenSomebody = "The Night Light: There, now you've woken somebody up."
	textDontMove      = "Riva: Don't move. That's you turning over."
)

// The skills of the bosses are plain, their rules make the difference.
var nightlightSkills = []*Skill{
	{ID: "night_light_shh", Name: "Shh", Slot: Auto, Color: "#F0D890", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Shh", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "night_light_lights_on", Name: "Lights On", Slot: Free, Color: "#F8F8E8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Lights On", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	shipSlipper = kindOf("corridor", "slipper").strong(11)
	shipOwl     = kindOf("shadow", "soot_owl").strong(11)
)

var knockAreas = []Area{
	{Set: setByID("sleepingship"), Also: []func() Trick{newKnot}, Opening: knockCreak, After: "notneeded", Rank: 65,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Left Board", "The Right Board"}, Line: "Floorboard: I creak on the left. My brother creaks on both."},
		Supplies: 9, Stages: 10, Gold: 83, Guests: []EnemyKind{shipSlipper, shipOwl}, Words: []string{
			"The Night Light: Everybody's asleep. So who are you?",
			"Tau: I live here. Only a bit later.",
			"Riva: That didn't help, Tau.",
			"Tau: It sounded better in my head.",
			"The Night Light: That's just what a burglar would say. I look after this corridor, and nobody gets past me.",
			"Riva: She's right. I'd have said the same. We'll have to do this very quietly.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Night Light")},
			{"quiet", counted(wokeNobodyKey, 1, "Beat the Night Light without waking anyone")},
			{"drifted", onlyRoad("Always take the right board")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var knockNights = map[string][]Night{
	"sleepingship": {
		{
			Name:     "The boards are restless",
			Foes:     []EnemyKind{kindOf("sleepingship", "floorboard"), kindOf("sleepingship", "floorboard"), shipSlipper, kindOf("sleepingship", "soup_pot")},
			Champion: kindOf("sleepingship", "floorboard").as("Loudest Board", 185, "basic_blade", "sleepingship_candle", "basic_guard"),
		},
		{
			Name:     "Something is cooking",
			Foes:     []EnemyKind{kindOf("sleepingship", "soup_pot"), shipOwl, kindOf("sleepingship", "soup_pot"), kindOf("sleepingship", "floorboard")},
			Champion: kindOf("sleepingship", "soup_pot").as("Proudest Pot", 175, "basic_blade", "sleepingship_soup", "basic_heavy"),
		},
	},
}

// knockTale holds nothing up.
var knockTale = Tale{
	{"my_left_one", "Slipper", "Could you look for my left one? I've been hopping in circles.", winFights(15, "sleepingship"), Reward{Gold: 1240, Supplies: 6},
		[]string{"Slipper: Every time you win, everybody jumps. One of those jumps is bound to shake him out."},
		[]string{"Slipper: He was under the wrong bed. He says he'd been looking for me, too."}},
}

var knockSpots = []Spot{
	{Key: "ship_with_a_teapot", Name: "Drawing", From: "notneeded", At: Point{452, 332}, Hidden: true, Stop: &Stop{
		Before: "sleepingship", At: Point{452, 312}, Touch: Point{452, 304}, Gold: 150,
		Hint:  "A chalk drawing on the wall",
		Text:  "It shows the ship with thirteen parts, and one of them is a teapot.",
		Later: "Riva: I drew the teapot.", When: since("sleepingship"),
	}},
	{Key: "sleepingship", From: "notneeded", At: Point{540, 316}, Way: []Point{{452, 332}}},
}

var knockFinds = []Part{
	{Key: "other_slipper", Area: "sleepingship", Name: "The other slipper", Clue: "It was under the wrong bed the whole time.",
		Lines: []string{"The Night Light: You fold blankets when you walk past them. Burglars don't do that. Go on, but on tiptoe."}},
}

var (
	knockArrival = Scene{Key: "the_pipe_isnt", Slides: []Slide{
		{Key: "knock_opened_it_last_night", Lines: []string{
			"Riva: I opened it last night. It's a night on the old ship, long before our last case.",
			"Riva: I lived behind that wall and listened to you snore. And one night there was a knock.",
		}},
		{Key: "knock_the_pipe_isnt", Lines: []string{
			"Tau: That wasn't me. I didn't know that you were there.",
			"Riva: I know. I always thought that it was the pipe.",
			"Riva: But the knock's in this jar, Tau, and the pipe isn't.",
		}},
		{Key: "knock_she_holds_it_out", Button: "Take it"},
		{Key: "knock_all_thirteen_parts", Lines: []string{
			"Tau: Look at her. She's still got all thirteen parts.",
			"Ship: Good evening. Somebody is up late.",
		}},
	}}
	knockCreak = Scene{Key: "thats_my_whole_job", Slides: []Slide{
		{Key: "knock_thats_my_whole_job", Lines: []string{
			"Floorboard: Creak. That's my whole job, and I'm good at it.",
			"Riva: Could you do it a bit more quietly?",
			"Floorboard: No.",
		}},
	}}
	knockEnding = Scene{Key: "one_knock", After: "sleepingship", Slides: []Slide{
		{Key: "knock_i_heard_it", Lines: []string{
			"Riva: That's me. I'm sewing on a costume for the next morning.",
			"Tau: What if you don't hear it?",
			"Riva: I heard it.",
		}},
		{Key: "knock_his_fist", Button: "Knock"},
		{Key: "knock_the_sewing_stops", Stands: 2 * time.Second},
		{Key: "knock_the_very_same_second", Lines: []string{
			"Riva: Look. I'd got my hand up. I was just about to knock on your side.",
			"Tau: In the very same second?",
		}},
		{Key: "knock_two_fists", Stands: 2 * time.Second},
		{Key: "knock_the_bolt", Stands: 2 * time.Second},
		{Key: "knock_only_ever_heard_one", Lines: []string{
			"Riva: I unlocked my door that night. I never opened it, but I never locked it again, either.",
			"Tau: Should I knock once more?",
			"Riva: No. I only ever heard one.",
		}},
		{Key: "knock_logbook", Lines: []string{"One knock. The answer took a little longer."}},
	}}
	knockAfter = Scene{Key: "after_still_with_me", Slides: []Slide{
		{Key: "knock_still_with_me", Lines: []string{"Emil: You couldn't find that one, could you, Nearly? No. It's still with me."}},
	}}
)

var (
	knockEvenings = []lineOfDay{
		{Key: "act55_you_snore", World: "littledoor", Lines: []string{
			"Riva: You snore just like you did back then.",
			"Tau: Then at least you always know where I am.",
		}, When: func(p *Profile) bool {
			return p.LostInARow > 0 && p.Trips["sleepingship"] > 0 && !p.beaten("sleepingship")
		}},
		{Key: "act55_knock_on_the_frame", World: "littledoor", Lines: []string{
			"Riva: I'm leaving my door open tonight.",
			"Tau: Then I'll knock on the frame.",
		}, When: since("sleepingship"), Soon: true},
	}
	knockMornings = []lineOfDay{
		{Key: "morning_two_slippers", World: "littledoor", Lines: []string{"Ship: Somebody left two slippers and a basket by the door."}, When: since("sleepingship")},
	}
)

// knockAct is all of it.
var knockAct = Act{
	Sequel: &Sequel{
		World: "littledoor", Area: "sleepingship", From: "sleepingship", Scene: knockArrival,
		Aim: "Knock on a wall, just once", Home: knockEnding, Done: "Ask Emil about the empty jar", Gentle: true,
	},
	Areas: knockAreas,
	Spots: knockSpots,
	Host:  knockTale,
	Gems: []Gem{
		{Set: setByID("sleepingship"), Stone: "Dioptase", Talk: "It looks best by one small light.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"sleepingship": "Soup Pot: Is that bread? I think that we'd go very well together.",
	},
	Rare:   []string{"sleepingship_snore"},
	Nights: knockNights,
	Bosses: map[string]Master{
		"sleepingship": {Moves: nightlightSkills, Trick: newNightLight},
	},
	Finds:    knockFinds,
	Voices:   []string{"The Night Light"},
	Evenings: knockEvenings,
	Mornings: knockMornings,
	Gossip: []Hearsay{
		{"sleepingship", []string{"Smith: Somebody ordered one left slipper from me. The baby's wearing it as a hat."}},
	},
	Last: addition{Scene: knockAfter, In: knockEnding.Key, Lead: "This was that night, on a shelf in the galley."},
}
