package core

// The Dish of the Day, its texts and numbers. The rules lie in dish.go.

const (
	mealKey  = "meals_eaten"
	dishSeen = "dish_seen"

	TextDishes        = "Dish of the Day"
	TextIngredient    = "Ingredient"
	textDish          = "Dish"
	textCook          = "Cook"
	textClearPlate    = "Clear plate"
	textEmilHasAnIdea = "Emil has an idea."

	textSweet   = "Heal %d%% more, load %d%% slower"
	textSalty   = "Foes hit for %d less, heal %d%% less"
	textBitter  = "Big moves hit %d%% harder, basic attacks %d%% weaker"
	textHot     = "Everybody loads %d%% faster"
	textHotDish = "You load %d%% faster, foes %d%%"
	textSour    = "Start with %d more energy and %d%% less HP"
)

var guideDish = guideText{"dish", "Dish of the Day", "Eat one meal before a run. Each of the five tastes has a good side and a bad side."}

// tastes are what every taste does, with a single dish of it.
var tastes = map[Taste]tasteRule{
	Sweet:  {Good: 20, Bad: 5, Text: textSweet},    // percent
	Salty:  {Good: 1, Bad: 25, Text: textSalty},    // HP of every hit, percent
	Bitter: {Good: 20, Bad: 10, Text: textBitter},  // percent
	Hot:    {Good: 10, Bad: 10, Text: textHotDish}, // percent
	Sour:   {Good: 2, Bad: 8, Text: textSour},      // energy, percent
}

// dishes are all there will be. One whose area is not in the game does not exist yet.
var dishes = []Dish{
	{Key: "radish_surprise", Area: "tasteless", Name: "Radish Surprise", Taste: Hot, From: "Second-best radish", Words: "Emil: The surprise comes a little later.", First: true},
	{Key: "pea_for_two", Area: "larder", Name: "Pea for Two", Taste: Sweet, From: "One pea", Words: "Emil: You'll have to cut it in the middle."},
	{Key: "emils_crust", Area: "queueup", Name: "Emil's Crust", Taste: Bitter, From: "Bottom of the pot", Words: "Emil: I didn't burn it. I finished it."},
	{Key: "captains_noodles", Area: "lowwater", Name: "Captain's Noodles", Taste: Salty, From: "Grey seaweed", Words: "Emil: They're noodles if you squint."},
	{Key: "salted_toast", Area: "saltworks", Name: "Salted Toast", Taste: Salty, From: "A pinch, exactly", Words: "Emil: This toast has been to the sea."},
	{Key: "lemon_face", Area: "icebox", Name: "Lemon Face", Taste: Sour, From: "Half a lemon", Words: "Emil: I've made it for everybody. Now we all look the same."},
	{Key: "thimble_stew", Area: "thepass", Name: "Thimble Stew", Taste: Hot, From: "Pepper from Pip", Words: "Emil: There are seven peppercorns in it, and Pip carried every one."},
	{Key: "bread_pudding", Area: "diningroom", Name: "Bread Pudding", Taste: Sweet, From: "Bread nobody ordered", Words: "Emil: It waited so long that it turned sweet."},
	{Key: "long_chew", Area: "cheesecave", Name: "Long Chew", Taste: Bitter, From: "Hard rind", Words: "Emil: You'll still be busy with it on Sunday."},
	{Key: "cherry_something", Area: "trolley", Name: "Cherry Something", Taste: Sweet, From: "Fallen cherry", Words: "Emil: I had a good name for it, and then I ate it."},
	{Key: "lawn_salad", Area: "basic", Name: "Lawn Salad", Taste: Bitter, From: "Dandelion leaf", Words: "Emil: Don't worry, the meadow grows back."},
	{Key: "quiet_pickle", Area: "ritual", Name: "Quiet Pickle", Taste: Sour, From: "Pickle", Words: "Emil: They'd kept it down there for years. They said it was a good one."},
	{Key: "pocket_lunch", Area: "fire", Name: "Pocket Lunch", Taste: Hot, From: "Warm chestnut", Words: "Emil: You carry it in your pocket first. That's the best part."},
}
