package core

import (
	"maps"
	"time"
)

// All names, texts and numbers of the seventh act of the second saga: somebody has built a
// house where the view used to be. It takes place on the map of The Rounds, where the
// house was to be seen all the time. Its rule is in house.go, content.go puts it together
// with the others.

const (
	crookedFrom = 6 // the first fight on a floor that leans
	landingAt   = 4 // the fight before which somebody mended the banister

	leanHeavy = 25  // percent more damage of the foe while the house leans towards the heroes
	leanSlow  = 120 // percent of the time that its moves take then
	leanLight = 15  // percent less damage while it leans back
	leanQuick = 80  // percent of the time

	tipsAt     = 160 // so much damage of the heroes makes it fall over
	tiptoeTips = 120 // the same below half of its HP
	catchIn    = 4 * time.Second
	catchHurts = 50 // the house, by the fright
	catchHeals = 3  // the heroes, by a cup of tea
	teaScalds  = 14 // the heroes, if nobody catches it

	textFloorsLean  = "Lodger: Above the third floor, every floor leans."
	textBanister    = "Riva mended a banister that was not broken."
	textWhichWay    = "Riva: They hit harder when it tips our way, and they're faster when it tips back."
	textItFalls     = "Number 44: Oh dear, I am falling, so sorry."
	textOnTiptoe    = "Number 44: Careful, there is tea on the top floor."
	TextFloor       = "Floor %d"
	TextLodger      = "Lodger"
	textOpenWindows = "Open the windows"
)

var guideFloors = guideText{"floors", "Crooked floors", "On a floor that leans towards you, foes hit harder and load slower. Where it leans away, they hit softer and load faster."}

var houseSkills = []*Skill{
	{ID: "house_door", Name: "Front Door", Slot: Auto, Color: "#A07CC4", Spark: "#FFF0D0", Stages: []Move{
		{Name: "Front Door", Time: 850 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "house_tile", Name: "Loose Tile", Slot: Free, Color: "#A07CC4", Spark: "#FFF0D0", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Loose Tile", Time: 1300 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 21}}},
	}},
}

func init() {
	for _, s := range houseSkills {
		s.link()
	}
	house := &setByID("house").Boss
	house.tips, house.Skills, house.own = true, nil, houseSkills
	maps.Copy(nights, houseNights)
}

// The lodgers who used to live elsewhere.
var (
	phantomLodger = kindOf("ritual", "phantom").strong(37)
	cuckooLodger  = kindOf("clockwork", "cuckoo_bird").strong(39)
)

// houseAreas lie in The Rounds, see sequels.
var houseAreas = []Area{
	{Set: setByID("house"), After: "jokes", Rank: 20, Crooked: true, Forks: Forks{Before: []int{2, 6, 8}, Names: [2]string{"Front stairs", "Back stairs"}, Line: "Lodger: There are good biscuits on the back stairs."},
		Supplies: 9, Stages: 10, Gold: 35, Opening: houseArrival, Guests: []EnemyKind{phantomLodger, cuckooLodger}, Words: []string{
			"Number 44: I am told that I stand in the way. Tea?",
			"Tau: Thank you, yes. It's only that the view behind you is coming back.",
			"Number 44: Then I shall be torn down. One hears of such things. More tea?",
			"Tau: I haven't finished this one.",
			"Number 44: I have five floors and nineteen lodgers.",
			"Number 44: One of them is always asleep. I have never once slammed a door at night.",
			"Riva: If you fall, I'll catch you.",
			"Number 44: Nobody catches five floors, my dear. Please go, before I tremble. It is bad for the cups.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Number 44")},
			{"catch", catchHouse(2)},
			{"drifted", onlyRoad("Take only the back stairs")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

func catchHouse(n int) Goal {
	return Goal{Text: "Never spill the tea", reached: func(r *Run) bool {
		return r.won() && r.Hero.Deeds.Caught >= n && r.Hero.Deeds.Spilled == 0
	}}
}

// houseNights are what else goes on there.
var houseNights = map[string][]Night{
	"house": {
		{
			Name:     "Welcome day",
			Foes:     []EnemyKind{kindOf("house", "doormat"), kindOf("house", "doormat"), cuckooLodger, kindOf("house", "sleepwalker")},
			Champion: kindOf("house", "doormat").as("Most Welcome Mat", 130, "house_bell", "house_stand", "house_key"),
		},
		{
			Name:     "Night shift",
			Foes:     []EnemyKind{kindOf("house", "sleepwalker"), kindOf("house", "sleepwalker"), phantomLodger, kindOf("house", "doormat")},
			Champion: kindOf("house", "sleepwalker").as("Deepest Sleeper", 130, "basic_jab", "house_nightcap", "basic_heavy"),
		},
	},
}

// houseTale is what the lodgers ask for as soon as the two have arrived.
var houseTale = Tale{
	{"cups", TextLodger, "A cup for everybody, once the scuffle is over?", beatFoes(28, "house"), Reward{Gold: 400, Supplies: 6}, []string{
		"Lodger: There'll be a bit of a scuffle on the stairs, I expect. There always is, before tea.",
		"Lodger: A cup for everybody, once the scuffle is over? They come out thirsty.",
	}, []string{
		"Lodger: Twenty-eight cups, would you like one too? It's only a little chipped.",
	}},
}

var houseFinds = []Part{
	{Key: "wallpaper", Area: "house", Name: "Wallpaper", Clue: "On the roll: Hills, washable.",
		Lines: []string{
			"Number 44: You caught me.",
			"Riva: You're a bit heavy on the left.",
			"Number 44: That is the piano. Would you stay for tea?",
		}},
}

var (
	houseArrival = Scene{Key: "view", Slides: []Slide{
		{Key: "flatcrate", Lines: []string{
			"Emil: Sorry, I can see right through this crate.",
			"Ship: That is a view. A hill lost it in Case 44.",
			"Riva: How do you pack a view?",
			"Emil: Upright, please.",
		}},
		{Key: "housefog", Lines: []string{
			"Lodger: There was only fog here when they built the house. So nobody noticed that it blocks a view.",
			"Lodger: Look, I even put up wallpaper with hills on it. I always wondered what was out there.",
		}},
		{Key: "stuck", Lines: []string{
			"Tau: The view belongs exactly where the house is.",
			"Riva: And the house has lodgers.",
			"Tau: How many?",
			"Riva: The house is full, by the look of the washing.",
		}},
		{Key: "tiptoe", Lines: []string{
			"Lodger: Shh. It heard you. It's nervous, it's been told that it's in the way. Biscuit?",
			"Riva: Then let's go up and talk to it.",
		}},
	}}
	// houseEnd waits for the boss and for the cups.
	houseEnd = Scene{Key: "view_home", Slides: []Slide{
		{Key: "teatime", Lines: []string{
			"Tau: One of them has to move.",
			"Number 44: I have never moved. Would you like tea?",
			"Riva: That's my fourth cup.",
		}},
		{Key: "windowhop"},
		{Key: "draught", Lines: []string{
			"A curtain moves, and one of the hats is gone.",
			"Riva: It just went through. In at the back, out at the front.",
			"Tau: Then the view can do that as well.",
		}, Button: textOpenWindows},
		{Key: "through"},
		{Key: "viewkitchen", Lines: []string{
			"Lodger: Would you look at that. You can see all of it, even from behind the stove.",
			"Lodger: I'll need less wallpaper now, that suits me.",
		}},
		{Key: "viewkitchen", Lines: []string{
			"Tau: I won this view and never came to see it.",
			"Lodger: Have the good chair, it faces the view. No, no, sit. I've got every morning.",
		}},
		{Key: "snailletter"},
		{Key: "viewboard", Lines: []string{"Riva: Look, they've left all their windows open for us."}},
		{Key: "case44", Lines: []string{"Case 44, one view.", "Returned, now with kitchen."}},
	}}
)

// houseEvenings and houseMornings are what is said on board meanwhile.
var (
	houseEvenings = []lineOfDay{
		{Key: "act12_teapot", World: "rounds", Lines: []string{"Riva: The teapot insisted on coming along."}, When: lostAt("view", "house")},
		{Key: "act12_roof", World: "rounds", Lines: []string{
			"Riva: What could you see from the roof?",
			"Tau: The whole valley. A river, two villages, a lot of washing. And our ship, a long way down.",
			"Tau: The light was on.",
		}, When: since("house")},
		{Key: "act12_cupboard", World: "rounds", Lines: []string{
			"Emil: The house gave me a key to a cupboard.",
			"Riva: That's a very kind cupboard.",
			"Emil: It says I may come whenever I like. And that I don't have to be in it.",
		}, When: since("house")},
	}
	houseMornings = []lineOfDay{
		{Key: "morning_tea", World: "rounds", Lines: []string{"Lodger: Tea's on its way up, mind the steam."}, When: since("house")},
	}
)
