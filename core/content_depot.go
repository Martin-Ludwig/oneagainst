package core

import (
	"slices"
	"time"
)

// All names, texts and numbers of the last world of the first saga: everything that a case
// ever cost lies in a store between the worlds. content.go puts it together with the others.

const (
	helperNeeds = 16 // points until somebody at the ring helps
	teamNeeds   = 7  // the same where four take turns
	dozeLasts   = 2 * time.Second
	swiftLasts  = 5 * time.Second
	HelpShown   = 700 * time.Millisecond

	PaperLayers = 4
	paperHolds  = 28              // damage that a layer takes at most
	wrapsAfter  = 7 * time.Second // since the last layer was torn
	tapeHolds   = 8 * time.Second
	tapeStrips  = 2 // perfect moves that tear it
	HerdRuns    = 7 // the move that brings the herd
	herdHurts   = 14
	seatedHits  = 0.5
	aloftHits   = 2.0
	aloftLong   = 2 * time.Second
	aloftShort  = time.Second

	DrawerSizes  = 4  // so many times the foe with the drawers shrinks
	endsAt       = 20 // percent of his HP
	comesBackAt  = 47
	reunionLasts = 1500 * time.Millisecond
	hintsAt      = 2 // wrong forms
	searchBoxes  = 5

	TextWhoHelps   = "Who stands at the ring with you?"
	textOnlyHelper = "Nobody else is here yet"
	textPaper      = "The Packer: Ah, you won't get through my paper."
	textTaped      = "The Packer: Ah, I'll wrap that one too."
	textHerd       = "The Stocktaker: When I get to seven, I send the herd."
	textBackwards  = "The Stocktaker: And now I count backwards."
	textSeated     = "The Stopper: I'm sitting here, and you can't move me."
	textLifted     = "The Stopper: I have to get up for my big move."
	textTwoHoles   = "The Stopper: There are two holes now, and I can only sit on one."
	textDrawerFree = "That drawer is free."
	TextTaped      = "Taped shut"

	TextFormAsks   = "What does the loser owe?"
	textHandIn     = "Hand it in"
	textAlwaysSo   = "Emil: Sorry, yes, that's how it always goes."
	textLeaveEmpty = "Riva: You can also leave it empty."
	textBowlWarm   = "Riva: Somebody kept my soup warm."
	textBowlKept   = "Riva: You kept my bowl where it belongs."

	textSundaysRiva = "Riva: You can have the window on Sundays."
	textSundaysTau  = "Tau: Please take the window on Sundays."
	textGoAboard    = "Go aboard"
	textMillAim     = "A light blinks in Millstead"
	textFeastAim    = "Everybody waits on board"

	textOneSea     = "One sea"
	TextAllSeas    = "On every box: One sea, blue, very large."
	textDropPulls  = "The frozen drop around your neck begins to pull."
	textPullsLeft  = "The drop pulls to the left."
	textPullsRight = "The drop pulls to the right."
	textDropWarm   = "The drop gets warm, so this is the box."

	TextBowl     = "Second bowl"
	textWarmSoup = "You warm up the soup in the second bowl."
	textNotAlone = "Not without Riva"
)

// How the steps of the story are saved.
const (
	comebackKey = "words/comeback"
	owedKey     = "owed"
	feastKey    = "feast"
	soupKey     = "soup/warm"
	searchKey   = "search"
	bumpKey     = "bump"
)

// FormBoxes are what one can tick.
var FormBoxes = [...]string{"Everything", "A sea", "A name"}

// drawerTexts say what is in a drawer when it is pulled for the first time.
var drawerTexts = map[string]string{
	"claimant_august": "This drawer had August in it, and now it's hot.",
	"claimant_echo":   "His last move comes back.",
	"claimant_laugh":  "A whole town laughs, and it's on the side of whoever was perfect last.",
}

// shrinksAt is the percentage of his HP at which he gets smaller, besides every empty drawer.
var shrinksAt = [...]int{80, 60, 40}

// Helpers are all who may stand at the ring. The last one only comes to the finale.
var Helpers = [...]Helper{
	{
		Key: "magpie", Name: "Baron Magpie", Deed: "Going, Gone", Text: "Sells the next big move",
		Call: "Baron Magpie: That big move is sold!", Lost: "Baron Magpie: I did the dishes, free of charge.",
		Views: map[string]string{
			"parcel":  "There's somebody in there with big moves for me to sell.",
			"mail":    "There aren't many big moves for me to sell in here.",
			"freight": "I can sell big moves even when they're wet.",
		},
		help: sellMove,
	},
	{
		Key: "hush", Name: "Madame Hush", Deed: "Lights Out", Text: "Puts the foe to sleep", Won: "mail",
		Call: "Madame Hush: Close your eyes for me, dear.", Lost: "Madame Hush: I made you cocoa, dear, and most of it is still there.",
		Views: map[string]string{
			"parcel":  "There's so much rustling in there, dear, that I may need a while.",
			"mail":    "They're already counting sheep in there, dear.",
			"freight": "His legs are asleep already, dear.",
		},
		help: lightsOut,
	},
	{
		Key: "puddle", Name: "Admiral Puddle", Deed: "My Tide", Text: "Speeds up your moves", Won: "freight",
		Call: "Admiral Puddle: All hands, the tide is in.", Lost: "Admiral Puddle: Sit down, crew. We lost, but the tide always comes back.",
		Views: map[string]string{
			"parcel":  "Be quick, crew, and tear that paper.",
			"mail":    "It is very dry in there, crew, but stay calm.",
			"freight": "This one is slow, crew, so bring the tide.",
		},
		help: comeIn,
	},
	{
		Key: "inspector", Name: "Inspector Stamp", Deed: "Void", Text: "Takes all good effects off the foe",
		Call: "Inspector Stamp: This was never approved.", help: makeVoid,
	},
}

// nobodysFoe is so large because of all that he has collected.
var nobodysFoe = EnemyKind{ID: "claimant", Name: "The Claimant", HP: 263, Power: 50, Pause: 500 * time.Millisecond, own: claimantSkills}

// claimantSkills are drawers but for the first one.
var claimantSkills = []*Skill{
	jab("claimant_small", "Small Claim", "#C8B898", "#FFF0D0", 700, 8),
	{ID: "claimant_august", Name: "August", Slot: Free, Drawer: true, Color: "#FFB04A", Spark: "#FFF0B0", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "August", Time: 2 * time.Second, Energy: -3, Big: true, Cast: true, Effects: []Effect{
			{Do: doDamage, Amount: 12}, {Do: doApply, Status: Burn, Amount: 3, To: byFoe}, {Do: doApply, Status: Burn, Amount: 1, To: bySelf},
		}},
	}},
	{ID: "claimant_echo", Name: "Echo", Slot: Free, Drawer: true, Color: "#A8C8F0", Spark: "#FFFFFF", Cooldown: 8 * time.Second, Stages: []Move{
		{Name: "Echo", Time: 2 * time.Second, Energy: -3, Big: true, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 24}}},
	}},
	{ID: "claimant_laugh", Name: "Laughter", Slot: Free, Drawer: true, Color: "#FF9AC0", Spark: "#FFF0A0", Cooldown: 10 * time.Second, Stages: []Move{
		{Name: "Laughter", Time: 2 * time.Second, Energy: -2, Big: true, Cast: true, Effects: []Effect{{Do: doDamage, Amount: 8}, {Do: doLaugh, Amount: 3}}},
	}},
}

func init() {
	setByID("parcel").Boss.wraps = true
	setByID("mail").Boss.counts = true
	setByID("freight").Boss.sits = true
}

// depotAreas are the aisles.
var depotAreas = []Area{
	{Set: setByID("parcel"), After: "ring", Supplies: 9, Stages: 10, Gold: 27, Guests: []EnemyKind{
		kindOf("mail", "label"), kindOf("shadow", "pickpocket").strong(30), kindOf("square", "clip").strong(30),
	}, Hails: []string{
		"Crate: Nobody has ever opened me.",
		"Tau: Do you want me to?",
		"Crate: No, but it is nice to be asked.",
	}, Words: []string{
		"Baron Magpie: That's my moon. I sold it, and I'd know it anywhere, because my thumbprint's on it.",
		"The Packer: Ah, careful. I wrapped it in nine layers, and it hasn't had a scratch since.",
		"Tau: But nobody can see it in there.",
		"The Packer: Nobody can drop it, either. I had a vase once, ah, a lovely vase. I looked at it every day.",
		"Tau: What happened to it?",
		"The Packer: I looked at it every day, and one day I sneezed and it broke.",
		"The Packer: So things stay in a box, where they can't break. You'll have to get past me first.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Packer")},
		{"paper", Goal{Text: "Tear off 10 layers of paper", reached: func(r *Run) bool { return r.Hero.Deeds.Torn >= 10 }}},
		{"sold", Goal{Text: "Have the Baron sell 2 big moves", reached: func(r *Run) bool { return r.Ring != nil && r.Ring.Sold >= 2 }}},
		{"time", hard(winWithin(65 * time.Second))},
		{"healthy", winHealthy(70)},
	}},
	{Set: setByID("mail"), After: "parcel", Quest: "refund", Supplies: 9, Stages: 10, Gold: 28, Guests: []EnemyKind{
		kindOf("freight", "rolling_ladder"), kindOf("shadow", "soot_owl").strong(33), kindOf("shadow", "lamplighter").strong(33),
	}, Hails: []string{
		"Label: Hold still. You have no address, so I have to stick one on you.",
		"Tau: I live where Riva lives.",
		"Label: That is too long to fit on me.",
		"Tau: Then just write Riva.",
	}, Words: []string{
		"Madame Hush: My dream's on one of these shelves, dear, and I'd so like to know how it ends.",
		"The Stocktaker: Nothing leaves until I've counted it all. One, two, three, a jar, five.",
		"Tau: How far do you usually get?",
		"The Stocktaker: I get to forty. Then I doze off, and I have to start again at one.",
		"Tau: Then she'll never get it back.",
		"The Stocktaker: Eleven, twelve. One more word, and I lose count.",
		"Tau: Sorry.",
		"The Stocktaker: One.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Stocktaker")},
		{"herd", Goal{Text: "Win before the herd gets you", reached: func(r *Run) bool { return r.won() && r.Hero.Deeds.Trampled == 0 }}},
		{"perfects", perfectsInARow(5)},
		{"stops", stopBigMoves(3)},
		{"noheal", hard(winWithHeals(3))},
	}},
	{Set: setByID("freight"), After: "mail", Quest: "awake", Search: true, Supplies: 9, Stages: 12, Gold: 29, Guests: []EnemyKind{
		kindOf("parcel", "crate"), kindOf("storm", "deckhand").strong(33), kindOf("frost", "frozen_sailor").strong(33),
	}, Hails: []string{
		"Rolling Ladder: Out of the way, I am needed on top.",
		"Tau: Who needs you?",
		"Rolling Ladder: Nobody yet, but I want to be up there when somebody does.",
	}, Words: []string{
		"Admiral Puddle: Crew, my sea is in that barrel. I can hear it, and it is not used to the dark.",
		"The Stopper: I'm the plug for that barrel.",
		"Tau: How long have you been sitting there?",
		"The Stopper: I've been sitting here since Case 288.",
		"Tau: That's my fault, I'm afraid. Wouldn't you like to get up for a moment?",
		"The Stopper: I can't. If I stand up, the sea gets out.",
		"Tau: That's what we came for.",
		"The Stopper: But nobody ever told me what happens after that.",
		"The Stopper: So I won't get up by myself. You'll have to fight me and push me off.",
	}, Challenges: []Challenge{
		{"boss", beatBoss("Stopper")},
		{"aloft", Goal{Text: "Hit him off his barrel 3 times", reached: func(r *Run) bool { return r.Hero.Deeds.Aloft >= 3 }}},
		{"time", hard(winWithin(60 * time.Second))},
		{"unhurt", unhurtFight()},
		{"set", winWithSet("freight")},
	}},
}

// lowestDrawer is where the letter A begins.
var lowestDrawer = Area{
	Set: &Set{
		ID: "drawer", Name: "The Lowest Drawer", Place: "The Lowest Drawer", Color: "#E0A860", Spark: "#FFF0C8",
		Boss: nobodysFoe,
	},
	After: "freight", Quest: "boxes", Stages: 1, Gold: 12, Duel: true, Rescue: true,
	Won: "Nobody lost", Lost: "Take your time, I always do.",
	Words: []string{
		"The Claimant: Everything here was lost fairly, and I have the signatures to show it.",
		"Tau: Did anybody ask who lost it?",
		"The Claimant: Nobody asked me either when I lost, because it was all within the rules.",
		"The Claimant: They took my chair, and even the plate on the table in front of it.",
		"The Claimant: So I learned to win, and I always do. I give nothing back, not even her. Beat me first.",
		"Tau: What do you do with it all?",
		"The Claimant: I keep it, so that nobody can ever take anything from me again.",
		"Riva: Tau, you forgot the spoon, didn't you?",
		"Tau: No, I brought two.",
	},
	Challenges: []Challenge{
		{bossKey, Goal{Text: "Open the lowest drawer", reached: (*Run).won}},
		{"empty", Goal{Text: "Empty all three drawers", reached: func(r *Run) bool { return r.Area.Rescue && r.Enemy.freed >= 3 }}},
		{"time", hard(winWithin(21 * time.Second))},
		{"healthy", winHealthy(60)},
		{"noheal", winWithHeals(1)},
	},
}

var comebackWords = []string{"Riva: My gloves, please."}

// depotNights are what else goes on in the aisles.
var depotNights = map[string][]Night{
	"parcel": {{
		Name:     "Shy boxes",
		Foes:     []EnemyKind{kindOf("parcel", "crate"), kindOf("parcel", "crate"), kindOf("mail", "label"), kindOf("square", "clip").strong(30)},
		Champion: kindOf("parcel", "crate").as("Unopened Since Monday", 130, "parcel_opener", "parcel_wrap", "parcel_heavy", "parcel_care"),
	}, {
		Name:     "Moving day",
		Foes:     []EnemyKind{kindOf("freight", "rolling_ladder").strong(31), kindOf("square", "clip").strong(30), kindOf("square", "clip").strong(30), kindOf("mail", "label")},
		Champion: kindOf("square", "clip").strong(30).as("Overstretched Clip", 135, "parcel_opener", "parcel_wrap", "parcel_care"),
	}},
	"mail": {{
		Name:     "Light sleepers",
		Foes:     []EnemyKind{kindOf("shadow", "soot_owl").strong(33), kindOf("mail", "label"), kindOf("shadow", "lamplighter").strong(33)},
		Champion: kindOf("shadow", "soot_owl").strong(33).as("Lightest Sleeper", 145, "basic_jab", "shadow_smoke", "mail_return"),
	}, {
		Name:     "Wrong address",
		Foes:     []EnemyKind{kindOf("mail", "label"), kindOf("mail", "label"), kindOf("freight", "rolling_ladder"), kindOf("shadow", "pickpocket").strong(30)},
		Champion: kindOf("mail", "label").as("Stickiest Label", 150, "mail_sheep", "mail_milk", "mail_label"),
	}},
	"freight": {{
		Name:     "Leak hour",
		Foes:     []EnemyKind{kindOf("parcel", "crate"), kindOf("parcel", "crate"), kindOf("storm", "deckhand").strong(37), kindOf("frost", "frozen_sailor").strong(33)},
		Champion: kindOf("parcel", "crate").as("Leakiest Crate", 135, "freight_hook", "freight_bottle", "freight_express"),
	}, {
		Name:     "Rush hour",
		Foes:     []EnemyKind{kindOf("freight", "rolling_ladder").strong(30), kindOf("freight", "rolling_ladder").strong(30), kindOf("mail", "label"), kindOf("parcel", "crate")},
		Champion: kindOf("freight", "rolling_ladder").strong(30).as("Longest Ladder", 115, "freight_hook", "freight_short", "freight_express"),
	}},
}

// depotTale is told by those who help at the ring.
var depotTale = Tale{
	{"refund", "Baron Magpie", "My receipt is in the Depot, and I'd pay well for it.", beatFoes(20, "parcel"), Reward{Gold: 260, Supplies: 5}, []string{
		"Baron Magpie: There's a receipt in the Depot with my name on it, my friend. It's only a small matter.",
		"Baron Magpie: I've sold a lot of things and never asked where they ended up. I'd pay well for that receipt.",
	}, []string{"Baron Magpie: It's for one wooden button, sewn on at night. There's no price on it, so I can't sell it."}},
	{"awake", "Madame Hush", "Make lots of noise, dear, I have to stay awake.", loudTimes(35, "mail"), Reward{Gold: 280, Supplies: 5}, []string{"Madame Hush: Be loud, dear. If I fall asleep in here, somebody will put a label on me."}, []string{"Madame Hush: I heard every step you took, dear, and I didn't mind at all."}},
	{"boxes", "Admiral Puddle", "Count the boxes for me, dear crew.", beatFoes(20, "freight"), Reward{Gold: 300, Supplies: 5}, []string{
		"Admiral Puddle: Count the boxes for me, dear crew.",
		"Admiral Puddle: I would like to know how much one person can guard, if they really try.",
	}, []string{"Admiral Puddle: So many boxes, crew, and all I ever guarded was one bathtub."}},
}

// depotSpots lead from the ship through the door and down the aisles to the letter A.
var depotSpots = []Spot{
	{Key: "landing", Name: "Tiebreaker", At: Point{64, 178}},
	{Key: "sign", Name: "Sign", At: Point{128, 142}, Stop: &Stop{
		Before: "parcel", At: Point{140, 104}, Touch: Point{132, 116}, Gold: 60,
		Hint: "A sign hangs at the door",
		Text: "The sign on the door says NO.",
		More: []string{"Ship: Those are my letters."},
	}},
	{Key: "door", Name: "The Depot", At: Point{180, 200}, Way: []Point{{128, 142}}, Host: true, Lines: []string{"Inspector Stamp: Every return opens a door."}, News: []Hearsay{
		{"parcel", []string{"Inspector Stamp: The moon has left the Depot, and I have ticked it off."}},
		{"mail", []string{"Inspector Stamp: The dream has been taken out, but a signature is still missing."}},
		{"freight", []string{"Inspector Stamp: The sea has been taken out, and now the whole hall is wet."}},
		{"drawer", []string{"Inspector Stamp: The door is open, so the key is no longer needed."}},
	}},
	{Key: "note1", Name: "Note", At: Point{250, 210}, Stop: &Stop{
		Before: "parcel", At: Point{258, 226}, Touch: Point{258, 224}, Supplies: 3,
		Hint: "You know this handwriting",
		Text: "Riva: I'm fine, but the soup here's grey.",
		More: []string{"Tau: Good thing I brought the pot.", "A label picks up the note and carries it away."},
	}},
	{Key: "parcel", At: Point{330, 188}, Way: []Point{{250, 210}}},
	{Key: "flat", Name: "Flat box", At: Point{404, 150}, Stop: &Stop{
		Before: "parcel", At: Point{398, 126}, Touch: Point{408, 132}, Gold: 110,
		Hint: "It has a pattern of squares",
		Text: "On a label: King, name to follow.",
	}},
	{Key: "note2", Name: "Note", At: Point{470, 128}, Stop: &Stop{
		Before: "mail", At: Point{488, 112}, Touch: Point{484, 118}, Supplies: 4,
		Hint: "The next note hangs a little higher",
		Text: "Riva: They filed me under A, by the way, not under R.",
		More: []string{"Tau: I'll start looking at A, then.", "A label picks up the note and carries it away."},
	}},
	{Key: "mail", At: Point{552, 168}, Way: []Point{{404, 150}, {470, 128}}},
	{Key: "note3", Name: "Note", At: Point{548, 262}, Stop: &Stop{
		Before: "freight", At: Point{568, 256}, Touch: Point{560, 256}, Supplies: 4,
		Hint: "This note smells of salt",
		Text: "Riva: Bring a spoon.",
		More: []string{"Tau: I'm bringing two.", "A label picks up the note and carries it away."},
	}},
	{Key: "freight", At: Point{446, 306}, Way: []Point{{548, 262}}},
	{Key: "drawer", At: Point{250, 320}},
}

// depotAchievements are the long goals there.
var depotAchievements = []Achievement{
	{Key: "foes", Name: "Open Box", Text: "Unpack 250 foes", Need: 250, count: foesBeaten},
	{Key: "perfects", Name: "Team Effort", Text: "Finish 300 moves perfectly in the Depot", Need: 300, count: perfectsDone},
	{Key: "narrow", Name: "Handle With Care", Text: "Have 10 HP or less left after beating a foe", Need: 1, count: narrowWins},
	{Key: "master", Name: "Aisle Expert", Text: "Finish all challenges of one area", Need: 1, count: areasMastered},
	{Key: "skills", Name: "Full Inventory", Text: "Find every skill of this world", count: skillsFound},
	{Key: "challenges", Name: "Nothing on the Shelf", Text: "Finish every challenge of this world", count: challengesDone},
}

// depotFinds go home, one from every aisle.
var depotFinds = []Part{
	{Key: "moon", Area: "parcel", Name: "Second Moon", Clue: "On every crate: Taken by right, never opened.",
		Lines: []string{
			"The Packer: Ah, hold it by the ribbon, please.",
			"Tau: I will. Would you like to come and see where it goes?",
			"The Packer: You mean outside? In all that wind?",
		}},
	{Key: "dream", Area: "mail", Name: "Dream", Clue: "The oldest crate: One seat at a table, lost.",
		Lines: []string{
			"The Stocktaker: Ninety-nine is the furthest I ever got.",
			"Tau: Shall we do the last one together?",
			"The Stocktaker: One hundred. Oh. There's a number after that as well.",
		}},
	{Key: "sea", Area: "freight", Name: "Sea", Clue: "The first form: The loser gives up everything.",
		Lines: []string{
			"The Stopper: I can't stand up. My legs fell asleep years ago.",
			"Tau: Then lean on me. Try the left one first.",
			"The Stopper: Which one is the left one?",
		}},
}

// depotVisits give back what was found.
var depotVisits = []Scene{
	{Key: "ribbon", After: "parcel", Slides: []Slide{
		{Key: "ribbon", Lines: []string{"The moon is wrapped in nine layers of paper, and it is still too bright to look at."}, Button: "Pull the ribbon"},
		{Key: "moonrise", Lines: []string{
			"The moon floats out of the door and goes home.",
			"Baron Magpie: I have never given a refund before. I feel faint.",
			"Tau: You did the right thing.",
			"Baron Magpie: Do not say it so loudly.",
		}},
		{Key: "gift", Lines: []string{
			"The Packer gets a present with eight bows.",
			"She unwraps them one after the other, and folds each piece of paper. Inside there is a vase.",
			"The Packer: Ah.",
		}},
	}},
	{Key: "listening", After: "mail", Slides: []Slide{
		{Key: "listening", Lines: []string{
			"Madame Hush holds the jar to her ear for a while.",
			"Madame Hush: So that is what I was dreaming of. A very large bed, dear, and somebody snoring in the next room.",
		}},
		{Key: "counting", Lines: []string{
			"Madame Hush counts for the sheep now. At one the first sheep yawns, at two it lies down.",
			"It is asleep at three.",
		}},
		{Key: "coat_of_shelves", Lines: []string{
			"The Claimant: You are giving away what I won.",
			"Tau: Have you ever looked inside one of these?",
			"The Claimant: Please do not touch anything.",
		}},
	}},
	{Key: "barrel", After: "freight", Slides: []Slide{
		{Key: "barrel", Lines: []string{"Tau: Please get up, your shift's over."}, Button: "Offer a hand"},
		{Key: "wave", Lines: []string{"First a trickle comes out of the barrel, then a wave, and then the whole sea."}},
		{Key: "afloat", Lines: []string{
			"On Low Tide all nine boats start to float, and this time they don't come back down.",
			"The forest floats too, because it used to be a ship, and the trees hold on to each other.",
		}},
		{Key: "shoreline", Lines: []string{
			"Swimmer: It goes all the way to the edge! I looked! There's more behind it!",
			"Admiral Puddle: I will need a bigger hat, crew.",
		}},
		{Key: "shoreline", Lines: []string{
			"The Quarry King writes the date on his harbour. Then he puts the spade away.",
			"The Stopper is finally allowed to go swimming.",
			"The Stopper: It's so wet in here.",
		}},
	}},
}

var (
	// depotArrival begins on board, where somebody is missing, and ends behind the door.
	depotArrival = Scene{Key: "depot", Slides: []Slide{
		{Key: "cold", Lines: []string{"Tau: The soup's gone cold."}},
		{Key: "nothing_broken", Lines: []string{
			"Tau looks for something that he could repair.",
			"Ship: She mended everything before she left. She even oiled the spare hinge.",
			"Tau: What does the spare hinge do?",
			"Ship: Nothing. It does it very smoothly now.",
		}},
		{Key: "nothing_broken", Lines: []string{"Tau: I always waited until somebody asked me.", "Ship: Well, nobody has asked you this time."}},
		{Key: "nothing_broken", Lines: []string{"Tau: I know, and I'm going anyway."}},
		{Key: "patches", Lines: []string{
			"Everybody you helped brings a patch for your coat. The Miller's is still a bit floury.",
			"Smith: I sharpened your dagger. I left the notches in, I thought you'd want to keep them.",
			"Tau: Thank you. And how many patches are on the coat?",
			"Smith: I stopped counting. Baby sewed one of them.",
		}},
		{Key: "guidance", Lines: []string{
			"Baron Magpie: Whatever somebody loses in a case ends up here. Moons, seas, one or two summers.",
			"Baron Magpie: So Riva must be in there, too.",
			"Tau: Why are you helping me?",
			"Baron Magpie: I sold tickets to that fight, my friend. I have been trying to give them back.",
		}},
		{Key: "doorman", Lines: []string{
			"Inspector Stamp: I read it all, from the first form to the last, and then I quit.",
			"Tau: You said \"I\".",
			"Inspector Stamp: Yes. I noticed that too.",
		}},
		{Key: "doorman", Lines: []string{
			"Inspector Stamp: If you return something, a door opens. It is in the small print, but nobody has tried it.",
			"Baron Magpie: There is no bell at the door, so it cannot be a shop.",
		}},
		{Key: "shelves", Lines: []string{"The Claimant: Welcome. Please do not touch anything."}},
	}}
	// letterA comes before the first fight for the lowest drawer.
	letterA = Scene{Key: "letter", Slides: []Slide{
		{Key: "letter", Lines: []string{
			"The end of a red cloth lies on the floor. It leads along the shelves, round three corners, to the letter A.",
			"Riva sits between Amber and Anvil and waves.",
			"Riva: You took the long way.",
			"Tau: But I brought the pot.",
		}},
		{Key: "coat_of_shelves", Lines: []string{
			"All the shelves turn around.",
			"The shelves were a coat the whole time, and there is somebody inside it.",
		}},
	}}
	lastDrawer = Scene{Key: "emil", Slides: []Slide{
		{Key: "emil", Lines: []string{"The lowest drawer opens from the inside."}, Stands: time.Second},
		{Key: "emil", Lines: []string{
			"Emil: Sorry, is it over? May I come out?",
			"Tau: Are you the Claimant?",
			"Emil: That was only my coat. I was inside it, and I'm Emil.",
			"Emil: I lost the very first case, and they took everything I had.",
			"Emil: So I kept adding shelves to the coat until nobody could reach me. In the end I only had this drawer.",
		}},
		{Key: "emil", Lines: []string{"The ring is still glowing, because the loser still owes something."}},
	}}
	owedSlides = []Slide{
		{Key: "ring_out", Lines: []string{"Ship: Nothing is owed, so the case is closed."}, Stands: time.Second},
		{Key: "ring_out", Lines: []string{"Then all the rings go out one by one, in Midnight, on Low Tide and in the meadow."}},
		{Key: "spoons", Lines: []string{
			"Tau: Our spoons were in your glove the whole time?",
			"Riva: Yes. I had a whole speech for you, I practised it in there.",
			"Tau: What did you want to say?",
			"Riva: Now I've forgotten all of it.",
		}},
		{Key: "spoons"}, // see nothingOwed
	}
	// flightHome is what happens before the player stands on the map again.
	flightHome = Scene{Key: "homeward", Slides: []Slide{
		{Key: "no_sign", Lines: []string{"Riva takes the sign off the door."}},
		{Key: "same_side", Lines: []string{
			"Tau: You promised to tell me, even at breakfast.",
			"Riva: I know. But you'd have lost the case on purpose for me, and taken a bow.",
			"Tau: Yes.",
			"Riva: And if you'd lost it, there wouldn't be a meadow any more.",
		}},
		{Key: "same_side", Lines: []string{
			"Tau: I did notice, you know. The gloves, the chair, all that soup. And I only asked once.",
			"Riva: I would've said it was nothing.",
			"Tau: Then I should've asked twice.",
			"Riva: Next time I'll say it first.",
		}},
		{Key: "whole_name", Lines: []string{"The sign belongs in front of the other two."}, Stands: time.Second},
		{Key: "still_mill", Lines: []string{
			"Miller: The mill's stood still since last night. It's awful, I've been wide awake.",
			"Miller: Something's been humming under there for years, and now it's stopped.",
			"Miller: I put my ear to the floor. I think they're playing cards.",
		}},
	}}
	underTheMill = Scene{Key: "table", Slides: []Slide{
		{Key: "still_mill", Lines: []string{"There is a hatch in the floor of the mill. The Miller's chair stands on it."}, Button: "Open the hatch"},
		{Key: "card_game", Lines: []string{
			"Old man: Come in, come in, mind the lamp. Is it still raining?",
			"Two people once argued at this table, and the first ring was drawn around it.",
			"Tau: And who won?",
			"Old man: Nobody. We agreed that same evening, I think, and then we stayed for the cards.",
		}},
		{Key: "card_game", Lines: []string{"A folded card lies under the short table leg."}, Button: "Pull it out"},
		{Key: "name_card", Lines: []string{
			"Tau: It's a name card. It says Emil. Your place was here the whole time.",
			"Emil: I looked everywhere else.",
			"Emil: Is this seat taken?",
		}},
		{Key: "wind", Lines: []string{"A wind comes up and turns the mill."}, Stands: time.Second},
	}}
	feastSlides = []Slide{
		{Key: "feast", Lines: []string{
			"The long table is back on board. For once there are not enough chairs, so the Miller has brought his.",
			"Foundry Mother brings a cake as tall as Tau, and she cuts him the first piece, and the second.",
		}},
		{Key: "feast", Lines: []string{
			"Tau: Not for sale.",
			"Baron Magpie: I did not say a word.",
			"Tau: You were looking at the table.",
			"Baron Magpie: I was looking at the cake.",
		}},
		{Key: "feast", Lines: []string{
			"Tau drops his fork and looks for it under the table. He is gone for quite a while.",
			"Riva: Did you find it?",
			"Tau: Yes. There's nothing down there, only shoes.",
		}},
		{Key: "crooked", Lines: []string{
			"Tau sews the two halves of the cloth together. It takes him all evening, and he will not let anybody help.",
			"Tau: It's a bit crooked.",
			"Riva: It's never looked better.",
		}},
		{Key: "recipe", Lines: []string{
			"Tau: Is that page 13?",
			"Riva: There really is a recipe on the back.",
		}},
		{Key: "full_shelves", Lines: []string{
			"Riva: The shelves are still full.",
			"Tau: How many boxes?",
			"Riva: I don't know. I never saw the end of the shelves.",
			"Tau: Then we've got a lot to bring back.",
		}},
		{Key: "off_again", Stands: 2 * time.Second},
		{Key: "off_again", Lines: []string{"This is the end of the first saga."}},
	}
)

// depot is the whole world.
var depot = World{
	ID: "depot", Name: "The Depot", Areas: depotAreas, Finale: lowestDrawer, Spots: depotSpots,
	After: "ring", Rank: 13, Arrival: depotArrival, Meeting: letterA, Ending: flightHome,
	Table: "together", Blanket: halfABlanket, Helped: true, Host: depotTale, Aims: Aims{
		Fly:   "Fly to the Depot",
		Find:  "Give back 3 things",
		Fight: "Open the lowest drawer",
		Done:  "The table is set",
	}, Achievements: depotAchievements,
}

// emptyBunk are the evenings after three lost runs while she is gone.
var emptyBunk = Slide{Key: "all_beds", Lines: []string{"Ship: I made a bed for each of us."}}

// depotDoor is where the host of the Depot stands, who never says that somebody is missing.
func depotDoor() *Spot {
	i := slices.IndexFunc(Worlds, func(w World) bool { return w.ID == depot.ID })
	return Worlds[i].HostTown()
}
