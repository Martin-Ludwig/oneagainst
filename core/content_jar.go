package core

import "time"

// All names, texts and numbers of the fifth act of the seventh saga: shelves full of minutes that
// belong to other people. The rules are in borrow.go, jar.go and now.go.

const (
	borrowEvery = 3 // every third costly move lands at once
	borrowTwice = 2 // and the next pressed skill loads that much longer

	jarLess  = 20 // percent, while the Fullest Jar is closed
	JarOpens = 4 * time.Second
	jarMore  = 20 // percent, while it is open

	DoorShuts   = 3 * time.Second // Nearly
	doorHalves  = 50              // percent of a basic hit
	JarsEvery   = 6 * time.Second // below two thirds
	jarsGive    = 1               // energy, for a jar that is caught
	BreathTakes = 6 * time.Second // below a third
	BreathOpen  = 4 * time.Second
	CoughStops  = 2 * time.Second

	nowLasts = 17 * time.Second // the fight that nobody wins
	nowLeast = 10               // HP that are always left

	borrowKey  = "moves_borrowed"
	byBorrow   = "beaten_by_a_borrowed_move"
	borrowSeen = "borrow_seen"

	textBorrowed        = "Nearly: That one's borrowed. You get it right now, and you wait for it later."
	textOneMoment       = "Nearly: Yes? Hello? One moment."
	textThrowThemOver   = "Riva: Throw them over here. I've got a good arm."
	textListenEverybody = "Nearly: Now. Listen, everybody."
	textTipOfMyTongue   = "Nearly: Sorry. It was right on the tip of my tongue."
	textNow             = "Rush Hour: Now."
	textAndNow          = "Rush Hour: And now."
	textAlsoNow         = "Rush Hour: And also now."
)

var guideBorrowed = guideText{"borrowed", "Borrowed time", "Every third costly move lands at once, and the next skill takes twice as long. Foes borrow as well."}

// The skills of the bosses are plain, their rules make the difference.
var fullestjarSkills = []*Skill{
	{ID: "fullest_jar_clink", Name: "Clink", Slot: Auto, Color: "#E88898", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Clink", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "fullest_jar_whole_wedding", Name: "Whole Wedding", Slot: Free, Color: "#F8E8C8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Whole Wedding", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var nearlySkills = []*Skill{
	{ID: "nearly_almost", Name: "Almost", Slot: Auto, Color: "#8C6848", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Almost", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "nearly_deep_breath", Name: "Deep Breath", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Deep Breath", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	cuckooLabel  = kindOf("mail", "label").strong(11)
	cuckooSpring = kindOf("millworks", "loose_spring").strong(11)
	cuckooBird   = kindOf("clockwork", "cuckoo_bird").strong(11)
)

var jarAreas = []Area{
	{Set: setByID("cuckoohouse"), Also: []func() Trick{newKnot, newBorrow}, Hails: []string{"Jam Jar: Please don't open me. I'm somebody's birthday."},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Birthdays", "The Mondays"}, Line: "Label: On the left are the birthdays. They sing if you wake them."},
		Supplies: 9, Stages: 10, Gold: 82, Guests: []EnemyKind{cuckooLabel, cuckooSpring, cuckooBird}, Words: []string{"Fullest Jar: There's a whole wedding in me, and I'm not sharing the cake."}, Challenges: []Challenge{
			{bossKey, beatNamed("Fullest Jar")},
			{"borrowed", counted(byBorrow, 3, "Finish 3 foes with a borrowed move")},
			{"drifted", onlyRoad("Always take the Mondays")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var jarFinale = Area{
	Set: &Set{
		ID: "notneeded", Name: "Not Needed", Place: "The Shelves", Color: "#F0D070", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "nearly", Name: "Nearly", HP: 330, Power: 13, Pause: 450 * time.Millisecond},
	},
	After: "cuckoohouse", Stages: 1, Gold: 35, Duel: true, Won: TextVictory, Also: []func() Trick{newKnot}, Opening: jarOnlyEleven,
	Words: []string{
		"Riva: You used to live in the big clock at Midnight. You're the cuckoo.",
		"Nearly: The Timekeeper stopped it for so long that I fell out of practice. Then it struck twelve at last.",
		"Nearly: I took a deep breath, and I was still breathing in when it was over. Nobody even knows I was there.",
		"Tau: I'm sorry. But Fenna can't finish her story any more, and that's because of you and us.",
		"Tau: We've been bringing your minutes back, just as we promised. You promised us Thursday.",
		"Nearly: You'll get it back, and Fenna will get hers. But first I want to call twelve, just once.",
		"Riva: Everybody's waiting now, Nearly. Please step away from the shelf.",
		"Nearly: I can't. If I take one out now, it all falls down. I'm so close.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Nearly")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(34 * time.Second))},
	},
}

var jarNights = map[string][]Night{
	"cuckoohouse": {
		{
			Name:     "Fresh from the shelf",
			Foes:     []EnemyKind{kindOf("cuckoohouse", "jam_jar"), kindOf("cuckoohouse", "jam_jar"), cuckooSpring, cuckooLabel},
			Champion: kindOf("cuckoohouse", "jam_jar").as("Sweetest Jar", 180, "basic_blade", "cuckoohouse_jam", "basic_heavy"),
		},
		{
			Name:     "Everything gets a name",
			Foes:     []EnemyKind{cuckooLabel, cuckooBird, cuckooLabel, kindOf("cuckoohouse", "jam_jar")},
			Champion: cuckooLabel.as("Longest Name", 165, "basic_jab", "cuckoohouse_lid", "basic_kick"),
		},
	},
}

// jarTale holds nothing up.
var jarTale = Tale{
	{"pay_it_back", "Jam Jar", "Could you borrow some time? I'd like to see it paid back.", countUp(borrowKey, 10, "cuckoohouse", "Land 10 borrowed moves", "moves"), Reward{Gold: 1220, Supplies: 6},
		[]string{"Jam Jar: Nearly only ever borrows. I'd like to see ten minutes that somebody pays back."},
		[]string{"Jam Jar: You paid every one of them back. I'm going to tell him that it's possible."}},
	{"a_proper_name", "Label", "I'd love to give everybody a proper name, but they won't hold still.", beatFoes(20, "cuckoohouse"), Reward{Gold: 1220, Supplies: 6},
		[]string{"Label: Knock twenty of them over, and I'll stick something nice on each."},
		[]string{"Label: One of them's called Upside Down now. That was my mistake, but he likes it."}},
}

var jarSpots = []Spot{
	{Key: "ferrydoor", Name: "The Mill", At: Point{52, 344}},
	{Key: "soupferry", Name: "The Ferry", At: Point{136, 348}, Host: true, Lines: []string{"Fenna: There's soup on the ferry, and there's always a chair for you."}},
	{Key: "jar_without_sound", Name: "Jar", At: Point{216, 332}, Stop: &Stop{
		Before: "cuckoohouse", At: Point{216, 312}, Touch: Point{216, 300}, Gold: 150,
		Hint:  "A jar with no sound in it",
		Text:  "On the label it says \"Hush\".",
		Later: "The jar is gone, and Madame Hush has left a thank-you note.", When: since("notneeded"),
	}},
	{Key: "cuckoohouse", From: "soupferry", At: Point{300, 336}, Way: []Point{{216, 332}}},
	{Key: "notneeded", From: "cuckoohouse", At: Point{372, 308}},
}

var jarAchievements = []Achievement{
	{Key: "foes", Name: "Jar by Jar", Text: "Meet 250 foes behind the little door", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "On the Dot", Text: "Finish 300 moves perfectly behind the little door", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "One Second to Spare", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Every Minute Counts", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Kept and Labelled", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Friday at Last", Text: "Finish every challenge of this world", count: challengesDone},
}

var jarFinds = []Part{
	{Key: "row_of_labels", Area: "cuckoohouse", Name: "A row of labels", Clue: "Every one of them says \"Not needed, I think\".",
		Lines: []string{"Riva: He's built something in the middle of the room. It looks like a night."}},
}

// towerDoor is where the two hold the door, once. No map, guide or list knows it.
var towerDoor = Area{
	Set: &Set{
		ID: "towerdoor", Name: "The Tower Door", Place: "The Tower Door", Color: "#8C84B8", Spark: "#FFF0C0",
		Boss: EnemyKind{ID: "rushhour", Name: "Rush Hour", HP: 900, Power: 20, Pause: time.Second, Skills: []string{"basic_jab"}, trick: newRushHour},
	},
	Stages: 1, Also: []func() Trick{newKnot},
}

// afterJars is for what comes right after the end of the world, one scene after the other.
func afterJars(p *Profile) bool { return p.has("take_it_anyway") }

var jarVisits = []Scene{
	{Key: "hold_the_door", After: "notneeded", When: afterJars, Fight: &towerDoor, Slides: []Slide{
		{Key: "jar_they_all_want_to_go_home", Lines: []string{
			"Nearly: They all want to go home, and they all want to go first.",
			"Nearly: If they get out of this door, then every day there ever was is going to happen today.",
			"Riva: Then nobody gets out. We hold the door.",
		}},
		{Key: "jar_me_first", Lines: []string{"Rush Hour: Me first! And me first! And me first!"}},
		{Key: "jar_one_after_the_other", Button: "Hold the door", Lines: []string{
			"Tau: One after the other, please.",
			"Rush Hour: There isn't any after. It's all at once.",
			"Riva: Same as always, Tau. You start, and I finish.",
		}},
	}},
	{Key: "it_doesnt_take_turns", After: "notneeded", When: afterJars, Slides: []Slide{
		{Key: "jar_on_the_stairs", Lines: []string{
			"Riva: Whatever you knocked over was up again before it was my turn.",
			"Tau: I know. So I hurried, and that made it worse.",
			"Riva: We didn't do anything wrong. It just doesn't take turns.",
		}},
		{Key: "jar_a_good_little_door", Lines: []string{"Nearly: There. That's going to hold for a few nights. It's a good little door."}},
		{Key: "jar_very_small", Stands: 3 * time.Second},
	}},
	{Key: "a_hat_on_a_duck", After: "notneeded", When: afterJars, Slides: []Slide{
		{Key: "jar_a_hat_on_a_duck", Lines: []string{"Fenna: The captain sneezed, and his hat landed on a duck. And I laughed so hard that I fell in."}},
		{Key: "jar_better_with_the_end", Lines: []string{"Nearly: It's a lot better with the end."}},
	}},
	{Key: "two_bowls", After: "notneeded", Evening: true, When: func(p *Profile) bool { return p.has("a_hat_on_a_duck") }, Slides: []Slide{
		{Key: "jar_both_got_your_name", Lines: []string{
			"Nearly: I wanted to bring these two myself. They've both got your name on them, Riva.",
			"Riva: Mine? But I'm not missing anything.",
			"Nearly: This is what the very first door cost. It says \"First breakfast, for two\".",
		}},
		{Key: "jar_first_breakfast", Button: "Open it"},
		{Key: "jar_he_swaps_the_bowls", Stands: 4 * time.Second},
		{Key: "jar_the_shiny_spoon", Stands: 4 * time.Second},
		{Key: "jar_the_one_with_the_crack", Lines: []string{
			"Riva: You took the one with the crack, so that I got the good one.",
			"Tau: I was hoping that you hadn't seen that.",
			"Riva: I had seen it. I'd only forgotten. And then I went and mended it.",
		}},
		{Key: "jar_should_have_told_you", Lines: []string{
			"Tau: I should have told you. It was easier to say \"on Friday\".",
			"Riva: And I should have asked before I fixed your bowl.",
			"Tau: I asked Nearly whose minute he'd keep, and I didn't ask twice. It was yours, the whole time.",
		}},
		{Key: "jar_red_dot_to_his_thumb", Stands: 3 * time.Second},
		{Key: "jar_by_myself", Lines: []string{
			"Tau: And that one?",
			"Riva: I don't know yet. I'd like to open this one by myself.",
		}},
		{Key: "jar_logbook", Lines: []string{"One minute back. It was ours."}},
	}},
}

var (
	jarArrival = Scene{Key: "a_good_ending", Slides: []Slide{
		{Key: "jar_the_captain_sneezed", Lines: []string{
			"Fenna: So I was on my very first ferry, and the captain sneezed, and then...",
			"Fenna: I don't know how it goes on. It's got a good ending, I remember liking it.",
		}},
		{Key: "jar_she_puts_the_spoon_down", Stands: 2 * time.Second},
		{Key: "jar_end_of_a_story", Lines: []string{
			"Tau: The Miller, the Keeper, and now Fenna. They've all lost the end of a story.",
			"Riva: And each time we'd just been through one of his doors.",
			"Tau: He said that nobody needed those minutes.",
		}},
		{Key: "jar_look_inside", Button: "Look inside"},
		{Key: "jar_a_label_on_every_one", Lines: []string{"Riva: He's put a label on every single one of them."}},
	}}
	jarOnlyEleven = Scene{Key: "only_eleven_more", Slides: []Slide{
		{Key: "jar_only_eleven_more", Lines: []string{
			"Tau: What is that?",
			"Nearly: It's midnight. It's going to be mine, I only need eleven more.",
		}},
	}}
	jarEnding = Scene{Key: "take_it_anyway", Slides: []Slide{
		{Key: "jar_never_asked_any", Lines: []string{"Nearly: I never asked any of them. I wrote \"not needed\" on it, and then I believed it."}},
		{Key: "jar_take_it", Button: "Take it"},
		{Key: "jar_take_it_anyway", Lines: []string{
			"Nearly: This is Fenna's. It says that she laughed so hard that she fell in.",
			"Tau: Doesn't your midnight fall down now?",
			"Nearly: Yes. Take it anyway.",
		}},
		{Key: "jar_midnight_falls_over", Stands: 3 * time.Second},
		{Key: "jar_right_at_the_bottom", Lines: []string{
			"Riva: Where are they all going?",
			"Nearly: To the big clock. That's where minutes go when they don't know who they belong to.",
			"Nearly: Thursday's last one is with them. I'd put it right at the bottom.",
		}},
	}}
	jarAfter = Scene{Key: "after_which_cake", Slides: []Slide{
		{Key: "jar_which_cake", Lines: []string{"Auntie Once: \"Please be at the table with the cake.\" How nice. I wonder which cake I mean."}},
	}}
)

// jarWorld is all of the place.
var jarWorld = World{
	ID: "littledoor", Name: "The Little Door", Areas: jarAreas, Finale: jarFinale, Spots: jarSpots,
	After: "underneath", Rank: 64, Arrival: jarArrival, Ending: jarEnding,
	Table: "hatchlight", Blanket: halfABlanket, Host: jarTale, Aims: Aims{
		Fly:   "Fenna: Could you find out how my story ends?",
		Each:  []string{"Find out who paid for the doors"},
		Fight: "Get the minutes back",
		Done:  "Carry the jars home",
	}, Achievements: jarAchievements,
}

var (
	jarEvenings = []lineOfDay{
		{Key: "act54_tell_her_story_again", World: "littledoor", Lines: []string{
			"Tau: Fenna tried to tell her story again tonight.",
			"Riva: Then let's go and get her the end of it.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["cuckoohouse"] > 0 && !p.beaten("notneeded") }},
		{Key: "act54_longer_every_time", World: "littledoor", Lines: []string{
			"Tau: Fenna's telling the story again.",
			"Riva: Then sit down. It gets longer every time.",
		}, When: since("notneeded"), Soon: true},
	}
	jarMornings = []lineOfDay{
		{Key: "morning_lost_the_end", World: "littledoor", Lines: []string{"Fenna: I've caught us some breakfast. There's a good story to it, but I've lost the end."}},
		{Key: "morning_nearly_breakfast", World: "littledoor", Lines: []string{"Nearly: Good morning. It's nearly breakfast."}, When: since("notneeded")},
	}
)

// jarAct is all of it.
var jarAct = Act{
	World: jarWorld,
	Gems: []Gem{
		{Set: setByID("cuckoohouse"), Stone: "Rhodochrosite", Talk: "It looks like jam that somebody stirred.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"cuckoohouse": "Label: May I write something on the lid? It looks so empty.",
	},
	Rare:   []string{"cuckoohouse_shelf"},
	Nights: jarNights,
	Bosses: map[string]Master{
		"cuckoohouse": {Moves: fullestjarSkills, Trick: newFullestJar},
		"notneeded":   {Moves: nearlySkills, Trick: newNearly},
	},
	Finds:    jarFinds,
	Visits:   jarVisits,
	Voices:   []string{"Nearly", "Rush Hour", "Riva", "Shopkeeper"},
	Evenings: jarEvenings,
	Mornings: jarMornings,
	Gossip: []Hearsay{
		{"notneeded", []string{"Lookout: There's rain coming out of a window in Midnight. Only the one window."}},
		{"notneeded", []string{"Trader: I'd buy a minute. I've got three customers who'd pay for five."}},
	},
	Last:   addition{Scene: jarAfter, In: jarEnding.Key, Lead: "This was that night, in a goldfish bowl."},
	Region: "Lost Minutes", Planet: Planet{Key: "littledoor", Veil: "small"},
	Guide: []lesser{
		{guideBorrowed, borrowSeen, "haste"},
	},
}
