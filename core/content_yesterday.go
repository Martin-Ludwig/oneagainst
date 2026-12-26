package core

import (
	"fmt"
	"maps"
	"strings"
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

	trailDries  = 4 * time.Second
	giftComes   = time.Second // after it was announced
	augustBurns = 4
	laughWaits  = 1500 * time.Millisecond
	laughCosts  = 16
	bellAfter   = time.Second

	textTwice        = "Delivered twice: A costly move lands again after 5 s."
	textRestingHat   = "Night Mayor: I am only resting my hat."
	textEarlyWave    = "Quarry Prince: The wave is early today."
	textHadAWindow   = "Quarry Prince: That one had a window."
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
	"Night Mayor: My left sock is not tired yet.",
	"Night Mayor: There is a moon under my bed.",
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

func yesterdayForks(easy, hard, who string) Forks {
	return Forks{Before: []int{3, 6, 8}, Names: [2]string{easy, hard}, Line: who + ": The " + strings.ToLower(hard) + " way has the better parcels."}
}

// yesterdayAreas are the best hours of a day that never ends.
var yesterdayAreas = []Area{
	{Set: setByID("lane"), Forks: yesterdayForks("Sunny", "Shady", "Little one"),
		Supplies: 9, Stages: 10, Gold: 38, Opening: laneOpening, Guests: []EnemyKind{oldLetterbox, eggHopper, oldWeathercock}, Words: []string{
			"Night Mayor: I am seven and I am not tired.",
			"Riva: The Postmaster put you back into yesterday.",
			"Night Mayor: Here the evening never ends, so I stay.",
			"Tau: Your town is waiting for you.",
			"Riva: Each parcel that lands twice makes him yawn.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Night Mayor")},
			{"excuses", putToSleep(2)},
			{"drifted", onlyRoad("Take only the shady way")},
			{"perfects", perfectsInARow(14)},
			{"healthy", winHealthy(60)},
		}},
	{Set: setByID("noon"), After: "lane", Quest: "supper_ready", Forks: yesterdayForks("Dry Sand", "Wet Sand", "Riva"),
		Supplies: 9, Stages: 10, Gold: 38, Opening: noonOpening, Guests: []EnemyKind{freshPie, fallingDrip, loopingBall}, Words: []string{
			"Quarry Prince: My castle is almost finished.",
			"Riva: The same wave takes it every noon.",
			"Tau: There is no tomorrow here, so come with us.",
			"Quarry Prince: Not before it is finished.",
			"Riva: The wave takes everything, ours too.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Quarry Prince")},
			{"wave", loseTowers(2)},
			{"perfects", perfectsInARow(14)},
			{"noheal", winWithoutHealing()},
			{"time", winWithin(75 * time.Second)},
		}},
	{Set: setByID("supper"), After: "noon", Quest: "august_hat", Forks: yesterdayForks("Garden", "Kitchen", "Emil"),
		Supplies: 9, Stages: 10, Gold: 38, Opening: supperOpening, Guests: []EnemyKind{oldSleepwalker, oldLamplighter, lateToast}, Words: []string{
			"The Tablecloth: Nobody leaves this table tonight.",
			"Tau: We only want to take our friends home.",
			"The Tablecloth: When they get up, the evening is over.",
			"The Tablecloth: So I cover you up as well.",
			"Riva: One perfect costly pull, and no glass falls.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Tablecloth")},
			{"glasses", Goal{"Pull the Tablecloth off without a crash", func(r *Run) bool { return r.Hero.Deeds.Glasses > 0 }, noStatus}},
			{"drifted", onlyRoad("Take only the kitchen way")},
			{"perfects", perfectsInARow(16)},
			{"healthy", winHealthy(60)},
		}},
}

func putToSleep(n int) Goal {
	return Goal{"Put the Night Mayor to sleep twice", func(r *Run) bool { return r.Hero.Deeds.Naps >= n }, noStatus}
}

func loseTowers(n int) Goal {
	return Goal{fmt.Sprintf("Let the wave take %d towers", n), func(r *Run) bool { return r.Hero.Deeds.Towers >= n }, noStatus}
}

// lastCollection is fought at five to six, before the post office.
var lastCollection = Area{
	Set: &Set{
		ID: "closing", Name: "The Last Collection", Place: "The Last Collection", Color: "#A9B8FF", Spark: "#F4F6FF",
		Boss: postmaster,
	},
	After: "supper", Quest: "free_chair", Stages: 1, Gold: 14, Duel: true,
	Won: "Somebody rang", Lost: "Postmaster Snail: Come back yesterday.",
	Words: []string{"Emil: What lands on him twice dries his trail."}, // the rest was said before the fight
	Challenges: []Challenge{
		{bossKey, Goal{textRing, func(r *Run) bool { return r.Hero.Deeds.Rang }, noStatus}},
		{"dry", Goal{"Dry his trail 3 times", func(r *Run) bool { return r.Hero.Deeds.Dried >= 3 }, noStatus}},
		{"noheal", winWithoutHealing()},
		{"time", winWithin(40 * time.Second)},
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
	{"supper_ready", "Little one", "Tell the big people that supper is ready.", beatFoes(20, "lane"), Reward{Gold: 420, Supplies: 6}, "They came, and they were not big at all."},
	{"august_hat", "Nana Flake", "My August is in there without a hat.", landCostly(60, "noon"), Reward{Gold: 440, Supplies: 6}, "He is a bit sunburnt, but he is home."},
	{"free_chair", "Emil", "Please keep the chair next to me free.", winFights(15, "supper"), Reward{Gold: 460, Supplies: 6}, "Nobody sat on it, thank you."},
}

// yesterdaySpots lie on four postcards, and the road is a silver trail.
var yesterdaySpots = []Spot{
	{Key: "archway", Name: "Tiebreaker", At: Point{52, 332}},
	{Key: "busstop", Name: "Bus Stop", At: Point{172, 252}, Way: []Point{{104, 292}}, Host: true, Lines: []string{"Little one: The bus came yesterday, it always does."}},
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
	{Key: "perfects", Name: "To the Minute", Text: "Finish 500 moves perfectly in Yesterday", Need: 500, count: perfectsDone},
	{Key: "narrow", Name: "Five to Six", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Best Day Ever", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "All Grown Up", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Home by Supper", Text: "Finish every challenge of this world", count: challengesDone},
}

var yesterdayFinds = []Part{
	{Key: "torch", Area: "lane", Name: "Torch", Clue: "Night Mayor: Who is Eventide?",
		Speaker: "Night Mayor", Line: "I am tired now, please take me home."},
	{Key: "calendar", Area: "noon", Name: "Calendar with one page", Clue: "On the page: The day before the first case ever.",
		Speaker: "Quarry Prince", Line: "I want a tomorrow, so take me along.",
		Before: Scene{Key: "one_page", Slides: []Slide{{Key: "past_lastpage", Lines: []string{"It was lying under the sand."}}}}},
	{Key: "blotting", Area: "supper", Name: "Blotting paper", Clue: "Emil, back then: I hope he says yes.",
		Speaker: "Tablecloth", Line: "Get up, but leave one chair free."},
}

// yesterdayVisits come after the finds.
var yesterdayVisits = []Scene{
	{Key: "which_bowl", After: "lane", Slides: []Slide{
		{Key: "stove", Lines: []string{"Riva: Which bowl is yours?", "Tau: The one with the crack, you know that."}},
	}},
	{Key: "stopped_writing", After: "supper", Slides: []Slide{
		{Key: "past_posted", Lines: []string{"Emil: He never came, so I stopped writing."}},
	}},
}

var (
	yesterdayArrival = Scene{Key: "yesterday", Slides: []Slide{
		{Key: "past_glasshouse", Lines: []string{"Nana Flake: The Postmaster took our August back.", "Ship: The blue is gone as well, and so is the laugh."}},
		{Key: "past_gate", Lines: []string{"Emil: He puts everything back as it was.", "Emil: He calls that place Yesterday."}},
		{Key: "past_keeper", Lines: []string{"Postmaster Snail: Yesterday it was all still on time.", "Tau: Our friends are in there and want to go home."}},
		{Key: "past_smaller", Lines: []string{"Riva: Do not look at my knees.", "Tau: My scarf has grown."}},
		{Key: "past_smaller", Lines: []string{"Riva: And your coat has no patches yet."}},
		{Key: "past_smaller", Lines: []string{"On the sign: You are as old here as you were then.", "Riva: The longer we stay, the more we forget."}},
	}}
	laneOpening = Scene{Key: "lane_opening", Slides: []Slide{
		{Key: "past_lane", Lines: []string{"Hopper: I am still an egg, please be careful.", "Tau: That is the Night Mayor, and he is seven."}},
	}}
	noonOpening = Scene{Key: "noon_opening", Slides: []Slide{
		{Key: "past_noon", Lines: []string{"Everybody laughs at the same place every noon.", "Riva: That boy with the shovel is the Quarry King."}},
	}}
	// supperOpening is the beginning that the two never had.
	supperOpening = Scene{Key: "supper_opening", Slides: []Slide{
		{Key: "past_twodoors"},
		{Key: "past_wall", Lines: []string{"Riva: Somebody on the other side is humming."}, Button: "Knock"},
		{Key: "past_wall", Stands: 2500 * time.Millisecond},
		{Key: "past_peep", Lines: []string{"Riva: Hello, I live next door."}},
		{Key: "past_then", Lines: []string{"Emil: That is our table, before anybody lost a case.", "Emil: And that one with the pen is me."}},
	}}
	// fiveToSix comes before the first fight at the post office.
	fiveToSix = Scene{Key: "five_to_six", Slides: []Slide{
		{Key: "past_five", Lines: []string{"Postmaster Snail: I put everything back as it was.", "Riva: Nobody here asked you for that."}},
		{Key: "past_pocket", Lines: []string{"Postmaster Snail: I was late once and never again.", "Tau: Let them go home, please."}},
		{Key: "past_five", Lines: []string{"Postmaster Snail: First I deliver this last letter.", "Riva: It has no name on it."}},
		{Key: "past_five", Lines: []string{"Postmaster Snail: Tomorrow it will be late again."}},
	}}
	yesterdayEnding = Scene{Key: "at_six", Slides: []Slide{
		{Key: "past_crack", Lines: []string{"Postmaster Snail: Nobody has ever rung at this door."}},
		{Key: "past_crack", Lines: []string{"Postmaster Snail: No name means nobody can have it."}, Button: "Read the address"},
		{Key: "past_envelope", Lines: []string{"Tau: To the one who always brings the post."}, Stands: 3 * time.Second},
		{Key: "past_six"},
		{Key: "past_six", Lines: []string{"Postmaster Snail: Nobody writes to me.", "Emil: I did."}},
		{Key: "past_letter"},
		{Key: "past_letter", Lines: []string{"Postmaster Snail: I am on time."}},
		{Key: "past_reverse"},
		{Key: "past_reverse", Lines: []string{"Postmaster Snail: I only have the one."}},
		{Key: "past_rain", Lines: []string{"Night Mayor: I have my beard back."}},
		{Key: "past_apart", Lines: []string{"Ship: There is no more room at this table.", "Riva: Then we put the wall in the middle."}},
		{Key: "past_inlay"},
		{Key: "past_beside", Lines: []string{"Emil: I kept the seat free.", "Postmaster Snail: I wiped my foot."}},
		{Key: "past_arrived", Lines: []string{"Riva: Somebody should mop that.", "Tau: Tomorrow."}},
		{Key: "past_ask_first"},
		{Key: "post_logbook", Lines: []string{"No case, one letter.", "Delivered on time."}},
	}}
	// secondShip is there in the morning after the end.
	secondShip = Scene{Key: "second_ship", After: "closing", Slides: []Slide{
		{Key: "past_another_morning", Lines: []string{"Agreeable: You are right, whatever it is."}},
	}}
)

// dawns are told in the morning, once what they wait for has happened.
var dawns = []Scene{secondShip}

// yesterday is the whole world.
var yesterday = World{
	ID: "yesterday", Name: "Yesterday", Areas: yesterdayAreas, Finale: lastCollection, Spots: yesterdaySpots, Twice: true,
	After: "postoffice", Rank: 22, Arrival: yesterdayArrival, Meeting: fiveToSix, Ending: yesterdayEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: yesterdayTale, Aims: Aims{
		Fly:   "Fly to Yesterday",
		Find:  "Bring everybody home from yesterday",
		Fight: "Ring at the Postmaster's door",
		Done:  "The letter has arrived",
	}, Achievements: yesterdayAchievements,
}

// yesterdayEvenings and yesterdayMornings are what is said on board meanwhile.
var (
	yesterdayEvenings = []lineOfDay{
		{Key: "act14_soup", World: "yesterday", Lines: []string{"Riva: Your soup has been warm since yesterday."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("closing") }},
		{Key: "act14_name", World: "yesterday", Lines: []string{"Riva: I nearly called you by the wrong name.", "Tau: I would have come anyway."}, When: until("closing")},
		{Key: "act14_closer", World: "yesterday", Lines: []string{"Emil: I can see the letterbox from here.", "Tau: Would you like to go closer?"}, When: until("closing")},
		{Key: "act14_early", World: "yesterday", Lines: []string{"Postmaster Snail: Good morning, I am early.", "Riva: It is the middle of the night."}, When: since("closing")},
	}
	yesterdayMornings = []lineOfDay{
		{Key: "morning_writes", World: "yesterday", Lines: []string{"Postmaster Snail: Somebody writes to you as well."}, When: since("closing")},
	}
)
