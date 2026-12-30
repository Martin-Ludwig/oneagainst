package core

import "time"

// All names, texts and numbers of the last act of the sixth saga: the way up a cold stove,
// and what squeaks every morning at six. The rules are in sunrise.go.

const (
	swingEvery = 5 * time.Second // the lamp, on either side
	swingMore  = 20              // percent, for a foe that stands in the light
	swingFast  = 10              // percent, for the heroes
	lampsToSee = 8               // in one run, from there on the bar of the foe is always there

	sparkEvery = 2   // pressed hits on Captain Flint
	SparksMost = 4   // lamps at the edge of his ring
	sparkMore  = 5   // percent for every lamp
	sparkHis   = 2.5 // percent for every lamp
	flintShows = 200 // percent of the time, for his big moves below a half

	sootSoftens = 67 // percent, the basic attack
	dayFor      = 4 * time.Second
	dayMore     = 25 // percent
	daySlower   = 50 // percent

	candleFirst = 4 * time.Second // Countess Crumb
	candleEvery = 8 * time.Second
	candleFast  = 10 // percent, without one
	crowdMore   = 17 // percent, between two thirds and one third
	fleaFast    = 25 // percent, below a third
	fleaSoft    = 25 // percent

	dayKey       = "daylight_let_in"
	stoveLampKey = "stove_lamps" // lampKey counts those of Match Street too
	swingSeen    = "swing_seen"

	textWatchHisEyes   = "Riva: When you can't see his bar, watch his eyes. They glow before a big one."
	textHelmetOff      = "Captain Flint: I am taking the helmet off. I want to see whom I am fighting."
	textNotSoBright    = "The Soot King: Not so bright, please. I look terrible."
	textMyFingerprint  = "The Soot King: Sorry. That was my fingerprint."
	textCosierLikeThis = "Countess Crumb: It is so much cosier like this."
	textEveryMatch     = "Old Small: All of them! Light every match you've got!"
	textSoManyOfYou    = "Countess Crumb: Since when are there so many of you?"
	textBetweenDresses = "Countess Crumb: Do not look. I am between dresses."
)

var guideSwing = guideText{"swing", "The lamp", "It swings over the ring. Light on the foe makes your hits stronger, light on you makes you faster."}

// The skills of the bosses are plain, their rules make the difference.
var flintSkills = []*Skill{
	{ID: "flint_scrape", Name: "Scrape", Slot: Auto, Color: "#C84030", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Scrape", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "flint_one_good_moment", Name: "One Good Moment", Slot: Free, Color: "#FFE090", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "One Good Moment", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var sootkingSkills = []*Skill{
	{ID: "sootking_smudge", Name: "Smudge", Slot: Auto, Color: "#383440", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Smudge", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "sootking_lights_out", Name: "Lights Out", Slot: Free, Color: "#A8A0B0", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Lights Out", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

var countessSkills = []*Skill{
	{ID: "countess_crank_handle", Name: "Crank Handle", Slot: Auto, Color: "#A85890", Spark: "#FFF8E8", Stages: []Move{
		{Name: "Crank Handle", Time: 900 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "countess_curtsy", Name: "Curtsy, Please", Slot: Free, Color: "#F0D070", Spark: "#FFFFFF", Cooldown: 6 * time.Second, Stages: []Move{
		{Name: "Curtsy, Please", Time: 1800 * time.Millisecond, Energy: -3, Big: true, Effects: []Effect{{Do: doDamage, Amount: 22}}},
	}},
}

// Those who were here before as well, each as strong as it fits the place.
var (
	ovenPepper  = kindOf("sootport", "pepper_guard").strong(12)
	ovenWick    = kindOf("fire", "wick").strong(12)
	ovenToast   = kindOf("fire", "toast").strong(12)
	flueOwl     = kindOf("shadow", "soot_owl").strong(12)
	flueGuard   = kindOf("ovendoor", "match_guard").strong(12)
	flueBellows = kindOf("fire", "bellows").strong(12)
)

var sunriseAreas = []Area{
	{Set: setByID("ovendoor"), Trick: newSwing, Also: []func() Trick{newKnot}, Hails: []string{"Match Guard: I can only get angry once, so I'm waiting for the right moment."}, After: "floor", Rank: 59,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"The Handle", "The Hinge"}, Line: "Wick: The handle's guarded. The hinge only creaks."},
		Supplies: 9, Stages: 10, Gold: 74, Guests: []EnemyKind{ovenPepper, ovenWick, ovenToast}, Words: []string{
			"Captain Flint: Please turn round. I have to say that. The Countess pays me in matches.",
			"Tau: If the sun comes back, you won't need any matches.",
			"Captain Flint: And if it does not come back, my children will be cold tomorrow. Today they are warm.",
			"Riva: How many have you got?",
			"Captain Flint: Four. They sleep in the guardroom, so I would be glad if we could do this quietly.",
		}, Challenges: []Challenge{
			{bossKey, beatNamed("Captain Flint")},
			{"lamps", counted(stoveLampKey, 30, "Light 30 lamps")},
			{"drifted", onlyRoad("Always take the hinge")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("flue"), Trick: newSwing, Also: []func() Trick{newKnot}, Hails: []string{"Soot Mite: Light's only a rumour. My uncle believed in it, and he was a bit odd."}, After: "ovendoor",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Up", "The Other Way"}, Line: "Soot Mite: Up is that way. So is the other one, I'm told."},
		Supplies: 9, Stages: 10, Gold: 75, Guests: []EnemyKind{flueOwl, flueGuard, flueBellows}, Words: []string{
			"Speck: That's the Soot King. He fills up the whole pipe, so no light gets out.",
			"The Soot King: Please do not look at me. I grew here because it was quiet and nobody cleaned.",
			"Riva: We only want to get through. We've got to turn the sun on.",
			"The Soot King: Then somebody will see me, and then somebody will come with a sponge.",
			"Tau: We know the sponge. He's quite sensitive.",
			"The Soot King: No. No light, and no visitors. I am sorry about my size.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Soot King")},
			{"daylight", counted(dayKey, 6, "Let daylight in 6 times")},
			{"drifted", onlyRoad("Always take the other way")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var sunriseFinale = Area{
	Set: &Set{
		ID: "hob", Name: "The Old Sun", Place: "The Stove Top", Color: "#F0D070", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "countess_crumb", Name: "Countess Crumb", HP: 350, Power: 14, Pause: 450 * time.Millisecond},
	},
	After: "flue", Stages: 1, Gold: 32, Duel: true, Also: []func() Trick{newKnot}, Opening: sunriseGoesIn,
	Words: []string{
		"Countess Crumb: You are late, and you have brought half the street. How sweet.",
		"Riva: You knew for years how to turn it on again.",
		"Countess Crumb: Of course I did. In the dark everybody needs somebody with a candle.",
		"Tau: They needed the sun.",
		"Countess Crumb: With a sun I am a small woman in a thimble. No, thank you. Blow out the lights.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Countess Crumb")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(30 * time.Second))},
	},
}

var sunriseNights = map[string][]Night{
	"ovendoor": {
		{
			Name:     "One guard looks away",
			Foes:     []EnemyKind{kindOf("ovendoor", "match_guard"), kindOf("ovendoor", "match_guard"), ovenToast, ovenPepper},
			Champion: kindOf("ovendoor", "match_guard").as("Reddest Hat", 175, "basic_blade", "ovendoor_berries", "basic_heavy"),
		},
		{
			Name:     "Two guards help climbing",
			Foes:     []EnemyKind{ovenPepper, ovenWick, ovenPepper, kindOf("ovendoor", "match_guard")},
			Champion: ovenPepper.as("Second Helper", 170, "basic_blade", "ovendoor_mitten", "basic_guard"),
		},
	},
	"flue": {
		{
			Name:     "Soot on everything",
			Foes:     []EnemyKind{kindOf("flue", "soot_mite"), kindOf("flue", "soot_mite"), flueBellows, flueGuard},
			Champion: kindOf("flue", "soot_mite").as("Oldest Mite", 155, "basic_jab", "flue_handprint", "basic_kick"),
		},
		{
			Name:     "Echo night",
			Foes:     []EnemyKind{flueOwl, kindOf("flue", "soot_mite"), flueOwl, flueBellows},
			Champion: flueOwl.as("Loudest Owl", 165, "basic_jab", "flue_echo", "basic_heavy"),
		},
	},
}

// sunriseTale holds nothing up.
var sunriseTale = Tale{
	{"light_the_way", "Speck", "Could you light the ladders for us? We can't see the steps.", countUp(lampKey, 15, "ovendoor", "Light 15 lamps", "lamps"), Reward{Gold: 1100, Supplies: 6},
		[]string{"Speck: Fifteen lamps would do it. Then everybody can see where to put their feet."},
		[]string{"Speck: We're up! The view's terribly big, and I'm not letting go of this ladder."}},
	{"for_my_brothers", "Wick", "Would you fight for my brothers? They've never seen a real fight.", winFights(15, "ovendoor"), Reward{Gold: 1100, Supplies: 6},
		[]string{"Wick: They came all the way from home, and all they've seen so far is a door handle."},
		[]string{"Wick: They clapped so hard that one of them went out. He's fine, we lit him again."}},
	{"the_sky_is_a_kitchen", "Harbour Child", "Is the sky a kitchen? Please clear the way, so that I can look.", beatFoes(20, "flue"), Reward{Gold: 1120, Supplies: 6},
		[]string{"Harbour Child: Mum says that I can go up as far as nobody's fighting."},
		[]string{"Harbour Child: It's true! There's a ladle as big as our school. I'm going to be a cook."}},
	{"win_quietly", "Soot Owl", "Could you win quietly? It echoes in here, and I'm trying to sleep.", winFights(15, "flue"), Reward{Gold: 1120, Supplies: 6},
		[]string{"Soot Owl: I flew in through the roof by mistake. The sooner they've all lost, the sooner it's quiet."},
		[]string{"Soot Owl: I heard every word of it, eleven times. But the last echo was rather nice."}},
}

var sunriseSpots = []Spot{
	{Key: "smile_in_the_soot", Name: "Window", From: "floor", At: Point{504, 172}, Hidden: true, Stop: &Stop{
		Before: "ovendoor", At: Point{504, 156}, Touch: Point{512, 164}, Gold: 150,
		Hint:  "A window that nobody can see through",
		Text:  "Somebody has drawn a smile in the soot.",
		Later: "Now it has eyes as well.", When: since("ovendoor"),
	}},
	{Key: "ovendoor", From: "floor", At: Point{436, 204}, Way: []Point{{504, 172}}},
	{Key: "sorry_handprint", Name: "Hand", From: "ovendoor", At: Point{360, 180}, Hidden: true, Stop: &Stop{
		Before: "flue", At: Point{360, 164}, Touch: Point{360, 168}, Supplies: 5,
		Hint:  "A handprint on the wall",
		Text:  "Next to it somebody wrote, very small: Sorry.",
		Later: "There is a second handprint next to it, and it is tiny.", When: since("flue"),
	}},
	{Key: "flue", From: "ovendoor", At: Point{292, 208}, Way: []Point{{360, 180}}},
	{Key: "hob", From: "flue", At: Point{204, 164}, Hidden: true},
}

var sunriseFinds = []Part{
	{Key: "the_last_match", Area: "ovendoor", Name: "The last match", Clue: "He gave it to the street that he lives in.",
		Lines: []string{
			"Captain Flint: I would like to be warm and on the right side, both at once. Is that possible?",
			"Tau: Take the other end of this ladder, and we'll find out.",
		}},
	{Key: "spot_of_daylight", Area: "flue", Name: "A spot of daylight", Clue: "It is as big as a coin, and it is warm.",
		Lines: []string{
			"Riva: Nobody's going to wash you off. I promise.",
			"The Soot King: Is there another place where it is always black?",
			"Riva: Under the kettle. I've never once cleaned it.",
			"The Soot King: That sounds lovely.",
		}},
}

var sunriseVisits = []Scene{
	{Key: "how_this_ends", After: "flue", Slides: []Slide{
		{Key: "sunrise_how_this_ends", Lines: []string{
			"Old Tack: I've been stuck to one wall all my life. I want to see how this ends.",
		}},
		{Key: "sunrise_i_didnt_tell", Lines: []string{"Hush-Hush: I didn't tell anybody."}},
	}},
}

var (
	sunriseArrival = Scene{Key: "saturday_night", Gives: "ovendoor_berries", Slides: []Slide{
		{Key: "sunrise_not_for_strangers", Lines: []string{
			"Speck: She's got the crank up there, on top of the stove. If the stove's warm by sunrise, they won't lift it.",
			"Old Small: That's a long way up. Nobody here climbs that for two strangers.",
		}},
		{Key: "sunrise_did_you_look", Lines: []string{
			"Riva: I'm the one who turned off your sun. I took the handle off, because it squeaked.",
			"Old Small: Did you know that we lived here?",
			"Riva: No.",
			"Old Small: Did you look?",
			"Riva: No, I didn't.",
		}},
		{Key: "sunrise_nobody_speaks", Stands: 3 * time.Second},
		{Key: "sunrise_one_lamp", Stands: 3 * time.Second},
		{Key: "sunrise_kicked_your_sky", Lines: []string{"Tau: And I kicked your sky. I did it for years, and I never asked what was behind it."}},
		{Key: "sunrise_more_than_two", Lines: []string{"Harbour Child: You'll need more than two. It's really dark up there."}},
		{Key: "sunrise_forty_people", Lines: []string{"On the tag: It took forty people to tie the bow."}},
	}}
	sunriseGoesIn = Scene{Key: "where_it_goes_in", Slides: []Slide{
		{Key: "sunrise_where_it_goes_in", Lines: []string{"Speck: That's where it goes in."}},
	}}
	sunriseEnding = Scene{Key: "six_o_clock", Slides: []Slide{
		{Key: "sunrise_the_ring_fits", Stands: 3 * time.Second},
		{Key: "sunrise_first_turn", Button: "Turn it", Lines: []string{"There is a squeak."}},
		{Key: "sunrise_second_turn", Button: "Turn it", Lines: []string{"Dot: That's it. That's the squeak."}},
		{Key: "sunrise_third_turn", Button: "Turn it"},
		{Key: "sunrise_match_street", Lines: []string{"Lamp Reader: There's nothing left for me to read. I think I'll go outside."}},
		{Key: "sunrise_just_as_small", Lines: []string{
			"Countess Crumb: You will all miss the dark.",
			"Harbour Child: You're just as small as we are.",
			"Countess Crumb: There is always a dark corner somewhere, dear. I shall find it.",
		}},
		{Key: "sunrise_a_hand_like_weather", Stands: 3 * time.Second},
		{Key: "sunrise_somebody_lives_there", Lines: []string{
			"Madame Hush: Put it down, please. Somebody lives there.",
		}},
		{Key: "sunrise_who_lit_it", Lines: []string{
			"Emil: Who lit it?",
			"Madame Hush: They did. I can hear them. They are all cheering.",
		}},
		{Key: "sunrise_now_a_reason", Lines: []string{"Inspector Stamp: Now I have a reason. How high should I write that their door is?"}},
		{Key: "sunrise_how_high", Lines: []string{
			"Tau: How high would you like your door to be?",
			"Speck: As high as you two are now. In case you visit.",
		}},
		{Key: "sunrise_second_door", Button: "Ring"},
		{Key: "sunrise_big_again", Stands: 3 * time.Second},
		{Key: "sunrise_a_monument", Lines: []string{
			"Tau: Emil, there's a monument to you down there. It's made of rusk.",
			"Emil: To me? What did I do?",
			"Tau: You sat on the edge, and all your crumbs fell down. They've been living on them for years.",
			"Emil: Am I sitting on the edge in the monument, too?",
			"Tau: Of course you are.",
		}},
		{Key: "sunrise_nearer_to_the_edge", Stands: 2 * time.Second},
		{Key: "sunrise_six_o_clock", Stands: 5 * time.Second},
		{Key: "sunrise_nine_spoons", Lines: []string{
			"Speck: You can have them back. We've got a door now, so we can walk.",
			"Riva: I'm sorry about the nine spoons, Tau.",
			"Tau: I've got used to the fork.",
		}},
		{Key: "sunrise_please_knock", Lines: []string{"On the sign: Do not kick. Please knock."}},
		{Key: "sunrise_one_short_again", Lines: []string{
			"Tau: Did you count the spoons?",
			"Riva: Yes. I'm one short again.",
		}},
		{Key: "sunrise_logbook", Lines: []string{"One sun. It squeaks at six, and nobody is allowed to oil it."}},
	}}
	sunriseAfter = Scene{Key: "after_twelve_never_came", Slides: []Slide{
		{Key: "sunrise_twelve_never_came", Lines: []string{"Miller: Eleven fifty-eight. Eleven fifty-nine. That's odd. The mill's turning again, and twelve never came."}},
	}}
)

var (
	sunriseEvenings = []lineOfDay{
		{Key: "act49_a_lamp_outside", World: "oldsun", Lines: []string{
			"Speck: Somebody's left a lamp outside your door.",
			"Riva: Did you see who it was?",
			"Speck: Yes. I'm not telling you.",
		}, When: func(p *Profile) bool { return p.LostInARow > 0 && p.Trips["ovendoor"] > 0 && !p.beaten("hob") }},
		{Key: "act49_it_was_the_stairs", World: "oldsun", Lines: []string{
			"Captain Flint: My little ones asked me who won.",
			"Riva: And what did you say?",
			"Captain Flint: I said that it was the stairs.",
		}, When: since("ovendoor"), Soon: true},
		{Key: "act49_three_at_least", World: "oldsun", Lines: []string{
			"Speck: I measured you wrong at the harbour.",
			"Riva: Aren't we two spoons tall?",
			"Speck: Three. At least.",
		}, When: since("flue"), Soon: true},
	}
	sunriseMornings = []lineOfDay{
		{Key: "morning_still_a_bit_sweet", World: "oldsun", Lines: []string{"Baker: The bread's still a bit sweet. I can't get the sugar out of my sleeves."}, When: since("ovendoor")},
	}
)

// sunriseAct is all of it.
var sunriseAct = Act{
	Sequel: &Sequel{
		World: "oldsun", Area: "ovendoor", Last: "hob", From: "ovendoor", Scene: sunriseArrival,
		Each: []string{
			"Climb the stove before sunrise",
			"Go up through the pipe",
			"Take the crank back",
		}, Home: sunriseEnding, Done: "Visit, and knock first", Gentle: true,
	},
	Areas: append(sunriseAreas, sunriseFinale),
	Spots: sunriseSpots,
	Host:  sunriseTale,
	Gems: []Gem{
		{Set: setByID("ovendoor"), Stone: "Sphene", Talk: "It's got more fire in it than a diamond.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("flue"), Stone: "Schorl", Talk: "It's even blacker than my cellar.", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"ovendoor": "Captain Flint: My little ones like the crust best. May I take it to them?",
		"flue":     "The Soot King: May I hold the bread with a napkin? I would like to leave it white.",
	},
	Rare:   []string{"flue_echo"},
	Nights: sunriseNights,
	Bosses: map[string]Master{
		"ovendoor": {Moves: flintSkills, Trick: newFlint},
		"flue":     {Moves: sootkingSkills, Trick: newSootKing},
		"hob":      {Moves: countessSkills, Trick: newCountess},
	},
	Finds:    sunriseFinds,
	Visits:   sunriseVisits,
	Voices:   []string{"Old Tack", "Hush-Hush", "On the tag", "On the sign"},
	Evenings: sunriseEvenings,
	Mornings: sunriseMornings,
	Gossip: []Hearsay{
		{"hob", []string{"Smith: Somebody's left a very small apron on my anvil. It says \"from one smith to another\"."}},
		{"hob", []string{"Trader: I've got forty new customers. They pay in peppercorns, and they always say good morning."}},
	},
	Last: addition{Scene: sunriseAfter, In: sunriseEnding.Key, Lead: "This was that night, a few minutes before twelve."},
	Smalls: []Small{
		{smallTack, "Old Tack", "Whoever hits you loses 2 HP.", sunriseVisits[0].Key},
		{smallHush, "Hush-Hush", "Once in every trip you get up again with 10 HP.", sunriseVisits[0].Key},
	},
	Guide: []lesser{
		{guideSwing, swingSeen, "haste"},
	},
}
