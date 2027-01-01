package core

import "time"

// After the end of an act comes one more picture: something that the two do not see. It
// raises a question and never shows a find, a reward or a foe to fight. Each has a line in
// additions whose Last is true. The fifteenth act ends with secondShip instead.
var (
	afterRoof = Scene{Key: "after_bidder", Slides: []Slide{
		{Key: "after_bidder", Lines: []string{
			"Baron Magpie: Bidder 1 wanted all thirteen parts.",
			"Baron Magpie: I kept him a chair in the front row, with a cushion.",
			"Baron Magpie: He pays well, and he never sits down.",
		}},
	}}
	afterDusk = Scene{Key: "after_successor", Slides: []Slide{
		{Key: "after_successor", Lines: []string{
			"Far away, a letter lies on a table. It begins: To my successor in the red scarf.",
			"Three bottles stand beside it. Nobody has sent them yet.",
		}},
	}}
	afterLow = Scene{Key: "after_meadow", Slides: []Slide{
		{Key: "after_meadow_square", Lines: []string{
			"Hopper: Excuse me, we live on this meadow.",
			"Polite voice: Not on this square.",
			"Hopper: And on that one?",
			"Polite voice: Until Thursday.",
		}},
	}}
	// Nothing is said here.
	afterCase = Scene{Key: "after_practice", Slides: []Slide{
		{Key: "after_practice", Stands: 2 * time.Second},
	}}
	afterDepot = Scene{Key: "after_unstamped", Slides: []Slide{
		{Key: "after_unstamped", Lines: []string{
			"Postmaster Snail: Here are one moon, one dream and one sea.",
			"Postmaster Snail: They were all sent, and they were all unpacked. But nobody has stamped them.",
		}},
	}}
	afterAugust = Scene{Key: "after_letter", Slides: []Slide{
		{Key: "after_oldest_letter", Lines: []string{"One letter in his bag is older than all the rest.", "Postmaster Snail: Tomorrow, then."}},
	}}
	// afterCrate follows the first of the two crates and afterEcho the second, whichever
	// that is. So the echo is at home by then, and a trip lies between the two.
	afterCrate = Scene{Key: "after_dusting", Slides: []Slide{
		{Key: "after_dusting", Lines: []string{"Emil: I took everything on this shelf.", "Emil: Sorry. But I never took this one."}},
	}}
	afterEcho = Scene{Key: "after_echo", Slides: []Slide{
		{Key: "after_echo_sleeps", Lines: []string{"Echo: I have won again, what a pity.", "Old woman: That voice is older than I am."}},
	}}
	afterBay = Scene{Key: "after_stain", Slides: []Slide{
		{Key: "after_old_stain", Lines: []string{"Old king: I was happy there, with a stain on the..."}},
	}}
	afterPicnic = Scene{Key: "after_chuckle", Slides: []Slide{
		{Key: "after_chuckle", Lines: []string{"Ship: Something on the shelf is laughing at us.", "Riva: Nobody's told a joke."}},
	}}
	afterGuffaw = Scene{Key: "after_porthole", Slides: []Slide{
		{Key: "after_porthole", Lines: []string{"Postmaster Snail: One is behind glass, and one works only in the mornings.", "Postmaster Snail: None of them is the way it was before."}},
	}}
	afterHouse = Scene{Key: "after_time", Slides: []Slide{
		{Key: "after_plenty_of_time", Lines: []string{"Number 44: A snail is on the way to Whitecap.", "Lodger: Then there's plenty of time."}},
	}}
	afterPost = Scene{Key: "after_collector", Slides: []Slide{
		{Key: "after_collector", Lines: []string{"Little one: Did you come to see the summer?", "Postmaster Snail: To collect it."}},
	}}
	afterLetter = Scene{Key: "after_wash", Slides: []Slide{
		{Key: "after_wash_day", Lines: []string{"Riva: I've washed all 399 costumes.", "Riva: So which one do I put on now?"}},
	}}
	afterEven = Scene{Key: "after_flat", Slides: []Slide{
		{Key: "after_flat", Lines: []string{"Foundry Mother: Listen, little one, there are two of them humming.", "Foundry Mother: And they're both out of tune."}},
	}}
	afterQueue = Scene{Key: "after_lines", Slides: []Slide{
		{Key: "pass_seven_lines", Lines: []string{"Little one: Somebody drew seven lines on this wall, and two of them are ticked.", "Little one: What were they counting?"}},
	}}
)
