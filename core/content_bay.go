package core

import (
	"fmt"
	"maps"
	"time"
)

// All names, texts and numbers of the fourth act of the second saga: a town that lost its
// blue and made a color of its own. content.go puts it together with the others.

const (
	PaintWet   = 4 * time.Second
	paintHeals = 8 // a second
	rubHeals   = 8 // the hero, for every move that lands on wet paint

	FlagDown  = 4 * time.Second
	flagHeals = 4   // a second
	flagHits  = 0.8 // times the damage while it is down

	WaveEvery = 6 * time.Second
	waveHeals = 14
	blueHeals = 2 // a second

	lineRises = 2 // trips to the beach until the painter gets higher

	textWatchSleeves = "Painter: I paint myself now, so watch your sleeves."
	textOneLeg       = "Flag Bearer: To this leg, I have stood on it for years."
)

// textSmaller is said each time he shrinks.
var textSmaller = [...]string{"Old Blue: Why does everybody shout?", "Old Blue: I will try to be a smaller sky."}

var painterSkills = []*Skill{
	{ID: "painter_dab", Name: "Dab", Slot: Auto, Color: "#A98BB6", Spark: "#F6F1E4", Stages: []Move{
		{Name: "Dab", Time: 750 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}},
	}},
	{ID: "painter_coat", Name: "Fresh Coat", Slot: Free, Coats: true, Color: "#C9B0D2", Spark: "#E4F0D8", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Fresh Coat", Time: 1800 * time.Millisecond, Big: true, Cast: true, Effects: []Effect{{Do: doGainEnergy, Amount: 1}}},
	}},
	{ID: "painter_bucket", Name: "Bucket", Slot: Free, Color: "#8E7C90", Spark: "#F6F1E4", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Bucket", Time: 1200 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var bearerSkills = []*Skill{
	{ID: "bearer_salute", Name: "Salute", Slot: Auto, Color: "#B7A6B4", Spark: "#FFE2B0", Stages: []Move{
		{Name: "Salute", Time: 800 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "bearer_leg", Name: "One Leg", Slot: Free, Color: "#CDBBC4", Spark: "#FFE2B0", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "One Leg", Time: 1300 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 23}}},
	}},
}

var blueSkills = []*Skill{
	{ID: "blue_wave", Name: "Small Wave", Slot: Auto, Color: "#64B4FC", Spark: "#E4F8FF", Stages: []Move{
		{Name: "Small Wave", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "blue_wide", Name: "Very Wide", Slot: Free, Color: "#2C80EC", Spark: "#E4F8FF", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Very Wide", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 24}}},
	}},
}

// oldBlue is a sky that came home to a town with another one.
var oldBlue = EnemyKind{ID: "old_blue", Name: "Old Blue", HP: 205, Power: 39, Pause: 500 * time.Millisecond, own: blueSkills, sloshes: true}

// raincoat has a helmet that comes from Midnight.
var raincoat = func() EnemyKind {
	k := kindOf("shore", "raincoat")
	k.Skills, k.own = []string{"basic_jab"}, []*Skill{SkillByID("square_hat")}
	return k
}()

func init() {
	for _, all := range [][]*Skill{painterSkills, bearerSkills, blueSkills} {
		for _, s := range all {
			s.link()
		}
	}
	painter, bearer := &setByID("shore").Boss, &setByID("paint").Boss
	painter.paints, painter.Skills, painter.own = true, nil, painterSkills
	bearer.flies, bearer.Skills, bearer.own = true, nil, bearerSkills
	foes := setByID("shore").Enemies
	for i := range foes {
		if foes[i].ID == raincoat.ID {
			foes[i] = raincoat
		}
	}
	maps.Copy(nights, bayNights)
}

func bayForks(easy, hard, line string, before ...int) Forks {
	return Forks{Before: before, Names: [2]string{easy, hard}, Line: line}
}

// bayAreas lead past those who guard the color of the town.
var bayAreas = []Area{
	{Set: setByID("shore"), After: "rounds", Teaches: Regen, Unspoiled: true, Forks: bayForks("Shallow", "Deep", "Emil: Parcels sink, may I suggest the deep end?", 3, 7, 9),
		Supplies: 9, Stages: 10, Gold: 32, Opening: shoreOpening, Guests: []EnemyKind{
			kindOf("basic", "blue_hopper").strong(36), kindOf("storm", "weathercock").strong(36),
		}, Words: []string{
			"The Lighthouse Painter: Mind the ladder. I paint this tower in Almost, my own colour, every spring.",
			"Tau: It's beautiful. We've brought back the real blue.",
			"The Lighthouse Painter: I know. I used to paint the sea, blue on blue, and nobody looked twice.",
			"The Lighthouse Painter: Then the blue was gone, and they all came to me to ask what it had looked like.",
			"The Lighthouse Painter: If the real one's back, nobody needs mine anymore.",
			"Riva: The town can still decide.",
			"The Lighthouse Painter: Not while I can hold a brush.",
		}, Challenges: []Challenge{
			{"boss", Goal{Text: "Beat the Painter", reached: (*Run).won}},
			{"dry", rubPaint(4, "Painter")},
			{"perfects", perfectsInARow(5)},
			{"healthy", winHealthy(70)},
			{"time", hard(winWithin(65 * time.Second))},
		}},
	{Set: setByID("paint"), After: "shore", Quest: "ripples", Forks: bayForks("Dry", "Wet", "Emil: Fresh paint sticks to every parcel.", 3, 7, 8),
		Supplies: 9, Stages: 10, Gold: 33, Opening: paintOpening, Guests: []EnemyKind{
			raincoat.strong(35), kindOf("neon", "patchwork").strong(35), kindOf("basic", "gnome").strong(35),
		}, Words: []string{
			"The Flag Bearer: I drink to my pink feathers. I lost the colour on the same morning as the blue.",
			"Tau: Then be glad, it's back.",
			"The Flag Bearer: When I came to this town, I was as grey as a dishcloth.",
			"The Flag Bearer: Nobody asked me why. They let me hold their flag. If the blue wins, they won't need it.",
			"Riva: Would you give your scarf back, Tau?",
			"Tau: I'd never give that back.",
			"The Flag Bearer: You see? And I won't give up this flag.",
			"The Flag Bearer: But I'll drink to you, if you get it down.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Flag Bearer")},
			{"flag", lowerFlag(3)},
			{"perfects", hard(perfectsInARow(8))},
			{"unhurt", unhurtFight()},
			{"stops", stopBigMoves(3)},
		}},
}

func rubPaint(n int, name string) Goal {
	return Goal{Text: fmt.Sprintf("Hit the wet %s %d times", name, n), reached: func(r *Run) bool { return r.Hero.Deeds.Rubbed >= n }}
}

func lowerFlag(n int) Goal {
	return Goal{Text: "Lower the flag " + times(n, "time"), reached: func(r *Run) bool { return r.Hero.Deeds.Lowered >= n }}
}

func catchWaves(n int, name string) Goal {
	return Goal{Text: "Get " + times(n, "wave") + " from " + name, reached: func(r *Run) bool { return r.Hero.Deeds.Waves >= n }}
}

// twoSkies is fought on the quay, between the sky that was here and the one that is.
var twoSkies = Area{
	Set: &Set{
		ID: "skies", Name: "Two Skies", Place: "Two Skies", Color: "#64B4FC", Spark: "#B8BCAC",
		Boss: oldBlue,
	},
	After: "paint", Quest: "fence", Stages: 1, Gold: 12, Duel: true,
	Won: "The bay is calm", Lost: "Old Blue: I am sorry, I am very wide.",
	Words: []string{
		"Old Blue: Sorry. I was the sky. May I come in?",
		"Riva: They've made themselves a new one.",
		"Old Blue: I can see that. It is very nice. Is it warm? Sorry, I only want to go home.",
		"Tau: You're washing their houses away.",
		"Old Blue: I am? Oh dear. I have been folded up in a box, and I thought, when I get out, I shall stretch.",
		"Old Blue: Sorry, how does one get smaller?",
	},
	Challenges: []Challenge{
		{bossKey, Goal{Text: "Calm Old Blue down", reached: (*Run).won}},
		{"waves", catchWaves(3, "Old Blue")},
		{"noheal", winWithHeals(1)},
		{"healthy", perfectsInARow(4)}, // the key is older than the goal
		{"time", hard(winWithin(23 * time.Second))},
	},
}

// bayNights are what else goes on at the coast.
var bayNights = map[string][]Night{
	"shore": {
		{
			Name:     "Drizzle",
			Foes:     []EnemyKind{kindOf("shore", "drip"), kindOf("shore", "drip"), raincoat, kindOf("storm", "weathercock").strong(36)},
			Champion: kindOf("shore", "drip").as("Bravest Drip", 145, "shore_slap", "shore_tea", "shore_undertow"),
		},
		{
			Name:     "Hopper visit",
			Foes:     []EnemyKind{kindOf("basic", "blue_hopper").strong(36), kindOf("basic", "blue_hopper").strong(36), raincoat, kindOf("shore", "drip")},
			Champion: kindOf("basic", "blue_hopper").strong(36).as("Famous Hopper", 145, "basic_jab", "shore_wall", "basic_heavy"),
		},
	},
	"paint": {
		{
			Name:     "Fresh coat",
			Foes:     []EnemyKind{kindOf("paint", "paint_pot"), kindOf("paint", "paint_pot"), kindOf("basic", "gnome").strong(35), raincoat.strong(35)},
			Champion: kindOf("paint", "paint_pot").as("Fullest Paint Pot", 135, "paint_brush", "paint_tins", "paint_primer"),
		},
		{
			Name:     "Parade",
			Foes:     []EnemyKind{raincoat.strong(35), raincoat.strong(35), kindOf("neon", "patchwork").strong(35), kindOf("basic", "gnome").strong(35)},
			Champion: raincoat.strong(35).as("Parade Raincoat", 135, "basic_jab", "paint_knife", "basic_heavy"),
		},
	},
}

// bayTale is told on the steps of the town.
var bayTale = Tale{
	{"ripples", "Mayor", "Find out whether our waves are still there.", beatFoes(20, "shore"), Reward{Gold: 320, Supplies: 5}, []string{
		"Mayor: Find out whether our waves are still there. We folded them ourselves, one per household.",
		"Mayor: Mine's the third from the left. It isn't very good.",
	}, []string{"Mayor: So all twelve waves are still there. Even mine."}},
	{"fence", "Mayor", "We need the fence done before the paint dries.", collectPoints(90, "paint"), Reward{Gold: 340, Supplies: 5}, []string{"Mayor: We need the fence done before the paint dries. It's taken eleven meetings to agree on a height."}, []string{"Mayor: The paint's still wet, but we voted nine to four that the fence is finished."}},
}

// baySpots lie around the steps, from where every road begins.
var baySpots = []Spot{
	{Key: "quay", Name: "Tiebreaker", At: Point{88, 316}},
	{Key: "townsteps", Name: "Town Steps", At: Point{300, 244}, Way: []Point{{168, 284}, {232, 272}}, Host: true, Lines: []string{"Mayor: Mind the paint, it's always a little wet."}, News: []Hearsay{
		{"shore", []string{"Mayor: We asked around, you have steady hands."}},
		{"paint", []string{"Mayor: The flag waved, so we all waved back."}},
		{"skies", []string{"Mayor: On blue mornings I need a second coffee."}},
		{"closing", []string{"Flag Bearer: To two feathers now, but quietly."}},
	}},
	{Key: "paintline", Name: "Paint line", At: Point{212, 156}, Stop: &Stop{
		Before: "shore", At: Point{132, 168}, Touch: Point{114, 174}, Supplies: 4,
		Hint:  "There is a line on the lighthouse",
		Text:  "The painter got this far today.",
		Later: "Now the line is one step higher.", When: func(p *Profile) bool { return p.Trips["shore"] >= lineRises || p.beaten("shore") },
	}},
	{Key: "shore", At: Point{192, 144}, Way: []Point{{268, 208}, {236, 172}}},
	{Key: "paintshop", Name: "Paint shop", From: "townsteps", At: Point{432, 212}, Stop: &Stop{
		Before: "paint", At: Point{412, 196}, Touch: Point{412, 196}, Gold: 130,
		Hint: "The shop sells one colour",
		Text: "On all forty tins: Almost.",
		More: []string{"On the last tin: Nearly."},
	}},
	{Key: "paint", At: Point{496, 168}, Way: []Point{{368, 224}, {432, 212}}},
	{Key: "beachtowel", Name: "Beach towel", From: "townsteps", At: Point{328, 278}, Stop: &Stop{
		Before: "skies", At: Point{272, 316}, Touch: Point{270, 320}, Supplies: 5,
		Hint:  "Somebody swims very fast",
		Text:  "Swimmer: I looked for blue! I only found wet!",
		Later: "Swimmer: I swam through the new blue! It tickles!", When: since("skies"),
	}},
	{Key: "skies", At: Point{356, 332}, Way: []Point{{344, 300}}},
}

// bayAchievements are the long goals there.
var bayAchievements = []Achievement{
	{Key: "foes", Name: "Colourful Company", Text: "Meet 250 foes in Marrow Bay", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Inside the Lines", Text: "Finish 300 moves perfectly in Marrow Bay", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Almost Lost", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Honorary Citizen", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Full Palette", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Not Almost", Text: "Finish every challenge of this world", count: challengesDone},
}

var bayFinds = []Part{
	{Key: "sketchbook", Area: "shore", Name: "Sketchbook", Clue: "In the sketchbook: I forget a little more each year.",
		Lines: []string{
			"The Lighthouse Painter: Ask the town first, I would say in green.",
			"Tau: Could I look through your sketchbook?",
			"The Lighthouse Painter: The first pages are quite blue. I forgot a little more each year, and they got better.",
		}},
	{Key: "feather", Area: "paint", Name: "Grey feather", Clue: "Flag Bearer: This was pink once.",
		Lines: []string{
			"The Flag Bearer: To the Mayor, whom you should ask nicely.",
			"Riva: You could write a toast down now and then. You must be hoarse.",
			"The Flag Bearer: To throat sweets.",
		}},
}

// The openings say who waits there and what the two want from them.
var (
	shoreOpening = Scene{Key: "drips", Slides: []Slide{
		{Key: "drips", Lines: []string{
			"Drip: Please do not make me fall. I have been hanging here since the second coat.",
			"Tau: We only want to get to the lighthouse.",
			"Drip: Then walk softly. Everything here is still a little wet.",
		}},
	}}
	paintOpening = Scene{Key: "matching", Slides: []Slide{
		{Key: "matching", Lines: []string{
			"Patchwork: I only came for the day, years ago.",
			"Riva: You match the houses.",
			"Patchwork: I do. That's why I never left.",
		}},
	}}
)

var (
	bayArrival = Scene{Key: "bay", Slides: []Slide{
		{Key: "cracks", Lines: []string{
			"Ship: This crate holds the colour blue. It comes through the cracks, so I have closed my eyes at that end.",
			"Ship: This coast lost it in Case 150.",
		}},
		{Key: "papersea", Lines: []string{
			"Tau: They have had no sky since then. And the sea's made of paper.",
			"Riva: This time we ask before we open it.",
			"Tau: Yes. I'll sit on the lid.",
		}},
		{Key: "almost", Lines: []string{
			"Mayor: Welcome. Yes, it was a shock. We woke up one day, and there was nothing up there.",
			"Mayor: We cried for a week. Then everybody brought a pot, and we mixed one, and voted. It's called Almost.",
			"Tau: It's got a bit of green in it.",
			"Mayor: And a bit of soup. We're fond of it.",
		}},
		{Key: "handlid", Lines: []string{
			"Tau: Would you like to have your blue back?",
			"Mayor: It's kind of you to ask. Last time nobody did.",
			"Mayor: I'll have to ask the painter and the flag.",
		}},
		{Key: "guards", Lines: []string{
			"Mayor: They guard our colour, and they'll fight you for it. Please don't take it personally.",
			"Riva: Then let's hear what they say.",
		}},
	}}
	// saidNo comes before the first fight on the quay.
	saidNo = Scene{Key: "saidno", Slides: []Slide{
		{Key: "saidno", Lines: []string{
			"Tau: So, would you like to have it back?",
			"Mayor: We've talked about it all night. There was a show of hands.",
			"Mayor: No, thank you.",
		}},
		{Key: "sitdown", Lines: []string{
			"Tau sits down on the crate.",
			"Tau: Then we'll take it home again.",
			"Riva: You took that no very well.",
		}},
		{Key: "postcap", Lines: []string{
			"Postmaster Snail: Marrow Bay. It says Marrow Bay, so I open it.",
			"Riva: They've just said they don't want it.",
			"Postmaster Snail: The label does not say that.",
			"Emil is gone again.",
		}},
		{Key: "bluerun", Lines: []string{"Mayor: Hold on to your houses, everybody."}},
	}}
	bayEnding = Scene{Key: "twoskies", Slides: []Slide{
		{Key: "bluelook", Lines: []string{"Painter: So that is what you look like. I had you a bit wider."}},
		{Key: "skystroke", Lines: []string{
			"Painter: Mornings can be blue and evenings Almost.",
			"Mayor: All in favour?",
			"Old Blue: Mornings are plenty, thank you, sorry.",
		}},
		{Key: "skystroke", Lines: []string{"Mayor: You won our sky and never looked up.", "Tau: I'm looking now."}},
		{Key: "pinkfeather", Lines: []string{
			"Flag Bearer: To my first pink feather. Please don't stare.",
			"Everybody stares.",
		}},
		{Key: "notepad", Lines: []string{
			"Postmaster Snail: Your refusal has been noted. The parcel was delivered anyway.",
			"Riva: Next time, please listen to the no.",
			"Postmaster Snail: There is no box for a no.",
			"Riva: I know. There ought to be.",
		}},
		{Key: "railblue", Lines: []string{
			"Riva: You asked, and you let them say no.",
			"Tau: And then I just sat there. I didn't know what to do next.",
		}},
		{Key: "railalmost", Lines: []string{"Riva: That's what it feels like, yes."}},
		{Key: "parcelbench", Lines: []string{
			"Your parcel is on the bench between them, still closed.",
			"Tau: Would you like to have it back?",
			"Riva: I don't know yet, can I say that?",
			"Tau: You can say that as long as you like.",
		}},
		{Key: "case150", Lines: []string{"Case 150, one blue.", "Returned, mornings only."}},
	}}
)

// bay is the whole world.
var bay = World{
	ID: "bay", Name: "Marrow Bay", Areas: bayAreas, Finale: twoSkies, Spots: baySpots,
	After: "rounds", Rank: 17, Arrival: bayArrival, Meeting: saidNo, Ending: bayEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: bayTale, Aims: Aims{
		Fly:   "Fly to Marrow Bay",
		Find:  "Ask the town about its blue",
		Fight: "Calm the old blue down",
		Done:  "Two skies share one bay",
	}, Achievements: bayAchievements,
}

// bayEvenings and bayMornings are what is said on board at the coast.
var (
	bayEvenings = []lineOfDay{
		{Key: "act9_nose", World: "bay", Lines: []string{"Riva: You've got a bit of Almost on your nose. It suits you."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("skies") }},
		{Key: "act9_scarf", World: "bay", Lines: []string{
			"Tau: What colour is my scarf in this light?",
			"Riva: It's still red, I checked.",
			"Tau: Do you check often?",
			"Riva: Every evening. The light here can't be trusted.",
		}},
		{Key: "act9_cross", World: "bay", Lines: []string{
			"Emil: They didn't want it, and nobody was cross.",
			"Riva: That happens more often than you'd think.",
			"Emil: Sorry, may I try? I don't want any more soup.",
			"Tau: All right.",
			"Emil: Oh, that's wonderful. May I have some more soup?",
		}, When: since("skies")},
		{Key: "act9_outside", World: "bay", Lines: []string{"Ship: Good evening, it is Almost outside.", "Tau: Then we should go and look."}, When: since("skies")},
	}
	bayMornings = []lineOfDay{
		{Key: "morning_painted", World: "bay", Lines: []string{"Mayor: We painted your breakfast, it's safe."}},
	}
)

// CoastLooks are the pictures that the map of the coast has besides the first one.
const CoastLooks = 5

// Coast says which of them fits: the line on the lighthouse climbs, the painter and the
// flag give in, and in the end mornings are blue and evenings are not.
func (p *Profile) Coast() int {
	switch {
	case p.beaten("skies") && p.Day.Trips == TripsPerDay-1:
		return 5
	case p.beaten("skies"):
		return 4
	case p.beaten("paint"):
		return 3
	case p.beaten("shore"):
		return 2
	case p.Trips["shore"] >= lineRises:
		return 1
	}
	return 0
}
