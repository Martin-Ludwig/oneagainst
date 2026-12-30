package core

import (
	"maps"
	"time"
)

// All names, texts and numbers of the eighth act of the second saga: a parcel that belongs
// to no case, and a post office in the house of a snail. The rules of its bosses are in
// mail.go, content.go puts it together with the others.

const (
	fasterBy    = 10  // percent less time for every move that Night Mail has made
	fasterLate  = 5   // so much more of it below half of his HP
	curveTakes  = 200 // percent of the time in the curve
	derailHurts = 50
	endHurries  = 40 // percent that an end gets faster at the most

	textFaster    = "Night Mail: I'm going faster, but I still brake in the bends."
	textInTheBend = "Riva: So a costly move in a bend tips him over."
	textHoldOn    = "Night Mail: Next stop, hold your hat, hold your hat."
	textWhichEnd  = "String: Whichever end swings is the one you hit."
	textForgotten = "Riva: And the end we forget gets faster."
	textOtherEnd  = "String: My other end says hello, I think."
	textSender    = "On the parcel: From %s"
	textOpenIt    = "Open the parcel"
)

// The questions that the act asks. A later saga comes back to both answers.
const (
	senderKey = "sender" // who the empty parcel is from
	closedKey = "closed" // the one that nobody opens
)

var nightMailSkills = []*Skill{
	{ID: "mail_run", Name: "Express Mail", Slot: Auto, Color: "#E8C060", Spark: "#FFF4C8", Stages: []Move{
		{Name: "Express Mail", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "mail_handcar", Name: "Handcar", Slot: Free, Color: "#6C94BC", Spark: "#FFF4C8", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Handcar", Time: 1300 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 20}}},
	}},
}

// The two ends take turns, so they are the two moves of one skill.
var stringSkills = []*Skill{
	{ID: "string_ends", Name: "Both Ends", Slot: Auto, Color: "#C49C70", Spark: "#FFF0D0", Stages: []Move{
		{Name: "Flick", Time: 700 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 6}}},
		{Name: "Whip", Time: 1700 * time.Millisecond, Energy: 1, Big: true, Effects: []Effect{{Do: doDamage, Amount: 19}}},
	}},
}

func init() {
	for _, all := range [][]*Skill{nightMailSkills, stringSkills} {
		for _, s := range all {
			s.link()
		}
	}
	mail, twine := &setByID("post").Boss, &setByID("waiting").Boss
	mail.drives, mail.Skills, mail.own = true, nil, nightMailSkills
	twine.ends, twine.Skills, twine.own = true, nil, stringSkills
	maps.Copy(nights, postNights)
}

// Those who have come from elsewhere, and the plane that waits for an address. The two last
// ones hit far harder than their power says.
var (
	ticketGuest    = kindOf("illusion", "ticket_man").strong(35)
	letterboxGuest = kindOf("doors", "letterbox").strong(36)
	waitingPlane   = kindOf("post", "paper_plane").strong(36)
	stackGuest     = kindOf("alley", "paper_stack").strong(33)
	understudy     = kindOf("mesmer", "understudy").strong(24)
)

// postAreas are the hall with a thousand shelves and the room where everybody waits.
var postAreas = []Area{
	{Set: setByID("post"), Teaches: Haste, Forks: Forks{Before: []int{2, 6, 8}, Names: [2]string{"Stairs", "Slide"}, Line: "On the sign: Stairs for letters, slide for parcels."},
		Supplies: 9, Stages: 10, Gold: 36, Guests: []EnemyKind{ticketGuest, letterboxGuest}, Hails: []string{
			"Paper Plane: Let me through, I am urgent.",
			"Riva: Where do you have to go?",
			"Paper Plane: Nobody wrote it on me.",
		}, Words: []string{
			"Night Mail: I'm late, so be quick. What have you got? A parcel? Who is it for?",
			"Tau: We don't know. That's what we want to find out.",
			"Night Mail: If there's no name, there's no parcel. No, no, no.",
			"Riva: It's sitting right here.",
			"Night Mail: But not on paper. The rule says it goes on the shelf, so give it here, quick.",
			"Night Mail: I had one like it once. I left it on the counter overnight, and forty people wept on it.",
			"Tau: Why did they weep?",
			"Night Mail: I didn't ask, I had letters to deliver.",
			"Riva: It's waited on a shelf long enough.",
			"Night Mail: Then catch me, quick, before I put it back there.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("Night Mail")},
			{"curve", derail(2)},
			{"drifted", onlyRoad("Take only the slide")},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
		}},
	{Set: setByID("waiting"), After: "post", Quest: "flying", Forks: Forks{Before: []int{3, 7, 8}, Names: [2]string{"Aisle", "Queue"}, Line: "Tau: The queue's slow, but it has better stories."},
		Supplies: 9, Stages: 10, Gold: 36, Opening: waitingOpening, Guests: []EnemyKind{waitingPlane, understudy, stackGuest}, Words: []string{
			"The String: Both my ends hold this parcel shut.",
			"Tau: Everybody here says it's theirs. So we'd like to look inside.",
			"The String: One end wants it. The other end wants it too.",
			"The String: As long as they both pull, nobody has to hear that it was for somebody else.",
			"Riva: That's a lot of work for a bit of string.",
			"The String: I am not a bit of string. I am the reason why forty people sit in one room and talk to each other.",
			"Tau: We'll open it for everybody.",
			"The String: Once I am untied, I am only a bit of string.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("String")},
			{"ends", stopBothEnds()},
			{"perfects", perfectsInARow(5)},
			{"noheal", winWithHeals(5)},
			{"time", hard(winWithin(70 * time.Second))},
		}},
}

func derail(n int) Goal {
	return Goal{Text: "Derail Night Mail twice", reached: func(r *Run) bool { return r.Hero.Deeds.Derailed >= n }}
}

func stopBothEnds() Goal {
	return Goal{Text: "Stop both ends of the String", reached: func(r *Run) bool { return r.Hero.Deeds.Ends == 3 }}
}

// postNights are what else goes on there.
var postNights = map[string][]Night{
	"post": {
		{
			Name:     "Air mail",
			Foes:     []EnemyKind{kindOf("post", "paper_plane"), kindOf("post", "paper_plane"), letterboxGuest, kindOf("post", "glue_bug")},
			Champion: kindOf("post", "paper_plane").as("Longest Flight", 145, "basic_jab", "post_wax", "post_air"),
		},
		{
			Name:     "Glue hour",
			Foes:     []EnemyKind{kindOf("post", "glue_bug"), kindOf("post", "glue_bug").strong(34), ticketGuest.strong(33), kindOf("post", "paper_plane")},
			Champion: kindOf("post", "glue_bug").as("Stickiest Bug", 115, "basic_blade", "basic_guard", "post_air"),
		},
	},
	"waiting": {
		{
			Name:     "This side up",
			Foes:     []EnemyKind{kindOf("waiting", "fragile"), kindOf("waiting", "fragile"), stackGuest, waitingPlane},
			Champion: kindOf("waiting", "fragile").as("Most Fragile", 135, "waiting_end", "waiting_stop", "basic_kick"),
		},
		{
			Name:     "Nine others",
			Foes:     []EnemyKind{understudy, understudy, waitingPlane, kindOf("waiting", "fragile")},
			Champion: understudy.as("Tenth Understudy", 120, "waiting_end", "waiting_chair", "basic_kick"),
		},
	},
}

// postTale is what the two ask for who work there.
var postTale = Tale{
	{"flying", "Night Mail", "Letters are flying about, bring them, quick.", beatFoes(20, "post"), Reward{Gold: 380, Supplies: 5}, []string{
		"Night Mail: There are letters flying about. Somebody left a window open. It's about twenty of them.",
		"Night Mail: Please bring them back, quick, before one lands in somebody's tea.",
	}, []string{"Night Mail: They've all landed, thank you. One was for me. I'll read it later, when I'm not so late."}},
	{"door", "Inspector Stamp", "I quit, and now I would like to hold a door.", beatFoes(20, "waiting"), Reward{Gold: 400, Supplies: 6}, []string{
		"Inspector Stamp: I quit, and now I would like to hold a door. I have shut so many.",
		"Inspector Stamp: It must be safe in there first. I do not wish to hold it for a scuffle.",
	}, []string{"Inspector Stamp: I counted 40 people, and one said hello. I said hello as well. There was no form."}},
}

// postSpots lie around the shell of the snail and before the room with the queue.
var postSpots = []Spot{
	{Key: "folds", Name: "Tiebreaker", At: Point{86, 320}},
	{Key: "counter", Name: "Counter 1", At: Point{244, 308}, Host: true, Lines: []string{"Inspector Stamp: I am only here to hold the door."}, News: []Hearsay{
		{"post", []string{"Inspector Stamp: I have slowed down, like the mail."}},
		{"waiting", []string{"The Archivist: I read my post before I eat it."}},
	}},
	{Key: "blank", Name: "Empty parcel", At: Point{264, 252}, Stop: &Stop{
		Before: "post", At: Point{286, 244}, Touch: Point{300, 244}, Gold: 130,
		Hint: "An empty parcel lies on the counter",
		Text: "It still needs a sender.",
		Asks: &Slide{Key: "post_three", Lines: []string{"It still needs a sender."}, Choices: []string{"Somebody", "Your neighbour", "The ship"}, Asks: senderKey},
	}},
	{Key: "post", From: "counter", At: Point{212, 176}, Way: []Point{{264, 252}}},
	{Key: "numbers", Name: "Ticket machine", At: Point{392, 248}, Stop: &Stop{
		Before: "waiting", At: Point{392, 268}, Touch: Point{392, 268}, Supplies: 4,
		Hint: "A machine prints numbers",
		Text: "Tau: It gave me number 400.",
		More: []string{"Riva: Put it back, we've had that one."},
	}},
	{Key: "waiting", From: "post", At: Point{480, 184}, Way: []Point{{300, 224}, {392, 248}, {472, 232}}},
	{Key: "note", Name: "The note", At: Point{480, 184}, Stop: &Stop{
		Before: "waiting", After: postEnding.Key, At: Point{516, 248}, Touch: Point{520, 260}, Supplies: 5, Still: "post_wall",
		Hint: "It hangs where everybody can read it",
		Text: "On the note: I am sorry, I should have moved over.",
	}},
}

// postAchievements are the long goals there.
var postAchievements = []Achievement{
	{Key: "foes", Name: "Next Window", Text: "Meet 250 foes in the Post Office", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Stamped Straight", Text: "Finish 300 moves perfectly in the Post Office", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Handle With Luck", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Own Key", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Every Shelf", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Return to Sender", Text: "Finish every challenge of this world", count: challengesDone},
}

var postFinds = []Part{
	{Key: "key", Area: "post", Name: "Small key", Clue: "Night Mail: There's one letter the Postmaster can't sort.",
		Lines: []string{
			"Night Mail: It never had a name on it. You'll have to ask around, quick.",
			"Tau: Whom do we ask?",
			"Night Mail: Ask in the waiting room. And bring a chair, it takes a while.",
		},
		Before: Scene{Key: "five", Slides: []Slide{
			{Key: "post_five", Lines: []string{
				"On the shelf stands a small box. It says: Five to six.",
				"Night Mail: That box is the Postmaster's own. He looks into it every night, and it's always empty.",
			}},
		}}},
	{Key: "nameless", Area: "waiting", Name: "The parcel", Clue: "Emil: This one has no case and no name.",
		Lines: []string{
			"The String: Open me at both ends, with everybody watching.",
			"Riva: I could use a good piece of string. For the curtains.",
			"The String: Would I have to hold anything shut?",
			"Riva: Only open.",
		}},
}

var (
	postArrival = Scene{Key: "postoffice", Slides: []Slide{
		{Key: "post_shelf", Lines: []string{
			"Emil: This one has no case and no name. It was on my shelf one morning, behind the moon.",
			"Emil: Sorry, I don't know where it came from.",
			"Riva: It's still warm.",
		}},
		{Key: "post_hands", Lines: []string{
			"Tau: Does anybody know who this is for?",
			"Everybody: That one is for me.",
			"Tau: Oh.",
		}},
		{Key: "post_house", Lines: []string{
			"Riva: The post office must have written it down.",
			"Emil: I'll wait on the ship, I have to dust.",
			"Tau: You dusted this morning.",
			"Emil: Yes. It's a dusty sort of day.",
		}},
		{Key: "post_slide", Lines: []string{
			"Paper Plane: Nobody gets past the shelves in here. There are eleven floors of them.",
			"Tau: Then we take the slide.",
		}},
	}}
	waitingOpening = Scene{Key: "waiting_room", Slides: []Slide{
		{Key: "post_full", Lines: []string{
			"Everybody in here is waiting for this parcel.",
			"Riva: The room gets longer with every guest. It had one window when we came in.",
		}},
		{Key: "post_full", Lines: []string{
			"Quarry King: They forgot to tell me to stop digging, forty-one times. I expect they're sorry about that.",
			"Scrapcat: I was called a cat in an unkind way.",
			"Tau: But you are a cat.",
			"Scrapcat: Yes, but they said it in an unkind way.",
		}},
		{Key: "post_full", Lines: []string{
			"Miss Beige: They laughed, and nobody said a word.",
			"Baron Magpie: I am here for a friend. Do go on, my dear, I am all ears.",
		}},
	}}
	// postEnding waits for the boss and for the wish of the one who holds the door.
	postEnding = Scene{Key: "for_everybody", Slides: []Slide{
		{Key: "post_closer", Lines: []string{
			"Tau: It's for everybody, so everybody looks.",
			"Baron Magpie: I am only looking for my friend.",
		}, Button: textOpenIt},
		{Key: "post_undone"},
		{Key: "post_note"},
		{Key: "post_silent", Lines: []string{
			"It is quite a while before anybody speaks.",
			"Quarry King: So it was for me.",
			"Miss Beige: Oh no, I rather think it was mine.",
			"Scrapcat: It was very kind.",
		}},
		{Key: "post_again", Lines: []string{
			"Tau: Who wrote it?",
			"Riva: I think that's why there's no name on it.",
			"Tau: Because he was ashamed?",
			"Riva: So that it fits everyone.",
		}},
		{Key: "post_wall"},
		{Key: "post_parcels", Lines: []string{"Riva: Which one stays closed for good?"}, Choices: []string{"The soft one", "The rattling one", "The cinnamon one"}, Asks: closedKey},
		{Key: "post_logbook", Lines: []string{"No case, one apology.", "Delivered to everybody."}},
	}}
)

// post is the whole world.
var post = World{
	ID: "postoffice", Name: "The Post Office", Areas: postAreas, Spots: postSpots,
	After: "house", Rank: 21, Arrival: postArrival, Ending: postEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: postTale, Aims: Aims{
		Fly:  "Fly to the Post Office",
		Find: "Find out who the parcel is for",
		Done: "It was for everybody",
	}, Achievements: postAchievements,
}

// postEvenings and postMornings are what is said on board meanwhile.
var (
	postEvenings = []lineOfDay{
		{Key: "act13_cake", World: "postoffice", Lines: []string{"Tau: A cake came without a name on it.", "Riva: Then we cut it for everybody."}, When: lostAt("postoffice", "waiting")},
		{Key: "act13_inside", World: "postoffice", Lines: []string{
			"Emil: May I ask what a post office smells like?",
			"Tau: Would you like to come along next time?",
			"Emil: No, no. I only wanted to know the smell.",
			"Riva: It smells of glue and wet wool.",
			"Emil: Yes. That's what I thought.",
		}, When: since("post")},
		{Key: "act13_said", World: "postoffice", Lines: []string{
			"Riva: Did anybody ever say sorry to you?",
			"Tau: You did, and I wasn't even cross.",
			"Riva: That's not how it works.",
			"Tau: It worked quite well.",
		}, When: told("for_everybody")},
	}
	postMornings = []lineOfDay{
		{Key: "morning_mail", World: "postoffice", Lines: []string{"Night Mail: Here's your breakfast, quick, it's still warm."}, When: since("post")},
	}
)
