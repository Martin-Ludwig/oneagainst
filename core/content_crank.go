package core

import "time"

// All names, texts and numbers of the sixth act of the sixth saga: a drawer full of things that
// wait for their day, and a crank. The rules are in crank.go.

const (
	bandWaits  = 2 * time.Second // from the costly hit until it snaps back
	bandShakes = 700 * time.Millisecond
	bandFoe    = 50 // percent of the hit that stretched it
	bandHero   = 1  // HP

	knotEvery = 7 * time.Second // the Knot of Bands
	knotThin  = 2 * time.Second
	knotLets  = 11 // damage before the power
	knotOpen  = 2 * time.Second
	knotMore  = 25 // percent

	bitTurns = 6 * time.Second // Spare Key
	bitShows = 1500 * time.Millisecond
	bitHolds = 50 // percent, for the skills of whoever the bit belongs to
	bitMore  = 25 // percent, for the others
	bitless  = 20 // percent faster, below a third

	clips     = 4  // the Sugar Coach
	clipSlows = 5  // percent
	sugarFast = 10 // percent for the heroes, below two thirds
	lidSlower = 30 // percent, below a third, and only big moves
	lidHarder = 20 // percent

	snapKey  = "bands_on_the_foe"
	bitKey   = "past_the_bit"
	bandSeen = "band_seen"

	textThatWasMine      = "Tau: Ow. That was mine."
	textTheySnapBack     = "Riva: They snap back at whoever was hit last. Hit him quickly, and he gets it instead."
	textItsThinNow       = "Speck: It's thin now! Hit it!"
	textStillForty       = "The Knot of Bands: We are still forty. One of us is new and very nervous."
	textThreeOfThese     = "Spare Key: Just in case, I brought three of these."
	textMuchLighter      = "Spare Key: Oh. That is much lighter."
	textKnockOffTheClips = "Speck: Knock off the clips! Then it can't go so fast."
	textVerySweet        = "Baker: There are twelve of us in here, and it's very sweet!"
	textWhyIsNobody      = "Countess Crumb: Drive on! Why is nobody driving?"
)

var guideBands = guideText{"bands", "Rubber bands", "A costly hit stretches a band. Two seconds later it snaps back at whoever was hit last."}

// The skills of the bosses are plain, their rules make the difference.
var knotofbandsSkills = []*Skill{
	{ID: "knotofbands_twang", Name: "Twang", Slot: Auto, Color: "#D87850", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Twang", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "knotofbands_let_go", Name: "Let Go", Slot: Free, Color: "#F0D8A0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Let Go", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var sparekeySkills = []*Skill{
	{ID: "sparekey_click", Name: "Click", Slot: Auto, Color: "#A8A090", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Click", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "sparekey_wrong_lock", Name: "Wrong Lock", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Wrong Lock", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var sugarcoachSkills = []*Skill{
	{ID: "sugarcoach_clatter", Name: "Clatter", Slot: Auto, Color: "#E8E8F0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Clatter", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "sugarcoach_shut_the_lid", Name: "Shut the Lid", Slot: Free, Color: "#D8A848", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Shut the Lid", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	bandsTape   = kindOf("square", "tape_measure").strong(9)
	bandsWindup = kindOf("clockwork", "windup").strong(9)
	keysBattery = kindOf("bands", "battery").strong(10)
	keysCuckoo  = kindOf("clockwork", "cuckoo_bird").strong(10)
	keysMaster  = kindOf("innercell", "master_key").strong(10)
)

var crankAreas = []Area{
	{Set: setByID("bands"), Also: []func() Trick{newKnot, newBands}, Hails: []string{"Battery: I'm either full or empty. Shall we find out?"},
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Left, Maybe", "Right, Maybe"}, Line: "Battery: I'd go left. But I might be empty, so ask again."},
		Supplies: 9, Stages: 10, Gold: 71, Guests: []EnemyKind{bandsTape, bandsWindup}, Words: []string{
			"Speck: The way to the back goes right through them.",
			"The Knot of Bands: We hold together, whatever happens. There are forty of us.",
			"Tau: And what are you holding?",
			"The Knot of Bands: We used to know. It was something important, and we were told not to let go.",
			"Riva: I told you that. It was a bag of flour. I used it up years ago.",
			"The Knot of Bands: That cannot be true. We would have noticed. Nobody gets past.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Knot of Bands")},
			{"snap", counted(snapKey, 12, "Have 12 bands hit the foe")},
			{"drifted", onlyRoad("Always take the way on the right")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("keys"), Also: []func() Trick{newKnot, newBands}, Hails: []string{"Old Manual: Step one. I'll say it in all eight languages, so please sit down."}, After: "bands",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Step One", "Step Eight"}, Line: "Old Manual: Turn left. For all other languages, turn right."},
		Supplies: 9, Stages: 10, Gold: 72, Guests: []EnemyKind{keysBattery, keysCuckoo, keysMaster}, Words: []string{
			"Riva: We're looking for a small brass crank.",
			"Spare Key: Just in case you are thieves, I have to say no. Nothing has ever left this drawer.",
			"Tau: But everything in here is waiting to be needed. And now somebody needs it.",
			"Spare Key: I fit the door of a house that was pulled down. If things can leave, what am I for?",
			"Riva: I couldn't throw you away either.",
			"Spare Key: Then you will understand that I have to stand here.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Spare Key")},
			{"bit", counted(bitKey, 10, "Hit Spare Key 10 times past his bit")},
			{"drifted", onlyRoad("Always take the other languages")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var crankFinale = Area{
	Set: &Set{
		ID: "coach", Name: "The Lid", Place: "The Edge", Color: "#E8E8F0", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "sugar_coach", Name: "Sugar Coach", HP: 370, Power: 19, Pause: 450 * time.Millisecond},
	},
	After: "keys", Stages: 1, Gold: 30, Duel: true, Also: []func() Trick{newKnot, newBands}, Opening: crankTooHeavy,
	Words: []string{
		"Riva: Who's in there?",
		"Countess Crumb: Twelve people who could not pay for their light. They can work it off at my court.",
		"Tau: Let them out.",
		"Countess Crumb: Give me the crank, and I shall think about it. Otherwise we are leaving.",
		"Riva: Then we'll stop your coach.",
	},
	Challenges: []Challenge{
		{bossKey, beatBoss("Sugar Coach")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(26 * time.Second))},
	},
}

var crankNights = map[string][]Night{
	"bands": {
		{
			Name:     "Somebody tidied up",
			Foes:     []EnemyKind{kindOf("bands", "battery"), kindOf("bands", "battery"), bandsTape, kindOf("bands", "dried_pen")},
			Champion: kindOf("bands", "battery").as("Fullest Battery", 170, "basic_blade", "bands_charge", "basic_heavy"),
		},
		{
			Name:     "Just one more",
			Foes:     []EnemyKind{kindOf("bands", "dried_pen"), bandsWindup, kindOf("bands", "dried_pen"), bandsTape},
			Champion: kindOf("bands", "dried_pen").as("Final Line", 155, "basic_jab", "bands_ink", "basic_kick"),
		},
	},
	"keys": {
		{
			Name:     "Chapter eight",
			Foes:     []EnemyKind{kindOf("keys", "old_manual"), kindOf("keys", "old_manual"), keysBattery, keysMaster},
			Champion: kindOf("keys", "old_manual").as("Thickest Manual", 180, "basic_blade", "keys_manual", "basic_guard"),
		},
		{
			Name:     "Family of keys",
			Foes:     []EnemyKind{keysMaster, keysCuckoo, keysMaster, keysBattery},
			Champion: keysMaster.as("Rustiest Key", 160, "basic_jab", "keys_ring", "basic_heavy"),
		},
	},
}

// crankTale holds nothing up.
var crankTale = Tale{
	{"make_them_snap", "Battery", "Could you make fifteen bands snap? I'd like to feel something.", countUp(snapKey, 15, "bands", "Let 15 bands snap", "bands"), Reward{Gold: 1060, Supplies: 6},
		[]string{"Battery: When one of them snaps, it tickles, and then I know that I'm not empty."},
		[]string{"Battery: Fifteen! Or none. I get plus and minus mixed up."}},
	{"one_line_left", "Dried Pen", "Would you give me something to write about? I've got one line left.", winFights(15, "bands"), Reward{Gold: 1060, Supplies: 6},
		[]string{"Dried Pen: I've been saving it for something good. Win a few fights, and maybe one of them's worth it."},
		[]string{"Dried Pen: I used it. It says: \"They came in, and it was fun.\" Now I can lie down."}},
	{"related_to_me", "Master Key", "Could you ask them if they're related to me?", beatFoes(20, "keys"), Reward{Gold: 1080, Supplies: 6},
		[]string{"Master Key: Somebody in this drawer must be family. They only tell the truth after a fight."},
		[]string{"Master Key: I've got a cousin! He doesn't fit anything either. We're having lunch on Friday."}},
}

var crankSpots = []Spot{
	{Key: "drawerseam", Name: "The Rug", At: Point{52, 344}},
	{Key: "boxshop", Name: "The Fallen Box", At: Point{136, 348}, Host: true, Lines: []string{"Shopkeeper: The prices are the same as up there. The coins are bigger, so bring somebody to help."}},
	{Key: "gentle_bow", Name: "Bow", At: Point{216, 332}, Stop: &Stop{
		Before: "bands", At: Point{216, 312}, Touch: Point{216, 300}, Gold: 150,
		Hint:  "A bow tied from a rubber band",
		Text:  "Somebody was bored, and very gentle.",
		Later: "Now there is a second one next to it.", When: since("bands"),
	}},
	{Key: "bands", From: "boxshop", At: Point{300, 336}, Way: []Point{{216, 332}}},
	{Key: "lock_without_door", Name: "Lock", At: Point{372, 308}, Stop: &Stop{
		Before: "keys", At: Point{372, 288}, Touch: Point{372, 280}, Supplies: 5,
		Hint:  "A lock without a door",
		Text:  "It opens, and nothing happens.",
		Later: "Somebody has oiled it anyway.", When: since("keys"),
	}},
	{Key: "keys", From: "bands", At: Point{452, 332}, Way: []Point{{372, 308}}},
	{Key: "coach", From: "keys", At: Point{540, 316}},
}

var crankAchievements = []Achievement{
	{Key: "foes", Name: "Odds and Ends", Text: "Meet 250 foes under the old sun", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Perfect Fit", Text: "Finish 300 moves perfectly under the old sun", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Just in Case", Text: "Win a fight with 10 HP or less left", Need: 1, count: narrowWins},
	{Key: "master", Name: "Good Tenant", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Nothing Thrown Away", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "A Place in the Sun", Text: "Finish every challenge of this world", count: challengesDone},
}

var crankFinds = []Part{
	{Key: "last_page", Area: "bands", Name: "Last page of a manual", Clue: "Step nine says: Call somebody who knows about it.",
		Lines: []string{
			"The Knot of Bands: There was no flour. So what do we hold now?",
			"Riva: Could you hold the drawer? It always slides shut, and people get stuck in here.",
			"The Knot of Bands: That is important. We shall not let go.",
		}},
	{Key: "key_tag", Area: "keys", Name: "Key tag", Clue: "It says: Front door, old house. Somebody drew a small sun next to it.",
		Lines: []string{
			"Riva: May we look behind you now?",
			"Spare Key: Please do. I have never seen anybody take something out. I should like to watch.",
		}},
}

var crankVisits = []Scene{
	{Key: "the_crank", After: "keys", Slides: []Slide{
		{Key: "crank_tried_on_everything", Lines: []string{
			"Tau: That's the crank that you tried on everything.",
			"Riva: On everything except the stove.",
		}},
		{Key: "crank_in_her_hand", Stands: 3 * time.Second},
		{Key: "crank_i_know_now", Lines: []string{
			"Riva: I know now where it's from. It squeaked every morning at six.",
			"Riva: I was living behind the wall, and nobody was supposed to know. I was afraid that it'd give me away.",
			"Riva: So I unscrewed it and put it in here. After that it was nice and quiet, and I forgot about it.",
		}},
		{Key: "crank_that_was_you", Lines: []string{
			"Speck: That was you?",
			"Riva: Yes.",
		}},
		{Key: "crank_he_says_nothing", Stands: 3 * time.Second},
		{Key: "crank_a_screw_missing", Lines: []string{
			"Riva: There's a screw missing.",
			"Speck: The Countess wears one on her finger. So she's known it all along.",
		}},
		{Key: "crank_lift", Button: "Lift"},
	}},
}

var (
	crankArrival = Scene{Key: "good_for_something", Slides: []Slide{
		{Key: "crank_good_for_something", Lines: []string{
			"Tape Measure: Welcome to the drawer! And what are you good for?",
			"Tau: That depends on the day.",
			"Tape Measure: Then you'll like it here. Everybody here is good for something, as soon as somebody needs it.",
		}},
		{Key: "crank_what_for", Lines: []string{
			"Riva: I put all of this in here myself.",
			"Tau: What for?",
			"Riva: In case somebody needs it one day. I couldn't tell any of them that it was over.",
		}},
	}}
	crankTooHeavy = Scene{Key: "too_heavy_for_me", Slides: []Slide{
		{Key: "crank_too_heavy_for_me", Lines: []string{
			"Countess Crumb: How kind of you to carry it. It was always too heavy for me.",
			"Speck: You knew where it was, and you let us sit in the dark!",
			"Countess Crumb: I knew where it was, and I sold candles. One gets used to a certain way of life.",
		}},
	}}
	crankEnding = Scene{Key: "twelve_people_out", Slides: []Slide{
		{Key: "crank_i_have_the_key", Lines: []string{"Countess Crumb: You have the coach, and I have the key."}},
		{Key: "crank_over_the_gap", Lines: []string{
			"Countess Crumb: If I drop it, nobody will ever open that lid. I would like the crank now.",
			"Riva: Take it. The sun can wait, and they can't.",
		}},
		{Key: "crank_a_bit_sticky", Lines: []string{"Baker: We're a bit sticky, but we're fine."}},
		{Key: "crank_hat_back_on", Lines: []string{
			"Speck: You didn't even think about it.",
			"Riva: No.",
		}},
		{Key: "crank_terrible_draught", Lines: []string{"Countess Crumb: There is a terrible draught in here."}},
		{Key: "crank_the_door_shuts", Stands: 3 * time.Second},
		{Key: "crank_two_empty_chairs", Lines: []string{
			"Fenna: They've been gone since breakfast. Ship, do you know where they are?",
			"Ship: They are behind the stove, and the small door has just been locked.",
			"Fenna: Then the stove has to come out. All of it, and right now.",
		}},
		{Key: "crank_nobody_hears", Lines: []string{
			"Riva: They were supposed to know before Sunday. We were going to tell them.",
			"Tau: Now they do know. And they won't wait until Sunday.",
		}},
		{Key: "crank_logbook", Lines: []string{"Twelve people out. One crank gone, and one door."}},
	}}
	crankAfter = Scene{Key: "after_nobody_will_look", Slides: []Slide{
		{Key: "crank_nobody_will_look", Lines: []string{"Countess Crumb: Up here nobody will look. Nobody has ever dared to climb the sun."}},
	}}
)

// crankWorld is all of the place.
var crankWorld = World{
	ID: "oldsun", Name: "Under the Old Sun", Areas: crankAreas, Finale: crankFinale, Spots: crankSpots,
	After: "rug", Rank: 57, Arrival: crankArrival, Ending: crankEnding,
	Table: "spoon_matchbox_table", Blanket: halfABlanket, Host: crankTale, Aims: Aims{
		Fly: "Riva: The big drawer's on the other side of the rug. Shall we look inside?",
		Each: []string{
			"Find the handle in the drawer",
			"Ask the one who guards everything",
		},
		Fight: "Carry the crank to the stove",
		Done:  "Find out what is falling from the sky",
	}, Achievements: crankAchievements,
}

var (
	crankEvenings = []lineOfDay{
		{Key: "act47_its_thursday", World: "oldsun", Lines: []string{
			"Tau: It's Thursday.",
			"Riva: Then bring the small thimble.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["bands"] > 0 && !p.beaten("coach") }},
		{Key: "act47_never_threw_out", World: "oldsun", Lines: []string{
			"Speck: There are more people in your drawer than in our whole harbour.",
			"Riva: I never throw anybody out.",
		}, When: since("bands"), Soon: true},
		{Key: "act47_move_over_a_bit", World: "oldsun", Lines: []string{
			"Tau: The Old Captain's kick used to work, didn't it?",
			"Riva: Yes. It made the crank jump on by one tooth. After I took it, a kick was only a kick.",
			"Tau: And I kicked it a hundred times.",
			"Riva: Do you still want to sit next to me?",
			"Tau: Move over a bit. The soup's on that side.",
		}, When: since("coach"), Soon: true},
	}
	crankMornings = []lineOfDay{
		{Key: "morning_put_this_aside", World: "oldsun", Lines: []string{"Spare Key: I put this aside for somebody. Just in case, I think that it was for you."}},
	}
)

// crankAct is all of it.
var crankAct = Act{
	World: crankWorld,
	Gems: []Gem{
		{Set: setByID("bands"), Stone: "Scapolite", Talk: "It splits the light in two.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
		{Set: setByID("keys"), Stone: "Staurolite", Talk: "It grows in the shape of a cross.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"bands": "Tape Measure: That's exactly half a loaf. I measured it twice.",
		"keys":  "Spare Key: Keep the tin. You never know.",
	},
	Rare:   []string{"bands_charge", "keys_manual"},
	Nights: crankNights,
	Bosses: map[string]Master{
		"bands": {Moves: knotofbandsSkills, Trick: newKnotOfBands},
		"keys":  {Moves: sparekeySkills, Trick: newSpareKey},
		"coach": {Moves: sugarcoachSkills, Trick: newSugarCoach},
	},
	Finds:    crankFinds,
	Visits:   crankVisits,
	Voices:   []string{"Baker", "Small Smith"},
	Evenings: crankEvenings,
	Mornings: crankMornings,
	Gossip:   []Hearsay{},
	Last:     addition{Scene: crankAfter, In: crankEnding.Key, Lead: "This was that night, on top of the stove."},
	Region:   "Small Skies", Planet: Planet{Key: "oldsun", Veil: "small"},
	Guide: []lesser{
		{guideBands, bandSeen, "follow"},
	},
}
