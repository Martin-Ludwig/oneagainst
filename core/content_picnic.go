package core

import (
	"fmt"
	"maps"
	"time"
)

// All names, texts and numbers of the fifth act of the second saga: an old king goes home,
// and somebody else lives there now. It takes place on the map of The Rounds. With it comes
// the first tier of the equipment, see tier.go. content.go puts it together with the others.

const (
	halfwayUp = 1. / 3 // where the bar begins once he has less than half of his HP

	textWholeBasket = "King Ant: Now we and the crumbs will lift the basket."

	starCrumbsGift = 20 // from the king, for one piece
	bossesBetween  = 3  // others that have to be beaten until a boss has found another one
	CrumbPrice     = 1000
	crumbsANight   = 3 // that the ants sell
	tierStep       = 4 // points for every tier

	TextRaise       = "Raise"
	TextStarCrumb   = "Star Crumb"
	TextCrumbFound  = "%d Star Crumb"
	TextAnts        = "Ants"
	TextForSale     = "1 Star Crumb"
	textThreeANight = "Three a night"
	textNeedCrumbs  = "You need %d Star Crumbs"
	textFirstCrumbs = TextSmith + ": Strong foes collect Star Crumbs to show off."
	TextSixtyOfUs   = "Crumb Guard: It took sixty of us to carry this one star crumb."
)

// dropHurts is what each load does to him when it comes down.
var dropHurts = [...]int{Biscuit: 6, JamJar: 18, Basket: 38}

// tiers are what the smith can raise a piece to, one after the other. Every piece begins
// with the first one.
var tiers = []Tier{
	{Name: "Basic"},
	{Name: "Common", Price: Improvement{Gold: 5000, Scrap: 8, Crumbs: starCrumbsGift}, Talks: [len(Pieces)]string{
		"It hums now, because there's a star in it.",
		"With these gloves you could carry my anvil.",
		"I had to use a tiny hammer for that one.",
		"Baby bit the armor and didn't leave a mark.",
		"These shoes are so fast now, I had to catch them twice.",
	}},
}

var guideRarity = guideText{"rarity", "Rarity", "The smith raises a piece for 20 Star Crumbs, and bosses with a bright crumb on the map have one."}

var kingAntSkills = []*Skill{
	jab("ant_crumb", "Crumb", "#F0C870", "#FFF4D0", 750, 8),
	{ID: "ant_lift", Name: "Lift", Slot: Free, Loose: true, Color: "#E0A860", Spark: "#FFF4D0", Cooldown: 5 * time.Second, Stages: []Move{
		{Name: "Lift", Time: 4500 * time.Millisecond, Energy: -1, Big: true, Effects: []Effect{{Do: doDamage, Amount: 34}}},
	}},
}

func init() {
	for _, s := range kingAntSkills {
		s.link()
	}
	king := &setByID("picnic").Boss
	king.lifts, king.Skills, king.own = true, nil, kingAntSkills
	maps.Copy(nights, picnicNights)
}

// picnicAreas lie in The Rounds, see sequels.
var picnicAreas = []Area{
	{Set: setByID("picnic"), After: "skies", Rank: 18, Forks: Forks{Before: []int{4, 7, 9}, Names: [2]string{"Short grass", "Tall grass"}, Line: "Emil: Half the post is in the tall grass, sorry."},
		Supplies: 9, Stages: 10, Gold: 33, Opening: picnicArrival, Guests: []EnemyKind{
			kindOf("basic", "gnome").strong(41), kindOf("basic", "hopper").strong(43),
		}, Words: []string{
			"King Ant: We are six hundred, and I speak for all. This blanket is ours, and so are the crumbs.",
			"Tau: But it belonged to this old king before.",
			"King Ant: He went away. When we moved in, there was only a cheese rind on it.",
			"King Ant: Since then we've built a roof and a road to the jam, and we've had nine weddings here.",
			"Old king: I didn't leave, I was... taken off it.",
			"Riva: On our ship we all share one pot. So you can share a blanket, too.",
			"King Ant: How big is the pot?",
			"Riva: It's too small, but we manage.",
			"King Ant: We'll think about it. But to get the blanket back, you have to beat us and the crumbs.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("King Ant")},
			{"heavy", dropBasket()},
			{"drifted", onlyTall()},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

func dropBasket() Goal {
	return Goal{Text: "Drop the basket on King Ant", reached: func(r *Run) bool { return r.Hero.Deeds.Baskets > 0 }}
}

// onlyTall is onlyDrifted without snow.
func onlyTall() Goal {
	g := onlyDrifted()
	g.Text = "Walk only through tall grass"
	return g
}

// picnicNights are what else goes on there.
var picnicNights = map[string][]Night{
	"picnic": {
		{
			Name:     "Crumb convoy",
			Foes:     []EnemyKind{kindOf("picnic", "crumb_guard"), kindOf("picnic", "crumb_guard"), kindOf("picnic", "sugar_porter"), kindOf("basic", "hopper").strong(43)},
			Champion: kindOf("picnic", "crumb_guard").as("Heaviest Crumb", 155, "picnic_throw", "picnic_crown", "basic_heavy"),
		},
		{
			Name:     "Nobody looks",
			Foes:     []EnemyKind{kindOf("basic", "gnome").strong(41), kindOf("basic", "gnome").strong(41), kindOf("basic", "hopper").strong(43), kindOf("picnic", "crumb_guard")},
			Champion: kindOf("basic", "gnome").strong(41).as("Boldest Gnome", 145, "basic_jab", "picnic_sandwich", "basic_heavy"),
		},
	},
}

// sequels are the acts that lead back to a world, in the order of the story.
var sequels = []Sequel{
	{World: "rounds", Area: "picnic", From: "quay", Scene: picnicArrival, Aim: "Bring a king home", Left: "Help the last ants move", Done: "Both kings have a seat"},
	{World: "rounds", Area: "house", From: "house", Scene: houseArrival, Aim: "Bring back a view", Wish: "Serve tea on every floor", Home: houseEnd, Done: "The house has a view"},
	{World: "low", Area: "shelf", From: "lowshore", Scene: shelfArrival, Aim: "Follow the lantern out to sea", Search: "Find the boat", Found: "Bring Riva home for breakfast", Home: shelfHome, Gentle: true, Done: "Everybody is up for breakfast"},
}

// picnicTale is what the new neighbour of the old king asks for in the end.
var picnicTale = Tale{
	{"halfhill", "King Ant", "Fourteen of us still camp on the king's half.", beatFoes(14, "picnic"), Reward{Gold: 360, Supplies: 5}, []string{
		"King Ant: Fourteen of us still camp on the king's half. We sent them a letter, and they ate it.",
		"King Ant: Go and tell them to move. And bend down when you do it.",
	}, []string{"King Ant: Now we've all moved over, and the jam too. We did it in one night."}},
}

var picnicFinds = []Part{
	{Key: "papercrown", Area: "picnic", Name: "Paper crown", Clue: "On the inside: One size fits all kings.",
		Lines: []string{
			"King Ant: Good. Now we and the crumbs read his label.",
			"Tau: Is it hard to read?",
			"King Ant: Yes, because one letter is as long as our main street.",
		}},
}

var (
	picnicArrival = Scene{Key: "hill", Slides: []Slide{
		{Key: "kingwaits", Lines: []string{
			"Ship: He lost his kingdom in Case 88. He forgot his own name along with it.",
			"Riva: How long has he been sitting in our kitchen?",
			"Ship: Since breakfast. He has knighted the kettle.",
		}},
		{Key: "kingbench", Lines: []string{
			"Tau: Would you like to go home?",
			"Old king: Very much, if I knew where that...",
			"Tau: What do you remember?",
			"Old king: I remember the sun. And something sticky.",
		}},
		{Key: "kinglabel", Lines: []string{
			"Emil: Sorry, his kingdom's on shelf 88. It looks quite small, but that's only because it's folded.",
			"Emil: The label on it says: King, name to follow.",
		}},
		{Key: "kingstain", Lines: []string{
			"Old king: I remember this stain. It happened on a Sunday.",
			"Riva: Your kingdom's a picnic blanket.",
			"Old king: It's a very good... yes. Yes, it is.",
		}},
		{Key: "anttown", Lines: []string{
			"Tau: But other people live on it now. They've built a town, with a bridge made out of a spoon.",
			"Riva: Then we have to ask them first.",
		}},
		{Key: "antgate", Lines: []string{
			"Crumb Guard: Halt, down there. No, up there. To see our king, you have to wrestle us.",
			"Tau: How many of you are there?",
			"Crumb Guard: Six hundred. We take turns.",
		}},
	}}
	// picnicHome ends with the first Star Crumbs, and the smith knows what to do with them.
	picnicHome = Scene{Key: "hill_home", After: "picnic", Slides: []Slide{
		{Key: "twokings", Lines: []string{
			"Old king: The label doesn't have my name. It only says it comes later.",
			"King Ant: No, no. We walked along every letter, twice. It says your name is To Follow.",
		}},
		{Key: "kingrises", Lines: []string{
			"Old king: Tofollow. But that is... that is me.",
			"Tau: It was on the label the whole time.",
			"Old king: My mother used to call it across the garden. Tofollow, your soup is ready.",
		}},
		{Key: "kinglabel", Lines: []string{
			"Emil: I read it every day, on every round. I'm so sorry.",
			"King Tofollow: You read it out to me, my boy. That was very... kind.",
		}},
		{Key: "twohalves", Lines: []string{"King Ant: Then we'll take the crumbs.", "King Tofollow: And I'll have the... oh, the view."}},
		{Key: "clothfold", Lines: []string{
			"Who gets the fold in the middle? The tall king and the strong ants have a tug of war over it.",
			"They only stop when Emil brings cake.",
		}},
		{Key: "stargift", Lines: []string{
			"King Ant: This crumb fell off a star. We tried to eat it for nine days, but we couldn't.",
			"King Ant: So take it to your smith, crumbs and all.",
		}},
		{Key: "staranvil", Lines: []string{fmt.Sprintf("%d Star Crumbs are enough to raise one piece.", starCrumbsGift)}},
		{Key: "case88", Lines: []string{"King, name To Follow."}},
		{Key: "longarm", Lines: []string{
			"Riva: How long is your arm?",
			"Tau: Long enough for the bread.",
			"Riva: And for the jam?",
			"Tau: If you lean a bit.",
		}},
	}}
	picnicVisits = []Scene{picnicHome}
)

// picnicEvenings and picnicMornings are what is said on board meanwhile.
var (
	picnicEvenings = []lineOfDay{
		{Key: "act10_soup", World: "rounds", Lines: []string{
			"Tau: There's an ant in the soup.",
			"Riva: She says it's her soup.",
			"Tau: Then I'm sorry to disturb.",
		}, When: lostAt("hill", "picnic")},
		{Key: "act10_bowed", World: "rounds", Lines: []string{"Tau: I bowed to two kings today.", "Riva: One of them was in your shoe."}, When: since("picnic")},
		{Key: "act10_labels", World: "rounds", Lines: []string{
			"Emil: What if the other labels are names too?",
			"Tau: What do the others say?",
			"Emil: Fragile. This Way Up. Best Before.",
			"Ship: Then we have a lot of reading to do.",
		}, When: since("picnic")},
	}
	picnicMornings = []lineOfDay{
		{Key: "morning_crumb", World: "rounds", Lines: []string{"King Ant: We and the crumbs brought you one very large crumb."}, When: since("picnic")},
	}
)
