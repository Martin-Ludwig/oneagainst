package core

import "time"

// All names, texts and numbers of the eighth act of the third saga, its end: a table at
// which everybody agrees. The rules are in table.go.

const (
	AgreeFull    = 4 // so often the same skill, and it is forgotten
	AgreeOthers  = 2 // so many others bring it back
	AgreeForgets = 8 * time.Second

	MaitreShows  = 6 * time.Second // his sign foretells one of our skills
	maitreWrites = 6 * time.Second
	maitreWrong  = 20 // percent more damage of everything that he did not foretell

	speechThirds = 3                              // pressed skills that end the speech
	toastLost    = Pause(1200 * time.Millisecond) // so long he looks for his place then

	agreeHeals    = 10              // percent of a hit that she gets back in the beginning
	callsFrom     = 2.0 / 3         // of her HP
	callEvery     = 1.0 / 12        // of her HP
	callOpens     = 3 * time.Second // so long she takes more damage after a call
	callHurts     = 25              // percent more
	unlitHurts    = 25              // percent more of skills that do not glow
	disagreeWaits = 10 * time.Second

	agreementKey = "agreement" // a skill glowed once, opens the page of the guide
	forgotKey    = "forgot"
	otherKey     = "unlit_skills"
	speechKey    = "speeches_cut"

	breakfastKey = "breakfast" // which ship is right, saved with its answer: never rename it

	textSuitsYou   = "Agreeable: You always use this one. It suits you."
	textItsGone    = "Tau: I knew how to do that a moment ago, and now it's gone."
	textDoElse     = "Riva: Then do something else until it comes back."
	textYouOrdered = "The Maître: You ordered this. You have only forgotten."
	textAndFinally = "The Toast: And finally, for the first time,"
	textWhatNow    = "Agreeable: What should I do now? Please tell me."
	textDisagree   = "Disagree"
)

var guideAgreement = guideText{"agreement", "Agreement", "The skill you use most glows and always ends perfectly. Use it too often and you forget it for a while."}

// callsOf are what comes from the table, one after the other.
var callsOf = [...]string{
	"Baron Magpie: Four coins, and that is my last word.",
	"Inspector Stamp: I do have an objection.",
	"Madame Hush yawns so loudly that a glass falls over.",
	"Admiral Puddle: My crew does not like the soup.",
}

// disagreements are what every press of the last button says. In the fifth one Riva turns
// her head after the line, without a word.
var disagreements = [...][]string{
	{"Tau: You're wrong about this.", "Agreeable: You are", "Tau: And I'm still here."},
	{"Tau: The bathrobe was much too small."},
	{"Riva: You ironed my cape, and I liked the creases."},
	{"Tau: I ate two breakfasts every day, so nobody would be sad. I couldn't do up my coat.", "Agreeable: I did not know that."},
	{"Tau: I do the same as you. I say yes to everyone, and then Riva has to say no for me."},
	{"Riva: And look, we've told you all that, and we're all still sitting here."},
	{"Tau: And your toast was too dark.", "Agreeable: The toast was very good, actually."},
}

// Disagreements is how often the last button is pressed.
const Disagreements = len(disagreements)

// toastSkills are a small one and the speech, which begins again at once.
var toastSkills = []*Skill{
	{ID: "toast_clink", Name: "Little Clink", Slot: Auto, Color: "#E8C878", Spark: "#FFFFF0", Stages: []Move{
		{Name: "Little Clink", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "toast_speech", Name: "The Speech", Slot: Free, Color: "#F4E4C0", Spark: "#FFFFFF", Cooldown: time.Second, Stages: []Move{
		{Name: "The Speech", Time: 9 * time.Second, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 40}}},
	}},
}

var maitreSkills = []*Skill{
	{ID: "maitre_little_bow", Name: "Little Bow", Slot: Auto, Color: "#E8E8F0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Little Bow", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "maitre_house_rule", Name: "House Rule", Slot: Free, Color: "#F4D8A8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "House Rule", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var agreeableSkills = []*Skill{
	{ID: "agreeable_soft_napkin", Name: "Soft Napkin", Slot: Auto, Color: "#A8DCD0", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Soft Napkin", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "agreeable_please_stay", Name: "Please Stay", Slot: Free, Color: "#F4D8A8", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Please Stay", Time: 1700 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	concordApplause = kindOf("avenue", "applause").strong(25)
	concordUsher    = kindOf("mesmer", "usher").strong(25)
	tableCoaster    = kindOf("concord", "coaster").strong(25)
	tableRaised     = kindOf("hall", "raised_hand").strong(25)
	tableDumpling   = kindOf("kitchen", "dumpling").strong(25)
)

// tableAreas are on board of the white ship. The last one is its finale.
var tableAreas = []Area{
	{Set: setByID("concord"), After: "corridor", Rank: 32, Opening: tableArrival, Trick: newAgreement,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Carpet", "Side Door"}, Line: "Usher: The carpet, please. That door's for people in a hurry."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{concordApplause, concordUsher}, Words: []string{
			"The Maître: Good evening. Yes, it is through there. No, you may not.",
			"The Maître: And you will have the soup.",
			"Tau: I haven't asked anything yet.",
			"The Maître: You were about to ask if you may see your friends. They are eating.",
			"Riva: We've come to take them home.",
			"The Maître: Nobody here wants to go home. I know that, because I answered for them.",
			"The Maître: You are sitting at the two ends of the table, with a candle.",
			"Riva: That's too far away from him.",
			"The Maître: That is not the answer I have written down. Sit, please, or I shall have to seat you.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Maître")},
			{"other", counted(otherKey, 15, "Use 15 costly skills that do not glow")},
			{"drifted", onlyRoad("Always take the Side Door")},
			{"perfects", perfectsInARow(11)},
			{"healthy", winHealthy(90)},
		}},
	{Set: setByID("table"), After: "concord", Trick: newAgreement,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Along the Table", "Under the Table"}, Line: "Riva: Nobody's looking under there. I'd go that way."},
		Supplies: 9, Stages: 10, Gold: 44, Guests: []EnemyKind{tableCoaster, tableRaised, tableDumpling}, Words: []string{
			"The Toast: Dear friends, dear friends of friends, dear chairs.",
			"The Toast: Before I begin, let me thank everybody for agreeing with us.",
			"Riva: Magpie, get up. We're here to fetch you.",
			"The Toast: I also thank the lady for her interruption, which did not happen.",
			"Tau: When does your speech end?",
			"The Toast: It does not. As long as I speak, everybody has to stay in their seat, and that makes her happy.",
			"The Toast: Which brings me to the tablecloth.",
			"Tau: Riva, would you like to interrupt him?",
			"Riva: I've wanted to since the chairs.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Toast")},
			{"speech", counted(speechKey, 3, "Cut the Toast short 3 times")},
			{"noheal", winWithoutHealing()},
			{"perfects", perfectsInARow(9)},
			{"time", winWithin(68 * time.Second)},
		}},
	{Set: &Set{
		ID: "tablehead", Name: "The Head of the Table", Place: "The Head of the Table", Color: "#A8DCD0", Spark: "#F4FFFC",
		Boss: EnemyKind{ID: "agreeable", Name: "Agreeable", HP: 370, Power: 33, Pause: 450 * time.Millisecond},
	}, After: "table", Trick: newAgreement, Stages: 1, Gold: 18, Duel: true, Opening: tableMeeting, Won: "They are all still here", Words: []string{
		"Agreeable: Is it not lovely? There are two hundred people here, and nobody is crying.",
		"Riva: Nobody's saying anything, either.",
		"Agreeable: You are right. So please stay.",
		"Tau: We're taking our friends home. They've got a village, and a shop, and a bed they like.",
		"Agreeable: Then they will wake up. One will say that the soup is thin, and one will say that it is not.",
		"Agreeable: By morning they will all be gone. I have seen it. I had a ship full of people once.",
		"Tau: What happened?",
		"Agreeable: I agreed with each of them, and they left, one after another.",
		"Agreeable: So now I keep the table long and the doors closed. Please do not make me ask you twice.",
		"Riva: She means it. She'd rather have them like this than lose them.",
	}, Challenges: []Challenge{
		{bossKey, beatBoss("Agreeable")},
		{"noheal", winWithoutHealing()},
		{"perfects", perfectsInARow(7)},
		{"time", winWithin(29 * time.Second)},
	}},
}

var tableNights = map[string][]Night{
	"concord": {
		{
			Name:     "Dress code",
			Foes:     []EnemyKind{kindOf("concord", "napkin_ring"), kindOf("concord", "napkin_ring"), concordUsher, kindOf("concord", "coaster")},
			Champion: kindOf("concord", "napkin_ring").as("Tightest Ring", 145, "concord_spoon", "concord_napkin", "basic_guard"),
		},
		{
			Name:     "Polite applause",
			Foes:     []EnemyKind{concordApplause, concordApplause, kindOf("concord", "coaster"), concordUsher},
			Champion: concordApplause.as("Slowest Applause", 150, "basic_blade", "concord_coat", "basic_heavy"),
		},
	},
	"table": {
		{
			Name:     "Flowers first",
			Foes:     []EnemyKind{kindOf("table", "centerpiece"), kindOf("table", "centerpiece"), tableRaised, tableCoaster},
			Champion: kindOf("table", "centerpiece").as("Tallest Centerpiece", 150, "basic_blade", "table_glass", "basic_heavy"),
		},
		{
			Name:     "Small stains",
			Foes:     []EnemyKind{tableCoaster, tableDumpling, tableCoaster, kindOf("table", "centerpiece")},
			Champion: tableCoaster.as("Cleanest Coaster", 145, "basic_jab", "table_salt", "basic_guard"),
		},
	},
}

// tableTale holds nothing up.
var tableTale = Tale{
	{"wrong_door", "Usher", "Could you go in through the wrong door for me, just once? I'd like to see what happens.", beatFoes(20, "concord"), Reward{Gold: 660, Supplies: 6},
		[]string{"Usher: I've shown two hundred people to their seats, and I haven't got one myself."},
		[]string{"Usher: You really did it, and the hall is still standing."}},
	{"lost_yawn", "Madame Hush", "Please make some noise, dear. I am so well rested that I cannot sleep.", landCostly(40, "table"), Reward{Gold: 680, Supplies: 6},
		[]string{"Madame Hush: Something is missing in me. I think it was a yawn."},
		[]string{"Madame Hush: Aah. That was a good yawn. Thank you, dear."}},
}

// tableSpots open the ship on the right.
var tableSpots = []Spot{
	{Key: "wishes", Name: "Book", From: "threeship", At: Point{380, 306}, Hidden: true, Stop: &Stop{
		Before: "concord", At: Point{380, 298}, Touch: Point{396, 260}, Gold: 150,
		Hint:  "A wishing book for guests",
		Text:  "Everybody wrote: As you like.",
		Later: "The new page is full, on both sides.", When: since("tablehead"),
	}},
	{Key: "concord", From: "threeship", At: Point{432, 330}, Way: []Point{{380, 306}}},
	{Key: "place_cards", Name: "Cards", From: "concord", At: Point{484, 344}, Hidden: true, Stop: &Stop{
		Before: "table", At: Point{484, 352}, Touch: Point{484, 380}, Supplies: 5,
		Hint:  "Two place cards touch",
		Text:  "One says You, and the other one says You Too.",
		Later: "Somebody has written real names on them.", When: wentTo("table"),
	}},
	{Key: "table", From: "concord", At: Point{536, 330}, Way: []Point{{484, 344}}, Hidden: true},
	{Key: "in_a_row", Name: "Three ships", From: "table", At: Point{560, 282}, Hidden: true, Stop: &Stop{
		Before: "tablehead", After: "tablehead", At: Point{564, 276}, Touch: Point{588, 262}, Supplies: 5,
		Hint: "Three ships, side by side",
		Text: "Agreeable: I disagreed twice today, once with a cloud.",
		More: []string{
			"Actually: I was wrong on Tuesday. It was interesting.",
			"Ship: They stay for dinner now, both of them.",
		},
	}},
	{Key: "tablehead", From: "table", At: Point{484, 278}, Way: []Point{{560, 282}}, Hidden: true},
}

var tableFinds = []Part{
	{Key: "coat_check", Area: "concord", Name: "Coat check", Clue: "On the hangers: a yawn, a ruler, a price tag and a tiny crew.",
		Lines: []string{"The Maître: I did not see that coming. How refreshing. What will you do next?"}},
	{Key: "bay_leaf", Area: "table", Name: "Bay leaf", Clue: "It is the only thing here that tastes of something.",
		Lines: []string{"The Toast: I have nothing more to say."}},
}

var tableVisits = []Scene{
	{Key: "handed_in", After: "concord", Slides: []Slide{
		{Key: "table_cloakroom", Lines: []string{
			"Riva: So this is what they had to hand in. That's Hush's yawn.",
			"Tau: Can we carry all of it?",
			"Riva: You take the ruler, I'll take the yawn.",
		}},
	}},
	{Key: "scarf_back", After: "table", Slides: []Slide{
		{Key: "table_napkin", Lines: []string{"Tau: I don't want to look like a dinner guest any more."}, Button: "Take the scarf back"},
		{Key: "table_crooked", Lines: []string{"Riva: It's crooked now.", "Tau: Good."}},
	}},
}

var (
	tableArrival = Scene{Key: "good_manners", Slides: []Slide{
		{Key: "table_no_end", Lines: []string{
			"Agreeable: Everybody has agreed to stay, even you.",
			"Riva: Nobody asked us.",
			"Agreeable: You would have said yes, so I did not trouble you with the question.",
		}},
		{Key: "table_magpie", Lines: []string{
			"Tau: Magpie, how much is this fork?",
			"Baron Magpie: It is fine as it is.",
			"Tau: You'd never say that. You once sold me my own button.",
		}},
		{Key: "table_hush_and_stamp", Lines: []string{
			"Riva: She isn't yawning, and he hasn't got a single objection.",
			"Tau: Inspector, I walked in without wiping my feet.",
			"Inspector Stamp: Quite right.",
			"Tau: Something's wrong with them.",
		}},
		{Key: "table_opinions", Lines: []string{
			"Agreeable: My mother told me that I am often wrong. I have thought about it for a long time.",
			"Agreeable: People have opinions, then they quarrel, and then they go home.",
			"Agreeable: Here nobody has any opinions, so nobody has to go.",
			"Riva: What did you do with their opinions?",
			"Agreeable: They are in the cloakroom. They were very heavy.",
		}},
		{Key: "table_folded", Lines: []string{
			"Tau: How did that get there?",
			"Riva: She folded it, and you let her.",
			"Tau: She was being so nice about it.",
			"Riva: I know. That's how she got all of them.",
		}},
	}}
	tableMeeting = Scene{Key: "two_ends", Slides: []Slide{
		{Key: "table_two_chairs", Lines: []string{
			"Agreeable: This far apart you cannot quarrel.",
			"Riva: This far apart I can't even hear him.",
		}},
	}}
	tableEnding = Scene{Key: "still_arguing", Slides: []Slide{
		{Key: "table_she_laughs", Lines: []string{"Riva: Now she's done it. She's got an opinion."}},
		{Key: "table_moved_apart", Lines: []string{
			"Old woman: Can somebody pass me the salt? I've been sitting next to it for days.",
			"Inspector Stamp: That chair is in the way. That one too. Oh, this is wonderful.",
			"Baron Magpie: You are welcome to buy it.",
		}},
		{Key: "table_small_oven", Lines: []string{"Foundry Mother: Listen to that. They're home, all three of them."}},
		{Key: "table_three_at_night", Lines: []string{
			"Actually: The correct breakfast is a potato.",
			"Agreeable: You are right, and I am making toast.",
			"Actually: You cannot agree with me and make toast.",
			"Agreeable: I believe I can.",
			"Ship: The soup has been on since four.",
		}},
		{Key: "table_open_doors", Lines: []string{
			"Riva: Should we tell them that it's the middle of the night?",
			"Tau: Tomorrow.",
			"Riva: And which of them is right about breakfast?",
		}, Choices: []string{"Soup", "Toast", "A potato"}, Asks: breakfastKey},
		{Key: "table_salt_back", Stands: 2 * time.Second},
		{Key: "table_a_little_salt", Lines: []string{
			"Tau: Today it needs a little salt.",
			"Riva: Take some. I've put it in the middle of the table.",
		}},
		{Key: "table_second_bell", Stands: 2 * time.Second},
		{Key: "table_no_tin", Lines: []string{"Emil: There's no tin today. I've looked three times, and once under the mat."}},
		{Key: "table_logbook", Lines: []string{"Three ships, one breakfast.", "We are still arguing."}},
	}}
	afterTable = Scene{Key: "after_three_hats", Slides: []Slide{
		{Key: "table_three_hats", Lines: []string{"Emil: Has anybody ever said thank you to whoever leaves us those tins?"}},
	}}
)

var (
	tableEvenings = []lineOfDay{
		{Key: "act23_our_soup", World: "ships", Lines: []string{"Emil: Our soup's got too much of everything in it. I'm so glad to be back."},
			When: func(p *Profile) bool { return p.LostInARow > 0 && wentTo("concord")(p) && !p.beaten("tablehead") }},
		{Key: "act23_how_are_you", World: "ships", Lines: []string{
			"Tau: Nobody there asked me how I am.",
			"Riva: How are you?",
			"Tau: Tired, and a bit angry.",
			"Riva: Good. That's two more than they had.",
		}, When: func(p *Profile) bool { return wentTo("concord")(p) && !p.beaten("tablehead") }, Soon: true},
		{Key: "act23_turnip_soup", World: "ships", Lines: []string{
			"Riva: He knew what I was going to say.",
			"Tau: Then say something else.",
			"Riva: Turnip soup, on a Tuesday.",
		}, When: func(p *Profile) bool { return p.beaten("concord") && !p.beaten("tablehead") }},
		{Key: "act23_my_sister", World: "ships", Lines: []string{"Ship: She is my sister. Please bring her along when you come back."},
			When: func(p *Profile) bool { return p.beaten("table") && !p.beaten("tablehead") }},
	}
	tableMornings = []lineOfDay{
		{Key: "morning_what_i_like", World: "ships", Lines: []string{"Emil: I packed what I like this time. I hope you like it too."}, When: wentTo("concord")},
	}
)

// tableAct is all of it.
var tableAct = Act{
	Sequel: &Sequel{
		World: "ships", Area: "concord", Last: "tablehead", From: "concord", Scene: tableArrival,
		Aim: "Find our friends", Each: []string{"Find our friends", "Get a word in at the table", "Disagree with her, and stay"},
		Home: tableEnding, Done: "Three ships argue about breakfast", Gentle: true,
	},
	Areas: tableAreas,
	Spots: tableSpots,
	Host:  tableTale,
	Gems: []Gem{
		{Set: setByID("concord"), Stone: "Talc", Talk: "It's so soft I couldn't haggle with it.", Text: "%d Shield", Effect: Effect{Do: doApply, Status: Shield, Amount: 2, To: bySelf}},
		{Set: setByID("table"), Stone: "Sodalite", Talk: "There's salt in it. Nobody will pass it to you.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
	},
	Tins: map[string]string{
		"concord": "They all thanked me for taking it, at exactly the same time.",
		"table":   "It stood at my place, with my name on it.",
	},
	Rare:   []string{"concord_nothanks", "table_speech"},
	Nights: tableNights,
	Bosses: map[string]Master{
		"concord":   {Moves: maitreSkills, Trick: newMaitre},
		"table":     {Moves: toastSkills, Trick: newToast},
		"tablehead": {Moves: agreeableSkills, Trick: newAgreeable},
	},
	Finds:  tableFinds,
	Visits: tableVisits,
	Voices: []string{"Usher", "Agreeable", "The Toast", "The Maître"},
	Outfits: []outfit{
		{scene: tableArrival.Key, figure: "hero_napkin"}, {scene: "scarf_back", figure: "hero_dinner"}, {scene: tableEnding.Key, figure: "hero_towel"},
		{scene: tableArrival.Key, figure: "partner_napkin", hers: true}, {scene: "scarf_back", figure: "partner_dinner", hers: true}, {scene: tableEnding.Key, figure: "partner_feather", hers: true},
	},
	Souvenirs: []Souvenir{{"second_bell", tableEnding.Key}},
	Evenings:  tableEvenings,
	Mornings:  tableMornings,
	Gossip: []Hearsay{
		{"concord", []string{"Trader: A swan bought a chair from me and then stood next to it all day."}},
		{"tablehead", []string{"Smith: Our ships came by today and argued over my roof. The baby loved it."}},
	},
	Last:  addition{Scene: afterTable, In: tableEnding.Key, Lead: "This was at the hatch, before anybody was awake."},
	Guide: []lesser{{guideAgreement, agreementKey, "twice"}},
}
