package core

import (
	"fmt"
	"slices"
	"time"
)

// All names, texts and numbers of the first act of the third saga: a village in which
// everybody agrees with everybody. The rules of the place and of its bosses are in nod.go,
// content.go puts it together with the others.

const (
	nodAdds     = 15 // percent for every nod
	nodsCount   = 3  // so many add up
	nodsToRise  = 4
	nodsOfNod   = 5 // the same for the last boss
	nodHeals    = 3 // HP for the heroes, when he nods
	nodHealsNod = 4

	potHits     = 2
	hedgeStays  = 5 * time.Second
	hedgeTurns  = 1500 * time.Millisecond
	hedgeSticks = 2500 * time.Millisecond

	sleeveTakes = 4500 * time.Millisecond
	sleeveLoses = time.Second
	sleeveHolds = 6  // percent of the HP of the Twins
	tornFast    = 20 // percent that both bars run faster

	NoesNeeded = 3
	gladLasts  = 3 * time.Second
	gladHurts  = 1.5 // times the damage

	adviceEvery = 5 * time.Second
	beansShield = 24
	peasHaste   = 4
	nodKeeps    = 20 // percent of his HP that nobody takes before she has spoken
	rivaSees    = 1800 * time.Millisecond

	nodsKey  = "nods"
	risenKey = "risen"

	textTheyClap    = "Emil: Sorry, but they clap louder every time you do the same thing."
	textTooMuch     = "Riva: That was one clap too many."
	textIAmBoth     = "Topiary: We're both doing it at once now, please don't look."
	textThisSleeve  = "Twins: This sleeve is mine, and so is that one."
	textWasThatANo  = "Madam Speaker: Was that a no, did I hear a no?"
	textTakeAShield = "Neighbour: Take a shield, my beans need one too."
	textHurryUp     = "Other neighbour: Hurry up, that's how I grow peas."
	textYesYes      = "The Nod: Yes, yes, of course, and also yes."
	textOnlyNods    = "Riva: He can only nod at a move he's seen before."
	textThinkAbout  = "Tau: I'd like to think about it."
)

// nodsBetter are the percents of his HP that the last boss gets back for what he has seen
// before. After them he is tired of it.
var nodsBetter = [...]int{4, 2, 1}

var guideNods = guideText{"nods", "Applause", "In Evenfield the same costly skill twice in a row earns a nod: 15% more for its next use, up to 45%. The fourth nod makes the foe strike hard, and another costly skill ends the applause."}

// ovation is what every foe there does after one nod too many.
var ovation = &Skill{ID: "even_ovation", Name: "Standing Ovation", Slot: Free, Color: "#F0C878", Spark: "#FFF8E0", Stages: []Move{
	{Name: "Standing Ovation", Time: 1250 * time.Millisecond, Big: true, Effects: []Effect{{Do: doDamage, Amount: 21}}},
}}

// topiarySkills are one for each of its sides.
var topiarySkills = []*Skill{
	jab("topiary_fan", "Fan", "#6CC08C", "#E4FFE0", 700, 7),
	{ID: "topiary_pour", Name: "Pour", Slot: Auto, Color: "#8CB4E8", Spark: "#F0FCFF", Stages: []Move{
		{Name: "Pour", Time: 1500 * time.Millisecond, Energy: 1, Big: true, Effects: []Effect{{Do: doDamage, Amount: 17}}},
	}},
}

var twinsSkills = []*Skill{
	jab("twins_tug", "Tug", "#8CA4D8", "#F0F4FF", 800, 8),
	{ID: "twins_sleeve", Name: "Long Sleeve", Slot: Free, Color: "#B4A0E0", Spark: "#F8F0FF", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Long Sleeve", Time: 1500 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 20}}},
	}},
}

// motionCarried is what everybody raises a hand for.
var motionCarried = &Skill{ID: "speaker_motion", Name: "Motion Carried", Slot: Free, Color: "#E8C05C", Spark: "#FFF8D0", Cooldown: 6 * time.Second, Stages: []Move{
	{Name: "Motion Carried", Time: 2 * time.Second, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 25}}},
}}

var speakerSkills = []*Skill{
	jab("speaker_bell", "Little Bell", "#F0D890", "#FFFFF0", 850, 9),
	motionCarried,
}

var nodSkills = []*Skill{
	jab("nod_bob", "Bob", "#A8D0C8", "#F0FFFC", 900, 9),
	{ID: "nod_agreement", Name: "Full Agreement", Slot: Free, Color: "#C8B4E8", Spark: "#FFFFFF", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Full Agreement", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 24}}},
	}},
}

// theNod agreed before anybody came in.
var theNod = EnemyKind{ID: "the_nod", Name: "The Nod", HP: 230, Power: 54, Pause: 450 * time.Millisecond, own: nodSkills, nods: true}

func init() {
	topiary, twins, speaker := &setByID("plot").Boss, &setByID("hedge").Boss, &setByID("hall").Boss
	topiary.turns, topiary.Skills, topiary.own = true, nil, topiarySkills[:1]
	twins.shares, twins.Skills, twins.own = true, nil, twinsSkills
	speaker.votes, speaker.Skills, speaker.own = true, nil, speakerSkills
}

// Those who were here before as well, each as strong as it fits the place.
var (
	plotHopper    = kindOf("basic", "hopper").strong(44)
	plotGnome     = kindOf("basic", "gnome").strong(42)
	streetMonkey  = kindOf("illusion", "mirror_monkey").strong(35)
	streetClipper = kindOf("plot", "clipper").strong(36)
	hallYesBird   = kindOf("hedge", "yesbird").strong(32)
	hallPaper     = kindOf("alley", "paper_stack").strong(30)
	hallDoorbell  = kindOf("hedge", "doorbell").strong(31)
)

func evenForks(before []int, easy, hard, line string) Forks {
	return Forks{Before: before, Names: [2]string{easy, hard}, Line: line}
}

// evenAreas are where nobody has said no for a year.
var evenAreas = []Area{
	{Set: setByID("plot"), Forks: evenForks([]int{2, 4, 8}, "Mowed", "Overgrown", "Turnip: The good parcels are where nobody mows."),
		Supplies: 9, Stages: 10, Gold: 38, Guests: []EnemyKind{plotHopper, plotGnome}, Hails: []string{
			"Turnip: Both neighbours say that nobody comes in here.",
			"Tau: And who looks after you?",
			"Turnip: The rain does, because it never asked for permission.",
		}, Words: []string{
			"Topiary: Good morning. Each neighbour cut one half of us, so we are half a peacock and half a teapot.",
			"Tau: Which would you rather be?",
			"Topiary: One of us says peacock and one says teapot, so we've agreed not to discuss it.",
			"Riva: We want to see what's behind you.",
			"Topiary: That's the garden. We stand in front of it, so nobody has to go in and feel bad.",
			"Topiary: We both think going in would be rude, so you'll have to beat us first.",
			"Tau: Then we'll be rude.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Topiary")},
			{"nods", switchInTime(3)},
			{"drifted", onlyRoad("Take only the overgrown way")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("hedge"), After: "plot", Quest: "tidy_garden", Forks: evenForks([]int{3, 6, 9}, "Front Doors", "Back Doors", "Doorbell: The good parcels go to the back door, because it's quieter there."),
		Supplies: 9, Stages: 10, Gold: 38, Guests: []EnemyKind{streetMonkey, streetClipper}, Hails: []string{
			"Yes-Bird: Yes.",
			"Tau: We haven't asked you anything yet.",
			"Yes-Bird: Yes.",
		}, Words: []string{
			"Twins: We share one sweater and one opinion.",
			"Tau: Does your paper say the garden is yours?",
			"Twins: We would rather not talk about it.",
			"Riva: Not even with each other?",
			"Twins: Especially not with each other. One of us said something in March. It was very cold in here until May.",
			"Tau: But if you both have a paper, one of them must be wrong.",
			"Twins: That is just the kind of thing that was said in March.",
			"Twins: Both of us want you to go away, so you'll have to get past us.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Twins Next Door")},
			{"sleeve", breakSleeves(3)},
			{"noheal", winWithHeals(5)},
			{"perfects", perfectsInARow(5)},
			{"time", hard(winWithin(75 * time.Second))},
		}},
	{Set: setByID("hall"), After: "hedge", Quest: "ring_once", Forks: evenForks([]int{2, 7, 9}, "Floor", "Balcony", "Raised Hand: All in favour of the balcony parcels?"),
		Supplies: 9, Stages: 10, Gold: 38, Guests: []EnemyKind{hallYesBird, hallPaper, hallDoorbell}, Hails: []string{
			"Raised Hand: I am in favour.",
			"Riva: In favour of what?",
			"Raised Hand: They tell us at the end.",
		}, Words: []string{
			"Madam Speaker: Order. Every law passes here, even the bad ones. Last week we voted for rain indoors.",
			"Riva: The garden's been given away twice.",
			"Madam Speaker: That is right. Both times we all voted for it, as always.",
			"Tau: Didn't anyone say no?",
			"Madam Speaker: Nobody ever has, young man, not in the nineteen years that I have rung this bell.",
			"Madam Speaker: After every vote I ask if anybody objects. I have always hoped that somebody would.",
			"Madam Speaker: Without an objection I cannot open that case again. So, are there any objections?",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Madam Speaker")},
			{"no", voteNo(3)},
			{"drifted", onlyRoad("Take only the balcony way")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

// These three count over all runs.

func switchInTime(n int) Goal {
	return Goal{Text: fmt.Sprintf("Get 3 nods and switch, %d times", n), reached: func(r *Run) bool { return r.game.Profile.Switched >= n }, tally: func(p *Profile) int { return p.Switched }, need: n}
}

func breakSleeves(n int) Goal {
	return Goal{Text: fmt.Sprintf("Break their shield %d times", n), reached: func(r *Run) bool { return r.game.Profile.Sleeves >= n }, tally: func(p *Profile) int { return p.Sleeves }, need: n}
}

func voteNo(n int) Goal {
	return Goal{Text: fmt.Sprintf("Vote no %d times", n), reached: func(r *Run) bool { return r.game.Profile.Noes >= n }, tally: func(p *Profile) int { return p.Noes }, need: n}
}

// secondGate is where the garden has to be opened.
var secondGate = Area{
	Set: &Set{
		ID: "gate", Name: "The Second Gate", Place: "The Second Gate", Color: "#8CC8B8", Spark: "#F4FFF8",
		Boss: theNod,
	},
	After: "hall", Quest: "somebody_wins", Stages: 1, Gold: 14, Duel: true,
	Words: []string{
		"The Nod: Yes. Good evening. I was sent to keep things quiet.",
		"Tau: But they should talk about the garden.",
		"The Nod: Yes, you are quite right. But then they would quarrel, so nobody should.",
		"Riva: He agrees even faster than you, Tau.",
		"Tau: Do I do that?",
		"The Nod: Yes. And I keep nodding until all is calm. Nobody has ever stayed cross with me for over a minute.",
		"Riva: Give me two minutes, and I'll be cross with you.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("Nod")},
		{"no_thanks", Goal{Text: "Surprise the Nod", reached: func(r *Run) bool { return r.Hero.Deeds.Refused }}},
		{"noheal", winWithHeals(1)},
		{"time", hard(winWithin(17 * time.Second))},
	},
}

// evenNights are what else goes on there.
var evenNights = map[string][]Night{
	"plot": {
		{
			Name:     "Turnip season",
			Foes:     []EnemyKind{kindOf("plot", "turnip"), kindOf("plot", "turnip"), plotHopper, plotGnome},
			Champion: kindOf("plot", "turnip").as("Oldest Turnip", 145, "basic_jab", "plot_tea", "basic_kick"),
		},
		{
			Name:     "Hedge day",
			Foes:     []EnemyKind{kindOf("plot", "clipper"), plotGnome, kindOf("plot", "clipper"), kindOf("plot", "turnip")},
			Champion: kindOf("plot", "clipper").as("Evenest Clipper", 130, "hedge_shears", "hedge_trim", "basic_guard"),
		},
	},
	"hedge": {
		{
			Name:     "Visiting hour",
			Foes:     []EnemyKind{kindOf("hedge", "doorbell"), kindOf("hedge", "doorbell"), streetClipper, kindOf("hedge", "yesbird")},
			Champion: kindOf("hedge", "doorbell").as("Loudest Doorbell", 120, "basic_blade", "hedge_fence", "basic_kick"),
		},
		{
			Name:     "Good manners",
			Foes:     []EnemyKind{kindOf("hedge", "yesbird"), streetMonkey, kindOf("hedge", "yesbird"), kindOf("hedge", "doorbell")},
			Champion: kindOf("hedge", "yesbird").as("Politest Yes-Bird", 145, "basic_jab", "hedge_sugar", "basic_guard"),
		},
	},
	"hall": {
		{
			Name:     "Big vote",
			Foes:     []EnemyKind{kindOf("hall", "raised_hand"), kindOf("hall", "raised_hand"), hallDoorbell, hallYesBird},
			Champion: kindOf("hall", "raised_hand").as("Highest Hand", 130, "hall_mallet", "hall_point", "basic_heavy"),
		},
		{
			Name:     "Paperwork",
			Foes:     []EnemyKind{hallPaper, hallYesBird, hallPaper, kindOf("hall", "raised_hand")},
			Champion: hallPaper.as("Thickest Stack", 130, "basic_blade", "hall_air", "basic_guard"),
		},
	},
}

// evenTale is what those ask for who would never complain.
var evenTale = Tale{
	{"tidy_garden", "Neighbour", "Tidy my garden, but my neighbour mustn't know.", beatFoes(20, "plot"), Reward{Gold: 480, Supplies: 6}, []string{
		"Neighbour: Tidy my garden, would you? He mustn't know. He'd think that I think it's mine.",
		"Neighbour: It is mine. But I wouldn't want him to know that I know.",
	}, []string{"Neighbour: I don't know what you did, of course. But thank you. Somebody's left me a peach."}},
	{"ring_once", "Doorbell", "One ring would be nice, not that I'd ask.", landCostly(28, "hedge"), Reward{Gold: 500, Supplies: 6}, []string{"Doorbell: One ring would be nice, not that I'd ask. People just wave from the gate now, so as not to disturb."}, []string{"Doorbell: That was lovely, if a little loud."}},
	{"somebody_wins", "Madam Speaker", "Show them that you can win against somebody.", winFights(15, "hall"), Reward{Gold: 520, Supplies: 6}, []string{"Madam Speaker: Show them that you can win against somebody, and still have lunch together."}, []string{"Madam Speaker: Three members disagreed over lunch today, and one of them even had seconds."}},
}

// wentTo reports whether there was a trip to the area already.
func wentTo(area string) func(*Profile) bool {
	return func(p *Profile) bool { return p.Trips[area] > 0 }
}

// evenSpots lie on both sides of one straight hedge.
var evenSpots = []Spot{
	{Key: "evenship", Name: "Tiebreaker", At: Point{60, 324}},
	{Key: "yours", Name: "Sign", At: Point{184, 348}, Stop: &Stop{
		Before: "plot", At: Point{184, 322}, Touch: Point{184, 336}, Gold: 150,
		Hint:  "A sign stands on the fence",
		Text:  "Yours, it says on both sides.",
		Later: "Somebody has crossed out both sides.", When: since("gate"),
	}},
	{Key: "fence", Name: "The Fence", At: Point{432, 320}, Way: []Point{{184, 348}, {320, 344}}, Host: true, Lines: []string{"Neighbour: It's his fence.", "Other neighbour: It's his fence."}, News: []Hearsay{
		{"gate", []string{"The Surveyor: That fence is crooked, how lovely."}},
		{"gate", []string{"Madam Speaker: At last somebody has voted no."}},
	}},
	{Key: "plot", From: "evenship", At: Point{320, 320}, Way: []Point{{184, 348}}},
	{Key: "curtain", Name: "Window", At: Point{224, 280}, Stop: &Stop{
		Before: "hedge", At: Point{256, 262}, Touch: Point{256, 262}, Supplies: 5,
		Hint:  "A curtain is moving",
		Text:  "Not a word is spoken in there.",
		Later: "I disagree, says somebody very softly.", When: wentTo("hedge"),
	}},
	{Key: "hedge", From: "plot", At: Point{184, 216}, Way: []Point{{224, 280}}},
	{Key: "laws", Name: "Notice", At: Point{224, 148}, Stop: &Stop{
		Before: "hall", At: Point{212, 122}, Touch: Point{208, 124}, Supplies: 5,
		Hint:  "Two new laws hang here",
		Text:  "Rain is forbidden. Rain is required.",
		Later: "It is drizzling, to be on the safe side.", When: wentTo("hall"),
	}},
	{Key: "hall", From: "hedge", At: Point{320, 120}, Way: []Point{{224, 148}}},
	{Key: "gate", At: Point{456, 216}, Way: []Point{{416, 148}}},
}

// evenAchievements are the long goals there.
var evenAchievements = []Achievement{
	{Key: "foes", Name: "Good Neighbours", Text: "Meet 250 foes in Evenfield", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "To the Inch", Text: "Finish 300 moves perfectly in Evenfield", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Slightly Disagreed With", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Seconded", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Well Argued", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Carried by One Vote", Text: "Finish every challenge of this world", count: challengesDone},
}

var evenFinds = []Part{
	{Key: "deed_left", Area: "plot", Name: "Garden paper", Clue: "On the paper: The garden is yours alone.",
		Lines: []string{
			"Topiary: Look, each neighbour has one of these papers.",
			"Riva: You knew that?",
			"Topiary: One half of us knew about one paper, and the other half knew about the other.",
		}},
	{Key: "deed_right", Area: "hedge", Name: "Garden paper", Clue: "On the paper: The garden is yours alone.",
		Lines: []string{
			"Twins: We never told each other.",
			"Tau: What would have happened?",
			"Twins: We would have needed two sweaters.",
		}},
	{Key: "old_ballot", Area: "hall", Name: "Old ballot", Clue: "On the ballot: No.",
		Lines: []string{
			"Madam Speaker: At last somebody votes against me.",
			"Tau: I'm sorry about the bell.",
			"Madam Speaker: Do not dare to be sorry. Vote against me again, slowly.",
		}},
}

// evenVisits come after the finds.
var evenVisits = []Scene{
	{Key: "one_name", After: "plot", Slides: []Slide{
		{Key: "even_both_smile", Lines: []string{
			"Tau: Why does nobody go in?",
			"Neighbour: Oh, I couldn't. It would be rude, because it's his garden too.",
			"Tau: And why doesn't he go in?",
			"Neighbour: He's far too polite as well. The apples were lovely, I believe.",
		}},
	}},
	{Key: "both_papers", After: "hedge", Slides: []Slide{
		{Key: "even_papers_apart", Button: "Put them side by side"},
		{Key: "even_papers", Lines: []string{
			"Tau: These papers say the same thing to two different people.",
			"Riva: So each one thinks the other's just being polite.",
			"Tau: And keeps out of the garden, to be polite back.",
		}},
	}},
	{Key: "the_day_before", After: "hall", Slides: []Slide{
		{Key: "even_ballot", Lines: []string{
			"Riva: Here's an old one. It says No, and it's underlined.",
			"Madam Speaker: That is from the day before she came. We sat until four in the morning, and there were shoes.",
			"Madam Speaker: It was a very good law.",
		}},
	}},
}

var (
	evenArrival = Scene{Key: "evenfield", Slides: []Slide{
		{Key: "even_side_by_side", Lines: []string{
			"Ship: There is another ship beside us, and she has parked very politely.",
			"Agreeable: You look well, sister. A little square.",
			"Ship: I do not have a sister.",
			"Ship: And the word is roomy.",
		}},
		{Key: "even_leans", Lines: []string{"Agreeable: You are right.", "Emil: She agreed very fast, if I may say so."}},
		{Key: "even_inside", Lines: []string{
			"Agreeable: When two quarrel, I say that both are right. Then they go home.",
			"Tau: That's very kind of you.",
			"Agreeable: You are right.",
		}},
		{Key: "even_cupboard", Lines: []string{
			"Riva: Nothing squeaks here, I've looked. Not one hinge.",
			"Tau: Isn't that good?",
			"Riva: I sat down on a chair, and it didn't make a sound.",
		}},
		{Key: "even_overgrown", Lines: []string{
			"Tau: What happened to this garden?",
			"Agreeable: Two neighbours fought over it for years. They shouted until the birds left.",
			"Agreeable: I gave it to both, and now it is quiet.",
		}},
		{Key: "even_both_smile", Lines: []string{"Riva: It names one neighbour. \"The garden is yours alone.\" But she gave it to two."}},
		{Key: "even_at_the_gate", Lines: []string{
			"Riva: The two of them haven't said a word to each other since she left.",
			"Tau: I think I'd have liked the shouting better.",
		}, Button: "Open the gate"},
		{Key: "even_my_foot", Lines: []string{"Turnip: That was my foot."}},
		{Key: "even_hush", Lines: []string{
			"Riva: That one's angry, and that's a good sign.",
			"Emil: They may only be angry in a fight, I think. Outside it they said good morning to me four times.",
		}},
	}}
	evenMeeting = Scene{Key: "second_gate", Slides: []Slide{
		{Key: "even_settled", Lines: []string{
			"Tau: Your papers are the same. Please read them, both of you, next to each other.",
			"Neighbour: She said it's settled, so it's settled.",
		}},
		{Key: "even_envoy", Lines: []string{
			"Agreeable: Please do not raise your voices. I cannot bear it when they do that.",
			"Agreeable: He will nod until you feel better.",
		}},
	}}
	evenEnding = Scene{Key: "first_row", Slides: []Slide{
		{Key: "even_silence", Stands: 2 * time.Second},
		{Key: "even_too_far", Lines: []string{
			"Neighbour: That fence is too far to the left.",
			"Other neighbour: It's not, and it never was.",
			"Neighbour: It's been too far to the left for eleven years, and I've been lying awake over it.",
		}},
		{Key: "even_windows", Lines: []string{
			"Neighbour: Your beans were always crooked.",
			"Other neighbour: You looked at my beans?",
			"Neighbour: Every morning.",
		}},
		{Key: "even_soup", Lines: []string{
			"Tau: Did they decide anything?",
			"Riva: No, and they're going on tomorrow. He's bringing a chair.",
		}},
		{Key: "even_crooked", Lines: []string{
			"Agreeable: They were so quiet when I left.",
			"Ship: I can hear them from up here, it is nice.",
			"Tau: Would you like to go down and listen?",
			"Agreeable: You are right.",
		}},
		{Key: "even_same_note", Lines: []string{"Emil: You two hum the same note.", "Ship: Ships hum, it means nothing."}},
		{Key: "even_logbook", Lines: []string{"One garden, two owners.", "Still being discussed."}},
	}}
)

// evenfield is the whole world.
var evenfield = World{
	ID: "evenfield", Name: "Evenfield", Areas: evenAreas, Finale: secondGate, Spots: evenSpots, Agrees: true,
	After: "shelf", Rank: 24, Arrival: evenArrival, Meeting: evenMeeting, Ending: evenEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: evenTale, Aims: Aims{
		Fly:   "Look at the other ship",
		Each:  []string{"See who the garden belongs to", "Find the other paper", "Find out who voted for this"},
		Fight: "Get both into the garden",
		Done:  "Evenfield is loud again",
	}, Achievements: evenAchievements,
}

// evenEvenings and evenMornings are what is said on board meanwhile. The soup comes right
// after the first trip, because the whole saga goes on with it.
var (
	evenEvenings = []lineOfDay{
		{Key: "act16_towels", World: "evenfield", Lines: []string{"Riva: Her towels are so soft that they don't dry anything."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("gate") }},
		{Key: "act16_soup", World: "evenfield", Lines: []string{"Tau: This is very good soup.", "Riva: You said that before you had a spoon."}, Soon: true},
		{Key: "act16_chocolate", World: "evenfield", Lines: []string{
			"Emil: She left a chocolate on my pillow, may I?",
			"Ship: I could put a screw on your pillow.",
			"Emil: That's very kind.",
			"Ship: It is a good screw.",
		}, When: until("gate")},
		{Key: "act16_doors", World: "evenfield", Lines: []string{
			"Riva: Her doors close without a sound.",
			"Tau: How do you know when somebody comes home?",
			"Riva: That's just it, I don't.",
		}},
		{Key: "act16_shouting", World: "evenfield", Lines: []string{"Tau: They were still shouting when we left.", "Riva: I know. It sounded like our kitchen."}, When: since("gate")},
	}
	evenMornings = []lineOfDay{
		{Key: "morning_fair", World: "evenfield", Lines: []string{"Agreeable: I sent some of everything, to be fair."}},
		{Key: "morning_beans", World: "evenfield", Lines: []string{"Neighbour: I brought you some beans. All of them are straight."}},
	}
)

// evenAct is all of it.
var evenAct = Act{
	World: evenfield,
	Gems: []Gem{
		{Set: setByID("plot"), Stone: "Peridot", Talk: "It grew on the side that nobody mows.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("hedge"), Stone: "Ametrine", Talk: "Two colours for the price of one.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("hall"), Stone: "Howlite", Talk: "That one goes with everything.", Text: "Regen for %d second", Effect: Effect{Do: doApply, Status: Regen, Amount: 1, To: bySelf}},
	},
	Tins: map[string]string{
		"plot":  "Both neighbours insisted that I take it.",
		"hedge": "I rang, and the tin was put outside.",
		"hall":  "They voted that I had found it already.",
	},
	Rare:     []string{"plot_turnip", "hedge_sweater", "hall_counter"},
	Nights:   evenNights,
	Moves:    slices.Concat([]*Skill{ovation}, topiarySkills, twinsSkills, speakerSkills, nodSkills),
	Finds:    evenFinds,
	Visits:   evenVisits,
	Voices:   []string{"Neighbour", "Other neighbour", "Topiary", "Twins"},
	Evenings: evenEvenings,
	Mornings: evenMornings,
	Outfits: []outfit{
		{scene: evenArrival.Key, figure: "hero_fork"},
		{scene: evenArrival.Key, figure: "partner_robe", hers: true},
		{scene: evenEnding.Key, figure: "hero_glove"},
	},
	Gossip: []Hearsay{
		{"plot", []string{"Miller: My hedge asked me what it should be."}},
		{"hedge", []string{"Trader: I sold one sweater to two people."}},
		{"gate", []string{"Smith: Baby shouted, and we clapped."}},
	},
	Last:   addition{Scene: afterEven, In: evenEnding.Key, Lead: "This was at Cinder Works, after you left Evenfield."},
	Region: "Quiet Stars", Planet: Planet{Key: "evenfield", Veil: "plain"},
	Guide: []lesser{{guideNods, nodsKey, "check"}},
}
