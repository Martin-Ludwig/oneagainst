package core

import (
	"fmt"
	"maps"
	"time"
)

// All names, texts and numbers of the ninth act of the second saga: a place where every day
// is the same one, and a letter that is late. The rules of the place and of its bosses are
// in yesterday.go, content.go puts it together with the others.

const (
	postTakes = 5 * time.Second // until a move lands again
	postShare = 50              // percent of what it did the first time

	YawnsToNap = 3
	yawnTakes  = time.Second // off his bar
	mayorNaps  = 2500 * time.Millisecond
	napHurts   = 1.5 // times the damage in his sleep

	SandWaves    = 8 * time.Second // from one to the next
	towerStands  = 3500 * time.Millisecond
	towerHolds   = 12 // percent of the HP of the prince
	princeStares = 2500 * time.Millisecond

	clothComes  = 8 * time.Second
	clothSlips  = 6 * time.Second        // unless somebody pulls
	clothSpills = 500 * time.Millisecond // until all post lands at once

	trailDries  = 2 * time.Second
	giftComes   = time.Second // after it was announced
	augustBurns = 4
	laughWaits  = 1500 * time.Millisecond
	laughCosts  = 16
	bellAfter   = time.Second

	textTwice        = "Delivered twice: A costly move lands again after 5 s."
	textRestingHat   = "Night Mayor: I'm only resting my hat."
	textEarlyWave    = "Quarry Prince: The wave's early, that's cheating."
	textHadAWindow   = "Quarry Prince: That tower had a window!"
	textNobodySpills = "Tablecloth: Nobody spills anything on my evening."
	textAllThree     = "Postmaster Snail: One August, one laugh, one blue."
	textClosed       = "Postmaster Snail: Closed."
	textRing         = "Ring the bell"
)

// twiceKey is how it is saved that the rule of the place was explained.
const twiceKey = "twice"

// textExcuses are said one after the other, a new one with every yawn.
var textExcuses = [...]string{
	"Night Mayor: I need a glass of water first.",
	"Night Mayor: My left sock isn't tired yet.",
	"Night Mayor: There's a moon under my bed.",
}

// giftsAt is with how many percent of his HP left the Postmaster fetches each gift.
var giftsAt = [...]int{66, 55, 44}

// BellArea is where the last button of the finale lies, as wide as all skills.
var BellArea = Rect{20, 384, 600, 86}

var guideTwice = guideText{"twice", "Delivered twice", "In Yesterday a costly move lands again after 5 seconds, half as strong. The post of both sides goes on into the next fight."}

var smallMayorSkills = []*Skill{
	{ID: "small_torch", Name: "Torch", Slot: Auto, Color: "#FFE48C", Spark: "#FFFFF0", Stages: []Move{
		{Name: "Torch", Time: 850 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "small_awake", Name: "Not Tired", Slot: Free, Color: "#8CA4E8", Spark: "#F0F4FF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Not Tired", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var princeSkills = []*Skill{
	{ID: "prince_shovel", Name: "Shovel", Slot: Auto, Color: "#E8C078", Spark: "#FFF4D0", Stages: []Move{
		{Name: "Shovel", Time: 800 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}},
	}},
	{ID: "prince_bucket", Name: "Bucket", Slot: Free, Color: "#58B4D8", Spark: "#E8FCFF", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Bucket", Time: 1300 * time.Millisecond, Energy: -2, Big: true, Effects: []Effect{{Do: doDamage, Amount: 19}}},
	}},
}

var clothSkills = []*Skill{
	{ID: "cloth_fold", Name: "Fold", Slot: Auto, Color: "#A8C4E0", Spark: "#FFFFFF", Stages: []Move{
		{Name: "Fold", Time: 850 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "cloth_smooth", Name: "Smooth Out", Slot: Free, Color: "#6C94CC", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Smooth Out", Time: 1400 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 21}}},
	}},
}

var postmasterSkills = []*Skill{
	{ID: "snail_postmark", Name: "Postmark", Slot: Auto, Color: "#A9B8FF", Spark: "#F4F6FF", Stages: []Move{
		{Name: "Postmark", Time: 1500 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 13}}},
	}},
	{ID: "snail_sack", Name: "Mail Sack", Slot: Free, Color: "#C8A070", Spark: "#FFF0D0", Cooldown: 7 * time.Second, Stages: []Move{
		{Name: "Mail Sack", Time: 2300 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 27}}},
	}},
}

// postmaster was late once.
var postmaster = EnemyKind{ID: "postmaster", Name: "Postmaster Snail", HP: 310, Power: 43, Pause: 450 * time.Millisecond, own: postmasterSkills, crawls: true}

func init() {
	for _, all := range [][]*Skill{smallMayorSkills, princeSkills, clothSkills, postmasterSkills} {
		for _, s := range all {
			s.link()
		}
	}
	mayor, prince, cloth := &setByID("lane").Boss, &setByID("noon").Boss, &setByID("supper").Boss
	mayor.sleepy, mayor.Skills, mayor.own = true, nil, smallMayorSkills
	prince.builds, prince.Skills, prince.own = true, nil, princeSkills
	cloth.covers, cloth.Skills, cloth.own = true, nil, clothSkills
	maps.Copy(nights, yesterdayNights)
}

// Those who were here before as well, each as strong as it fits the place.
var (
	oldLetterbox   = kindOf("doors", "letterbox").strong(42)
	eggHopper      = kindOf("basic", "hopper").strong(44)
	oldWeathercock = kindOf("storm", "weathercock").strong(40)
	freshPie       = kindOf("fair", "custard_pie").strong(39)
	fallingDrip    = kindOf("shore", "drip").strong(39)
	loopingBall    = kindOf("july", "beach_ball").strong(38)
	oldSleepwalker = kindOf("house", "sleepwalker").strong(34)
	oldLamplighter = kindOf("shadow", "lamplighter").strong(32)
	lateToast      = kindOf("fire", "toast").strong(30)
)

func yesterdayForks(easy, hard, line string, before ...int) Forks {
	return Forks{Before: before, Names: [2]string{easy, hard}, Line: line}
}

// yesterdayAreas are the best hours of a day that never ends.
var yesterdayAreas = []Area{
	{Set: setByID("lane"), Forks: yesterdayForks("Sunny", "Shady", "Little one: I hide my best things in the shade.", 3, 4, 8),
		Supplies: 9, Stages: 10, Gold: 38, Opening: laneOpening, Guests: []EnemyKind{oldLetterbox, eggHopper, oldWeathercock}, Words: []string{
			"Night Mayor: I'm seven and I'm not tired.",
			"Tau: What are you doing up on that wall?",
			"Night Mayor: Watching the sun. It never goes down here. Nobody calls you in, and there isn't one pillow.",
			"Riva: The Postmaster's put you in yesterday. You're a mayor. You've got four hundred beds to look after.",
			"Night Mayor: That sounds awful.",
			"Tau: They're all lying awake, waiting for you.",
			"Night Mayor: It's never bedtime here, so I'm staying.",
			"Riva: Each parcel that lands twice makes him yawn.",
			"Night Mayor: No, it doesn't.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Night Mayor")},
			{"excuses", putToSleep(2)},
			{"drifted", onlyRoad("Take only the shady way")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("noon"), After: "lane", Quest: "supper_ready", Forks: yesterdayForks("Dry Sand", "Wet Sand", "Riva: Parcels wash up where it's wet.", 2, 6, 9),
		Supplies: 9, Stages: 10, Gold: 38, Opening: noonOpening, Guests: []EnemyKind{freshPie, fallingDrip, loopingBall}, Words: []string{
			"Quarry Prince: My castle's nearly finished, look. That's the harbour, for when the sea's good.",
			"Tau: It's the best one on the whole beach.",
			"Riva: The same wave gets it every noon.",
			"Quarry Prince: Today it won't. I've made the wall thicker.",
			"Tau: Did you make it thicker yesterday, too?",
			"Quarry Prince: I do that every day. It's three spades thick now.",
			"Tau: There's no tomorrow here. Come with us, and it'll still be standing in the evening.",
			"Quarry Prince: Not till it's finished.",
			"Riva: Careful, that wave takes everything, even our shields.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Quarry Prince")},
			{"wave", loseTowers(2)},
			{"perfects", perfectsInARow(5)},
			{"noheal", winWithHeals(5)},
			{"time", hard(winWithin(65 * time.Second))},
		}},
	{Set: setByID("supper"), After: "noon", Quest: "august_hat", Forks: yesterdayForks("Garden", "Kitchen", "Emil: The best parcels are always in the kitchen.", 4, 7, 8),
		Supplies: 9, Stages: 10, Gold: 38, Opening: supperOpening, Guests: []EnemyKind{oldSleepwalker, oldLamplighter, lateToast}, Words: []string{
			"The Tablecloth: Nobody leaves this table tonight. There is pudding.",
			"Tau: It smells lovely. We only want to take our friends home.",
			"The Tablecloth: This is the last evening before the very first case, dears.",
			"The Tablecloth: In the morning they will quarrel over a chair, and I shall be folded up and put in a box.",
			"The Tablecloth: If they get up, my evening is over.",
			"Riva: It's over already. They're only sitting there because you're holding on to their knees.",
			"The Tablecloth: Do stay, dears, I'll tuck you in.",
			"Riva: If you pull at the perfect moment, no glass falls over.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Tablecloth")},
			{"glasses", Goal{Text: "Let every glass stand", reached: func(r *Run) bool { return r.Hero.Deeds.Glasses > 0 }}},
			{"drifted", onlyRoad("Take only the kitchen way")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

func putToSleep(n int) Goal {
	return Goal{Text: "Put him to sleep " + times(n, "time"), reached: func(r *Run) bool { return r.Hero.Deeds.Naps >= n }}
}

func loseTowers(n int) Goal {
	return Goal{Text: fmt.Sprintf("Let the wave take %d towers", n), reached: func(r *Run) bool { return r.Hero.Deeds.Towers >= n }}
}

// lastCollection is fought at five to six, before the post office.
var lastCollection = Area{
	Set: &Set{
		ID: "closing", Name: "The Last Collection", Place: "The Last Collection", Color: "#A9B8FF", Spark: "#F4F6FF",
		Boss: postmaster,
	},
	After: "supper", Quest: "free_chair", Stages: 1, Gold: 14, Duel: true,
	Won: "Somebody rang", Lost: "Postmaster Snail: Come back yesterday.",
	Words: []string{"Emil: Whatever lands on him twice dries his trail."}, // the rest was said before the fight
	Challenges: []Challenge{
		{bossKey, Goal{Text: textRing, reached: func(r *Run) bool { return r.Hero.Deeds.Rang }}},
		{"dry", Goal{Text: "Dry his trail 3 times", reached: func(r *Run) bool { return r.Hero.Deeds.Dried >= 3 }}},
		{"noheal", winWithHeals(2)},
		{"time", hard(winWithin(18 * time.Second))},
	},
}

// yesterdayNights are what else goes on there.
var yesterdayNights = map[string][]Night{
	"lane": {
		{
			Name:     "Windy day",
			Foes:     []EnemyKind{kindOf("lane", "kite"), kindOf("lane", "kite"), oldWeathercock, oldLetterbox},
			Champion: kindOf("lane", "kite").as("Highest Kite", 145, "basic_jab", "lane_scrape", "basic_kick"),
		},
		{
			Name:     "Egg hunt",
			Foes:     []EnemyKind{eggHopper, eggHopper, oldLetterbox, kindOf("lane", "kite")},
			Champion: eggHopper.as("Fastest Egg", 145, "basic_jab", "lane_catapult", "basic_kick"),
		},
	},
	"noon": {
		{
			Name:     "High noon",
			Foes:     []EnemyKind{fallingDrip, fallingDrip, kindOf("noon", "deck_chair"), loopingBall},
			Champion: fallingDrip.as("Same Drip", 145, "shore_slap", "noon_lemonade", "noon_splash"),
		},
		{
			Name:     "Pie again",
			Foes:     []EnemyKind{freshPie, freshPie, loopingBall, kindOf("noon", "deck_chair")},
			Champion: freshPie.as("First Pie", 130, "noon_shovel", "noon_splash", "basic_kick"),
		},
	},
	"supper": {
		{
			Name:     "Table manners",
			Foes:     []EnemyKind{kindOf("supper", "napkin"), kindOf("supper", "napkin"), lateToast, oldSleepwalker},
			Champion: kindOf("supper", "napkin").as("Proudest Swan", 145, "basic_jab", "supper_swan", "basic_guard"),
		},
		{
			Name:     "Lights on",
			Foes:     []EnemyKind{oldLamplighter, oldLamplighter, oldSleepwalker, kindOf("supper", "napkin")},
			Champion: oldLamplighter.as("First Lamplighter", 130, "supper_knife", "supper_swan", "basic_guard"),
		},
	},
}

// yesterdayTale is what those ask for who want somebody back.
var yesterdayTale = Tale{
	{"supper_ready", "Little one", "Will you tell the big people it's supper?", beatFoes(20, "lane"), Reward{Gold: 420, Supplies: 6}, []string{
		"Little one: Will you tell the big people it's supper? They won't come when I call!",
		"Little one: They say in a minute, and then it's the same minute again.",
	}, []string{"Little one: Why are the big people so small?"}},
	{"august_hat", "Nana Flake", "My August is in there, lambs, without a hat!", landCostly(32, "noon"), Reward{Gold: 440, Supplies: 6}, []string{
		"Nana Flake: My August is in there, lambs, and it went without a hat. In that sun.",
		"Nana Flake: Wrap up the parcels nicely and it will come along by itself, it always liked a ribbon.",
	}, []string{"Nana Flake: August is home again, the poor lamb, and a bit sunburnt."}},
	{"free_chair", "Emil", "Please keep the chair next to me free.", winFights(15, "supper"), Reward{Gold: 460, Supplies: 6}, []string{"Emil: Please keep the chair next to me free. If that's all right. People do tend to sit."}, []string{"Emil: The chair's still free. I checked. Thank you."}},
}

// yesterdaySpots lie on four postcards, and the road is a silver trail.
var yesterdaySpots = []Spot{
	{Key: "archway", Name: "Tiebreaker", At: Point{52, 332}},
	{Key: "busstop", Name: "Bus Stop", At: Point{172, 252}, Way: []Point{{104, 292}}, Host: true, Lines: []string{"Little one: Why does the bus always come yesterday?"}, News: []Hearsay{
		{"closing", []string{"Little one: Why was the bus early today?"}},
	}},
	{Key: "timetable", Name: "Timetable", At: Point{132, 208}, Stop: &Stop{
		Before: "lane", At: Point{100, 212}, Touch: Point{88, 204}, Gold: 130,
		Hint: "A bus timetable with one line",
		Text: "Next bus: yesterday.",
	}},
	{Key: "lane", From: "busstop", At: Point{164, 152}, Way: []Point{{132, 208}}},
	{Key: "flag", Name: "Sandcastle", At: Point{284, 176}, Stop: &Stop{
		Before: "noon", At: Point{292, 152}, Touch: Point{286, 168}, Supplies: 5,
		Hint: "A sandcastle with a flag",
		Text: "On the flag: Harbour 1.",
	}},
	{Key: "noon", From: "lane", At: Point{408, 148}, Way: []Point{{284, 176}}},
	{Key: "freshpaint", Name: "Letterbox", At: Point{524, 208}, Stop: &Stop{
		Before: "supper", At: Point{556, 212}, Touch: Point{560, 212}, Supplies: 5,
		Hint: "A letterbox, freshly painted",
		Text: "Last collection at six.",
	}},
	{Key: "supper", From: "noon", At: Point{476, 296}, Way: []Point{{524, 208}}},
	{Key: "closing", At: Point{300, 300}, Way: []Point{{388, 320}}},
}

// yesterdayAchievements are the long goals there.
var yesterdayAchievements = []Achievement{
	{Key: "foes", Name: "Since Yesterday", Text: "Meet 250 foes in Yesterday", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "To the Minute", Text: "Finish 300 moves perfectly in Yesterday", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Five to Six", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Best Day Ever", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "All Grown Up", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Home by Supper", Text: "Finish every challenge of this world", count: challengesDone},
}

var yesterdayFinds = []Part{
	{Key: "torch", Area: "lane", Name: "Torch", Clue: "Night Mayor: Who is Eventide?",
		Lines: []string{
			"Night Mayor: I'm tired now... take me home, please.",
			"Tau: Would you like to be carried?",
			"Night Mayor: Mayors aren't carried... well, a bit.",
		}},
	{Key: "calendar", Area: "noon", Name: "Calendar with one page", Clue: "On the page: The day before the first case ever.",
		Lines: []string{
			"Quarry Prince: Take me along, I want a tomorrow.",
			"Tau: What would you like to do with it?",
			"Quarry Prince: I'd dig a bigger harbour.",
		},
		Before: Scene{Key: "one_page", Slides: []Slide{{Key: "past_lastpage", Lines: []string{"It was lying under the sand."}}}}},
	{Key: "blotting", Area: "supper", Name: "Blotting paper", Clue: "Emil, back then: I hope he says yes.",
		Lines: []string{
			"Tablecloth: You may get up now, dears. But one chair stays free.",
			"Tau: For whom?",
			"Tablecloth: He was invited. He never came, and nobody has moved it since.",
		}},
}

// yesterdayVisits come after the finds.
var yesterdayVisits = []Scene{
	{Key: "which_bowl", After: "lane", Slides: []Slide{
		{Key: "stove", Lines: []string{
			"Riva: Which bowl is yours?",
			"Tau: The one with the crack, you know that.",
			"Riva: Yes. Of course I know that.",
		}},
	}},
	{Key: "stopped_writing", After: "supper", Slides: []Slide{
		{Key: "past_posted", Lines: []string{
			"Emil: Sorry, I stopped writing when he never came.",
			"Tau: How many did you write?",
			"Emil: One. I just wrote it rather often.",
		}},
	}},
}

var (
	yesterdayArrival = Scene{Key: "yesterday", Slides: []Slide{
		{Key: "past_glasshouse", Lines: []string{
			"Nana Flake: The Postmaster took our August back, lamb. He folded it up and carried it off, with the cricket.",
			"Ship: The blue is gone as well, and so is the laugh.",
		}},
		{Key: "past_gate", Lines: []string{
			"Emil: He puts everything back as it was. The moon goes on its old shelf, and I suppose I do too.",
			"Tau: You don't.",
			"Emil: He calls that place Yesterday.",
		}},
		{Key: "past_keeper", Lines: []string{
			"Postmaster Snail: Yesterday it was all still on time.",
			"Tau: Our friends are in there, they want to go home.",
			"Postmaster Snail: They have been returned. Nobody has complained.",
			"Riva: How old are they in there?",
			"Postmaster Snail: As old as they were.",
		}},
		{Key: "past_smaller", Lines: []string{"Riva: Don't look at my knees.", "Tau: My scarf has grown."}},
		{Key: "past_smaller", Lines: []string{
			"Riva: It hasn't. And your coat's got no patches yet.",
			"Tau: I had a coat this small?",
		}},
		{Key: "past_smaller", Lines: []string{
			"On the sign: You are as old here as you were then.",
			"Riva: The longer we stay, the more we forget.",
			"Tau: Then say my name now and again.",
		}},
	}}
	laneOpening = Scene{Key: "lane_opening", Slides: []Slide{
		{Key: "past_lane", Lines: []string{
			"Hopper: I'm still an egg, please be careful.",
			"Tau: That's the Night Mayor over there, on the wall, and he's seven.",
			"Riva: He's got the nightcap already.",
		}},
	}}
	noonOpening = Scene{Key: "noon_opening", Slides: []Slide{
		{Key: "past_noon", Lines: []string{
			"Everybody laughs at the same place every noon.",
			"Riva: That boy with the shovel is the Quarry King.",
			"Tau: He looks happy.",
			"Riva: He looks busy.",
		}},
	}}
	// supperOpening is the beginning that the two never had.
	supperOpening = Scene{Key: "supper_opening", Slides: []Slide{
		{Key: "past_twodoors"},
		{Key: "past_wall", Lines: []string{
			"Riva: There's humming on the other side.",
			"Riva: It's a boy. He doesn't know the end of it yet.",
		}, Button: "Knock"},
		{Key: "past_wall", Stands: 2500 * time.Millisecond},
		{Key: "past_peep", Lines: []string{
			"Riva: Hello, I live next door.",
			"The humming stops.",
		}},
		{Key: "past_then", Lines: []string{
			"Emil: That's our table, before anybody lost a case. That's the good lamp. Nobody's shouting yet.",
			"Emil: And that one with the pen is me.",
			"Tau: What are you writing?",
			"Emil: An invitation. I haven't sent it for ever so long.",
		}},
	}}
	// fiveToSix comes before the first fight at the post office.
	fiveToSix = Scene{Key: "five_to_six", Slides: []Slide{
		{Key: "past_five", Lines: []string{
			"Postmaster Snail: Everything is back where it was.",
			"Riva: Nobody here asked you to.",
			"Postmaster Snail: Nobody ever asks. It is noticed only when something is late.",
		}},
		{Key: "past_pocket", Lines: []string{
			"Postmaster Snail: The post was late once. That will never happen again.",
			"Tau: What happened, that one time?",
			"Postmaster Snail: It is five to six.",
			"Tau: Let them go home, please.",
		}},
		{Key: "past_five", Lines: []string{
			"Postmaster Snail: This last letter goes out first. Then nothing was ever late, and nobody ever waited.",
			"Riva: There's no name on it.",
		}},
		{Key: "past_five", Lines: []string{"Postmaster Snail: By tomorrow it will be late again."}},
	}}
	yesterdayEnding = Scene{Key: "at_six", Slides: []Slide{
		{Key: "past_crack", Lines: []string{
			"Postmaster Snail: Nobody has ever rung at this door.",
			"Emil: Sorry, I wasn't sure if you were in.",
		}},
		{Key: "past_crack", Lines: []string{
			"Postmaster Snail: No name means nobody can have it.",
			"Riva: Turn it over.",
		}, Button: "Read the address"},
		{Key: "past_envelope", Lines: []string{"Tau: To the one who always brings the post."}, Stands: 3 * time.Second},
		{Key: "past_six"},
		{Key: "past_six", Lines: []string{
			"Postmaster Snail: Nobody writes to me.",
			"Emil: I did.",
			"Emil: I invited you to supper once. You stood in the doorway with your bag, and it smelled of soup.",
			"Emil: You said you still had four more streets to do. So I wrote you a proper invitation.",
		}},
		{Key: "past_letter"},
		{Key: "past_letter", Lines: []string{"Postmaster Snail: I am on time."}},
		{Key: "past_reverse"},
		{Key: "past_reverse", Lines: []string{
			"Riva: Supper at six. Bring your slippers.",
			"Postmaster Snail: I only have the one.",
		}},
		{Key: "past_rain", Lines: []string{
			"Night Mayor: My beard, it's back... good night.",
			"Riva: That's four crates, a moon and a mayor.",
			"Tau: I won it all once, so I'll carry it home.",
		}},
		{Key: "past_apart", Lines: []string{
			"Ship: There is no more room at this table. I have counted twice, once with elbows.",
			"Riva: Then the wall goes in the middle. It's a good board.",
		}},
		{Key: "past_inlay"},
		{Key: "past_beside", Lines: []string{
			"Emil: I kept the seat free.",
			"Postmaster Snail: I wiped my foot.",
			"Emil: You needn't have.",
			"Postmaster Snail: I wanted to.",
		}},
		{Key: "past_arrived", Lines: []string{"Riva: That floor needs a mop.", "Tau: Tomorrow."}},
		{Key: "past_ask_first"},
		{Key: "past_logbook", Lines: []string{"No case, one letter.", "Delivered on time."}},
	}}
)

// yesterday is the whole world.
var yesterday = World{
	ID: "yesterday", Name: "Yesterday", Areas: yesterdayAreas, Finale: lastCollection, Spots: yesterdaySpots, Twice: true,
	After: "postoffice", Rank: 22, Arrival: yesterdayArrival, Meeting: fiveToSix, Ending: yesterdayEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: yesterdayTale, Aims: Aims{
		Fly:   "Fly to Yesterday",
		Find:  "Bring them home",
		Fight: "Ring at the Postmaster's door",
		Done:  "Delivered on time",
	}, Achievements: yesterdayAchievements,
}

// yesterdayEvenings and yesterdayMornings are what is said on board meanwhile.
var (
	yesterdayEvenings = []lineOfDay{
		{Key: "act14_soup", World: "yesterday", Lines: []string{"Riva: Your soup has been warm since yesterday."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("closing") }},
		{Key: "act14_name", World: "yesterday", Lines: []string{
			"Riva: I nearly called you by the wrong name.",
			"Tau: Which one?",
			"Riva: \"Opponent\".",
			"Tau: I would have come anyway.",
		}, When: until("closing")},
		{Key: "act14_closer", World: "yesterday", Lines: []string{
			"Emil: I can see the letterbox from here.",
			"Tau: Would you like to go closer?",
			"Emil: This is closer.",
		}, When: until("closing")},
		{Key: "act14_early", World: "yesterday", Lines: []string{
			"Postmaster Snail: Good morning, I am early.",
			"Riva: It's the middle of the night.",
			"Postmaster Snail: Yes. I wanted to see what that is like.",
			"Riva: And?",
			"Postmaster Snail: It is dark. I shall do it again.",
		}, When: since("closing")},
	}
	yesterdayMornings = []lineOfDay{
		{Key: "morning_writes", World: "yesterday", Lines: []string{"Postmaster Snail: Somebody writes to you as well."}, When: since("closing")},
	}
)
