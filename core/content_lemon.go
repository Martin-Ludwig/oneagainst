package core

import "time"

// All names, texts and numbers of the fourth act of the eighth saga: a break on purpose, and
// a spoonful of lemon. The rules are in calm.go.

const (
	calmWider  = 50 // percent, the golden part of the bar
	calmMore   = 3  // damage for a hit there
	hastySlows = 20 // percent, the next skill after a press far too early

	freezeEvery = 7 * time.Second // Brain Freeze hits rarely and hard
	freezeShows = 1250 * time.Millisecond
	ThawsOpen   = 2 * time.Second

	patienceKey = "never_too_early"
	calmSeen    = "calm_seen"

	textTookMyTime          = "Riva: There. I took my time, and it worked."
	textFingersAreCold      = "Tau: Now my fingers are cold as well."
	textDoingSoWell         = "Brain Freeze: You're doing so well. Don't stop to be proud of it."
	textCouldNotPutItBetter = "Aunt Winter: I could not have put it better."
)

var guideCalm = guideText{"calm", "The calm spot", "The golden part of your bar is much wider here. Pressing the clock far too early slows your next skill down."}

// The skills of the bosses are plain, their rules make the difference.
var brainfreezeSkills = []*Skill{
	{ID: "brain_freeze_tingle", Name: "Tingle", Slot: Auto, Color: "#A8D8F0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Tingle", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "brain_freeze_right_behind_eyes", Name: "Right Behind Eyes", Slot: Free, Color: "#F0F8D0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Right Behind Eyes", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	iceDraught = kindOf("corridor", "draught").strong(11)
	iceFisher  = kindOf("frost", "ice_fisher").strong(11)
)

var lemonAreas = []Area{
	{Set: setByID("icebox"), Trick: newCalmSpot, Also: []func() Trick{newKnot}, Opening: lemonListen, After: "catchoftheday", Rank: 71,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Slippery Left", "The Slippery Right"}, Line: "Cold Spoon: Both ways are slippery. Just don't lick the wall."},
		Supplies: 9, Stages: 10, Gold: 93, Guests: []EnemyKind{iceDraught, iceFisher}, Words: []string{
			"Brain Freeze: I'm sitting right behind your eyes, and I'm staying there until you've learned to eat.",
			"Tau: I know how to eat. I do it all the time.",
			"Brain Freeze: You just swallow, love. You didn't even notice that it was lemon.",
			"Tau: It was lemon?",
			"Riva: He's got a point.",
			"Brain Freeze: So we'll practise. Hit me when you're ready, and not before.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Brain Freeze")},
			{"calm", counted(patienceKey, 15, "Win 15 fights without pressing the clock too early")},
			{"drifted", onlyRoad("Always take the slippery right")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var lemonNights = map[string][]Night{
	"icebox": {
		{
			Name:     "Shut the door behind you",
			Foes:     []EnemyKind{kindOf("icebox", "small_cube"), iceDraught, kindOf("icebox", "small_cube"), kindOf("icebox", "cold_spoon")},
			Champion: kindOf("icebox", "small_cube").as("Chilliest Cube", 175, "basic_blade", "icebox_cube", "basic_guard"),
		},
		{
			Name:     "Nice and slowly",
			Foes:     []EnemyKind{kindOf("icebox", "cold_spoon"), iceFisher, kindOf("icebox", "cold_spoon"), kindOf("icebox", "small_cube")},
			Champion: kindOf("icebox", "cold_spoon").as("Stickiest Spoon", 170, "basic_jab", "icebox_spoonful", "basic_heavy"),
		},
	},
}

// lemonTale holds nothing up.
var lemonTale = Tale{
	{"no_hurry_at_all", "Cold Spoon", "Could you have a word with ten of them? There's no hurry at all.", beatFoes(10, "icebox"), Reward{Gold: 1360, Supplies: 6},
		[]string{"Cold Spoon: They keep slamming the door, and then I start to shiver, and then I rattle."},
		[]string{"Cold Spoon: It's so peaceful now. I stuck to somebody's nose, but only for a second."}},
}

var lemonSpots = []Spot{
	{Key: "handle_on_the_inside", Name: "Door", From: "catchoftheday", At: Point{216, 236}, Hidden: true, Stop: &Stop{
		Before: "icebox", At: Point{216, 236}, Touch: Point{224, 244}, Gold: 150,
		Hint: "A door with a handle on the inside",
		Text: "It opens without a sound.",
	}},
	{Key: "icebox", From: "catchoftheday", At: Point{144, 212}, Way: []Point{{216, 236}}},
}

var lemonFinds = []Part{
	{Key: "blank_place_card", Area: "icebox", Name: "Blank place card", Clue: "Miss Thyme left it here. There is no name on it.",
		Lines: []string{"Brain Freeze: Small bites, love. You won't see me again."}},
}

var (
	lemonArrival = Scene{Key: "may_not_hurry", Slides: []Slide{
		{Key: "lemon_may_not_hurry", Lines: []string{"Aunt Winter: You may stay as long as you like, but you may not hurry."}},
		{Key: "lemon_i_can_taste_it", Lines: []string{
			"Riva: I can taste it. It's cold, and it's lemon.",
			"Aunt Winter: That is all it ever wanted to be, dear.",
		}},
		{Key: "lemon_all_at_once", Lines: []string{"Tau: It was very g"}},
		{Key: "lemon_much_too_fast", Lines: []string{
			"Brain Freeze: That was much too fast.",
			"Riva: I told you to eat slowly.",
			"Tau: Who eats sorbet slowly?",
		}},
		{Key: "lemon_the_open_icebox", Button: "Follow him", Lines: []string{"Brain Freeze: Come along. One step at a time, please."}},
	}}
	lemonListen = Scene{Key: "could_you_listen", Slides: []Slide{
		{Key: "lemon_could_you_listen", Lines: []string{
			"Small Cube: Could you listen to me for a moment?",
			"Riva: Of course.",
			"Small Cube: That's so nice of you. Oh no, now I'm melting.",
		}},
	}}
	lemonEnding = Scene{Key: "it_took_all_day", After: "icebox", Slides: []Slide{
		{Key: "lemon_three_spoons", Button: "Taste"},
		{Key: "lemon_not_on_her_list", Lines: []string{
			"Tau: Why didn't Miss Thyme take yours? It's the best one I've ever had.",
			"Aunt Winter: She wanted to. I told her that she could eat it here, sitting down, like everybody else.",
			"Riva: And then?",
			"Aunt Winter: She said that sitting down was not on her list.",
		}},
		{Key: "lemon_i_hold_it_open", Lines: []string{"Aunt Winter: Do come again. You see, I hold it open now. I have been practising."}},
		{Key: "lemon_logbook", Lines: []string{"Nothing much happened, and it took all day."}},
		{Key: "lemon_the_fourth_course", Stands: 2 * time.Second},
	}}
	lemonAfter = Scene{Key: "after_tastes_of_tin", Slides: []Slide{
		{Key: "lemon_tastes_of_tin", Lines: []string{"Wim: That's strange. The cheese tastes of tin. In every single one."}},
	}}
)

var (
	lemonEvenings = []lineOfDay{
		{Key: "act61_over_it_not_in_it", World: "sevencourses", Lines: []string{
			"Tau: My nose is still cold.",
			"Riva: Hold it over the pot. Over it, Tau, not in it.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["icebox"] > 0 && !p.beaten("icebox") }},
		{Key: "act61_he_is_practising", World: "sevencourses", Lines: []string{
			"Riva: You've had that spoonful in your mouth for quite a while.",
			"Tau: Mm-hm.",
			"Emil: He's practising. Don't rush him.",
		}, When: since("icebox"), Soon: true},
	}
	lemonMornings = []lineOfDay{
		{Key: "morning_you_will_sit_down", World: "sevencourses", Lines: []string{"Aunt Winter: This is for the road. But you will sit down when you eat it, will you not, dear?"}, When: since("icebox")},
	}
)

// lemonAct is all of it.
var lemonAct = Act{
	Sequel: &Sequel{
		World: "sevencourses", Area: "icebox", From: "icebox", Scene: lemonArrival,
		Aim: "Take your time", Home: lemonEnding, Done: "You are rested", Gentle: true,
	},
	Areas: lemonAreas,
	Spots: lemonSpots,
	Host:  lemonTale,
	Gems: []Gem{
		{Set: setByID("icebox"), Stone: "Cryolite", Talk: "In water you can't see it any more.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
	},
	Tins: map[string]string{
		"icebox": "Aunt Winter: You will chew that one, please. I am watching.",
	},
	Rare:   []string{"icebox_lemon"},
	Nights: lemonNights,
	Bosses: map[string]Master{
		"icebox": {Moves: brainfreezeSkills, Trick: newBrainFreeze},
	},
	Finds:    lemonFinds,
	Voices:   []string{"Brain Freeze"},
	Evenings: lemonEvenings,
	Mornings: lemonMornings,
	Gossip: []Hearsay{
		{"icebox", []string{"Smith: The baby had her first ice cream today. She looked at me as if I'd hidden it from her."}},
	},
	Last: addition{Scene: lemonAfter, In: lemonEnding.Key, Lead: "This was that evening, on a hillside."},
	Guide: []lesser{
		{guideCalm, calmSeen, "follow"},
	},
}
