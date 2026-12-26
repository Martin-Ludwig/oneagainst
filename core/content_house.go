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
	catchIn    = 3 * time.Second
	catchHurts = 50 // the house, by the fright
	catchHeals = 3  // the heroes, by a cup of tea
	teaScalds  = 14 // the heroes, if nobody catches it

	textFloorsLean  = "Lodger: From the third floor up, every floor leans."
	textBanister    = "Riva mended a banister that was not broken."
	textWhichWay    = "Riva: Tipped our way they hit hard, tipped back fast."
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
	{Set: setByID("house"), After: "jokes", Rank: 20, Crooked: true, Forks: Forks{Before: []int{2, 6, 8}, Names: [2]string{"Front stairs", "Back stairs"}, Line: "Lodger: Good biscuits, up the back stairs."},
		Supplies: 9, Stages: 10, Gold: 35, Opening: houseArrival, Guests: []EnemyKind{phantomLodger, cuckooLodger}, Words: []string{
			"Number 44: I stand in the way, they say, tea?",
			"Tau: The view behind you is coming back.",
			"Number 44: Then I shall be torn down, more tea?",
			"Riva: If you fall, I'll catch you.",
			"Number 44: Nobody catches five floors, please go.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Number 44")},
			{"catch", catchHouse(2)},
			{"drifted", onlyRoad("Take only the back stairs")},
			{"perfects", perfectsInARow(14)},
			{"healthy", winHealthy(60)},
		}},
}

func catchHouse(n int) Goal {
	return Goal{"Never spill the tea", func(r *Run) bool {
		return r.won() && r.Hero.Deeds.Caught >= n && r.Hero.Deeds.Spilled == 0
	}, noStatus}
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
	{"cups", TextLodger, "A cup for everybody, once the scuffle is over?", beatFoes(28, "house"), Reward{Gold: 400, Supplies: 6}, nil, []string{"Twenty-eight cups, would you like one too?"}},
}

var houseFinds = []Part{
	{Key: "wallpaper", Area: "house", Name: "Wallpaper", Clue: "On the roll: Hills, washable.",
		Lines: []string{"Number 44: You caught me, would you stay for tea?"}},
}

var (
	houseArrival = Scene{Key: "view", Slides: []Slide{
		{Key: "flatcrate", Lines: []string{"Emil: Sorry, I can see right through this crate.", "Ship: That is a view, a hill lost it in Case 44."}},
		{Key: "housefog", Lines: []string{"Lodger: Only fog here back then, good for building.", "Lodger: Have a look at my wallpaper, hills all over."}},
		{Key: "stuck", Lines: []string{"Tau: The view belongs exactly where the house is.", "Riva: And the house has lodgers."}},
		{Key: "tiptoe", Lines: []string{"Lodger: It heard you, it's nervous, biscuit?", "Riva: Then let's go up and talk to it."}},
	}}
	// houseEnd waits for the boss and for the cups.
	houseEnd = Scene{Key: "view_home", Slides: []Slide{
		{Key: "teatime", Lines: []string{"Tau: One of them has to move.", "Number 44: I have never moved, would you like tea?"}},
		{Key: "windowhop"},
		{Key: "draught", Lines: []string{"Riva: It just went through.", "Tau: Then the view can do that as well."}, Button: textOpenWindows},
		{Key: "through"},
		{Key: "viewkitchen", Lines: []string{"Lodger: Smaller wallpaper, that'll do me nicely."}},
		{Key: "viewkitchen", Lines: []string{"Tau: I won this view and never came to see it.", "Lodger: Have the good chair, it faces the view."}},
		{Key: "snailletter"},
		{Key: "viewboard", Lines: []string{"Riva: So people really do leave windows open."}},
		{Key: "case44", Lines: []string{"Case 44, one view.", "Returned, now with kitchen."}},
	}}
)

// houseEvenings and houseMornings are what is said on board meanwhile.
var (
	houseEvenings = []lineOfDay{
		{Key: "act12_teapot", World: "rounds", Lines: []string{"Riva: The teapot insisted on coming along."}, When: lostAt("view", "house")},
		{Key: "act12_roof", World: "rounds", Lines: []string{"Riva: What could you see from the roof?", "Tau: Our ship, and the light was on."}, When: since("house")},
		{Key: "act12_cupboard", World: "rounds", Lines: []string{"Emil: The house gave me a key to a cupboard.", "Riva: That's a very kind cupboard."}, When: since("house")},
	}
	houseMornings = []lineOfDay{
		{Key: "morning_tea", World: "rounds", Lines: []string{"Lodger: Tea's on its way up, mind the steam."}, When: since("house")},
	}
)
