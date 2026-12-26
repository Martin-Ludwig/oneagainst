package core

import (
	"maps"
	"time"
)

// All names, texts and numbers of the sixth act of the second saga: a town that takes every
// joke seriously, because its laugh was lost in a case. content.go puts it together with the
// others, and mood.go has its rules.

const (
	cheersNeeded = 2 // small hits until a foe is glad
	laughNeeds   = 3 // the same for the old laugh
	crossTakes   = 1.2
	gladHeals    = 3 // a second, for both
	gladPays     = 2 // times the gold

	asksEvery    = 6 * time.Second
	asksSooner   = 5 * time.Second // once half of his HP is gone
	asksFirst    = 2 * time.Second // sooner than later, or a quick fight never sees it
	asksFor      = 800 * time.Millisecond
	answerIn     = 1300 * time.Millisecond
	topples      = 22
	silenceHurts = 20

	textMoods      = "Squib: Small hits cheer us up, costly ones annoy us."
	textLastAct    = "Straight Man: Show me, the last act is a pie fight."
	textSoup       = "Straight Man: Why did the soup cross the ring?"
	textFromTheTop = "Straight Man: I will start again from the top."
	textReversed   = "Old Laugh: Ha, wrong place, now it is all reversed."
)

var guideMoods = guideText{"moods", "Moods", "Two basic hits in a row cheer a foe up, and it pays double. A move that costs energy annoys it, and it takes more damage."}

var straightSkills = []*Skill{
	{ID: "straight_line", Name: "Dry Line", Slot: Auto, Color: "#C8CCE8", Spark: "#F4ECFF", Stages: []Move{
		{Name: "Dry Line", Time: 850 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "straight_bow", Name: "Deep Bow", Slot: Free, Color: "#7C84B8", Spark: "#FFF4D0", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Deep Bow", Time: 1200 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 21}}},
	}},
}

var laughSkills = []*Skill{
	{ID: "laugh_ha", Name: "Ha", Slot: Auto, Color: "#C4B0F0", Spark: "#FFF4D0", Stages: []Move{
		{Name: "Ha", Time: 700 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 7}}},
	}},
	{ID: "laugh_old", Name: "Old Punchline", Slot: Free, Color: "#A07CE0", Spark: "#FFF4D0", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Old Punchline", Time: 1300 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

func init() {
	for _, all := range [][]*Skill{straightSkills, laughSkills} {
		for _, s := range all {
			s.link()
		}
	}
	man, laugh := &setByID("fair").Boss, &setByID("jokes").Boss
	man.asks, man.Skills, man.own = true, nil, straightSkills
	laugh.laughs, laugh.Skills, laugh.own = true, nil, laughSkills
	maps.Copy(nights, guffawNights)
}

func guffawForks(easy, hard, line string, before ...int) Forks {
	return Forks{Before: before, Names: [2]string{easy, hard}, Line: line}
}

// The guests from the fair on Long Dusk. They laugh there.
var (
	seriousMonkey = kindOf("illusion", "mirror_monkey").strong(32)
	hatRabbit     = kindOf("illusion", "hat_rabbit").strong(33)
	cardShark     = kindOf("illusion", "card_shark").strong(32)
	ticketMan     = kindOf("illusion", "ticket_man").strong(32)
	squib         = kindOf("fair", "squib")
)

// guffawAreas are the fair on which nobody laughs and the alley where the laugh hides.
var guffawAreas = []Area{
	{Set: setByID("fair"), After: "picnic", Moody: true, Forks: guffawForks("Quiet", "Crowded", "Emil: In a crowd somebody always drops a parcel.", 4, 6, 9),
		Supplies: 9, Stages: 10, Gold: 34, Opening: fairOpening, Guests: []EnemyKind{seriousMonkey, hatRabbit}, Words: []string{
			"The Straight Man: I begin a joke and nobody ends it.",
			"The Straight Man: My partner left, and I need an answer.",
			"Tau: Riva, do you know a good one?",
			"Riva: Only the one about your cooking.",
			"The Straight Man: Answer me, and I tell you where it hides.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Straight Man")},
			{"answer", answerHim(3)},
			{"crowded", onlyRoad("Walk only through the crowd")},
			{"perfects", perfectsInARow(12)},
			{"healthy", winHealthy(60)},
		}},
	{Set: setByID("jokes"), After: "fair", Quest: "pies", Moody: true, Forks: guffawForks("Wide", "Narrow", "Emil: The big parcels got stuck in the narrow lane.", 2, 3, 8),
		Supplies: 9, Stages: 10, Gold: 34, Opening: jokesOpening, Guests: []EnemyKind{squib, cardShark, ticketMan}, Words: []string{
			"The Old Laugh: I am the laugh this town lost.",
			"Tau: Good, the town is waiting for you.",
			"The Old Laugh: They do not get a single joke of mine.",
			"Riva: So you laugh at their hats.",
			"The Old Laugh: I laugh until they laugh along.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Old Laugh")},
			{"moods", merryInARow(4)},
			{"perfects", perfectsInARow(14)},
			{"noheal", winWithoutHealing()},
			{"time", winWithin(70 * time.Second)},
		}},
}

func answerHim(n int) Goal {
	return Goal{"Give the Straight Man " + times(n, "answer"), func(r *Run) bool { return r.Hero.Deeds.Answers >= n }, noStatus}
}

func merryInARow(n int) Goal {
	return Goal{"Beat " + times(n, "cheerful foe") + " in a row", func(r *Run) bool { return r.Hero.Deeds.Merry >= n }, noStatus}
}

// onlyRoad is onlyDrifted where no snow lies.
func onlyRoad(text string) Goal {
	g := onlyDrifted()
	g.Text = text
	return g
}

// guffawNights are what else goes on there.
var guffawNights = map[string][]Night{
	"fair": {
		{
			Name:     "Pie day",
			Foes:     []EnemyKind{kindOf("fair", "custard_pie"), kindOf("fair", "custard_pie"), squib, hatRabbit},
			Champion: kindOf("fair", "custard_pie").as("Highest Pie", 145, "fair_pins", "fair_popcorn", "fair_cannonball"),
		},
		{
			Name:     "Monkey school",
			Foes:     []EnemyKind{seriousMonkey, seriousMonkey, squib, kindOf("fair", "custard_pie")},
			Champion: seriousMonkey.as("Most Serious Monkey", 145, "illusion_shard", "fair_shoes", "basic_heavy"),
		},
	},
	"jokes": {
		{
			Name:     "Beard contest",
			Foes:     []EnemyKind{kindOf("jokes", "old_joke"), kindOf("jokes", "old_joke"), ticketMan, squib},
			Champion: kindOf("jokes", "old_joke").as("Oldest Joke", 135, "jokes_clap", "jokes_beard", "jokes_pun"),
		},
		{
			Name:     "Card evening",
			Foes:     []EnemyKind{cardShark, cardShark, squib, kindOf("jokes", "old_joke")},
			Champion: cardShark.as("Giggling Shark", 145, "basic_jab", "jokes_cushion", "basic_heavy"),
		},
	},
}

// guffawTale is what the town asks for.
var guffawTale = Tale{
	{"pies", "Clown", "Somebody has to test all the pies.", beatFoes(20, "fair"), Reward{Gold: 360, Supplies: 5}, "They all fly well, thank you very much."},
	{"smile", "Straight Man", "Make them happy, I would like to see it.", beatCheerful(10), Reward{Gold: 380, Supplies: 5}, "I nearly smiled, please tell nobody."},
}

// guffawSpots lie between the ticket booth and the alley with the hats.
var guffawSpots = []Spot{
	{Key: "lawn", Name: "Tiebreaker", At: Point{86, 316}},
	{Key: "booth", Name: "Ticket Booth", At: Point{236, 292}, Host: true, Lines: []string{"Clown: Please enjoy yourself, but quietly."}, News: []Hearsay{
		{"fair", "Clown: He told me half a joke, that is a start."},
		{"jokes", "Clown: Please enjoy yourself, and do it loudly."},
	}},
	{Key: "coaster", Name: "Roller coaster", At: Point{212, 232}, Stop: &Stop{
		Before: "fair", At: Point{178, 236}, Touch: Point{162, 234}, Supplies: 4,
		Hint:  "Everybody on it is reading",
		Text:  "On the sign: Please scream indoors.",
		Later: "One of them has turned the page.", When: func(p *Profile) bool { return p.Trips["fair"] >= 3 },
	}},
	{Key: "fair", From: "booth", At: Point{188, 172}, Way: []Point{{212, 232}}},
	{Key: "mirrors", Name: "Mirror tent", At: Point{272, 212}, Stop: &Stop{
		Before: "jokes", At: Point{296, 192}, Touch: Point{300, 190}, Gold: 130,
		Hint: "The mirrors make you very wide",
		Text: "Tau: I look like the Admiral.",
		More: []string{"Riva: You look like his tub."},
	}},
	{Key: "jokes", From: "fair", At: Point{488, 176}, Way: []Point{{272, 212}, {360, 224}, {424, 200}}},
}

// guffawAchievements are the long goals there.
var guffawAchievements = []Achievement{
	{Key: "foes", Name: "Full House", Text: "Meet 250 foes in Guffaw", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Good Timing", Text: "Finish 500 moves perfectly in Guffaw", Need: 500, count: perfectsDone},
	{Key: "narrow", Name: "Not Funny", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Season Ticket", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Whole Repertoire", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Last Laugh", Text: "Finish every challenge of this world", count: challengesDone},
}

var guffawFinds = []Part{
	{Key: "poster", Area: "fair", Name: "Old poster", Clue: "Straight Man: She always had the second half.",
		Speaker: "The Straight Man", Line: "Not funny, but it was an answer."},
	{Key: "laugh", Area: "jokes", Name: "The laugh", Clue: "On its crate: Please keep dry.",
		Speaker: "The Old Laugh", Line: "I think my jokes are too old for them."},
}

// The openings say who waits there and what the two want from them.
var (
	fairOpening = Scene{Key: "never_off", Slides: []Slide{
		{Key: "never_off", Lines: []string{"Squib: I am a firecracker, and I have never gone off.", "Riva: There is no hurry."}},
	}}
	jokesOpening = Scene{Key: "know_this", Slides: []Slide{
		{Key: "know_this", Lines: []string{"Old Joke: Stop me if you know this one.", "Tau: I know this one."}},
	}}
)

var (
	guffawArrival = Scene{Key: "guffaw", Slides: []Slide{
		{Key: "giggle", Lines: []string{"Ship: This crate laughed at my landing.", "Ship: It is the laugh that Guffaw lost in Case 351."}},
		{Key: "straight", Lines: []string{"Tau: Would you like to have your laugh back?", "Clown: Yes, please, we would enjoy that."}},
		{Key: "escapes", Lines: []string{"Tau: This time I asked first.", "Riva: You did, and now it is running away."}},
		{Key: "hatcloud", Lines: []string{"Clown: It is laughing at our hair, not at our jokes.", "Clown: Here every quarrel ends in a pie fight."}},
		{Key: "tent", Lines: []string{"Clown: Ask the Straight Man, he waits for it as well."}},
	}}
	// guffawEnding tells the joke about the king to its end, and the one about the soup never.
	guffawEnding = Scene{Key: "new_laugh", After: "jokes", Slides: []Slide{
		{Key: "waits", Lines: []string{"Tau: What was the best joke back then?", "Old Laugh: Why did the king sit on the clock?"}},
		{Key: "waits", Lines: []string{"Old Laugh: He wanted to be on time."}},
		{Key: "waits", Stands: 2 * time.Second},
		{Key: "bang", Lines: []string{"Squib: Was that me?"}},
		{Key: "everybody", Lines: []string{"Clown: That is not our old laugh.", "Riva: No, this one is new."}},
		{Key: "everybody", Lines: []string{"Clown: You were the champion who never laughed.", "Tau: I should have asked what it was about."}},
		{Key: "firstrow", Lines: []string{"Old Laugh: Then I am free, is this seat taken?"}},
		{Key: "door", Lines: []string{"Straight Man: Why did the soup cross the ring?", "Giggles: I know how that joke ends."}},
		{Key: "case351", Lines: []string{"Case 351, one laugh.", "Returned, slightly used."}},
		{Key: "cork", Lines: []string{"Tau: There is a cork in this wall.", "Riva: I did not want my light to wake you."}},
		{Key: "cork", Lines: []string{"Riva: I told you that I never dared to knock.", "Tau: You could have pulled the cork."}},
	}}
	guffawVisits = []Scene{guffawEnding}
)

// guffaw is the whole world.
var guffaw = World{
	ID: "guffaw", Name: "Guffaw", Areas: guffawAreas, Spots: guffawSpots,
	After: "picnic", Rank: 19, Arrival: guffawArrival,
	Table: "hatchlight", Blanket: halfABlanket, Host: guffawTale, Aims: Aims{
		Fly:  "Fly to Guffaw",
		Find: "Catch the laugh of the town",
		Done: "The town laughs, and it is new",
	}, Achievements: guffawAchievements,
}

// guffawEvenings and guffawMornings are what is said on board meanwhile.
var (
	guffawEvenings = []lineOfDay{
		{Key: "act11_ceiling", World: "guffaw", Lines: []string{"Tau: Why is there pie on the ceiling?", "Riva: They wanted to thank me."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("jokes") }},
		{Key: "act11_soup", World: "guffaw", Lines: []string{"Tau: Why did the soup cross the ring?", "Riva: Because you left the lid off."}, When: since("jokes")},
		{Key: "act11_king", World: "guffaw", Lines: []string{"Emil: I do not understand the joke about the king.", "Riva: Nobody does, that is why it is old."}, When: since("jokes")},
	}
	guffawMornings = []lineOfDay{
		{Key: "morning_pie", World: "guffaw", Lines: []string{"Clown: We threw you breakfast, it is on the hatch."}},
	}
)
