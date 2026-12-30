package core

import (
	"maps"
	"time"
)

// All names, texts and numbers of the act between the second and the third saga: somebody
// has fallen asleep in a boat. It takes place under the map of Low Tide. Its rule is in
// pull.go, content.go puts it together with the others.

const (
	pullFirst  = 4 * time.Second // after the beginning of a run
	pullEvery  = 8 * time.Second
	pullLast   = 4 * time.Second // the same once her hem is empty
	pullDrifts = time.Second
	pullHolds  = 7 * time.Second // after a move of hers
	grassLies  = time.Second     // before it comes

	tuckAfter    = 2 * time.Second // the pull, then comes her big move
	tuckGentle   = 0.5             // of its damage if the pull got only her
	costumeHolds = 10              // percent of her HP
	helmetKeeps  = 8               // damage of the first hit
	beardHeals   = 3               // percent of her HP
	beardEvery   = 3 * time.Second
	plumesFast   = 15 // percent that her bar runs faster

	textGrass       = "Tau: The grass lies down before it pulls."
	textThatHand    = "Tau: I know that hand, hold on."
	textComeAlong   = "Undertow: Come along, it is all downhill."
	textHoldingOn   = "Undertow: You are holding on to each other."
	textTryBeard    = "Undertow: Try this costume on, it has a beard."
	textHemEmpty    = "Undertow: Now I am all alone, please do not go."
	TextSomeoneHand = "Whose hand?"
	TextSomeoneArm  = "Whose shield?"
	TextOldCobalt   = "Old Cobalt"

	pullKey  = "pull"  // the player knows what the grass means
	holdKey  = "holds" // and the chain
	bowlName = "bowl"  // the question about the bowl, saved with its answer
)

// costumesAt are the percents of her HP at which she takes the next one.
var costumesAt = [...]int{66, 55, 44}

var guidePull = guideText{"pull", "The pull", "On The Quiet Shelf a pull comes every 8 seconds, and whoever it takes loads nothing for 1 second. A move from gloves or armor holds on for 4 seconds."}

var undertowSkills = []*Skill{
	{ID: "undertow_fold", Name: "Fold", Slot: Auto, Color: "#6C9CE8", Spark: "#E8FCFF", Stages: []Move{
		{Name: "Fold", Time: 850 * time.Millisecond, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 9}}},
	}},
	{ID: "undertow_tuck", Name: "Tuck In", Slot: Free, Color: "#8CB4FC", Spark: "#FFFFFF", Stages: []Move{
		{Name: "Tuck In", Time: 1400 * time.Millisecond, Big: true, Effects: []Effect{{Do: doDamage, Amount: 20}}},
	}},
}

func init() {
	for _, s := range undertowSkills {
		s.link()
	}
	boss := &setByID("shelf").Boss
	boss.folds, boss.Skills, boss.own = true, nil, undertowSkills
	maps.Copy(nights, shelfNights)
}

// warmSailor has drifted out to sea and likes it here.
var warmSailor = kindOf("frost", "frozen_sailor").strong(34)

// shelfAreas lie in Low Tide, see sequels.
var shelfAreas = []Area{
	{Set: setByID("shelf"), After: "closing", Rank: 23, Pulls: true,
		Supplies: 9, Stages: 9, Gold: 38, Opening: shelfArrival, Midway: Midway{After: 4, Scene: shelfFound}, Guests: []EnemyKind{warmSailor}, Hails: []string{
			"Drifter: Just passing through.",
			"Tau: Have you seen a boat?",
			"Drifter: One came by snoring, some year or other.",
		}, Words: []string{
			"Undertow: Be quiet, please. I carry whoever is too tired to swim.",
			"Tau: That's my friend you're carrying. Is she all right?",
			"Undertow: She nodded off in her boat, and I have tucked her in.",
			"Undertow: I have her costumes too. I am folding them.",
			"Riva: That was kind of you, but one night is enough.",
			"Undertow: Stay a while. I will fold your faces and put them on the shelf with the others.",
			"Riva: No. I still have to find out which face is mine.",
			"Tau: She can sleep at home, we've got a bed. And breakfast is getting cold.",
			"Undertow: Everyone drifts off. Let me hold you.",
		}, Challenges: []Challenge{
			{"boss", beatBoss("The Undertow")},
			{"hold", holdOn(4)},
			{"perfects", perfectsInARow(5)},
			{"healthy", hard(winHealthy(80))},
			{"unhurt", unhurtFight()},
		}},
}

// holdOn counts over all runs.
func holdOn(n int) Goal {
	return Goal{Text: "Hold on through 4 pulls", reached: func(r *Run) bool { return r.game.Profile.Holds >= n }, tally: func(p *Profile) int { return p.Holds }, need: n}
}

// shelfNights are what else goes on there.
var shelfNights = map[string][]Night{
	"shelf": {
		{
			Name:     "Nobody at home",
			Foes:     []EnemyKind{kindOf("shelf", "empty_shell"), kindOf("shelf", "empty_shell"), kindOf("shelf", "drifter"), warmSailor},
			Champion: kindOf("shelf", "empty_shell").as("Emptiest Shell", 110, "basic_blade", "shelf_tight", "basic_heavy"),
		},
		{
			Name:     "Just passing through",
			Foes:     []EnemyKind{kindOf("shelf", "drifter"), kindOf("shelf", "drifter"), kindOf("shelf", "tangle"), kindOf("shelf", "empty_shell")},
			Champion: kindOf("shelf", "drifter").as("Longest Visit", 145, "basic_jab", "shelf_broth", "basic_kick"),
		},
	},
}

// beatHer counts the same as winRuns in the words of somebody who sends his regards.
func beatHer(area string) Task {
	t := winRuns(1, area)
	t.Text = beatBoss(setByID(area).Boss.Name).Text
	return t
}

// shelfTale is what two of them ask for. Neither holds up the end.
var shelfTale = Tale{
	{"old_shells", TextOldCobalt, "Tell my old shells I said hello.", beatFoes(8, "shelf"), Reward{Gold: 400, Supplies: 6}, []string{
		"Old Cobalt: Tell my old shells I said hello. The big one is a little deaf, so shout.",
	}, []string{
		"Old Cobalt: And did the small one wave? She never behaved.",
	}},
	{"left_boot", "Old Captain", "The sea has my left boot, ask for it.", beatHer("shelf"), Reward{Gold: 400, Scrap: 3}, []string{
		"Old Captain: The sea took my left boot. The Undertow knows where it is, so ask her for it.",
		"Old Captain: I'd go myself, but I've only got the right one.",
	}, []string{"Old Captain: It's still wet, but it's mine. Thank you."}},
}

var shelfFinds = []Part{
	{Key: "buttonshell", Area: "shelf", Name: "Button-sized shell", Clue: "Somebody small walked out of it at the front.",
		Lines: []string{
			"Old Cobalt: I moved out of that one at nine, dear.",
			"Riva: At nine years old?",
			"Old Cobalt: At nine in the morning. It pinched.",
		},
		Before: Scene{Key: "folded", Slides: []Slide{
			{Key: "shelf_folded", Lines: []string{"Undertow: Come and visit, any night you like."}},
			{Key: "shelf_wave", Lines: []string{
				"Riva: We'll come on Sundays, and go home again.",
				"Undertow: Everybody says that they will come.",
				"Tau: We'll bring soup.",
			}},
		}}},
}

var (
	shelfArrival = Scene{Key: "spare_bowl", Slides: []Slide{
		{Key: "shelf_spare_bowl", Lines: []string{"Riva: Whose bowl is this one?", "Tau: Yours, you eat from it every day."}},
		{Key: "shelf_spare_bowl", Lines: []string{
			"Riva: Oh, of course.",
			"She washes it, although it is clean.",
		}},
		{Key: "shelf_rinse"},
		{Key: "shelf_dark_window", Lines: []string{
			"Riva: They're all gone, the knight, the ghost, and the one with the horns.",
			"Riva: I've been 399 other people. So who am I without a costume?",
		}},
		{Key: "shelf_note", Lines: []string{
			"Note: Gone to see the sea, back before breakfast.",
			"Tau: It's eleven. She said before breakfast, and it's eleven.",
		}},
		{Key: "shelf_snore", Lines: []string{
			"Tau: Listen. Down there.",
			"Ship: Somebody is snoring.",
			"Tau: She's asleep, and the sea has not noticed.",
		}},
		{Key: "shelf_bucket", Lines: []string{"Ship: Wear the bucket, it makes me feel better."}, Button: "After her"},
		{Key: "shelf_bucket_on"},
	}}
	// shelfFound comes in the middle of the first run. From then on both are there.
	shelfFound = Scene{Key: "found_her", Slides: []Slide{
		{Key: "shelf_found", Lines: []string{
			"Riva: I must've dozed off. Is it breakfast?",
			"Tau: Yes.",
			"Riva: Why are you wearing a bucket?",
			"Tau: The ship was worried.",
		}},
		{Key: "shelf_introduce", Lines: []string{"Old Cobalt: Mind the shelf, dears. These are mine, I am introducing her."}},
		{Key: "shelf_four", Button: "Go on", Looks: []Look{
			{"Small", "Old Cobalt: I kept a pebble in this one."},
			{"Dented", "Old Cobalt: That was a boat, I wore it well."},
			{"Pretty", "Old Cobalt: Everybody liked me best in that one."},
			{"Big", "Old Cobalt: I left it on Tuesday, it is still warm."},
		}},
		{Key: "shelf_along", Lines: []string{
			"Riva: And which one of them is you?",
			"Old Cobalt: None, dear. I am the one who walked out.",
		}},
		{Key: "shelf_empty_bowl", Lines: []string{
			"Riva: I had 399 of them.",
			"Old Cobalt: Then you are very good at walking.",
			"Riva: Doesn't it get cold, in between?",
			"Old Cobalt: It does, for about a week. You should stay near people while it lasts.",
		}},
		{Key: "shelf_blue", Lines: []string{
			"Old Cobalt: Your arm is as blue as mine. You will fit in here.",
			"Tau: She fits in upstairs, too.",
		}},
		{Key: "shelf_hold_on", Button: "Hold on"},
	}}
	// shelfHome is the breakfast. It waits for nothing but the victory.
	shelfHome = Scene{Key: "shelf_home", Gives: "shelf_plate", Slides: []Slide{
		{Key: "shelf_ashore"},
		{Key: "shelf_ashore_near"},
		{Key: "shelf_his_coat"},
		{Key: "shelf_her_name", Asks: bowlName, Choices: []string{"Riva", "Mine", "Not yet"}},
		{Key: "shelf_her_name", After: bowlName},
		{Key: "shelf_brim", Lines: []string{
			"Riva: I'm not quite myself yet.",
			"Tau: No hurry, the soup isn't good anyway.",
			"Riva: Who made it?",
			"Tau: I did.",
			"Riva: Then I'll have two.",
		}},
		{Key: "shelf_same_laugh"},
		{Key: "shelf_logbook", Lines: []string{"No case, one bowl,", "and everybody up for breakfast."}},
	}}
	// secondShip comes in the morning after the next night and leads on to the third saga.
	secondShip = Scene{Key: "another_morning", Slides: []Slide{
		{Key: "another_morning", Lines: []string{"Agreeable: You are right, whatever it is."}},
	}}
)

// twoSpoons is the evening after a lost run as long as she is out at sea.
var twoSpoons = Slide{Key: "homely", Lines: []string{"Tau: I left the lamp on, and set out two spoons."}}

// shelfEvenings and shelfMornings are what is said on board afterwards.
var (
	shelfEvenings = []lineOfDay{
		{Key: "act15_sand", World: "low", Lines: []string{"Riva: There's sand in the soup again.", "Tau: It's very well travelled sand."}, When: lostAt(shelfFound.Key, "shelf")},
	}
	shelfMornings = []lineOfDay{
		{Key: "morning_biscuit", World: "low", Lines: []string{"Old Captain: I brought you a sea biscuit. It's older than my boat."}, When: since("shelf")},
	}
)

// Astray reports whether she is out at sea and nobody has found her yet. Nothing on board
// may show her then.
func (p *Profile) Astray() bool { return p.saw(shelfArrival) && !p.saw(shelfFound) }

// Together reports whether both are on board, or side by side on the way.
func (p *Profile) Together() bool { return p.Duo() && !p.Astray() }
