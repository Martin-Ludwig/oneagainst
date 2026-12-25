package main

import rl "github.com/gen2brain/raylib-go/raylib"

// This file says what places and foes look like. A new area needs a scenery
// here and its layers in assets, a new foe a figure in the atlas and a look.
// Whatever has neither is shown as the meadow and its Hopper.

// scenery is how an area looks.
type scenery struct {
	layers string         // its pictures are <layers>_far, _mid, _ground, _near, _rays and _lava
	light  [2]rl.Color    // on the sky and on the ground, for those that borrow their layers
	day    [3][2]rl.Color // the same light from the first stage to the boss
	night  rl.Color       // what is left of the light when a big move is charging
	rays   [2]float32     // how bright the rays are on the first stage and at the boss
	lava   [2]float32     // the same for the glow in the ground; without it there is no _lava
	flower string         // stands for the life of a foe
	petals [2]rl.Color    // that fall from it
	bloom  rl.Color       // the light around it
	soul   rl.Color       // what a fallen foe turns into
	tufts  string         // what stands on the ground
	bend   float32        // how far the wind moves that
	air    []weather
	card   float32 // how far its postcard is moved, to show the best of it
}

// weather is something small that drifts through the air.
type weather struct {
	count   int
	vx, vy  float32 // pixels per second, more if it is near
	size    float32
	color   rl.Color
	glows   bool // otherwise it is a flake
	flicker float32
}

var meadow = scenery{
	layers: "meadow", light: [2]rl.Color{rl.White, rl.White},
	day: [3][2]rl.Color{ // it starts in the morning and the boss comes at dusk
		{{R: 255, G: 255, B: 255, A: 255}, {R: 255, G: 255, B: 255, A: 255}},
		{{R: 255, G: 226, B: 176, A: 255}, {R: 255, G: 232, B: 196, A: 255}},
		{{R: 236, G: 146, B: 128, A: 255}, {R: 206, G: 158, B: 168, A: 255}},
	},
	night:  rl.Color{R: 34, G: 44, B: 92, A: 255},
	rays:   [2]float32{1, 1},
	flower: "violet", petals: [2]rl.Color{{R: 232, G: 176, B: 255, A: 255}, {R: 168, G: 104, B: 216, A: 255}},
	bloom: rl.White, soul: rl.Color{R: 255, G: 226, B: 140, A: 255},
	tufts: "grass", bend: 1,
	air: []weather{{count: 26, vx: -9, size: 6, color: rl.Color{R: 255, G: 232, B: 160, A: 255}, glows: true, flicker: 2}}, // pollen
}

// under is s in the light of another place, which has no pictures yet.
func (s scenery) under(sky, land rl.Color) scenery {
	s.light = [2]rl.Color{sky, land}
	return s
}

var sceneries = map[string]scenery{
	"Green Meadow": meadow,
	"Cinder Works": {
		layers: "cinder", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the smoke closes in, the fire below grows
			{{R: 206, G: 202, B: 226, A: 255}, {R: 236, G: 230, B: 244, A: 255}},
			{{R: 236, G: 214, B: 206, A: 255}, {R: 240, G: 220, B: 220, A: 255}},
			{{R: 255, G: 190, B: 162, A: 255}, {R: 226, G: 186, B: 180, A: 255}},
		},
		night: rl.Color{R: 66, G: 42, B: 62, A: 255},
		rays:  [2]float32{0.35, 1}, lava: [2]float32{0.55, 1.1},
		flower: "match", petals: [2]rl.Color{{R: 255, G: 190, B: 80, A: 255}, {R: 226, G: 70, B: 30, A: 255}},
		bloom: rl.Color{R: 255, G: 120, B: 40, A: 255}, soul: rl.Color{R: 255, G: 130, B: 50, A: 255},
		tufts: "slag", card: -215,
		air: []weather{
			{count: 30, vx: -9, vy: 17, size: 2, color: rl.Color{R: 214, G: 196, B: 196, A: 255}},                          // ash
			{count: 16, vx: -6, vy: -24, size: 5, color: rl.Color{R: 255, G: 116, B: 40, A: 255}, glows: true, flicker: 5}, // embers
		},
	},
	"Midnight Tower": {
		layers: "tower", light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{ // the moon moves on, and at the boss it is midnight
			{{R: 255, G: 236, B: 226, A: 255}, {R: 255, G: 238, B: 226, A: 255}},
			{{R: 236, G: 240, B: 255, A: 255}, {R: 236, G: 236, B: 252, A: 255}},
			{{R: 190, G: 202, B: 255, A: 255}, {R: 200, G: 204, B: 250, A: 255}},
		},
		night:  rl.Color{R: 48, G: 50, B: 104, A: 255},
		rays:   [2]float32{0.6, 1.2},
		flower: "cog", petals: [2]rl.Color{{R: 252, G: 224, B: 128, A: 255}, {R: 154, G: 90, B: 44, A: 255}},
		bloom: rl.Color{R: 255, G: 200, B: 100, A: 255}, soul: rl.Color{R: 150, G: 200, B: 255, A: 255},
		tufts: "parts",
		air:   []weather{{count: 28, vx: -5, vy: 5, size: 4, color: rl.Color{R: 176, G: 208, B: 255, A: 255}, glows: true, flicker: 1.5}}, // dust in the moonlight
	},

	"Jungle":    meadow.under(rl.Color{R: 150, G: 236, B: 190, A: 255}, rl.Color{R: 150, G: 214, B: 168, A: 255}),
	"Graveyard": meadow.under(rl.Color{R: 146, G: 136, B: 206, A: 255}, rl.Color{R: 136, G: 134, B: 184, A: 255}),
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

var looks = map[string]look{
	"Hopper":      {"hopper", rl.White},
	"Blue Hopper": {"blue", rl.White},
	"Locust":      {"locust", rl.White},

	"Wick":           {"wick", rl.White},
	"Bellows":        {"bellows", rl.White},
	"Slagback":       {"slagback", rl.White},
	"Foundry Mother": {"mother", rl.White},

	"Windup":         {"windup", rl.White},
	"Cuckoo Bird":    {"cuckoo", rl.White},
	"Polisher":       {"polisher", rl.White},
	"The Timekeeper": {"keeper", rl.White},

	"Ape":    {"hopper", rl.Color{R: 226, G: 196, B: 170, A: 255}},
	"Spider": {"blue", rl.Color{R: 226, G: 150, B: 220, A: 255}},
	"Troll":  {"hopper", rl.Color{R: 150, G: 190, B: 120, A: 255}},
	"Mantis": {"locust", rl.Color{R: 190, G: 255, B: 150, A: 255}},

	"Zombie":  {"hopper", rl.Color{R: 160, G: 210, B: 170, A: 255}},
	"Ghoul":   {"hopper", rl.Color{R: 220, G: 190, B: 226, A: 255}},
	"Phantom": {"blue", rl.Color{R: 170, G: 226, B: 255, A: 200}},
	"Lich":    {"locust", rl.Color{R: 200, G: 160, B: 255, A: 255}},
}

func lookOf(foe string) look {
	if l, ok := looks[foe]; ok {
		return l
	}
	return look{"hopper", rl.White}
}

// rings are the radii of the ring that fits around a large figure.
var rings = map[string]float32{"locust": 108, "mother": 113, "keeper": 118}

func ringOf(figure string) float32 {
	if r, ok := rings[figure]; ok {
		return r
	}
	return 88
}
