package main

import (
	"slices"
	"strings"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file says what places and foes look like. A new area needs a scenery
// here and its layers in assets, a new foe a figure in the atlas and a look.
// Whatever has neither is shown as the meadow and its Hopper.

// scenery is how an area looks.
type scenery struct {
	crowd  string         // the picture of an audience or of its buckets, maybe none
	layers string         // its pictures are <layers>_far, _mid, _ground, _near, _rays and _lava
	light  [2]rl.Color    // on the sky and on the ground, for those that borrow their layers
	day    [3][2]rl.Color // the same light from the first stage to the boss
	night  rl.Color       // what is left of the light when a big move is charging
	rays   [2]float32     // how bright the rays are on the first stage and at the boss
	lava   [2]float32     // the same for the glow in the ground; without it there is no _lava
	fall   rl.Rectangle   // water that falls far away, with X in its middle
	eyes   []rl.Vector2   // where something looks out of the dark, the bold ones first
	blue   string         // the picture of a second sky that comes in from the right
	votes  bool           // everybody there raises a hand now and then, <layers>_votes_far
	fars   []string       // other skies that a trick asks for, <layers>_<name>_far, see display.far
	nears  bool           // what one walks to gets nearer after every three fights, <layers>2_far and 3_far
	twice  bool           // the ground looks different from the second trip on, <layers>_two_ground
	freed  bool           // there is a second sky for the time after it was won, <layers>_home_far
	frees  string         // what brings that sky instead: the key of another area or of a scene
	flower string         // stands for the life of a foe
	petals [2]rl.Color    // that fall from it
	bloom  rl.Color       // the light around it
	soul   rl.Color       // what a fallen foe turns into
	tufts  string         // what stands on the ground
	bend   float32        // how far the wind moves that
	stiff  [4]bool        // the kinds it does not move; some of them are mirrored
	air    []weather
	cheers int        // so many of the stands from the back are people who jump for joy
	stands []stand    // what stands in it at its own distance; _mid is the sheet of their pictures
	cloud  string     // the picture of what giggles in the sky until the boss comes
	early  rl.Vector2 // where a very small Hopper has arrived before the hero
	drift  drift      // what lies on the harder road of a fork
	stairs string     // the scenery of a harder road that leads through other rooms
	later  string     // the scenery from the scene in the middle of the way on
	low    []stand    // what stands there when a pull lays it down, with pictures of their own
	yard   string     // the scenery where the boss waits, if that is another place
	hangs  []hanging  // what hangs on the walls and from the ceiling
	wall   string     // the picture of a wall from which people help, who are in <layers>_folk
}

// fightsNearer are the fights after which a place with nears shows its next sky.
const fightsNearer = 3

// closer names the skies of a place where one can see how far one has come.
func (s scenery) closer() []string { return []string{s.layers + "2_far", s.layers + "3_far"} }

// room is the part of a place one fights in: its first road, the harder one, what comes
// after the scene in the middle, or where the boss is.
func (s scenery) room(drifted, boss, late bool) scenery {
	switch {
	case boss && s.yard != "":
		return sceneries[s.yard]
	case late && s.later != "":
		return sceneries[s.later]
	case drifted && s.stairs != "":
		return sceneries[s.stairs]
	}
	return s
}

// drift shows that a foe comes from the harder road: something lies around its feet, and
// more of it is in the air. Without colors it cannot be seen.
type drift struct {
	light, dark rl.Color // where the light falls on it, and in the shade
	speed       float32  // of what is in the air, in pixels per second; less than 0 rises, 0 is nothing
	ground      string   // the picture of another floor, whose dirt also sticks to the foe
	dims        rl.Color // the light on everything, where the harder road is a dark one
	blades      string   // the picture of what is in front of whoever fights there, instead of heaps
	top         float32  // where that begins
	runs        bool     // it runs over the head of the foe instead
	deep        bool     // everybody stands in it up to the knees
}

// snowed is the drift of every place where it snows.
var snowed = drift{light: rl.Color{R: 246, G: 250, B: 255, A: 255}, dark: rl.Color{R: 142, G: 170, B: 222, A: 255}, speed: 58}

// weather is something small that drifts through the air.
type weather struct {
	count   int
	vx, vy  float32 // pixels per second, more if it is near
	size    float32
	color   rl.Color
	glows   bool // otherwise it is a flake
	flicker float32
	low     float32 // it stays below this height
	flat    float32 // how much wider than high it is, for fog
	streak  float32 // how high it is, for rain
}

// evening is the light of a place that changes only for the boss, to a color for the sky and
// one for the ground.
func evening(sky, land rl.Color) [3][2]rl.Color {
	return [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {sky, land}}
}

var meadow = scenery{
	layers: "meadow", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
	day: [3][2]rl.Color{ // it starts in the morning and the boss comes at dusk
		{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
		{{R: 255, G: 226, B: 176, A: 255}, {R: 255, G: 232, B: 196, A: 255}},
		{{R: 236, G: 146, B: 128, A: 255}, {R: 206, G: 158, B: 168, A: 255}},
	},
	night:  rl.Color{R: 34, G: 44, B: 92, A: 255},
	rays:   [2]float32{0.7, 0.7},
	flower: "violet", petals: [2]rl.Color{{R: 232, G: 176, B: 255, A: 255}, {R: 168, G: 104, B: 216, A: 255}},
	bloom: rl.White, soul: rl.Color{R: 255, G: 226, B: 140, A: 255},
	tufts: "grass", bend: 1, stands: meadowStands,
	air: []weather{{count: 26, vx: -9, size: 6, color: rl.Color{R: 255, G: 232, B: 160, A: 255}, glows: true, flicker: 2}}, // pollen
}

var sceneries = map[string]scenery{
	"Green Meadow": meadow,
	"Cinder Works": {
		layers: "cinder", early: rl.Vector2{X: 612, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the smoke closes in, the fire below grows
			{{R: 206, G: 202, B: 226, A: 255}, {R: 236, G: 230, B: 244, A: 255}},
			{{R: 236, G: 214, B: 206, A: 255}, {R: 240, G: 220, B: 220, A: 255}},
			{{R: 255, G: 190, B: 162, A: 255}, {R: 226, G: 186, B: 180, A: 255}},
		},
		night: rl.Color{R: 66, G: 42, B: 62, A: 255},
		rays:  [2]float32{0.35, 1}, lava: [2]float32{0.55, 1.1},
		flower: "match", petals: [2]rl.Color{{R: 255, G: 190, B: 80, A: 255}, {R: 226, G: 70, B: 30, A: 255}},
		bloom: rl.Color{R: 255, G: 120, B: 40, A: 255}, soul: rl.Color{R: 255, G: 130, B: 50, A: 255},
		tufts: "slag", stiff: [4]bool{true, true, true, true}, stands: cinderStands,
		air: []weather{
			{count: 30, vx: -9, vy: 17, size: 2, color: rl.Color{R: 214, G: 196, B: 196, A: 255}},                          // ash
			{count: 16, vx: -6, vy: -24, size: 5, color: rl.Color{R: 255, G: 116, B: 40, A: 255}, glows: true, flicker: 5}, // embers
		},
	},
	"Midnight Tower": {
		layers: "tower", early: rl.Vector2{X: 612, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the moon moves on, and at the boss it is midnight
			{{R: 255, G: 236, B: 226, A: 255}, {R: 255, G: 238, B: 226, A: 255}},
			{{R: 236, G: 240, B: 255, A: 255}, {R: 236, G: 236, B: 252, A: 255}},
			{{R: 190, G: 202, B: 255, A: 255}, {R: 200, G: 204, B: 250, A: 255}},
		},
		night:  rl.Color{R: 48, G: 50, B: 104, A: 255},
		rays:   [2]float32{0.6, 1.2},
		flower: "cog", petals: [2]rl.Color{{R: 252, G: 224, B: 128, A: 255}, {R: 154, G: 90, B: 44, A: 255}},
		bloom: rl.Color{R: 255, G: 200, B: 100, A: 255}, soul: rl.Color{R: 150, G: 200, B: 255, A: 255},
		tufts: "parts", stiff: [4]bool{true, true, true, true}, stands: towerStands,
		air: []weather{{count: 28, vx: -5, vy: 5, size: 4, color: rl.Color{R: 176, G: 208, B: 255, A: 255}, glows: true, flicker: 1.5}}, // dust in the moonlight
	},

	"First Light": {
		layers: "roof", early: rl.Vector2{X: 24, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the only morning. Here it is not the way to the boss, but how much of it is sold
			{{R: 96, G: 108, B: 150, A: 255}, {R: 140, G: 146, B: 186, A: 255}},
			{{R: 178, G: 168, B: 192, A: 255}, {R: 196, G: 192, B: 214, A: 255}},
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
		},
		night:  rl.Color{R: 70, G: 56, B: 104, A: 255},
		rays:   [2]float32{0, 0.8},
		flower: "cog", petals: [2]rl.Color{{R: 252, G: 224, B: 128, A: 255}, {R: 154, G: 92, B: 192, A: 255}},
		bloom: rl.Color{R: 255, G: 200, B: 100, A: 255}, soul: rl.Color{R: 208, G: 152, B: 236, A: 255},
		tufts: "parts", stiff: [4]bool{true, true, true, true}, stands: roofStands,
		air: []weather{{count: 24, vx: -7, vy: -4, size: 4, color: rl.Color{R: 255, G: 204, B: 150, A: 255}, glows: true, flicker: 1.5}}, // dust in the first light
	},

	"Neon Alley": {
		layers: "neon", early: rl.Vector2{X: 24, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the evening ends in blue, at the boss all signs turn red
			{{R: 255, G: 240, B: 236, A: 255}, {R: 255, G: 244, B: 244, A: 255}},
			{{R: 206, G: 214, B: 255, A: 255}, {R: 226, G: 230, B: 255, A: 255}},
			{{R: 255, G: 150, B: 190, A: 255}, {R: 250, G: 178, B: 214, A: 255}},
		},
		night: rl.Color{R: 62, G: 48, B: 112, A: 255},
		rays:  [2]float32{0.6, 1.1}, lava: [2]float32{0.5, 1.1},
		flower: "tube", petals: [2]rl.Color{{R: 255, G: 176, B: 220, A: 255}, {R: 25, G: 240, B: 224, A: 255}},
		bloom: rl.Color{R: 255, G: 60, B: 160, A: 255}, soul: rl.Color{R: 60, G: 240, B: 230, A: 255},
		tufts: "litter", bend: 0.5, stiff: [4]bool{1: true, 2: true, 3: true}, stands: neonStands,
		air: []weather{
			{count: 70, vx: -46, vy: 430, size: 1, color: rl.Color{R: 150, G: 176, B: 240, A: 255}, streak: 12},                       // rain
			{count: 7, vx: -5, vy: -9, size: 70, color: rl.Color{R: 120, G: 60, B: 130, A: 255}, glows: true, flicker: 0.6, low: 170}, // steam
		},
	},

	"Jungle": {
		layers: "jungle", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // a golden morning, a green noon, a dusk as red as a warning
			{{R: 255, G: 250, B: 236, A: 255}, {R: 255, G: 250, B: 240, A: 255}},
			{{R: 216, G: 246, B: 214, A: 255}, {R: 214, G: 238, B: 208, A: 255}},
			{{R: 255, G: 116, B: 118, A: 255}, {R: 214, G: 140, B: 154, A: 255}},
		},
		night: rl.Color{R: 40, G: 50, B: 78, A: 255},
		rays:  [2]float32{0.6, 0.45}, lava: [2]float32{0.8, 0.35},
		fall: rl.Rectangle{X: 326, Y: 88, Width: 24, Height: 96},
		eyes: []rl.Vector2{{X: 92, Y: 194}, {X: 556, Y: 184}, {X: 106, Y: 206}, {X: 562, Y: 204}, {X: 88, Y: 226}, {X: 548, Y: 224}, {X: 160, Y: 212}, {X: 490, Y: 212}, {X: 100, Y: 148}, {X: 566, Y: 146}},

		flower: "hibiscus", petals: [2]rl.Color{{R: 255, G: 124, B: 80, A: 255}, {R: 216, G: 44, B: 68, A: 255}},
		bloom: rl.Color{R: 255, G: 110, B: 90, A: 255}, soul: rl.Color{R: 190, G: 255, B: 120, A: 255},
		tufts: "fern", stiff: [4]bool{true, true, true, true}, stands: jungleStands,
		air: []weather{
			{count: 6, vx: -7, size: 90, color: rl.Color{R: 62, G: 78, B: 56, A: 255}, glows: true, flicker: 0.5}, // mist
			{count: 8, vx: -13, vy: 21, size: 2.4, color: rl.Color{R: 196, G: 160, B: 70, A: 255}},
			{count: 8, vx: -10, vy: 16, size: 2.4, color: rl.Color{R: 120, G: 176, B: 70, A: 255}},                         // leaves
			{count: 20, vx: -4, vy: -5, size: 6, color: rl.Color{R: 226, G: 255, B: 130, A: 255}, glows: true, flicker: 3}, // specks of light
		},
	},

	"Graveyard": {
		layers: "graveyard", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // from the blue hour into a violet night
			{{R: 222, G: 246, B: 255, A: 255}, {R: 240, G: 248, B: 255, A: 255}},
			{{R: 232, G: 214, B: 255, A: 255}, {R: 238, G: 226, B: 255, A: 255}},
			{{R: 240, G: 158, B: 240, A: 255}, {R: 226, G: 184, B: 244, A: 255}},
		},
		night: rl.Color{R: 58, G: 52, B: 104, A: 255},
		rays:  [2]float32{0.8, 1}, lava: [2]float32{0.7, 1.15},
		flower: "candle", petals: [2]rl.Color{{R: 140, G: 252, B: 224, A: 255}, {R: 200, G: 196, B: 220, A: 255}},
		bloom: rl.Color{R: 70, G: 240, B: 214, A: 255}, soul: rl.Color{R: 110, G: 240, B: 220, A: 255},
		tufts: "graves", bend: 1, stiff: [4]bool{1: true, 3: true}, stands: graveyardStands,
		air: []weather{
			{count: 9, vx: -11, size: 15, color: rl.Color{R: 104, G: 126, B: 186, A: 255}, glows: true, flicker: 0.5, low: 236, flat: 6}, // fog
			{count: 15, vx: -7, size: 9, color: rl.Color{R: 70, G: 236, B: 212, A: 255}, glows: true, flicker: 1.6, low: 130},            // wisps
			{count: 7, vx: -16, vy: 13, size: 3, color: rl.Color{R: 150, G: 122, B: 168, A: 255}},                                        // leaves
		},
	},

	"Highbough Gate": {
		layers: "ambush", early: rl.Vector2{X: -80, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the lamps are lit, and then the night comes
			{{R: 255, G: 244, B: 236, A: 255}, {R: 214, G: 208, B: 226, A: 255}},
			{{R: 226, G: 214, B: 250, A: 255}, {R: 190, G: 184, B: 220, A: 255}},
			{{R: 176, G: 170, B: 236, A: 255}, {R: 160, G: 152, B: 206, A: 255}},
		},
		night:  rl.Color{R: 50, G: 48, B: 100, A: 255},
		rays:   [2]float32{0.7, 0.5},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 214, B: 140, A: 255}, {R: 200, G: 196, B: 220, A: 255}},
		bloom: rl.Color{R: 255, G: 190, B: 110, A: 255}, soul: rl.Color{R: 240, G: 236, B: 255, A: 255},
		tufts: "grass", bend: 1, stands: ambushStands, wall: "ambush_wall",
		air: []weather{{count: 14, vx: -9, size: 5, color: rl.Color{R: 255, G: 210, B: 130, A: 255}, glows: true, flicker: 1.4}}, // fireflies
	},

	"Dusk Rooftops": {
		layers: "dusk", early: rl.Vector2{X: 24, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it is always the same evening
			{{R: 255, G: 246, B: 240, A: 255}, {R: 255, G: 246, B: 244, A: 255}},
			{{R: 250, G: 236, B: 246, A: 255}, {R: 250, G: 238, B: 250, A: 255}},
			{{R: 236, G: 214, B: 250, A: 255}, {R: 238, G: 220, B: 250, A: 255}},
		},
		night:  rl.Color{R: 60, G: 48, B: 108, A: 255},
		rays:   [2]float32{0.6, 0.8},
		flower: "lamp", petals: [2]rl.Color{{R: 255, G: 224, B: 140, A: 255}, {R: 154, G: 108, B: 196, A: 255}},
		bloom: rl.Color{R: 255, G: 190, B: 110, A: 255}, soul: rl.Color{R: 214, G: 196, B: 255, A: 255},
		tufts: "roofs", stiff: [4]bool{true, true, true, true}, stands: duskStands,
		air: []weather{
			{count: 16, vx: -22, vy: 5, size: 3, color: rl.Color{R: 244, G: 232, B: 250, A: 255}},                             // down out of the pillows
			{count: 14, vx: -14, vy: -3, size: 4, color: rl.Color{R: 255, G: 206, B: 130, A: 255}, glows: true, flicker: 1.6}, // the last light
		},
	},

	"Glass Fair": {
		layers: "fair", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the evening is the same, only the lamps get more colourful
			{{R: 255, G: 244, B: 240, A: 255}, {R: 255, G: 246, B: 246, A: 255}},
			{{R: 246, G: 238, B: 255, A: 255}, {R: 246, G: 240, B: 255, A: 255}},
			{{R: 240, G: 220, B: 255, A: 255}, {R: 236, G: 226, B: 255, A: 255}},
		},
		night:  rl.Color{R: 56, G: 48, B: 112, A: 255},
		rays:   [2]float32{0.5, 0.9},
		flower: "floss", petals: [2]rl.Color{{R: 255, G: 180, B: 224, A: 255}, {R: 240, G: 144, B: 200, A: 255}},
		bloom: rl.Color{R: 255, G: 150, B: 214, A: 255}, soul: rl.Color{R: 176, G: 236, B: 255, A: 255},
		tufts: "fair", stiff: [4]bool{true, true, true, true}, stands: fairStands,
		air: []weather{
			{count: 12, vx: -20, vy: 11, size: 3, color: rl.Color{R: 255, G: 178, B: 222, A: 255}},                            // paper that somebody threw
			{count: 10, vx: -20, vy: 9, size: 3, color: rl.Color{R: 164, G: 230, B: 250, A: 255}},                             // in two colours
			{count: 12, vx: -12, vy: -3, size: 4, color: rl.Color{R: 255, G: 224, B: 160, A: 255}, glows: true, flicker: 1.8}, // sparks of glass
		},
	},
	"The Mute Opera": {
		layers: "opera", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // one lamp after the other goes out in the house, and the stage gets brighter
			{{R: 255, G: 246, B: 250, A: 255}, {R: 246, G: 236, B: 246, A: 255}},
			{{R: 232, G: 222, B: 246, A: 255}, {R: 250, G: 240, B: 246, A: 255}},
			{{R: 200, G: 190, B: 230, A: 255}, {R: 255, G: 246, B: 246, A: 255}},
		},
		night:  rl.Color{R: 48, G: 36, B: 88, A: 255},
		rays:   [2]float32{0.4, 1},
		flower: "rose", petals: [2]rl.Color{{R: 206, G: 128, B: 240, A: 255}, {R: 150, G: 80, B: 200, A: 255}},
		bloom: rl.Color{R: 206, G: 128, B: 240, A: 255}, soul: rl.Color{R: 240, G: 220, B: 255, A: 255},
		tufts: "stage", stiff: [4]bool{true, true, true, true}, stands: operaStands,
		air: []weather{
			{count: 18, vx: -4, vy: 4, size: 3, color: rl.Color{R: 255, G: 236, B: 210, A: 255}},                            // dust in the light
			{count: 10, vx: -9, vy: 12, size: 3, color: rl.Color{R: 206, G: 128, B: 240, A: 255}},                           // petals from the boxes
			{count: 8, vx: -3, vy: -2, size: 4, color: rl.Color{R: 255, G: 214, B: 150, A: 255}, glows: true, flicker: 1.4}, // the small lamps
		},
	},
	"The Long Good Night": { // the opera, with everybody asleep
		crowd:  "gallery",
		layers: "opera", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it gets lighter with everybody who wakes
			{{R: 118, G: 118, B: 190, A: 255}, {R: 150, G: 146, B: 206, A: 255}},
			{{R: 190, G: 176, B: 226, A: 255}, {R: 206, G: 194, B: 230, A: 255}},
			{{R: 255, G: 244, B: 246, A: 255}, {R: 255, G: 244, B: 240, A: 255}},
		},
		night:  rl.Color{R: 48, G: 36, B: 88, A: 255},
		rays:   [2]float32{0.4, 1},
		flower: "rose", petals: [2]rl.Color{{R: 206, G: 128, B: 240, A: 255}, {R: 150, G: 80, B: 200, A: 255}},
		bloom: rl.Color{R: 206, G: 128, B: 240, A: 255}, soul: rl.Color{R: 240, G: 220, B: 255, A: 255},
		tufts: "stage", stiff: [4]bool{true, true, true, true}, stands: operaStands,
		air: []weather{
			{count: 18, vx: -4, vy: 4, size: 3, color: rl.Color{R: 255, G: 236, B: 210, A: 255}},                            // dust in the light
			{count: 10, vx: -9, vy: 12, size: 3, color: rl.Color{R: 206, G: 128, B: 240, A: 255}},                           // petals from the boxes
			{count: 8, vx: -3, vy: -2, size: 4, color: rl.Color{R: 255, G: 214, B: 150, A: 255}, glows: true, flicker: 1.4}, // the small lamps
		},
	},
	"Mosswood": {
		layers: "moss", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it gets darker the deeper one walks
			{{R: 255, G: 250, B: 234, A: 255}, {R: 255, G: 250, B: 240, A: 255}},
			{{R: 224, G: 248, B: 224, A: 255}, {R: 224, G: 244, B: 220, A: 255}},
			{{R: 184, G: 220, B: 216, A: 255}, {R: 188, G: 220, B: 204, A: 255}},
		},
		night:  rl.Color{R: 32, G: 60, B: 76, A: 255},
		rays:   [2]float32{0.7, 0.4},
		flower: "anemone", petals: [2]rl.Color{{R: 255, G: 144, B: 188, A: 255}, {R: 200, G: 72, B: 128, A: 255}},
		bloom: rl.Color{R: 255, G: 160, B: 200, A: 255}, soul: rl.Color{R: 192, G: 255, B: 176, A: 255},
		tufts: "moss", bend: 1, stiff: [4]bool{1: true, 2: true, 3: true}, stands: mossStands,
		air: []weather{
			{count: 18, vx: -5, vy: -9, size: 4, color: rl.Color{R: 208, G: 255, B: 240, A: 255}, glows: true, flicker: 1.6}, // bubbles that think there is still water
			{count: 9, vx: -11, vy: 15, size: 2.4, color: rl.Color{R: 144, G: 192, B: 96, A: 255}},                           // leaves
		},
	},
	"Broken Quarry": {
		layers: "quarry", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the evening comes down the steps
			{{R: 255, G: 246, B: 234, A: 255}, {R: 255, G: 250, B: 240, A: 255}},
			{{R: 255, G: 228, B: 210, A: 255}, {R: 255, G: 232, B: 220, A: 255}},
			{{R: 244, G: 180, B: 168, A: 255}, {R: 236, G: 192, B: 184, A: 255}},
		},
		night:  rl.Color{R: 72, G: 60, B: 104, A: 255},
		rays:   [2]float32{0.5, 0.9},
		flower: "buoy", petals: [2]rl.Color{{R: 255, G: 128, B: 112, A: 255}, {R: 248, G: 240, B: 224, A: 255}},
		bloom: rl.Color{R: 255, G: 208, B: 128, A: 255}, soul: rl.Color{R: 255, G: 220, B: 160, A: 255},
		tufts: "works", stiff: [4]bool{true, true, true, true}, stands: quarryStands,
		air: []weather{
			{count: 22, vx: -14, vy: 3, size: 2.4, color: rl.Color{R: 255, G: 232, B: 200, A: 255}},                         // dust of the stones
			{count: 8, vx: -9, vy: -3, size: 4, color: rl.Color{R: 255, G: 216, B: 144, A: 255}, glows: true, flicker: 1.4}, // and the sun in it
		},
	},
	"The Clean Square": {
		layers: "square", early: rl.Vector2{X: 24, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // a bright day, and at the end the sun is packed as well
			{{R: 255, G: 252, B: 240, A: 255}, {R: 255, G: 252, B: 244, A: 255}},
			{{R: 250, G: 240, B: 226, A: 255}, {R: 250, G: 242, B: 230, A: 255}},
			{{R: 244, G: 212, B: 190, A: 255}, {R: 236, G: 214, B: 204, A: 255}},
		},
		night:  rl.Color{R: 40, G: 52, B: 92, A: 255},
		rays:   [2]float32{0.6, 0.5},
		flower: "dandelion", petals: [2]rl.Color{{R: 255, G: 255, B: 255, A: 255}, {R: 200, G: 220, B: 236, A: 255}},
		bloom: rl.White, soul: rl.Color{R: 214, G: 236, B: 255, A: 255},
		tufts: "packed", stiff: [4]bool{true, true, true, true}, stands: squareStands,
		air: []weather{{count: 24, vx: -14, vy: -3, size: 3, color: rl.Color{R: 255, G: 255, B: 250, A: 255}}}, // seeds of the dandelions
	},
	"Now Serving 400": {
		crowd: "bigstamp", layers: "ring", early: rl.Vector2{X: 24, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the evening on which the story began
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 244, B: 240, A: 255}},
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 244, B: 240, A: 255}},
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 244, B: 240, A: 255}},
		},
		night:  rl.Color{R: 48, G: 40, B: 92, A: 255},
		rays:   [2]float32{0.4, 0.4},
		flower: "signal", petals: [2]rl.Color{{R: 255, G: 224, B: 150, A: 255}, {R: 224, G: 96, B: 96, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 160, A: 255}, soul: rl.Color{R: 214, G: 226, B: 255, A: 255},
		tufts: "grass", bend: 1, cheers: 20, stands: ringStands,
		air: []weather{{count: 22, vx: -7, size: 5, color: rl.Color{R: 255, G: 216, B: 140, A: 255}, glows: true, flicker: 2}}, // fireflies
	},
	"Grey Alley": {
		layers: "alley", early: rl.Vector2{X: 612, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it gets darker, but no color comes back
			{{R: 250, G: 250, B: 250, A: 255}, {R: 250, G: 250, B: 250, A: 255}},
			{{R: 228, G: 228, B: 234, A: 255}, {R: 232, G: 232, B: 238, A: 255}},
			{{R: 204, G: 204, B: 216, A: 255}, {R: 212, G: 212, B: 222, A: 255}},
		},
		night:  rl.Color{R: 52, G: 54, B: 70, A: 255},
		rays:   [2]float32{0.4, 0.6},
		flower: "signal", petals: [2]rl.Color{{R: 240, G: 240, B: 240, A: 255}, {R: 140, G: 142, B: 152, A: 255}},
		bloom: rl.White, soul: rl.Color{R: 232, G: 232, B: 240, A: 255},
		tufts: "cans", stiff: [4]bool{true, true, true, true}, stands: alleyStands,
		air: []weather{{count: 26, vx: -8, vy: 14, size: 2.4, color: rl.Color{R: 226, G: 226, B: 228, A: 255}}}, // flakes of paint
	},
	"Room 101": {
		layers: "office", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the lamps go out, one row after the other
			{{R: 255, G: 252, B: 240, A: 255}, {R: 255, G: 252, B: 244, A: 255}},
			{{R: 232, G: 232, B: 220, A: 255}, {R: 236, G: 236, B: 226, A: 255}},
			{{R: 200, G: 206, B: 206, A: 255}, {R: 210, G: 214, B: 212, A: 255}},
		},
		night:  rl.Color{R: 24, G: 50, B: 62, A: 255},
		rays:   [2]float32{0.6, 0.3},
		flower: "potplant", petals: [2]rl.Color{{R: 132, G: 196, B: 84, A: 255}, {R: 60, G: 130, B: 76, A: 255}},
		bloom: rl.Color{R: 236, G: 255, B: 190, A: 255}, soul: rl.Color{R: 232, G: 244, B: 208, A: 255},
		tufts: "files", stiff: [4]bool{true, true, true, true}, stands: officeStands,
		air: []weather{{count: 22, vx: -3, vy: 3, size: 4, color: rl.Color{R: 255, G: 248, B: 200, A: 255}, glows: true, flicker: 1}}, // dust under the lamps
	},
	"Silent Lake": {
		layers: "lake", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the sky gets brighter, the ice darker
			{{R: 240, G: 248, B: 255, A: 255}, {R: 244, G: 250, B: 255, A: 255}},
			{{R: 216, G: 236, B: 255, A: 255}, {R: 224, G: 240, B: 255, A: 255}},
			{{R: 192, G: 204, B: 255, A: 255}, {R: 204, G: 216, B: 255, A: 255}},
		},
		night:  rl.Color{R: 24, G: 44, B: 100, A: 255},
		rays:   [2]float32{0.5, 1},
		flower: "rime", petals: [2]rl.Color{{R: 216, G: 244, B: 255, A: 255}, {R: 112, G: 176, B: 224, A: 255}},
		bloom: rl.Color{R: 160, G: 228, B: 255, A: 255}, soul: rl.Color{R: 184, G: 240, B: 255, A: 255},
		tufts: "shards", stiff: [4]bool{true, true, true, true}, stands: lakeStands,
		air: []weather{
			{count: 40, vx: -13, vy: 22, size: 2.6, color: rl.Color{R: 240, G: 250, B: 255, A: 255}},                        // snow
			{count: 10, vx: -4, vy: 6, size: 5, color: rl.Color{R: 144, G: 255, B: 224, A: 255}, glows: true, flicker: 1.2}, // the light of the north
		},
	},
	"Thunder Mast": {
		layers: "mast", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the cloud closes in
			{{R: 240, G: 236, B: 255, A: 255}, {R: 244, G: 240, B: 255, A: 255}},
			{{R: 220, G: 216, B: 248, A: 255}, {R: 224, G: 220, B: 248, A: 255}},
			{{R: 196, G: 188, B: 240, A: 255}, {R: 204, G: 196, B: 236, A: 255}},
		},
		night:  rl.Color{R: 44, G: 40, B: 96, A: 255},
		rays:   [2]float32{0.6, 0.4},
		flower: "lantern", petals: [2]rl.Color{{R: 255, G: 232, B: 144, A: 255}, {R: 140, G: 128, B: 208, A: 255}},
		bloom: rl.Color{R: 255, G: 224, B: 128, A: 255}, soul: rl.Color{R: 255, G: 240, B: 160, A: 255},
		tufts: "deck", stiff: [4]bool{true, true, true, true}, stands: mastStands,
		air: []weather{
			{count: 60, vx: -90, vy: 420, size: 1, color: rl.Color{R: 168, G: 176, B: 232, A: 255}, streak: 12},                        // rain
			{count: 6, vx: -26, size: 80, color: rl.Color{R: 96, G: 92, B: 144, A: 255}, glows: true, flicker: 0.5, low: 240, flat: 3}, // the cloud itself
		},
	},
	"The Moon Aisle": {
		layers: "moonaisle", freed: true, early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // nobody has turned the lamps on, the moon has to do
			{{R: 255, G: 252, B: 244, A: 255}, {R: 250, G: 250, B: 252, A: 255}},
			{{R: 236, G: 238, B: 248, A: 255}, {R: 236, G: 238, B: 248, A: 255}},
			{{R: 214, G: 222, B: 246, A: 255}, {R: 220, G: 226, B: 246, A: 255}},
		},
		night:  rl.Color{R: 40, G: 48, B: 84, A: 255},
		rays:   [2]float32{0.7, 0.9},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 244, B: 208, A: 255}, {R: 214, G: 180, B: 130, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 190, A: 255}, soul: rl.Color{R: 255, G: 244, B: 200, A: 255},
		tufts: "stock", stiff: [4]bool{true, true, true, true}, stands: moonaisleStands,
		air: []weather{
			{count: 20, vx: -3, vy: 3, size: 3, color: rl.Color{R: 255, G: 250, B: 226, A: 255}, glows: true, flicker: 1.4}, // dust in the moonlight
			{count: 8, vx: -10, vy: 11, size: 3, color: rl.Color{R: 220, G: 176, B: 120, A: 255}},                           // shreds of brown paper
		},
	},
	"The Dream Aisle": {
		layers: "dreamaisle", freed: true, early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it gets later without anybody going to bed
			{{R: 255, G: 246, B: 255, A: 255}, {R: 250, G: 246, B: 255, A: 255}},
			{{R: 244, G: 232, B: 252, A: 255}, {R: 240, G: 232, B: 252, A: 255}},
			{{R: 222, G: 208, B: 246, A: 255}, {R: 224, G: 212, B: 246, A: 255}},
		},
		night:  rl.Color{R: 44, G: 34, B: 80, A: 255},
		rays:   [2]float32{0.6, 0.9},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 244, B: 208, A: 255}, {R: 214, G: 180, B: 130, A: 255}},
		bloom: rl.Color{R: 255, G: 214, B: 190, A: 255}, soul: rl.Color{R: 232, G: 208, B: 255, A: 255},
		tufts: "stock", stiff: [4]bool{true, true, true, true}, stands: dreamaisleStands,
		air: []weather{
			{count: 16, vx: -3, vy: -5, size: 5, color: rl.Color{R: 255, G: 206, B: 214, A: 255}, glows: true, flicker: 1.4}, // dreams that found a gap in their lid
			{count: 12, vx: -6, vy: 4, size: 3, color: rl.Color{R: 250, G: 248, B: 255, A: 255}},                             // tufts of wool
		},
	},
	"The Sea Cellar": {
		layers: "cellar", freed: true, early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the further down, the more it smells of salt
			{{R: 246, G: 255, B: 255, A: 255}, {R: 246, G: 255, B: 255, A: 255}},
			{{R: 226, G: 244, B: 248, A: 255}, {R: 228, G: 244, B: 248, A: 255}},
			{{R: 204, G: 230, B: 240, A: 255}, {R: 208, G: 230, B: 238, A: 255}},
		},
		night:  rl.Color{R: 18, G: 44, B: 72, A: 255},
		rays:   [2]float32{0.5, 0.8},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 244, B: 208, A: 255}, {R: 214, G: 180, B: 130, A: 255}},
		bloom: rl.Color{R: 150, G: 236, B: 236, A: 255}, soul: rl.Color{R: 180, G: 250, B: 244, A: 255},
		tufts: "stock", stiff: [4]bool{true, true, true, true}, stands: cellarStands,
		air: []weather{
			{count: 26, vx: -2, vy: 96, size: 1.6, color: rl.Color{R: 170, G: 232, B: 240, A: 255}, streak: 6},                // it drips from the vaults
			{count: 10, vx: -4, vy: -10, size: 4, color: rl.Color{R: 176, G: 244, B: 240, A: 255}, glows: true, flicker: 1.4}, // bubbles
		},
	},
	"Doorstep Pass": {
		layers: "doors", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the lamps beside the doors go on
			{{R: 255, G: 252, B: 246, A: 255}, {R: 250, G: 250, B: 255, A: 255}},
			{{R: 240, G: 240, B: 250, A: 255}, {R: 238, G: 242, B: 255, A: 255}},
			{{R: 222, G: 216, B: 240, A: 255}, {R: 222, G: 226, B: 250, A: 255}},
		},
		night:  rl.Color{R: 40, G: 56, B: 112, A: 255},
		rays:   [2]float32{0.6, 0.8},
		flower: "lolly", petals: [2]rl.Color{{R: 255, G: 200, B: 120, A: 255}, {R: 150, G: 226, B: 220, A: 255}},
		bloom: rl.Color{R: 255, G: 226, B: 170, A: 255}, soul: rl.Color{R: 255, G: 244, B: 216, A: 255},
		tufts: "beach", stiff: [4]bool{true, true, true, true}, stands: doorsStands, drift: snowed,
		air: []weather{
			{count: 40, vx: -11, vy: 20, size: 2.6, color: rl.Color{R: 246, G: 251, B: 255, A: 255}}, // it always snows a little
		},
	},
	"Carrot Market": {
		layers: "market", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the market is open until the last nose is sold
			{{R: 255, G: 252, B: 244, A: 255}, {R: 252, G: 250, B: 252, A: 255}},
			{{R: 255, G: 240, B: 228, A: 255}, {R: 246, G: 240, B: 248, A: 255}},
			{{R: 246, G: 216, B: 214, A: 255}, {R: 232, G: 220, B: 240, A: 255}},
		},
		night:  rl.Color{R: 48, G: 52, B: 104, A: 255},
		rays:   [2]float32{0.6, 0.9},
		flower: "lolly", petals: [2]rl.Color{{R: 255, G: 200, B: 120, A: 255}, {R: 150, G: 226, B: 220, A: 255}},
		bloom: rl.Color{R: 255, G: 214, B: 160, A: 255}, soul: rl.Color{R: 255, G: 240, B: 214, A: 255},
		tufts: "beach", stiff: [4]bool{true, true, true, true}, stands: marketStands, drift: snowed,
		air: []weather{
			{count: 40, vx: -11, vy: 20, size: 2.6, color: rl.Color{R: 246, G: 251, B: 255, A: 255}}, // it always snows a little
		},
	},
	"The Last of July": {
		layers: "july", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // for them it is still July
			{{R: 255, G: 255, B: 250, A: 255}, {R: 250, G: 252, B: 255, A: 255}},
			{{R: 250, G: 244, B: 240, A: 255}, {R: 242, G: 244, B: 252, A: 255}},
			{{R: 244, G: 226, B: 222, A: 255}, {R: 230, G: 230, B: 248, A: 255}},
		},
		night:  rl.Color{R: 36, G: 60, B: 116, A: 255},
		rays:   [2]float32{0.7, 0.9},
		flower: "lolly", petals: [2]rl.Color{{R: 255, G: 200, B: 120, A: 255}, {R: 150, G: 226, B: 220, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 168, A: 255}, soul: rl.Color{R: 255, G: 246, B: 220, A: 255},
		tufts: "beach", stiff: [4]bool{true, true, true, true}, stands: julyStands, drift: snowed,
		air: []weather{
			{count: 40, vx: -11, vy: 20, size: 2.6, color: rl.Color{R: 246, G: 251, B: 255, A: 255}},                       // it always snows a little
			{count: 8, vx: 5, vy: -4, size: 5, color: rl.Color{R: 255, G: 240, B: 180, A: 255}, glows: true, flicker: 1.2}, // the lamps on the beach
		},
	},
	"The First of August": {
		layers: "thaw", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it gets warmer from hit to hit
			{{R: 255, G: 246, B: 232, A: 255}, {R: 250, G: 244, B: 244, A: 255}},
			{{R: 255, G: 240, B: 216, A: 255}, {R: 250, G: 238, B: 232, A: 255}},
			{{R: 255, G: 232, B: 196, A: 255}, {R: 250, G: 230, B: 216, A: 255}},
		},
		night:  rl.Color{R: 74, G: 52, B: 84, A: 255},
		rays:   [2]float32{0.8, 1},
		flower: "lolly", petals: [2]rl.Color{{R: 255, G: 200, B: 120, A: 255}, {R: 150, G: 226, B: 220, A: 255}},
		bloom: rl.Color{R: 255, G: 222, B: 150, A: 255}, soul: rl.Color{R: 255, G: 240, B: 200, A: 255},
		tufts: "beach", stiff: [4]bool{true, true, true, true}, stands: thawStands, drift: snowed,
		air: []weather{
			{count: 24, vx: -2, vy: 120, size: 1.6, color: rl.Color{R: 214, G: 238, B: 255, A: 255}, streak: 6},              // everything drips
			{count: 18, vx: 6, vy: -12, size: 4, color: rl.Color{R: 255, G: 226, B: 140, A: 255}, glows: true, flicker: 1.4}, // summer
		},
	},
	"Crumbly Corner": {
		layers: "corner", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the evening goes on, and the rain does not
			{{R: 255, G: 252, B: 250, A: 255}, {R: 255, G: 252, B: 250, A: 255}},
			{{R: 236, G: 232, B: 246, A: 255}, {R: 240, G: 236, B: 248, A: 255}},
			{{R: 212, G: 212, B: 242, A: 255}, {R: 226, G: 224, B: 246, A: 255}},
		},
		night:  rl.Color{R: 40, G: 48, B: 104, A: 255},
		rays:   [2]float32{0.5, 0.8},
		flower: "match", petals: [2]rl.Color{{R: 255, G: 224, B: 160, A: 255}, {R: 240, G: 160, B: 80, A: 255}},
		bloom: rl.Color{R: 255, G: 190, B: 110, A: 255}, soul: rl.Color{R: 255, G: 240, B: 214, A: 255},
		tufts: "slag", stiff: [4]bool{true, true, true, true}, stands: cornerStands,
		drift: drift{light: rl.Color{R: 176, G: 134, B: 108, A: 255}, dark: rl.Color{R: 116, G: 78, B: 66, A: 255}, ground: "corner_mud_ground"},
		air: []weather{
			{count: 54, vx: -40, vy: 330, size: 1.6, color: rl.Color{R: 190, G: 212, B: 246, A: 255}, streak: 12},
		},
	},
	"Singing Caves": {
		layers: "caves", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the further in, the more it shines
			{{R: 230, G: 226, B: 246, A: 255}, {R: 236, G: 232, B: 250, A: 255}},
			{{R: 240, G: 240, B: 252, A: 255}, {R: 242, G: 240, B: 252, A: 255}},
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
		},
		night:  rl.Color{R: 52, G: 48, B: 112, A: 255},
		rays:   [2]float32{0.6, 1},
		flower: "lolly", petals: [2]rl.Color{{R: 150, G: 244, B: 228, A: 255}, {R: 196, G: 176, B: 244, A: 255}},
		bloom: rl.Color{R: 120, G: 216, B: 208, A: 255}, soul: rl.Color{R: 200, G: 250, B: 240, A: 255},
		tufts: "slag", stiff: [4]bool{true, true, true, true}, stands: cavesStands,
		drift: drift{dims: rl.Color{R: 128, G: 122, B: 168, A: 255}},
		air: []weather{
			{count: 18, vx: 3, vy: -5, size: 5, color: rl.Color{R: 150, G: 244, B: 228, A: 255}, glows: true, flicker: 1.3}, // dust that hangs there
		},
	},
	"Checkered Hill": {
		layers: "hill", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // a long afternoon
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 255, G: 248, B: 236, A: 255}, {R: 255, G: 248, B: 240, A: 255}},
			{{R: 255, G: 234, B: 210, A: 255}, {R: 255, G: 238, B: 220, A: 255}},
		},
		night:  rl.Color{R: 96, G: 72, B: 120, A: 255},
		rays:   [2]float32{0.5, 0.9},
		flower: "lolly", petals: [2]rl.Color{{R: 255, G: 214, B: 224, A: 255}, {R: 176, G: 226, B: 200, A: 255}},
		bloom: rl.Color{R: 255, G: 226, B: 176, A: 255}, soul: rl.Color{R: 255, G: 244, B: 216, A: 255},
		stands: hillStands,
		drift: drift{light: rl.Color{R: 164, G: 220, B: 112, A: 255}, dark: rl.Color{R: 60, G: 132, B: 76, A: 255},
			ground: "hill_tall_ground", blades: "hill_drift", top: 232},
		air: []weather{
			{count: 16, vx: 9, vy: -3, size: 3, color: rl.Color{R: 255, G: 250, B: 236, A: 255}}, // seeds on their way
		},
	},
	"The White Beach": {
		layers: "beach", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // paper has no evening, it only gets a little warmer
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 255, G: 250, B: 242, A: 255}, {R: 255, G: 250, B: 244, A: 255}},
			{{R: 252, G: 240, B: 226, A: 255}, {R: 250, G: 240, B: 230, A: 255}},
		},
		night:  rl.Color{R: 96, G: 78, B: 104, A: 255},
		rays:   [2]float32{0.2, 0.35},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 240, A: 255}, {R: 176, G: 164, B: 168, A: 255}},
		bloom: rl.Color{R: 255, G: 236, B: 206, A: 255}, soul: rl.Color{R: 255, G: 250, B: 236, A: 255},
		tufts: "coast", stiff: [4]bool{true, true, true, true}, stands: beachStands,
		drift: drift{light: rl.Color{R: 255, G: 250, B: 240, A: 255}, dark: rl.Color{R: 150, G: 138, B: 146, A: 255}, ground: "beach_deep_ground", deep: true},
		air: []weather{
			{count: 12, vx: -9, vy: 5, size: 2, color: rl.Color{R: 150, G: 138, B: 146, A: 255}}, // specks of ink
		},
	},
	"Almost Town": {
		layers: "town", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 246, G: 240, B: 246, A: 255}, {R: 246, G: 242, B: 248, A: 255}},
			{{R: 232, G: 222, B: 236, A: 255}, {R: 234, G: 226, B: 238, A: 255}},
		},
		night:  rl.Color{R: 60, G: 44, B: 84, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "lamp", petals: [2]rl.Color{{R: 255, G: 226, B: 176, A: 255}, {R: 176, G: 150, B: 180, A: 255}},
		bloom: rl.Color{R: 255, G: 210, B: 150, A: 255}, soul: rl.Color{R: 255, G: 236, B: 206, A: 255},
		tufts: "coast", stiff: [4]bool{true, true, true, true}, stands: townStands,
		drift: drift{light: rl.Color{R: 176, G: 160, B: 178, A: 255}, dark: rl.Color{R: 108, G: 86, B: 112, A: 255}, ground: "town_wet_ground", runs: true},
		air: []weather{
			{count: 16, vx: 4, vy: -7, size: 4, color: rl.Color{R: 255, G: 214, B: 150, A: 255}, glows: true, flicker: 1.2}, // from the windows
		},
	},
	"Two Skies": {
		layers: "skies", blue: "skies_blue_far", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
		},
		night:  rl.Color{R: 52, G: 56, B: 116, A: 255},
		rays:   [2]float32{0.3, 0.3},
		flower: "bubble", petals: [2]rl.Color{{R: 244, G: 252, B: 255, A: 255}, {R: 100, G: 180, B: 252, A: 255}},
		bloom: rl.Color{R: 160, G: 214, B: 255, A: 255}, soul: rl.Color{R: 228, G: 248, B: 255, A: 255},
		tufts: "coast", stiff: [4]bool{true, true, true, true}, stands: skiesStands,
		air: []weather{
			{count: 22, vx: -30, vy: -8, size: 2.4, color: rl.Color{R: 214, G: 238, B: 255, A: 255}}, // spray
		},
	},
	"Serious Fair": {
		layers: "serious", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it stays bright, as announced
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 255, G: 252, B: 244, A: 255}, {R: 255, G: 252, B: 246, A: 255}},
			{{R: 255, G: 232, B: 206, A: 255}, {R: 255, G: 236, B: 216, A: 255}},
		},
		night:  rl.Color{R: 72, G: 80, B: 128, A: 255},
		rays:   [2]float32{0.3, 0.6},
		flower: "floss", petals: [2]rl.Color{{R: 248, G: 204, B: 88, A: 255}, {R: 108, G: 192, B: 168, A: 255}},
		bloom: rl.Color{R: 255, G: 232, B: 160, A: 255}, soul: rl.Color{R: 255, G: 240, B: 196, A: 255},
		stands: seriousStands,
		drift:  drift{light: rl.Color{R: 255, G: 246, B: 220, A: 255}, blades: "serious_drift", top: 230},
	},
	"Echo of a Laugh": {
		layers: "hats", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // an afternoon in narrow lanes
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 255, G: 244, B: 240, A: 255}, {R: 255, G: 246, B: 244, A: 255}},
			{{R: 250, G: 214, B: 222, A: 255}, {R: 246, G: 222, B: 232, A: 255}},
		},
		night:  rl.Color{R: 64, G: 52, B: 112, A: 255},
		rays:   [2]float32{0.4, 0.7},
		flower: "ticket", petals: [2]rl.Color{{R: 200, G: 176, B: 240, A: 255}, {R: 248, G: 204, B: 88, A: 255}},
		bloom: rl.Color{R: 236, G: 220, B: 255, A: 255}, soul: rl.Color{R: 240, G: 228, B: 255, A: 255},
		stands: hatsStands, cloud: "hats_cloud",
		drift: drift{light: rl.Color{R: 255, G: 246, B: 220, A: 255}, blades: "hats_drift"},
	},
	"The Lowest Drawer": {
		layers: "drawer", freed: true, early: rl.Vector2{X: 24, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it gets lighter with every drawer that is empty
			{{R: 226, G: 228, B: 250, A: 255}, {R: 234, G: 234, B: 250, A: 255}},
			{{R: 238, G: 234, B: 246, A: 255}, {R: 244, G: 238, B: 244, A: 255}},
			{{R: 255, G: 246, B: 232, A: 255}, {R: 255, G: 246, B: 234, A: 255}},
		},
		night:  rl.Color{R: 22, G: 24, B: 54, A: 255},
		rays:   [2]float32{0.4, 1},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 244, B: 208, A: 255}, {R: 214, G: 180, B: 130, A: 255}},
		bloom: rl.Color{R: 255, G: 216, B: 150, A: 255}, soul: rl.Color{R: 255, G: 232, B: 180, A: 255},
		tufts: "stock", stiff: [4]bool{true, true, true, true}, stands: drawerStands,
		air: []weather{
			{count: 22, vx: -3, vy: -4, size: 4, color: rl.Color{R: 255, G: 222, B: 150, A: 255}, glows: true, flicker: 1.4}, // what shines out of the last drawer
		},
	},
	"Bath Time": {
		crowd: "buckets", layers: "bath", early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // it gets lighter with everything that comes back
			{{R: 220, G: 208, B: 244, A: 255}, {R: 228, G: 216, B: 244, A: 255}},
			{{R: 244, G: 224, B: 240, A: 255}, {R: 244, G: 228, B: 236, A: 255}},
			{{R: 255, G: 244, B: 236, A: 255}, {R: 255, G: 246, B: 240, A: 255}},
		},
		night:  rl.Color{R: 52, G: 44, B: 104, A: 255},
		rays:   [2]float32{0.5, 1},
		flower: "bubble", petals: [2]rl.Color{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 192, B: 220, A: 255}},
		bloom: rl.Color{R: 255, G: 216, B: 240, A: 255}, soul: rl.Color{R: 216, G: 244, B: 255, A: 255},
		tufts: "wash", stiff: [4]bool{true, true, true, true}, stands: bathStands,
		air: []weather{
			{count: 20, vx: -5, vy: -12, size: 5, color: rl.Color{R: 255, G: 228, B: 248, A: 255}, glows: true, flicker: 1.2}, // bubbles
			{count: 10, vx: -8, vy: 3, size: 3, color: rl.Color{R: 255, G: 208, B: 160, A: 255}, glows: true, flicker: 1.6},   // the last light
		},
	},
}

func init() { // light falls into the rooms of the house alike
	parlour := scenery{
		layers: "parlour", early: rl.Vector2{X: 614, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // outside is fog, so it is always the same hour
			{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
			{{R: 255, G: 248, B: 236, A: 255}, {R: 255, G: 248, B: 238, A: 255}},
			{{R: 255, G: 240, B: 220, A: 255}, {R: 255, G: 242, B: 226, A: 255}},
		},
		night:  rl.Color{R: 60, G: 60, B: 108, A: 255},
		rays:   [2]float32{0.3, 0.45},
		flower: "ticket", petals: [2]rl.Color{{R: 152, G: 216, B: 196, A: 255}, {R: 255, G: 240, B: 208, A: 255}},
		bloom: rl.Color{R: 255, G: 226, B: 170, A: 255}, soul: rl.Color{R: 255, G: 240, B: 208, A: 255},
		stands: parlourStands, stairs: "Back stairs", yard: "Before Number 44",
		hangs: []hanging{{lampHangs, 308, -6}, {hillsHang, 204, 92}, {teaHangs, 590, 56}},
		air: []weather{
			{count: 18, vx: -3, vy: -5, size: 3, color: rl.Color{R: 255, G: 236, B: 196, A: 255}, glows: true, flicker: 1.2}, // dust in the light, steam of the tea
		},
	}
	back, garden := parlour, parlour
	back.layers, back.stands, back.hangs = "back", backStands, []hanging{{bulbHangs, 320, -6}}
	back.stairs, back.yard = "", ""
	garden.layers, garden.stands, garden.hangs = "garden", gardenStands, nil
	garden.stairs, garden.yard = "", ""
	sceneries["Number 44"], sceneries["Back stairs"], sceneries["Before Number 44"] = parlour, back, garden
}

func init() { // the post office is round, warm and a little tired
	hall := scenery{
		layers: "hall", early: rl.Vector2{X: 24, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{{R: 244, G: 246, B: 255, A: 255}, {R: 244, G: 244, B: 255, A: 255}},
			{{R: 255, G: 250, B: 240, A: 255}, {R: 255, G: 250, B: 242, A: 255}},
			{{R: 255, G: 238, B: 216, A: 255}, {R: 255, G: 240, B: 222, A: 255}},
		},
		night:  rl.Color{R: 48, G: 46, B: 92, A: 255},
		rays:   [2]float32{0.25, 0.4},
		flower: "ticket", petals: [2]rl.Color{{R: 248, G: 248, B: 212, A: 255}, {R: 184, G: 192, B: 96, A: 255}},
		bloom: rl.Color{R: 240, G: 244, B: 190, A: 255}, soul: rl.Color{R: 248, G: 248, B: 212, A: 255},
		stands: hallStands, stairs: "Slide",
		air: []weather{
			{count: 14, vx: -10, vy: 7, size: 5, color: rl.Color{R: 255, G: 250, B: 232, A: 255}},                            // letters that nobody has caught
			{count: 14, vx: -3, vy: -5, size: 3, color: rl.Color{R: 255, G: 240, B: 200, A: 255}, glows: true, flicker: 1.2}, // dust in the light
		},
	}
	slide := hall
	slide.layers, slide.stands, slide.stairs, slide.early = "slide", slideStands, "", rl.Vector2{}
	slide.air = []weather{{count: 22, vx: -46, vy: 26, size: 5, color: rl.Color{R: 250, G: 252, B: 255, A: 255}}}
	wait := hall
	wait.layers, wait.stands, wait.stairs, wait.early = "wait", waitStands, "Queue", rl.Vector2{X: 616, Y: 286}
	wait.petals = [2]rl.Color{{R: 255, G: 244, B: 220, A: 255}, {R: 208, G: 156, B: 120, A: 255}}
	wait.bloom, wait.soul = rl.Color{R: 255, G: 222, B: 180, A: 255}, rl.Color{R: 255, G: 240, B: 216, A: 255}
	wait.air = hall.air[1:]
	queue := wait
	queue.layers, queue.stands, queue.stairs, queue.early = "queue", queueStands, "", rl.Vector2{}
	sceneries["Sorting Hall"], sceneries["Slide"] = hall, slide
	sceneries["Waiting Room"], sceneries["Queue"] = wait, queue
}

func init() { // Yesterday is as it is remembered: too beautiful to be true
	lane := scenery{
		layers: "lane", twice: true, early: rl.Vector2{X: 26, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // no hour passes there
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 246, B: 232, A: 255}, {R: 255, G: 248, B: 236, A: 255}},
		},
		night:  rl.Color{R: 60, G: 72, B: 128, A: 255},
		rays:   [2]float32{0.5, 0.7},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 240, B: 200, A: 255}, {R: 128, G: 196, B: 224, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 190, A: 255}, soul: rl.Color{R: 232, G: 240, B: 255, A: 255},
		stands: laneStands, stairs: "Shady",
		air: []weather{{count: 16, vx: -5, vy: -3, size: 4, color: rl.Color{R: 255, G: 246, B: 208, A: 255}, glows: true, flicker: 1.2}}, // dust in the sun
	}
	shady := lane
	shady.layers, shady.stands, shady.stairs, shady.early = "shady", shadyStands, "", rl.Vector2{X: 614, Y: 286}
	noon := lane
	noon.layers, noon.stands, noon.stairs = "noon", noonStands, "Wet Sand"
	noon.air = []weather{{count: 14, vx: -8, vy: -2, size: 3, color: rl.Color{R: 255, G: 255, B: 255, A: 255}, glows: true, flicker: 2}} // spray
	wet := noon
	wet.layers, wet.stands, wet.stairs = "wet", wetStands, ""
	supper := lane
	supper.layers, supper.stands, supper.stairs, supper.early = "supper", supperStands, "Kitchen", rl.Vector2{X: 616, Y: 286}
	supper.night = rl.Color{R: 48, G: 40, B: 96, A: 255}
	supper.air = []weather{{count: 18, vx: -3, vy: -5, size: 4, color: rl.Color{R: 255, G: 214, B: 140, A: 255}, glows: true, flicker: 1.6}} // what the lamps attract
	kitchen := supper
	kitchen.layers, kitchen.stands, kitchen.stairs, kitchen.early = "kitchen", kitchenStands, "", rl.Vector2{X: 26, Y: 286}
	closing := supper
	closing.layers, closing.stands, closing.stairs, closing.early = "closing", closingStands, "", rl.Vector2{X: 616, Y: 286}
	sceneries["Short Trousers Lane"], sceneries["Shady"] = lane, shady
	sceneries["The Blue Noon"], sceneries["Wet Sand"] = noon, wet
	sceneries["Supper Square"], sceneries["Kitchen"] = supper, kitchen
	sceneries["The Last Collection"] = closing
}

func init() { // the shelf is blue and still, and somebody has left a light on
	shelf := scenery{
		layers: "shelf", early: rl.Vector2{X: 616, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{rl.White, rl.White},
		},
		night:  rl.Color{R: 44, G: 56, B: 112, A: 255},
		rays:   [2]float32{0.35, 0.5},
		flower: "bubble", petals: [2]rl.Color{{R: 232, G: 252, B: 255, A: 255}, {R: 108, G: 176, B: 240, A: 255}},
		bloom: rl.Color{R: 160, G: 216, B: 255, A: 255}, soul: rl.Color{R: 176, G: 228, B: 255, A: 255},
		stands: shelfStands, low: shelf_lowStands, later: "Shelf with a lamp", yard: "Edge of the shelf",
		air: []weather{
			{count: 12, vx: 3, vy: -13, size: 5, color: rl.Color{R: 196, G: 236, B: 255, A: 255}, glows: true, flicker: 1.4}, // bubbles
			{count: 14, vx: 5, vy: 4, size: 2, color: rl.Color{R: 200, G: 224, B: 248, A: 255}},                              // what always sinks
		},
	}
	lamp, edge := shelf, shelf
	lamp.layers, lamp.stands, lamp.low, lamp.later, lamp.yard = "shelf_lit", shelf_litStands, shelf_lit_lowStands, "", ""
	edge.layers, edge.stands, edge.low, edge.later, edge.yard = "shelf_top", shelf_topStands, shelf_top_lowStands, "", ""
	sceneries["The Quiet Shelf"], sceneries["Shelf with a lamp"], sceneries["Edge of the shelf"] = shelf, lamp, edge
}

func init() { // the queue stands in the sun, and whoever pushes past walks behind its tents
	road := scenery{
		layers: "passroad", nears: true, light: [2]rl.Color{rl.White, rl.White},
		day:    evening(rl.Color{R: 255, G: 244, B: 226, A: 255}, rl.Color{R: 255, G: 246, B: 230, A: 255}),
		night:  rl.Color{R: 60, G: 60, B: 116, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 246, B: 220, A: 255}, {R: 176, G: 148, B: 232, A: 255}},
		bloom: rl.Color{R: 255, G: 240, B: 200, A: 255}, soul: rl.Color{R: 244, G: 240, B: 255, A: 255},
		stands: passroadStands, stairs: "Behind the Tents",
		air: []weather{{count: 14, vx: -14, vy: 3, size: 3, color: rl.Color{R: 255, G: 252, B: 240, A: 255}, flicker: 1}}, // seeds from the meadow
	}
	back := road
	back.layers, back.stands, back.stairs = "passback", passbackStands, ""
	sceneries["The Long Queue"], sceneries["Behind the Tents"] = road, back
}

func init() { // Evenfield is tidy, and whatever stands on one side stands on the other one as well
	plot := scenery{
		layers: "evenplot", early: rl.Vector2{X: 320, Y: 286}, light: [2]rl.Color{rl.White, rl.White},
		day:    evening(rl.Color{R: 255, G: 244, B: 226, A: 255}, rl.Color{R: 255, G: 246, B: 230, A: 255}),
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "ticket", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 140, G: 204, B: 180, A: 255}},
		bloom: rl.Color{R: 232, G: 248, B: 220, A: 255}, soul: rl.Color{R: 240, G: 252, B: 236, A: 255},
		stands: evenplotStands, stairs: "Overgrown",
		air: []weather{{count: 16, vx: -6, vy: 3, size: 4, color: rl.Color{R: 255, G: 252, B: 236, A: 255}, flicker: 1}}, // petals of the arches
	}
	wild := plot
	wild.layers, wild.stands, wild.stairs, wild.early = "evenplot_wild", evenplot_wildStands, "", rl.Vector2{}
	street := plot
	street.layers, street.stands, street.stairs, street.early = "evenstreet", evenstreetStands, "Back Doors", rl.Vector2{}
	back := street
	back.layers, back.stands, back.stairs = "evenback", evenbackStands, ""
	floor := plot
	floor.layers, floor.stands, floor.stairs, floor.votes, floor.early = "evenhall", evenhallStands, "Balcony", true, rl.Vector2{}
	floor.night = rl.Color{R: 60, G: 44, B: 104, A: 255}
	floor.air = []weather{{count: 14, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 240, B: 208, A: 255}, glows: true, flicker: 1.2}} // dust that nobody mentions
	rail := floor
	rail.layers, rail.stands, rail.stairs = "evenrail", evenrailStands, ""
	bed := plot
	bed.layers, bed.stands, bed.stairs, bed.early = "evenbed", evenbedStands, "", rl.Vector2{}
	bed.night = rl.Color{R: 60, G: 48, B: 108, A: 255}
	sceneries["The Shared Garden"], sceneries["Overgrown"] = plot, wild
	sceneries["Hedge Street"], sceneries["Back Doors"] = street, back
	sceneries["The Quiet Parliament"], sceneries["Balcony"] = floor, rail
	sceneries["The Second Gate"] = bed
}

func sceneryOf(area string) scenery {
	if s, ok := sceneries[area]; ok {
		return s
	}
	return meadow
}

// lit is the light on the sky and on the ground at the given share of the way.
func (s *scenery) lit(t float32) (sky, land rl.Color) {
	i := 0
	if t = min(max(t, 0), 1) * 2; t > 1 {
		i, t = 1, t-1
	}
	a, b := s.day[i], s.day[i+1]
	return times(rl.ColorLerp(a[0], b[0], t), s.light[0]), times(rl.ColorLerp(a[1], b[1], t), s.light[1])
}

// look is the figure that plays a foe. Until all have one of their own some
// share it, each in another color.
type look struct {
	figure string
	tint   rl.Color
}

// plain is a figure in its own colors.
func plain(figure string) look { return look{figure, rl.White} }

var looks = map[string]look{
	"Hopper":       {"hopper", rl.White},
	"Blue Hopper":  {"blue", rl.White},
	"Locust":       {"locust", rl.White},
	"Dandelion":    {"dandelion", rl.White},
	"Garden Gnome": {"gnome", rl.White},

	"Wick":           {"wick", rl.White},
	"Bellows":        {"bellows", rl.White},
	"Slagback":       {"slagback", rl.White},
	"Toast":          {"toast", rl.White},
	"Foundry Mother": {"mother", rl.White},

	"Windup":         {"windup", rl.White},
	"Cuckoo Bird":    {"cuckoo", rl.White},
	"Polisher":       {"polisher", rl.White},
	"The Timekeeper": {"keeper", rl.White},

	"Baron Magpie": {"magpie", rl.White},

	"Little Wick":    {"wick", rl.White},
	"Lost Locust":    {"locust", rl.Color{R: 214, G: 206, B: 255, A: 255}},
	"Gate Doorman":   {"doorman", rl.Color{R: 255, G: 214, B: 170, A: 255}},
	"Grandpa Hopper": {"hopper", rl.Color{R: 226, G: 226, B: 240, A: 255}},
	"Full Bellows":   {"bellows", rl.Color{R: 255, G: 200, B: 190, A: 255}},
	"The Big Fire":   {"wick", rl.Color{R: 255, G: 190, B: 120, A: 255}},
	"The Old Gavel":  {"gavel", rl.White},
	"Runaway Cuckoo": {"cuckoo", rl.Color{R: 190, G: 226, B: 255, A: 255}},
	"Runaway Ape":    {"ape", rl.Color{R: 255, G: 206, B: 160, A: 255}},

	"Oldest Zombie": {"zombie", rl.Color{R: 190, G: 220, B: 255, A: 255}},
	"Crypt Spider":  {"spider", rl.Color{R: 200, G: 190, B: 255, A: 255}},
	"Choir Phantom": {"phantom", rl.Color{R: 255, G: 214, B: 170, A: 255}},
	"Drum Major":    {"windup", rl.Color{R: 255, G: 214, B: 140, A: 255}},
	"Noon Cuckoo":   {"cuckoo", rl.Color{R: 255, G: 214, B: 140, A: 255}},
	"Foreman":       {"polisher", rl.Color{R: 255, G: 190, B: 170, A: 255}},

	"Pickpocket":        {"pickpocket", rl.White},
	"Soot Owl":          {"sootowl", rl.White},
	"Lamplighter":       {"lamplighter", rl.White},
	"Night Mayor":       {"nightmayor", rl.White},
	"Captain Hoot":      {"sootowl", rl.Color{R: 255, G: 214, B: 150, A: 255}},
	"Master Pickpocket": {"pickpocket", rl.Color{R: 255, G: 196, B: 214, A: 255}},

	"Mirror Monkey":   {"monkey", rl.White},
	"Card Shark":      {"cardshark", rl.White},
	"Ticket Man":      {"ticketman", rl.White},
	"Rabbit in a Hat": {"rabbit", rl.White},
	"Ringmaster":      {"ringmaster", rl.White},
	"House Shark":     {"cardshark", rl.Color{R: 255, G: 206, B: 150, A: 255}},
	"Seventh Monkey":  {"monkey", rl.Color{R: 255, G: 190, B: 226, A: 255}},

	"Usher":            {"usher", rl.White},
	"Prompter":         {"prompter", rl.White},
	"Understudy":       {"understudy", rl.White},
	"The Diva":         {"diva", rl.White},
	"Madame Hush":      {"hush", rl.White},
	"Head Usher":       {"usher", rl.Color{R: 190, G: 214, B: 255, A: 255}},
	"First Understudy": {"understudy", rl.Color{R: 255, G: 206, B: 170, A: 255}},

	"Scrapcat":  {"scrapcat", rl.White},
	"Doorman":   {"doorman", rl.White},
	"Patchwork": {"patchwork", rl.White},
	"Mainframe": {"mainframe", rl.White},

	"Ape":    {"ape", rl.White},
	"Spider": {"spider", rl.White},
	"Troll":  {"troll", rl.White},
	"Sloth":  {"sloth", rl.White},
	"Mantis": {"mantis", rl.White},

	"Zombie":      {"zombie", rl.White},
	"Ghoul":       {"ghoul", rl.White},
	"Phantom":     {"phantom", rl.White},
	"Old Bolster": {"bolster", rl.White},
	"Lich":        {"lich", rl.White},

	"Sprig":       {"sprig", rl.White},
	"Bristle":     {"bristle", rl.White},
	"Sporecap":    {"sporecap", rl.White},
	"Old Stag":    {"oldstag", rl.White},
	"Biggest Hug": {"bristle", rl.Color{R: 255, G: 210, B: 170, A: 255}},
	"Tallest Hat": {"sporecap", rl.Color{R: 210, G: 200, B: 255, A: 255}},

	"Pebbler":         {"pebbler", rl.White},
	"Mudling":         {"mudling", rl.White},
	"Brick":           {"brick", rl.White},
	"Quarry King":     {"quarryking", rl.White},
	"Largest Pebble":  {"pebbler", rl.Color{R: 255, G: 210, B: 160, A: 255}},
	"Wettest Mudling": {"mudling", rl.Color{R: 160, G: 210, B: 255, A: 255}},

	"Snowhare":      {"snowhare", rl.White},
	"Ice Fisher":    {"icefisher", rl.White},
	"Frozen Sailor": {"frozensailor", rl.White},
	"Penguin":       {"penguin", rl.White},
	"Lake Queen":    {"lakequeen", rl.White},
	"Hare Referee":  {"snowhare", rl.Color{R: 255, G: 200, B: 220, A: 255}},
	"Boot Breeder":  {"icefisher", rl.Color{R: 180, G: 230, B: 190, A: 255}},

	"Sparkfly":     {"sparkfly", rl.White},
	"Deckhand":     {"deckhand", rl.White},
	"Weathercock":  {"weathercock", rl.White},
	"Old Captain":  {"oldcaptain", rl.White},
	"Rain Tourist": {"blue", rl.Color{R: 200, G: 255, B: 210, A: 255}},
	"First Mate":   {"deckhand", rl.Color{R: 255, G: 200, B: 160, A: 255}},

	"Admiral Puddle": {"puddle", rl.White},

	"Tape Measure":            {"tapemeasure", rl.White},
	"Clip":                    {"clip", rl.White},
	"The Surveyor":            {"surveyor", rl.White},
	"Paper Stack":             {"paperstack", rl.White},
	"Water Cooler":            {"watercooler", rl.White},
	"Miss Beige":              {"beige", rl.White},
	"Squib":                   {"squib", rl.White},
	"Custard Pie":             {"custardpie", rl.White},
	"The Straight Man":        {"straightman", rl.White},
	"Highest Pie":             {"custardpie_big", rl.White},
	"Most Serious Monkey":     {"monkey", rl.Color{R: 200, G: 212, B: 255, A: 255}},
	"Old Joke":                {"oldjoke", rl.White},
	"The Old Laugh":           {"oldlaugh", rl.White},
	"Oldest Joke":             {"oldjoke_big", rl.White},
	"Giggling Shark":          {"cardshark", rl.Color{R: 255, G: 226, B: 170, A: 255}},
	"The Archivist":           {"archivist", rl.White},
	"Inspector Stamp":         {"inspector", rl.White},
	"Overpacked Hopper":       {"hopper", rl.Color{R: 255, G: 220, B: 160, A: 255}},
	"Longest Tape":            {"tapemeasure", rl.Color{R: 255, G: 190, B: 190, A: 255}},
	"Chief Suspect":           {"scrapcat", rl.Color{R: 210, G: 210, B: 220, A: 255}},
	"Dampest Stack":           {"paperstack", rl.Color{R: 176, G: 208, B: 255, A: 255}},
	"Tallest Stack":           {"paperstack", rl.Color{R: 255, G: 226, B: 170, A: 255}},
	"Crate":                   {"crate", rl.White},
	"Label":                   {"label", rl.White},
	"Rolling Ladder":          {"rolling_ladder", rl.White},
	"The Packer":              {"packer", rl.White},
	"The Stocktaker":          {"stocktaker", rl.White},
	"The Stopper":             {"stopper", rl.White},
	"The Claimant":            {"claimant", rl.White},
	"Unopened Since Monday":   {"crate", rl.Color{R: 255, G: 206, B: 190, A: 255}},
	"Lightest Sleeper":        {"sootowl", rl.Color{R: 224, G: 206, B: 255, A: 255}},
	"Leakiest Crate":          {"crate", rl.Color{R: 176, G: 226, B: 255, A: 255}},
	"Overstretched Clip":      {"clip", rl.Color{R: 190, G: 232, B: 255, A: 255}},
	"Stickiest Label":         {"label", rl.Color{R: 255, G: 222, B: 150, A: 255}},
	"Longest Ladder":          {"rolling_ladder", rl.Color{R: 255, G: 200, B: 190, A: 255}},
	"Permanent Clip":          {"clip", rl.Color{R: 255, G: 190, B: 190, A: 255}},
	"Dumpling":                {"dumpling", rl.White},
	"Whisk":                   {"whisk", rl.White},
	"The Old Oven":            {"oven", rl.White},
	"Glimmer":                 {"glimmer", rl.White},
	"Tuner Bat":               {"tunerbat", rl.White},
	"The Echo":                {"echo", rl.White},
	"Unfilled Dumpling":       {"dumpling_empty", rl.White},
	"Hopeful Bellows":         {"bellows", rl.Color{R: 255, G: 222, B: 170, A: 255}},
	"Most Precious Glimmer":   {"glimmer", rl.Color{R: 255, G: 200, B: 226, A: 255}},
	"Sleepless Tuner":         {"tunerbat", rl.Color{R: 190, G: 232, B: 255, A: 255}},
	"Crumb Guard":             {"crumbguard", rl.White},
	"Sugar Porter":            {"sugarporter", rl.White},
	"King Ant the Heavy":      {"kingant", rl.White},
	"Doormat":                 {"doormat", rl.White},
	"Sleepwalker":             {"sleepwalker", rl.White},
	"Number 44":               {"number44", rl.White},
	"Most Welcome Mat":        {"doormat_big", rl.White},
	"Deepest Sleeper":         {"sleepwalker_big", rl.White},
	"Heaviest Crumb":          {"crumbguard_big", rl.White},
	"Boldest Gnome":           {"gnome", rl.Color{R: 255, G: 222, B: 170, A: 255}},
	"Paper Plane":             {"paperplane", rl.White},
	"Glue Bug":                {"gluebug", rl.White},
	"Night Mail":              {"nightmail", rl.White},
	"Fragile":                 {"fragile", rl.White},
	"The String":              {"thestring", rl.White},
	"Longest Flight":          {"paperplane_big", rl.White},
	"Stickiest Bug":           {"gluebug_big", rl.White},
	"Most Fragile":            {"fragile_big", rl.White},
	"Tenth Understudy":        {"understudy", rl.Color{R: 200, G: 226, B: 255, A: 255}},
	"Letterbox":               {"letterbox", rl.White},
	"Kite":                    {"kite", rl.White},
	"Deck Chair":              {"deckchair", rl.White},
	"Napkin":                  {"napkin", rl.White},
	"Night Mayor, aged seven": {"nightboy", rl.White},
	"Quarry Prince, aged six": {"quarryprince", rl.White},
	"The Tablecloth":          {"tablecloth", rl.White},
	"Hedge Clipper":           {"clipper", rl.White},
	"Turnip":                  {"turnip", rl.White},
	"Yes-Bird":                {"yesbird", rl.White},
	"Oldest Turnip":           {"turnip", rl.Color{R: 255, G: 224, B: 190, A: 255}},
	"Evenest Clipper":         {"clipper", rl.Color{R: 200, G: 236, B: 255, A: 255}},
	"Loudest Doorbell":        {"ringer", rl.Color{R: 255, G: 206, B: 186, A: 255}},
	"Politest Yes-Bird":       {"yesbird", rl.Color{R: 255, G: 214, B: 236, A: 255}},
	"Highest Hand":            {"raisedhand", rl.Color{R: 255, G: 232, B: 176, A: 255}},
	"Thickest Stack":          {"paperstack", rl.Color{R: 236, G: 226, B: 190, A: 255}},
	"Doorbell":                {"ringer", rl.White},
	"Raised Hand":             {"raisedhand", rl.White},
	"The Topiary":             {"topiary", rl.White},
	"The Twins Next Door":     {"twins", rl.White},
	"Madam Speaker":           {"speaker", rl.White},
	"The Nod":                 {"thenod", rl.White},
	"Hat Tipper":              {"hattipper", rl.White},
	"The Doorman":             {"doorman_away", rl.White},
	"Folding Chair":           {"foldingchair", rl.White},
	"Price Tag":               {"pricetag", rl.White},
	"Highest Hat":             {"hattipper_big", rl.White},
	"Kindest Chair":           {"foldingchair_big", rl.White},
	"Tangle":                  {"tangle", rl.White},
	"Empty Shell":             {"emptyshell", rl.White},
	"Drifter":                 {"drifter", rl.White},
	"Emptiest Shell":          {"emptyshell_big", rl.White},
	"Longest Visit":           {"drifter_big", rl.White},
	"The Undertow":            {"undertow", rl.White},
	"Postmaster Snail":        {"postsnail", rl.White},
	"Highest Kite":            {"kite_big", rl.White},
	"Fastest Egg":             {"hopperegg_big", rl.White},
	"Same Drip":               {"drip_big", rl.White},
	"First Pie":               {"custardpie_big", rl.White},
	"Proudest Swan":           {"napkin_big", rl.White},
	"First Lamplighter":       {"lamplighter_big", rl.White},
	"Sunshade":                {"sunshade", rl.White},
	"Pepper Mill":             {"peppermill", rl.White},
	"Beach Ball":              {"beachball", rl.White},
	"Sir Shovel":              {"sirshovel", rl.White},
	"The Nose Dealer":         {"nosedealer", rl.White},
	"The Lifeguard":           {"lifeguard", rl.White},
	"Nana Flake":              {"nanaflake", rl.White},
	"Fullest Letterbox":       {"letterbox", rl.Color{R: 255, G: 222, B: 170, A: 255}},
	"Most Polite Wick":        {"wick", rl.Color{R: 196, G: 232, B: 255, A: 255}},
	"Loudest Sneeze":          {"peppermill", rl.Color{R: 255, G: 190, B: 176, A: 255}},
	"Widest Sunshade":         {"sunshade", rl.Color{R: 226, G: 206, B: 255, A: 255}},
	"Highest Ball":            {"beachball", rl.Color{R: 255, G: 224, B: 160, A: 255}},
	"Sailor on Holiday":       {"frozensailor", rl.Color{R: 255, G: 226, B: 190, A: 255}},
	"Drip":                    {"drip", rl.White},
	"Raincoat":                {"raincoat", rl.White},
	"Paint Pot":               {"paintpot", rl.White},
	"The Lighthouse Painter":  {"lightpainter", rl.White},
	"The Flag Bearer":         {"flagbearer", rl.White},
	"Old Blue":                {"oldblue", rl.White},
	"Bravest Drip":            {"drip", rl.Color{R: 255, G: 222, B: 190, A: 255}},
	"Famous Hopper":           {"blue", rl.Color{R: 255, G: 236, B: 200, A: 255}},
	"Fullest Paint Pot":       {"paintpot_full", rl.White},
	"Parade Raincoat":         {"raincoat", rl.Color{R: 255, G: 226, B: 206, A: 255}},
}

// greys are the figures that art/grey.py has paled, for the place that lost its colors.
var greys = []string{"scrapcat", "patchwork", "doorman"}

func init() {
	for _, name := range greys {
		atlas[name+"_grey"] = atlas[name]
	}
}

// lookIn is the look of a foe in a certain place.
func lookIn(place, foe string) look {
	l := lookOf(foe)
	if drawn, ok := toldLooks[foe]; ok && place == "The Plan" {
		l = look{drawn, rl.White}
	}
	if place == "Grey Alley" && slices.Contains(greys, l.figure) {
		l.figure += "_grey"
	}
	if foe == "Hopper" && place == "Short Trousers Lane" { // it was still an egg
		l.figure = "hopperegg"
	}
	if place == "Almost Town" { // it has painted whoever lives there
		switch l.figure {
		case "raincoat":
			l.figure = "raincoat_town"
			if l.tint == rl.White { // or the light on it would make it white
				l.tint = rl.Color{R: 210, G: 194, B: 214, A: 255}
			}
		case "patchwork":
			l = look{"patchwork_grey", rl.Color{R: 226, G: 204, B: 226, A: 255}}
		}
	}
	return l
}

func lookOf(foe string) look {
	if l, ok := looks[foe]; ok {
		return l
	}
	return look{"hopper", rl.White}
}

// rings are the radii of the ring that fits around a large figure.
var rings = map[string]float32{"locust": 108, "mother": 113, "lich": 113, "bolster": 113, "mantis": 106, "keeper": 118, "mainframe": 118, "magpie": 108, "nightmayor": 113, "ringmaster": 113, "diva": 113, "hush": 113, "oldstag": 113, "quarryking": 118, "lakequeen": 113, "oldcaptain": 108, "puddle": 118,
	"surveyor": 113, "surveyor_short": 100, "beige": 113, "archivist": 113, "inspector": 118, "gavel": 100,
	"packer": 118, "stocktaker": 113, "stopper": 118, "claimant": 118, "claimant_3": 118, "claimant_2": 113, "claimant_1": 100,
	"sirshovel": 113, "echo": 113, "kingant": 118, "number44": 118, "lifeguard": 113, "nanaflake": 118,
	"nightboy": 100, "quarryprince": 104, "tablecloth": 113, "postsnail": 118,
	"topiary": 113, "twins": 113, "speaker": 113, "thenod": 118, "doorman_away": 113, "nightmail": 100, "thestring": 100, "thestring_quick": 100, "thestring_slow": 100}

func ringOf(figure string) float32 {
	switch {
	case strings.HasPrefix(figure, "nosedealer"):
		return 113
	case strings.HasPrefix(figure, "undertow"):
		return 113
	case strings.HasPrefix(figure, "lightpainter"):
		return 113
	case strings.HasPrefix(figure, "oven"), strings.HasPrefix(figure, "flagbearer"), strings.HasPrefix(figure, "oldblue"):
		return 118
	}
	if r, ok := rings[figure]; ok {
		return r
	}
	return 88
}
