package core

import "time"

// All names, texts and numbers of the last act of the fifth saga: an auction, and something
// that has no price. The rules are in sale.go, tags and hat are those of bill.go and ball.go.

const (
	caratShines  = 67 // percent of the damage of costly skills while he shines
	caratTags    = 5 * time.Second
	CaratNeeds   = 2 // tagged skills make him dull
	CaratDull    = 8 * time.Second
	caratSore    = 25 // percent more damage while he is dull
	CaratStumble = 2 * time.Second

	changeSlower = 40 // percent, for both towers
	changeBack   = 12 // a hit of the basic attack heals this part of its damage
	ChangeDry    = 4 * time.Second
	ChangeFalls  = 1500 * time.Millisecond
	changeOffset = 3 * time.Second // half a round of the right tower
	changeSmalls = 2               // small hits before a big one

	magpieSecond = 66 // percent of her HP
	magpieLast   = 33
	MagpieWrites = 2 * time.Second
	magpieSore   = 25 // percent more damage while she writes
	magpieHits   = 2  // costly ones bring a gift
	magpieFaster = 20 // percent
	magpieWeaker = 20 // percent

	textPolishedAgain  = "Uncle Carat: I am freshly polished. Only a skill with a price tag on it can scratch me."
	textDanceStep      = "Uncle Carat: That was a dance step."
	textTwoBack        = "Exact Change: That was twelve. Here is two back."
	textSuitsMeBetter  = "Grandmother Magpie: That looks better on me than on you."
	textNotElevenCoins = "Helmet Maker: I'm worth more than eleven coins!"
	textWhoSentThis    = "Grandmother Magpie: Who sent me this? What do they want for it?"
	textItsForYou      = "Fenna: It's a present. You don't have to pay for it."
)

// The skills of the bosses are plain, their rules make the difference.
var realCaratSkills = []*Skill{
	jab("realcarat_not_short", "Not Short", "#A8D8E8", "#FFF8E8", 900, 9),
	swing("realcarat_pay_up", "Pay Up", "#FFFFFF", "#FFFFFF", 1800, 22),
}

var changeSkills = []*Skill{
	jab("change_one_coin", "One Coin", "#F0D070", "#FFF8E8", 900, 9),
	swing("change_two_back", "Two Back", "#A8B0C0", "#FFFFFF", 1800, 22),
}

var grandmotherSkills = []*Skill{
	jab("grandmother_teaspoon", "Teaspoon", "#6C5078", "#FFF8E8", 900, 9),
	swing("grandmother_eleven_rings", "Eleven Rings", "#F0D070", "#FFFFFF", 1800, 22),
}

// Those who were here before as well, each as strong as it fits the place.
var (
	receiptGun   = kindOf("drop", "price_gun").strong(11)
	receiptPrint = kindOf("ledger", "fine_print").strong(11)
	receiptStack = kindOf("alley", "paper_stack").strong(11)
	countTape    = kindOf("square", "tape_measure").strong(10)
	countShark   = kindOf("illusion", "card_shark").strong(10)
	countFee     = kindOf("longreceipt", "late_fee").strong(10)
)

var saleAreas = []Area{
	{Set: setByID("longreceipt"), Trick: newPriceTags, Also: []func() Trick{newKnot}, Opening: saleOneNightmare, After: "weighed", Rank: 51,
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Page Two", "Page Nine"}, Line: "Helmet Maker: The left way is page two. On page nine they throw things at you."},
		Supplies: 9, Stages: 10, Gold: 62, Guests: []EnemyKind{receiptGun, receiptPrint, receiptStack}, Words: []string{
			"Uncle Carat: I have heard about that story. I am told that I was tiny in it.",
			"Riva: You were. You fell over your ring.",
			"Uncle Carat: I do not fall over, and I am not short. Now turn back. This street is closed until he is sold.",
			"Tau: He's your nephew. Do you want him to be sold?",
			"Uncle Carat: Nobody has asked me what I want in thirty years. My job is to guard the street. Pay up, or fight.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Real Uncle Carat")},
			{"paid", counted(taggedKey, 15, "Hit with 15 tagged skills")},
			{"drifted", onlyRoad("Always take page nine")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
	{Set: setByID("counting"), Trick: newHat, Also: []func() Trick{newKnot}, Opening: salePenny, Hails: []string{"Abacus: You are going to lose by one, or win by one. My counting is always wrong by one."}, After: "longreceipt",
		Forks:    Forks{Before: []int{3, 6, 9}, Names: [2]string{"Left by One", "Right by One"}, Line: "Abacus: The left way is safer by one. Or the right one is. By one."},
		Supplies: 9, Stages: 10, Gold: 63, Guests: []EnemyKind{countTape, countShark, countFee}, Words: []string{
			"Exact Change: Nobody takes an account book out of this room.",
			"Riva: We only want to look at one page. There's an empty line on it.",
			"Exact Change: There are no empty lines. All our sums come out right, that is why the house still stands.",
			"Tau: And what if there was an empty line?",
			"Exact Change: Then our sums would have been wrong for years. We would rather fight you than look.",
		}, Challenges: []Challenge{
			{bossKey, beatBoss("The Exact Change")},
			{"hat", counted(hatKey, 25, "Win the hat 25 times")},
			{"drifted", onlyRoad("Always take the way on the right")},
			{"perfects", perfectsInARow(5)},
			{"noheal", hard(winWithHeals(3))},
		}},
}

var saleFinale = Area{
	Set: &Set{
		ID: "notforsale", Name: "Not for Sale", Place: "The Auction", Color: "#6C5078", Spark: "#FFFFFF",
		Boss: EnemyKind{ID: "grandmother_magpie", Name: "Grandmother Magpie", HP: 330, Power: 16, Pause: 450 * time.Millisecond},
	},
	After: "counting", Stages: 1, Gold: 28, Duel: true, Won: TextVictory, Also: []func() Trick{newKnot}, Opening: saleLotOne,
	Words: []string{
		"Grandmother Magpie: Nobody here can pay what he is worth, so I am keeping him.",
		"Tau: You can't keep him. He's our friend.",
		"Grandmother Magpie: I paid for everything that I have. That way nobody can come and take it back.",
		"Baron Magpie: Did nobody ever give you anything?",
		"Grandmother Magpie: That is enough. I am keeping him, and I am keeping all of you as well.",
	},
	Challenges: []Challenge{
		{bossKey, beatNamed("Grandmother Magpie")},
		{"noheal", winWithHeals(1)},
		{"perfects", perfectsInARow(4)},
		{"time", hard(winWithin(31 * time.Second))},
	},
}

var saleNights = map[string][]Night{
	"longreceipt": {
		{
			Name:     "Final notice",
			Foes:     []EnemyKind{kindOf("longreceipt", "late_fee"), kindOf("longreceipt", "late_fee"), receiptPrint, receiptStack},
			Champion: kindOf("longreceipt", "late_fee").as("Latest Fee", 170, "basic_blade", "longreceipt_unrolled", "basic_heavy"),
		},
		{
			Name:     "Empty stickers",
			Foes:     []EnemyKind{receiptGun, kindOf("longreceipt", "late_fee"), receiptGun, receiptPrint},
			Champion: receiptGun.as("Emptiest Gun", 155, "basic_jab", "longreceipt_sticker", "basic_heavy"),
		},
	},
	"counting": {
		{
			Name:     "Sums",
			Foes:     []EnemyKind{kindOf("counting", "abacus"), kindOf("counting", "abacus"), countShark, countFee},
			Champion: kindOf("counting", "abacus").as("Surest Abacus", 165, "basic_jab", "counting_gavel", "basic_heavy"),
		},
		{
			Name:     "Small margins",
			Foes:     []EnemyKind{countTape, kindOf("counting", "abacus"), countTape, countShark},
			Champion: countTape.as("Longest Measure", 160, "basic_jab", "counting_thread", "basic_heavy"),
		},
	},
}

// saleTale holds nothing up.
var saleTale = Tale{
	{"only_cardboard", "Helmet Maker", "Could you use up those price tags? They even stick on my helmets.", countUp(taggedKey, 8, "longreceipt", "Hit with 8 tagged skills", "tags"), Reward{Gold: 920, Supplies: 6},
		[]string{"Helmet Maker: Once a tag's been paid, it's just cardboard. Bring me eight, and I'll mend my roof with them."},
		[]string{"Helmet Maker: It's a lovely warm roof, and it says \"half price\" over my bed."}},
	{"count_to_twenty", "Penny", "Can you count to twenty with me? You hit, and I count.", beatFoes(20, "counting"), Reward{Gold: 920, Supplies: 6},
		[]string{"Penny: I can only count to six, because that's how much I owe so far."},
		[]string{"Penny: Twenty! I didn't know that there were numbers that you don't owe anybody."}},
	{"cannot_weigh", "Mr. Tare", "Please bring me something that I cannot weigh.", countUp(knotKey, 5, "counting", "Make 5 moves together", "moves"), Reward{Gold: 940, Supplies: 6},
		[]string{"Mr. Tare: I have seen the two of you strike as one. I would like to know whose half is heavier."},
		[]string{"Mr. Tare: I put your move on the scale, and the scale did not move. I shall take the afternoon off."}},
}

var saleSpots = []Spot{
	{Key: "nine_hiccups", Name: "Line", From: "weighed", At: Point{232, 148}, Hidden: true, Stop: &Stop{
		Before: "longreceipt", At: Point{232, 132}, Touch: Point{232, 136}, Gold: 150,
		Hint:  "A line in very small writing",
		Text:  "Nine hiccups were charged for. The tenth was free.",
		Later: "The road is covered in torn price tags.", When: since("longreceipt"),
	}},
	{Key: "longreceipt", From: "weighed", At: Point{312, 124}, Way: []Point{{232, 148}}},
	{Key: "small_chair", Name: "Chair", From: "longreceipt", At: Point{392, 112}, Hidden: true, Stop: &Stop{
		Before: "counting", At: Point{392, 96}, Touch: Point{392, 100}, Supplies: 5,
		Hint:  "A small chair at a big desk",
		Text:  "Somebody learned to read here, by reading the bill for his own childhood.",
		Later: "Penny has drawn a ship on the desk.", When: since("notforsale"),
	}},
	{Key: "counting", From: "longreceipt", At: Point{472, 104}, Way: []Point{{392, 112}}},
	{Key: "notforsale", From: "counting", At: Point{552, 108}, Hidden: true},
}

var saleFinds = []Part{
	{Key: "the_last_metres", Area: "longreceipt", Name: "The last metres", Clue: "Milk, warm. Then there is an empty line. Then it says: Milk, spilled.",
		Lines: []string{"Uncle Carat: Go on up. And if you get him out, tell him that I was tall in the story."}},
	{Key: "the_big_book", Area: "counting", Name: "The big book", Clue: "It has the same date and the same empty line. A bit of golden thread is stuck to the paper.",
		Lines: []string{"Exact Change: We have looked at the empty line. Nothing is missing, so the house has not fallen down."}},
}

var saleVisits = []Scene{
	{Key: "same_day", After: "longreceipt", Slides: []Slide{
		{Key: "sale_empty_line", Lines: []string{
			"Riva: There's an empty line. She never leaves a line empty.",
			"Tau: Maybe she forgot.",
			"Riva: She charged him for a yawn, Tau. She doesn't forget. I want to see the book that this was copied from.",
		}},
	}},
	{Key: "under_her_arm", After: "counting", Slides: []Slide{
		{Key: "sale_under_her_arm", Stands: 3 * time.Second},
	}},
}

var (
	saleArrival = Scene{Key: "fourteen_presents", Slides: []Slide{
		{Key: "sale_fifteen_plates", Lines: []string{
			"Emil: I've set fifteen places again. Shall I take the Baron's away?",
			"Riva: No, leave it there.",
		}},
		{Key: "sale_paid_for_now", Lines: []string{"On the note: These are paid for now. Please open them."}},
		{Key: "sale_tiny_bell", Lines: []string{"Fenna: I lost my bell years ago, and I only said it once. He was reading the newspaper at the time."}},
		{Key: "sale_no_number", Lines: []string{
			"Tau: Mine's a price tag, and there's nothing on it.",
			"Riva: Maybe he ran out of ink.",
		}},
		{Key: "sale_a_hook", Lines: []string{
			"Tau: Is it soup recipes?",
			"Riva: It's a hook. For my cape.",
			"Tau: We've all got one by the door. I thought that you didn't want one.",
			"Riva: I never asked. I always kept my cape on, in case I had to leave in a hurry.",
			"Tau: Shall I put it up for you?",
			"Riva: Not yet. First we get him back.",
		}},
		{Key: "sale_poster", Lines: []string{"On the poster: Everything must go. First for sale is one grandson, in good condition."}},
	}}
	saleOneNightmare = Scene{Key: "one_nightmare", Slides: []Slide{
		{Key: "sale_one_nightmare", Lines: []string{
			"On the road: For chasing off one nightmare, two coins.",
			"Tau: So she got up in the night to chase his nightmare away.",
			"Riva: And then she sat down and charged him for it.",
		}},
	}}
	salePenny = Scene{Key: "paid_by_the_letter", Slides: []Slide{
		{Key: "sale_paid_by_the_letter", Lines: []string{
			"Riva: Aren't you cold up there?",
			"Penny: Yes. But I get paid by the letter, and it's a long word.",
		}},
	}}
	saleLotOne = Scene{Key: "lot_one", Slides: []Slide{
		{Key: "sale_lot_one", Lines: []string{"Grandmother Magpie: First for sale is one grandson. He has hardly been used."}},
		{Key: "sale_brought_your_plate", Lines: []string{
			"Baron Magpie: You should not have come here for me.",
			"Emil: We've brought your plate.",
		}},
		{Key: "sale_id_like_to_bid", Asks: "what_we_bid", Choices: []string{"Half a sandwich", "My seat", "A Tuesday"}, Lines: []string{"Tau: I'd like to bid."}},
		{Key: "sale_everybody_bids", Lines: []string{
			"Wim: I've got half a sandwich with me.",
			"Emil: I'll give my chair for him. I only use the edge anyway.",
			"Miller: We've got plenty of Tuesdays in the village. She can have two for him.",
		}},
		{Key: "sale_lunch_and_furniture", Lines: []string{"Grandmother Magpie: That is lunch and some furniture. What is it worth, Mr. Tare?"}},
		{Key: "sale_the_scale_tips", After: keptKey, Lines: []string{
			"Grandmother Magpie: Your scale must be broken.",
			"Mr. Tare: It has never worked better.",
		}},
		{Key: "sale_thats_my_zero", Lines: []string{
			"Tau: That's my zero.",
			"Mr. Tare: I write a zero when something is not for sale. I have done it twice in forty years.",
		}},
		{Key: "sale_another_zero", Stands: 3 * time.Second},
		{Key: "sale_only_ninety_thousand", Lines: []string{
			"Riva: So mine only says ninety thousand.",
			"Tau: Ninety thousand is enough to buy a whole street.",
			"Riva: I deserved that.",
		}},
		{Key: "sale_the_gavel_falls", Stands: 2 * time.Second},
	}}
	saleEnding = Scene{Key: "fifteen_plates", Slides: []Slide{
		{Key: "sale_ten", Lines: []string{"Grandmother Magpie: Ten."}},
		{Key: "sale_error_in_the_books", Lines: []string{
			"Baron Magpie: What happened on that day?",
			"Grandmother Magpie: That line is a mistake in the books.",
		}},
		{Key: "sale_golden_thread", Lines: []string{"Grandmother Magpie: It was a cold night. That is all I am going to say about it."}},
		{Key: "sale_he_buttons_up", Stands: 3 * time.Second},
		{Key: "sale_quite_short", Lines: []string{
			"Riva: Whose bill are you writing now?",
			"Penny: It's mine. It's still quite short.",
		}},
		{Key: "sale_forgot_to_write", Lines: []string{
			"Penny: What do I owe you?",
			"Baron Magpie: I forgot to write it down.",
		}},
		{Key: "sale_pennys_button", Stands: 3 * time.Second},
		{Key: "sale_too_dark", Lines: []string{"Grandmother Magpie: It is too dark to write."}},
		{Key: "sale_not_ready", Lines: []string{
			"Emil: May I keep my present now?",
			"Baron Magpie: You could have kept it the first time. I was not ready to give it without a price.",
		}},
		{Key: "sale_one_broken_door", Lines: []string{"Baron Magpie: One broken door to pay for. I have never enjoyed paying for anything so much."}},
		{Key: "sale_cape_on_its_hook", Stands: 3 * time.Second},
		{Key: "sale_another_error", Lines: []string{"On the note: This is one more mistake in the books."}},
		{Key: "sale_he_keeps_the_ring", Stands: 3 * time.Second},
		{Key: "sale_logbook", Lines: []string{"We got one friend back. Tau says that no number is big enough for that."}},
		{Key: "sale_one_spoon_short", Lines: []string{
			"Riva: That's odd. I'm one spoon short.",
			"Tau: Again?",
		}},
	}}
	saleAfter = Scene{Key: "after_teabag_sail", Slides: []Slide{
		{Key: "sale_teabag_sail", Lines: []string{"A tiny voice: Land ahoy!"}},
	}}
)

var (
	saleEvenings = []lineOfDay{
		{Key: "act41_rang_my_bell", World: "nestborough", Lines: []string{"Fenna: I rang my bell for the Baron tonight. He couldn't hear it, but it made me feel better."}, When: func(p *Profile) bool {
			return p.LostInARow > 0 && p.Trips["longreceipt"] > 0 && !p.beaten("notforsale")
		}},
		{Key: "act41_ring_it", World: "nestborough", Lines: []string{
			"Fenna: Who's going to tell me what my bell is worth now?",
			"Tau: Ring it for us. Then we'll know.",
		}, When: since("longreceipt"), Soon: true},
		{Key: "act41_say_out_loud", World: "nestborough", Lines: []string{
			"Riva: I'd like to say out loud who it was.",
			"Tau: Me, too. But he should hear it first.",
		}, When: since("counting"), Soon: true},
	}
	saleMornings = []lineOfDay{
		{Key: "morning_no_charge", World: "nestborough", Lines: []string{"Helmet Maker: There's no charge. I've been practising that sentence all morning."}, When: since("longreceipt")},
	}
)

// saleAct is all of it.
var saleAct = Act{
	Sequel: &Sequel{
		World: "nestborough", Area: "longreceipt", Last: "notforsale", From: "longreceipt", Scene: saleArrival,
		Each: []string{
			"Get the Baron back",
			"Look for the empty line",
			"Go to the auction",
		}, Home: saleEnding, Done: "Breakfast for fifteen, and one more", Gentle: true,
	},
	Areas: append(saleAreas, saleFinale),
	Spots: saleSpots,
	Host:  saleTale,
	Gems: []Gem{
		{Set: setByID("longreceipt"), Stone: "Ulexite", Talk: "Lay it on a page, and the words climb up.", Text: "%d damage", Effect: Effect{Do: doDamage, Amount: 3}},
		{Set: setByID("counting"), Stone: "Rutile Quartz", Talk: "There's a gold thread inside. Who sewed it in there?", Text: "Heal %d", Effect: Effect{Do: doHeal, Amount: 3}},
	},
	Tins: map[string]string{
		"longreceipt": "Emil: The Baron would say two coins. No, he'd say three, because of the note.",
		"counting":    "Fenna: The Baron would've cried by now, and then he'd have said it was only the dust.",
	},
	Rare:   []string{"longreceipt_unrolled", "counting_gavel"},
	Nights: saleNights,
	Bosses: map[string]Master{
		"longreceipt": {Moves: realCaratSkills, Trick: newRealCarat},
		"counting":    {Moves: changeSkills, Trick: newExactChange},
		"notforsale":  {Moves: grandmotherSkills, Trick: newGrandmother},
	},
	Souvenirs: []Souvenir{
		{"kept_mitten", saleEnding.Key, keptKey, "the mitten"}, {"kept_spoon", saleEnding.Key, keptKey, "the bent spoon"}, {"kept_bell", saleEnding.Key, keptKey, "the silent bell"},
		{"cape_on_hook", saleEnding.Key, "", ""}, {"blank_tag", saleEnding.Key, "", ""},
	},
	Finds:    saleFinds,
	Visits:   saleVisits,
	Voices:   []string{"Penny", "Exact Change", "On the note", "On the poster", "On the road", "A tiny voice"},
	Evenings: saleEvenings,
	Mornings: saleMornings,
	Gossip: []Hearsay{
		{"notforsale", []string{"Trader: The Baron gave me one of his tags. It says \"liked by Emil\", and I can't work out what I'd earn on it."}},
		{"notforsale", []string{"Lookout: There's a very small bird on your mast, and she's waving at everybody."}},
	},
	Last: addition{Scene: saleAfter, In: saleEnding.Key, Lead: "This was that night, behind the stove."},
}
