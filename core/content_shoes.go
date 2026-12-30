package core

import "time"

// All names, texts and numbers of the fourth act of the seventh saga: fourteen pairs of shoes,
// seen from below. The rules are in shoes.go.

const (
	candleBurns = 1  // percent of her HP for every move of hers
	CandleWarm  = 10 // percent harder, below two thirds
	CandleHot   = 20 // percent harder, below a third
	CandleLow   = 9  // percent that she may burn, for the challenge

	lowKey = "candle_not_burnt"

	textTwoHoursLeft   = "The Hour Candle: Two hours left. Please sit up straight."
	textTenMinutesLeft = "The Hour Candle: Ten minutes left, and I must say, I am rather enjoying it."
)

// The skills of the bosses are plain, their rules make the difference.
var hourcandleSkills = []*Skill{
	{ID: "hour_candle_hot_drip", Name: "Hot Drip", Slot: Auto, Color: "#F0C860", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Hot Drip", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "hour_candle_bright_hour", Name: "Bright Hour", Slot: Free, Color: "#F8F0E0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Bright Hour", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	underNapkin = kindOf("supper", "napkin").strong(12)
	underMill   = kindOf("noses", "pepper_mill").strong(12)
)

var shoesAreas = []Area{
	{Set: setByID("underneath"), Also: []func() Trick{newKnot}, Opening: shoesBentDown, After: "bucketchain", Rank: 63,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Quiet Shoes", "The Dancing Shoes"}, Line: "Napkin: On the left it's quiet. On the right somebody taps his foot."},
		Supplies: 9, Stages: 10, Gold: 81, Guests: []EnemyKind{underNapkin, underMill}, Words: []string{
			"The Hour Candle: Fourteen guests are at this table, and I hear sixteen.",
			"Riva: You said that she wouldn't notice us.",
			"Tau: I said that she wouldn't see us. I forgot about my knees.",
			"The Hour Candle: I give every guest one evening, and there is just enough of me for fourteen.",
			"Riva: We only need one minute of it. It's right there, under that chair.",
			"The Hour Candle: If I give you a minute, somebody up there has to go to bed early. Not at my table.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Hour Candle")},
			{"low", hard(counted(lowKey, 1, "Beat the Hour Candle before she burns low"))},
			{"drifted", onlyRoad("Always take the dancing shoes")},
			{"perfects", perfectsInARow(5)},
			{"noheal", winWithHeals(5)},
		}},
}

var shoesNights = map[string][]Night{
	"underneath": {
		{
			Name:     "Somebody dances",
			Foes:     []EnemyKind{kindOf("underneath", "table_leg"), kindOf("underneath", "table_leg"), underNapkin, underMill},
			Champion: kindOf("underneath", "table_leg").as("Most Kicked Leg", 185, "basic_blade", "underneath_shoe", "basic_guard"),
		},
		{
			Name:     "Everybody drops something",
			Foes:     []EnemyKind{kindOf("underneath", "dropped_fork"), underNapkin, kindOf("underneath", "dropped_fork"), kindOf("underneath", "table_leg")},
			Champion: kindOf("underneath", "dropped_fork").as("Cleanest Fork", 160, "basic_jab", "underneath_crumbs", "basic_kick"),
		},
	},
}

// shoesTale holds nothing up.
var shoesTale = Tale{
	{"pick_me_up", "Dropped Fork", "Would somebody pick me up? Everybody else gets picked up.", winFights(15, "underneath"), Reward{Gold: 1200, Supplies: 6},
		[]string{"Dropped Fork: When you win, people look down to see what the noise was. One day they'll see me."},
		[]string{"Dropped Fork: I was up there for one bite. It was cake, and I think she wants me to forget it."}},
}

var shoesSpots = []Spot{
	{Key: "e_and_s", Name: "Letters", From: "bucketchain", At: Point{216, 236}, Hidden: true, Stop: &Stop{
		Before: "underneath", At: Point{216, 232}, Touch: Point{216, 236}, Gold: 150,
		Hint:  "Two letters under the table top",
		Text:  "Somebody has scratched \"E and S\" into the wood, and a very small spoon.",
		Later: "Somebody has added \"and everybody\".", When: since("underneath"),
	}},
	{Key: "underneath", From: "bucketchain", At: Point{144, 212}, Way: []Point{{216, 236}}},
}

var shoesFinds = []Part{
	{Key: "rolling_minute", Area: "underneath", Name: "The rolling minute", Clue: "It smells of soup and candles.",
		Lines: []string{"The Hour Candle: It is only one minute. I will burn a little more slowly, and nobody will notice."}},
}

var (
	shoesArrival = Scene{Key: "fourteen_pairs_of_shoes", Slides: []Slide{
		{Key: "shoes_those_are_mine", Lines: []string{
			"Riva: This is our feast, the one after the Depot.",
			"Tau: I know those shoes over there. They're mine.",
		}},
		{Key: "shoes_too_good_a_time", Lines: []string{
			"Riva: It must have rolled off the table, and nobody noticed.",
			"Tau: They were all having too good a time.",
		}},
	}}
	shoesBentDown = Scene{Key: "somebodys_bent_down", Slides: []Slide{
		{Key: "shoes_somebodys_bent_down", Lines: []string{
			"Dropped Fork: At last. Somebody's bent down.",
			"Tau: Sorry, we're only passing through.",
			"Dropped Fork: I've been lying here for an hour. You're not getting past until somebody picks me up.",
		}},
	}}
	shoesEnding = Scene{Key: "two_pairs_of_eyes", After: "underneath", Slides: []Slide{
		{Key: "shoes_what_hands_do", Button: "Go on", Looks: []Look{{"Plate", "Foundry Mother is hiding her own cake under the table. She must have tasted it."}, {"Hands", "Whenever the Night Mayor nods off, Madame Hush pinches him very gently."}, {"List", "The Baron is writing a list. \"Bread, a seat, a song.\" There are no prices on it."}, {"Chair", "Emil is sitting on the edge, and his feet don't touch the floor."}}},
		{Key: "shoes_he_bends_down", Stands: 2 * time.Second},
		{Key: "shoes_eye_to_eye", Stands: 2 * time.Second},
		{Key: "shoes_it_gets_louder", Lines: []string{
			"Young Tau: Is it still good, later on?",
			"Tau: It gets louder.",
		}},
		{Key: "shoes_from_above", Lines: []string{
			"Riva: Did you find it?",
			"Young Tau: Yes. There's nothing down there, only shoes.",
		}},
		{Key: "shoes_too_much_soup", Lines: []string{"Tau: I remember that. I thought I'd had too much soup."}},
		{Key: "shoes_kneeling_on_my_tail", Lines: []string{
			"Emil: Oh. That's when I sat down with all of you for the first time. I thought I'd made it up.",
			"Riva: You didn't. We were there.",
			"Emil: I remember that somebody was kneeling on my tail. I didn't like to say anything.",
		}},
		{Key: "shoes_all_the_way_back", Stands: 3 * time.Second},
		{Key: "shoes_logbook", Lines: []string{"Fourteen guests, and two more under the table."}},
	}}
	shoesAfter = Scene{Key: "after_not_touched_it", Slides: []Slide{
		{Key: "shoes_not_touched_it", Lines: []string{"The Timekeeper: It is 11:59 again. I have not touched it this time, I give you my word."}},
	}}
)

var (
	shoesEvenings = []lineOfDay{
		{Key: "act53_a_good_party", World: "backstage", Lines: []string{
			"Tau: I've got candle wax on my sleeve.",
			"Riva: Then you were at a good party.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["underneath"] > 0 && !p.beaten("underneath") }},
		{Key: "act53_a_draught_back_then", World: "backstage", Lines: []string{
			"Tau: There was a draught in our old kitchen. I'd forgotten that.",
			"Riva: Sausage hadn't moved in yet.",
		}, When: since("underneath"), Soon: true},
	}
	shoesMornings = []lineOfDay{
		{Key: "morning_leftovers_from_a_feast", World: "backstage", Lines: []string{"Emil: These are leftovers from a feast. I don't know which one, but they're still good."}, When: since("underneath")},
	}
)

// shoesAct is all of it.
var shoesAct = Act{
	Sequel: &Sequel{
		World: "backstage", Area: "underneath", From: "underneath", Scene: shoesArrival,
		Aim: "Find a minute between fourteen pairs of shoes", Home: shoesEnding, Done: "Bring it back to the one who sat down", Gentle: true,
	},
	Areas: shoesAreas,
	Spots: shoesSpots,
	Host:  shoesTale,
	Gems: []Gem{
		{Set: setByID("underneath"), Stone: "Wulfenite", Talk: "It's as thin as a slice of candle.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"underneath": "Dropped Fork: I could help you with that. It's what I do.",
	},
	Rare:   []string{"underneath_feast"},
	Nights: shoesNights,
	Bosses: map[string]Master{
		"underneath": {Moves: hourcandleSkills, Trick: newHourCandle},
	},
	Finds:    shoesFinds,
	Voices:   []string{"Young Tau"},
	Evenings: shoesEvenings,
	Mornings: shoesMornings,
	Gossip: []Hearsay{
		{"underneath", []string{"Trader: What does a candle like that cost? I'd like to sell evenings by the hour."}},
	},
	Last: addition{Scene: shoesAfter, In: shoesEnding.Key, Lead: "This was at the same time, at the top of a tower."},
}
