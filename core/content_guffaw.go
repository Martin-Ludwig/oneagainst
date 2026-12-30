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
	answerIn     = 2200 * time.Millisecond
	topples      = 22
	silenceHurts = 20

	textMoods      = "Squib: Small hits cheer us up, costly ones annoy us."
	textLastAct    = "Straight Man: Show me that you can fight with pies."
	textSoup       = "Straight Man: Why did the soup cross the ring?"
	textFromTheTop = "Straight Man: I will start again from the top."
	textReversed   = "Old Laugh: Ha, that was the wrong place to laugh. Now it's all the other way round."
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
			"The Straight Man: I begin a joke, and nobody...",
			"Tau: Nobody what?",
			"The Straight Man: Ends it. I'd say why did the, and she'd say because. Every evening, two shows on...",
			"Tau: On Sundays?",
			"The Straight Man: See, you can do it. She left with the laugh. There was nothing here for her to...",
			"Riva: We're looking for that laugh. It came this way.",
			"The Straight Man: I saw it. But I've had half a joke in me for years, and you'll have to end it before I...",
			"Tau: Riva, do you know a good one?",
			"Riva: Only the one about your cooking.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Straight Man")},
			{"answer", answerHim(3)},
			{"crowded", onlyRoad("Walk only through the crowd")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("jokes"), After: "fair", Quest: "pies", Moody: true, Forks: guffawForks("Wide", "Narrow", "Emil: The big parcels got stuck in the narrow lane.", 2, 3, 8),
		Supplies: 9, Stages: 10, Gold: 34, Opening: jokesOpening, Guests: []EnemyKind{squib, cardShark, ticketMan}, Words: []string{
			"The Old Laugh: In my day I was this town's laugh. I filled that tent.",
			"The Old Laugh: They held on to each other so as not to fall off the benches.",
			"Tau: Good, they're all waiting for you.",
			"The Old Laugh: Are they? I tried the joke about the king and the clock, and the one about the wet trousers.",
			"The Old Laugh: They don't get a single one of my jokes.",
			"Riva: So you laugh at their hats instead.",
			"The Old Laugh: Well, one of us ought to be laughing. I'm a laugh, girl. If I stop, what am I?",
			"Tau: They'd like to laugh with you. It isn't the same as being laughed at.",
			"The Old Laugh: Then I'll go on laughing until they laugh along.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Old Laugh")},
			{"moods", merryInARow(4)},
			{"perfects", perfectsInARow(5)},
			{"noheal", winWithHeals(4)},
			{"time", hard(winWithin(60 * time.Second))},
		}},
}

func answerHim(n int) Goal {
	return Goal{Text: "Give the Straight Man " + times(n, "answer"), reached: func(r *Run) bool { return r.Hero.Deeds.Answers >= n }}
}

func merryInARow(n int) Goal {
	return Goal{Text: "Beat " + times(n, "cheerful foe") + " in a row", reached: func(r *Run) bool { return r.Hero.Deeds.Merry >= n }}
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
	{"pies", "Clown", "Sorry, could you test all the pies, please?", beatFoes(20, "fair"), Reward{Gold: 360, Supplies: 5}, []string{
		"Clown: Sorry, could you test all the pies, please? They should fly straight and land softly.",
		"Clown: We used to test them on each other, and it made people sad.",
	}, []string{"Clown: They all fly beautifully, thank you, sorry. You've got a bit there. And there."}},
	{"smile", "Straight Man", "If you could make them happy, I might...", beatCheerful(10), Reward{Gold: 380, Supplies: 5}, []string{
		"Straight Man: If you could make them happy, I might...",
		"Straight Man: I won't promise anything. It's been years, and the corners are...",
	}, []string{"Straight Man: I nearly smiled, so please don't..."}},
}

// guffawSpots lie between the ticket booth and the alley with the hats.
var guffawSpots = []Spot{
	{Key: "lawn", Name: "Tiebreaker", At: Point{86, 316}},
	{Key: "booth", Name: "Ticket Booth", At: Point{236, 292}, Host: true, Lines: []string{"Clown: Please enjoy yourself quietly."}, News: []Hearsay{
		{"fair", []string{"Clown: He told me half a joke, that's a start."}},
		{"jokes", []string{"Clown: Please enjoy yourself as loudly as you can."}},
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
	{Key: "perfects", Name: "Good Timing", Text: "Finish 300 moves perfectly in Guffaw", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Not Funny", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Season Ticket", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Whole Repertoire", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Last Laugh", Text: "Finish every challenge of this world", count: challengesDone},
}

var guffawFinds = []Part{
	{Key: "poster", Area: "fair", Name: "Old poster", Clue: "Straight Man: She always told the second half.",
		Lines: []string{
			"The Straight Man: It wasn't funny, but at last it had an...",
			"Tau: End?",
			"The Straight Man: Thank you.",
		}},
	{Key: "laugh", Area: "jokes", Name: "The laugh", Clue: "On its crate: Please keep dry.",
		Lines: []string{
			"The Old Laugh: In my day they knew all my jokes.",
			"Tau: Tell me one. I'm a very good listener.",
			"The Old Laugh: So is a chair, lad. I want somebody who laughs.",
		}},
}

// The openings say who waits there and what the two want from them.
var (
	fairOpening = Scene{Key: "never_off", Slides: []Slide{
		{Key: "never_off", Lines: []string{
			"Squib: I'm a firecracker that never went off.",
			"Riva: There's no hurry.",
			"Squib: That's what they said last year.",
		}},
	}}
	jokesOpening = Scene{Key: "know_this", Slides: []Slide{
		{Key: "know_this", Lines: []string{
			"Old Joke: Stop me if you know this one.",
			"Tau: I know this one.",
			"Old Joke: Nobody's ever stopped me before.",
		}},
	}}
)

var (
	guffawArrival = Scene{Key: "guffaw", Slides: []Slide{
		{Key: "giggle", Lines: []string{
			"Ship: This crate laughed at my landing.",
			"Tau: It was a bit bumpy.",
			"Ship: It is the laugh that Guffaw lost in Case 351. I would like to return it soon.",
		}},
		{Key: "straight", Lines: []string{
			"Tau: Would you like to have your laugh back?",
			"Clown: Yes, please, we would enjoy that.",
			"Riva: Can't you tell by looking at us?",
			"Clown: This is my enjoying face.",
		}},
		{Key: "escapes", Lines: []string{
			"Tau: This time I asked first.",
			"Riva: You did, and now it's running away.",
			"Tau: Is that my fault as well?",
			"Riva: No. That one's on the hinges.",
		}},
		{Key: "hatcloud", Lines: []string{
			"Clown: Oh dear. It's laughing at our hair, not at our jokes.",
			"Clown: Sorry in advance. Every quarrel ends in a pie fight here, and nobody's found one funny since the case.",
		}},
		{Key: "tent", Lines: []string{"Clown: Please ask the Straight Man, he misses it too. He had half of the best act in town."}},
	}}
	// guffawEnding tells the joke about the king to its end, and the one about the soup never.
	guffawEnding = Scene{Key: "new_laugh", After: "jokes", Slides: []Slide{
		{Key: "waits", Lines: []string{
			"Tau: What was the best joke back then?",
			"Old Laugh: Why did the king sit on the clock?",
			"Tau: I don't know.",
		}},
		{Key: "waits", Lines: []string{
			"Old Laugh: He wanted to be on time.",
			"Nobody laughs. A chair creaks.",
		}},
		{Key: "waits", Stands: 2 * time.Second},
		{Key: "bang", Lines: []string{
			"Bang.",
			"Squib: Was that me?",
		}},
		{Key: "everybody", Lines: []string{
			"Everybody is laughing, and the Clown has to sit down.",
			"Clown: That's not our old laugh.",
			"Riva: No, this one's new.",
		}},
		{Key: "everybody", Lines: []string{
			"Clown: You were the champion who never laughed. We'd tried so hard, that day.",
			"Tau: I thought I had to be serious. I should have asked what it was about.",
		}},
		{Key: "firstrow", Lines: []string{"Old Laugh: Then I am free. Is that seat taken?"}},
		{Key: "door", Lines: []string{
			"Straight Man: Why did the soup cross the ring?",
			"Giggles: I know how that joke ends.",
			"Straight Man: You always...",
			"Giggles: I always did.",
		}},
		{Key: "case351", Lines: []string{"Case 351, one laugh.", "Returned, slightly used."}},
		{Key: "cork", Lines: []string{
			"Tau: There's a cork in this wall. In my half of it.",
			"Riva: That was me. I didn't want my light to wake you.",
		}},
		{Key: "cork", Lines: []string{
			"Riva: I told you I never dared to knock.",
			"Tau: You could've pulled the cork.",
			"Riva: I did, once. You were singing.",
		}},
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
		Done: "The town has a new laugh",
	}, Achievements: guffawAchievements,
}

// guffawEvenings and guffawMornings are what is said on board meanwhile.
var (
	guffawEvenings = []lineOfDay{
		{Key: "act11_ceiling", World: "guffaw", Lines: []string{
			"Tau: Why is there pie on the ceiling?",
			"Riva: They wanted to thank me.",
			"Tau: And that one, behind the clock?",
			"Riva: I wanted to thank them.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("jokes") }},
		{Key: "act11_soup", World: "guffaw", Lines: []string{"Tau: Why did the soup cross the ring?", "Riva: Because you left the lid off."}, When: since("jokes")},
		{Key: "act11_king", World: "guffaw", Lines: []string{
			"Emil: Sorry, I don't get the king joke.",
			"Riva: Nobody does, that's why it's old.",
			"Emil: But why would he sit on the clock?",
			"Tau: To be on time.",
			"Emil: On top of it?",
			"Riva: Leave it, Emil.",
		}, When: since("jokes")},
	}
	guffawMornings = []lineOfDay{
		{Key: "morning_pie", World: "guffaw", Lines: []string{"Clown: We threw you breakfast, it's on the hatch."}},
	}
)
