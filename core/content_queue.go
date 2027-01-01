package core

import (
	"fmt"
	"time"
)

// All names, texts and numbers of the second act of the third saga: a queue in front of an
// open door. It lies on a road that later acts go on with. The rule of its boss is in
// queue.go, smoothAct puts everything together.

const (
	mannersWait   = 2 * time.Second
	mannersAdd    = 25  // percent that his next move is harder, below half of his HP twice
	pushFrom      = 0.5 // of his bar
	shockLasts    = 3 * time.Second
	shockLastsLow = 1500 * time.Millisecond
	shockHurts    = 1.5 // times the damage

	insistMove = 1 // the skill with which he opens the fight

	textDontPush    = "Doorman: Please don't push in while I'm bowing."
	textInsistTwice = "Doorman: From now on I'll insist twice as hard."
	textYouPushed   = "Doorman: You pushed me, and everybody saw it."
	TextOutraged    = "Outraged"
)

// PlaceInLine says how many are still in front, the heroes included.
func PlaceInLine(n int) string {
	ending := "th"
	if n <= 3 { // no queue here is longer than ten
		ending = [...]string{"st", "nd", "rd"}[n-1]
	}
	return fmt.Sprintf("%d%s in line", n, ending)
}

// doormanSkills are polite.
var doormanSkills = []*Skill{
	jab("doorman_aside", "Step Aside", "#7CC4C0", "#F4FFF0", 900, 9),
	{ID: "doorman_insist", Name: "I Insist", Slot: Free, Color: "#E8C878", Spark: "#FFFFF0", Cooldown: 5 * time.Second, Stages: []Move{
		{Name: "I Insist", Time: 1800 * time.Millisecond, Energy: -2, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

func init() {
	boss := &setByID("pass").Boss
	boss.insists, boss.Skills, boss.own = true, nil, doormanSkills
}

// queueTicketMan hands out numbers for a queue that does not move.
var queueTicketMan = kindOf("illusion", "ticket_man").strong(26)

// smoothAreas lie on the road that the Agreeable took. There is only the first one so far.
var smoothAreas = []Area{
	{Set: setByID("pass"), Forks: Forks{Before: []int{3, 6, 8}, Names: [2]string{"In Line", "Push Past"}, Lines: []string{
		"Everybody: The queue is on the left. Please don't look right.",
		"Tau: The people on the left are nicer, but the right side is quicker.",
		"Hat Tipper: Whichever you like. After you.",
	}},
		Supplies: 9, Stages: 10, Gold: 38, Midway: Midway{After: 4, Scene: queueMidway}, Counts: true, Guests: []EnemyKind{queueTicketMan}, Hails: []string{
			"Hat Tipper: Good day. I believe I was here before you.",
		}, Words: []string{
			"Doorman: Oh, it's you again. My shoulder still hurts from Neon Alley.",
			"Doorman: Lovely tunnel, isn't it? I came here on holiday and found the door open, with nobody guarding it.",
			"Tau: So you're guarding it now?",
			"Doorman: Of course. Anybody may go in, as soon as one of them goes first. I bow, they bow, and then I wait.",
			"Riva: So they've been bowing since spring. Fine, we'll go first.",
			"Doorman: You came from the very back. If I let you go first, anybody could just walk through a door.",
			"Tau: Isn't that what doors are for?",
			"Doorman: Not while I'm guarding it. You'll have to get past me, but you may have the first move. I insist.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("The Doorman")},
			{"push", pushIn(3)},
			{"drifted", onlyRoad("Choose Push Past at every fork")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
}

// pushIn counts over all runs.
func pushIn(n int) Goal {
	return Goal{Text: fmt.Sprintf("Push past the Doorman %d times", n), reached: func(r *Run) bool { return r.game.Profile.Pushes >= n }, tally: func(p *Profile) int { return p.Pushes }, need: n}
}

// queueNights are what else goes on there.
var queueNights = map[string][]Night{
	"pass": {
		{
			Name:     "Hat day",
			Foes:     []EnemyKind{kindOf("pass", "hat_tipper"), kindOf("pass", "hat_tipper"), kindOf("pass", "queue_tag"), queueTicketMan},
			Champion: kindOf("pass", "hat_tipper").as("Highest Hat", 145, "queue_stick", "queue_tip", "basic_guard"),
		},
		{
			Name:     "Waiting room",
			Foes:     []EnemyKind{kindOf("pass", "folding_chair"), queueTicketMan, kindOf("pass", "folding_chair"), kindOf("pass", "hat_tipper")},
			Champion: kindOf("pass", "folding_chair").as("Kindest Chair", 120, "basic_blade", "queue_turn", "basic_heavy"),
		},
	},
}

// smoothTale holds nothing up.
var smoothTale = Tale{
	{"hold_beard", "First in line", "Could you hold my beard while I bow to everybody?", beatFoes(20, "pass"), Reward{Gold: 540, Supplies: 6}, []string{
		"First in line: Could you hold my beard while I bow to everybody?",
		"First in line: There are ninety of us, and somebody always starts a fight while I'm busy bowing.",
	}, []string{"First in line: I bowed to all ninety, and one of them even bowed back."}},
}

// smoothSpots are one road, and nobody knows yet what lies at the end of it.
var smoothSpots = []Spot{
	{Key: "passfoot", Name: "Tiebreaker", At: Point{64, 316}},
	{Key: "tents", Name: "Tent Camp", At: Point{184, 268}, Way: []Point{{144, 328}}, Host: true, Lines: []string{"Second in line: Please come in. No, really, you first."}, News: []Hearsay{
		{"pass", []string{"Second in line: Everybody's through now, but we still hold the door for each other."}},
	}},
	{Key: "birthrock", Name: "Little rock", At: Point{248, 244}, Stop: &Stop{
		Before: "pass", At: Point{256, 326}, Touch: Point{284, 332}, Gold: 150,
		Hint:  "Somebody was born in this queue",
		Text:  "The girl born here is six, and she has never pushed.",
		Later: "The man at the front has braided his beard now.", When: wentTo("pass"),
	}},
	{Key: "pass", At: Point{282, 212}, Way: []Point{{248, 244}}},
	{Key: "roadbend", Name: "Round the bend", At: Point{448, 256}, Way: []Point{{292, 188}, {352, 184}, {380, 224}}, Soon: true},
	{Key: "roadend", Name: "Far down the road", At: Point{556, 144}, Way: []Point{{496, 268}, {512, 192}}, Soon: true},
}

// smoothAchievements are the long goals there.
var smoothAchievements = []Achievement{
	{Key: "foes", Name: "Pleased to Meet You", Text: "Meet 250 foes on the Smooth Road", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Flawless Manners", Text: "Finish 300 moves perfectly on this road", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "It Was Nothing", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "A Compliment Earned", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Seconds, Please", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Honestly Good", Text: "Finish every challenge of this world", count: challengesDone},
}

var smoothFinds = []Part{
	{Key: "hatband", Area: "pass", Name: "Hatband", Clue: "This hatband has been lifted so often that it shines.",
		Lines: []string{
			"Doorman: All right, you can have the door. Nobody has ever pushed me in the middle of a bow before.",
			"Tau: What will you do now?",
			"Doorman: I've still got four days of holiday. I thought I might sit down.",
		}},
}

var (
	smoothArrival = Scene{Key: "smooth", Slides: []Slide{
		{Key: "pass_horizon", Lines: []string{
			"Ship: This is the next place on my list. The tunnel is open, and nobody goes through.",
			"Tau: Are they waiting for something?",
			"Ship: Yes. Each of them is waiting for the other one to go first.",
		}},
		{Key: "pass_after_you", Lines: []string{
			"First in line: After you, please. I insist.",
			"Second in line: No, after you. I insisted first, back in spring.",
			"First in line: My dear fellow, when I started holding this door, your beard was still short.",
			"Tau: Couldn't you both go at the same time?",
			"First in line: What, squeeze through side by side, like cows?",
		}},
		{Key: "pass_called_me", Lines: []string{
			"Second in line: A white ship told me I'm the most polite man on this mountain. So I can't possibly go first.",
			"First in line: How odd. She told me the same thing.",
			"Riva: I bet she told everybody in this queue.",
		}},
		{Key: "pass_last_place", Lines: []string{
			"Riva: Why are you standing back here?",
			"Tau: A lady asked me to hold her place. That was an hour ago.",
		}},
		{Key: "pass_turn_round", Lines: []string{
			"Riva: Let's just walk to the front and go through.",
			"Second in line: Past all of us? Nobody has pushed in here since spring.",
			"Second in line: If you do, every one of us will have to stand in your way. It's only good manners.",
			"Riva: Fine. Then we'll talk to you one at a time.",
		}},
	}}
	// queueMidway comes after the fourth fight of the first run.
	queueMidway = Scene{Key: "armbands", Slides: []Slide{
		{Key: "pass_armbands", Lines: []string{
			"Swimmer: Is this the queue for the water? Is it far?",
			"Little one: I don't know. I've never been to the front. I was born at that rock back there.",
			"Tau: That's twenty steps from here.",
			"Little one: It's twenty-two. We moved up on my birthday.",
			"Swimmer: You can have one of my armbands! You'll need it when you get there!",
		}},
	}}
	// queueEnd comes after the boss: now everybody may go, and nobody does.
	queueEnd = Scene{Key: "after_you", After: "pass", Slides: []Slide{
		{Key: "pass_nobody_goes", Lines: []string{
			"Tau: The door is free. You can all go now.",
			"First in line: Wonderful. After you.",
			"Second in line: I couldn't possibly go before you.",
		}},
		{Key: "pass_push_in", Lines: []string{
			"Tau: That little girl is six. She's never seen the other side.",
			"First in line: Then she must go first. After her mother, and after her mother's aunt.",
			"Riva: Hold my bag, Tau.",
		}, Button: "Push in"},
		{Key: "pass_mouths_open", Lines: []string{
			"Everybody: Excuse me, there's a queue here.",
			"Riva: I know. It's behind me.",
		}},
		{Key: "pass_after_her", Lines: []string{
			"First in line: Come back here. I want to complain about you.",
			"Second in line: So do I, and I'll go first this time.",
			"Tau: Riva, they're all following you.",
			"Riva: Good. Don't tell them where they are until the last one's inside.",
			"Little one: Twenty-three. Twenty-four. Twenty-five.",
		}},
		{Key: "pass_no_light", Lines: []string{
			"Agreeable: I would light the way for you, but I cannot find the switch for my lamp.",
			"Ship: It is on your left, under the lamp.",
		}},
		{Key: "pass_there_it_is", Lines: []string{
			"Agreeable: You are right. There it is.",
			"Tau: You only met her in Evenfield. How did you know that?",
			"Ship: I do not know how I knew that.",
		}},
		{Key: "pass_logbook", Lines: []string{"One queue, one open door.", "Somebody was rude and pushed in."}},
	}}
	smoothVisits = []Scene{queueEnd}
)

// smooth is the whole world. It has no finale before the road is finished.
var smooth = World{
	ID: "smooth", Name: "The Smooth Road", Areas: smoothAreas, Spots: smoothSpots,
	After: "gate", Rank: 25, Arrival: smoothArrival,
	Table: "hatchlight", Blanket: halfABlanket, Host: smoothTale, Aims: Aims{
		Fly:  "Visit the next place on the list",
		Find: "Get the queue through the door",
		Done: "The whole queue is through",
	}, Achievements: smoothAchievements,
}

// smoothEvenings and smoothMornings are what is said on board meanwhile. What Riva says
// about the other ship comes right after the first trip, because the whole saga needs it.
var (
	smoothEvenings = []lineOfDay{
		{Key: "act17_home_first", World: "smooth", Lines: []string{"Tau: The whole queue let us go home first. It took them ages to decide."}, When: func(p *Profile) bool { return p.LostInARow > 0 && !p.beaten("pass") }},
		{Key: "act17_mend", World: "smooth", Lines: []string{
			"Riva: There's nothing to mend on that white ship. I looked for an hour.",
			"Tau: Did you like it there?",
			"Riva: No. With nothing to mend, I didn't know what to do with my hands.",
		}, Soon: true},
		{Key: "act17_umbrella", World: "smooth", Lines: []string{
			"Riva: You let eleven people go ahead of you today.",
			"Tau: Twelve. One of them came back for his umbrella.",
		}},
	}
	smoothMornings = []lineOfDay{
		{Key: "morning_queue", World: "smooth", Lines: []string{"First in line: We each packed you something. Please open mine second."}},
	}
)

// smoothAct is everything that this act adds to the game.
var smoothAct = Act{
	World: smooth,
	Gems: []Gem{
		{Set: setByID("pass"), Stone: "Zircon", Talk: "The seller insisted that I take this one.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins:     map[string]string{"pass": "I let three people take it before me, and it was still there."},
	Rare:     []string{"queue_push"},
	Nights:   queueNights,
	Moves:    doormanSkills,
	Finds:    smoothFinds,
	Visits:   smoothVisits,
	Voices:   []string{"First in line", "Second in line"},
	Evenings: smoothEvenings,
	Mornings: smoothMornings,
	Outfits: []outfit{
		{scene: smoothArrival.Key, figure: "hero_cane"},
		{scene: queueEnd.Key, figure: "partner_band", hers: true},
	},
	Gossip: []Hearsay{
		{"pass", []string{"Trader: A man held the door open for me until I bought the door from him. That's service."}},
	},
	Last:   addition{Scene: afterQueue, In: queueEnd.Key, Lead: "This was in the tunnel, after everybody had gone."},
	Region: "Quiet Stars", Planet: Planet{Key: "smooth", Veil: "small"},
}
