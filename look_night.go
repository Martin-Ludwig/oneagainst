package main

import (
	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "night" looks. Its rules lie in core/night_talk.go.

// feather is one of the pictures of a feather: its shade is s, its quill q, in pixels of
// two by two.
var feather = []string{
	"......ww.",
	"....wwwww",
	"..wwwqwws",
	".wwqwwss.",
	".sqwsss..",
	".q.......",
	"q........",
}

// The feathers that lie on one side, from where it stands. They leave the faces free and
// stay above the HP.
var (
	heroFeathers = [...]rl.Vector2{{X: -76, Y: 120}, {X: -4, Y: 112}, {X: 52, Y: 134}, {X: -122, Y: 236}, {X: 62, Y: 232}, {X: -62, Y: 266}, {X: 20, Y: 274}}
	foeFeathers  = [...]rl.Vector2{{X: -88, Y: 112}, {X: 4, Y: 88}, {X: 80, Y: 118}, {X: -94, Y: 222}, {X: 90, Y: 214}, {X: -56, Y: 268}, {X: 50, Y: 274}}
)

// feathered lets the feathers of one side sway around whoever stands at x.
func feathered(x float32, places []rl.Vector2) {
	for i, at := range places {
		sway := pulse(0.5 + 0.07*float64(i))
		left := 2*round((x+at.X+10*sway)/2) - 9
		top := 2*round((at.Y+6*pulse(0.9+0.05*float64(i)))/2) - 7
		// every other one looks the other way
		pixel := func(row, col int) (float32, float32) {
			if i%2 == 1 {
				col = len(feather[row]) - 1 - col
			}
			return left + float32(2*col), top + float32(2*row)
		}
		for row, line := range feather {
			for col, p := range line {
				if p != '.' {
					px, py := pixel(row, col)
					box(px-2, py, 6, 2, ink)
					box(px, py-2, 2, 6, ink)
				}
			}
		}
		for row, line := range feather {
			for col, p := range line {
				c := ivory
				switch p {
				case '.':
					continue
				case 's':
					c = rl.Color{R: 168, G: 180, B: 212, A: 255}
				case 'q':
					c = rl.Color{R: 232, G: 196, B: 128, A: 255}
				}
				px, py := pixel(row, col)
				box(px, py, 2, 2, c)
			}
		}
	}
}

// apart is how far from each other the two stand. In the long corridor every line through the
// doors brings them a little closer.
func apart(g *core.Game) float32 {
	if r, ok := g.Screen.(*core.Run); ok && r.Area.ID == "corridor" {
		return 118 - 4*float32(g.Profile.DoorLines())
	}
	return usually
}

func init() {
	show(func(p *core.SleeplessPillow, r *core.Run) display {
		s := display{draw: func(h *hud, view *scene) {
			if h.greeting {
				return
			}
			if p.Ours.On {
				feathered(view.hero.home+view.hero.x, heroFeathers[:])
			}
			if p.Theirs.On && r.Enemy.Alive() {
				feathered(view.foe.home+view.foe.x, foeFeathers[:])
			}
		}}
		if p.Thin {
			s.pose = "thin"
		}
		return s
	})
	// The lines through the doors are told like all others, see apart for the two.
	show(func(*core.DoorTalk, *core.Run) display { return display{} })

	corridor := scenery{
		layers: "corridor", stands: corridorStands, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{{R: 176, G: 172, B: 212, A: 255}, {R: 176, G: 172, B: 212, A: 255}},
			{{R: 206, G: 202, B: 232, A: 255}, {R: 206, G: 202, B: 232, A: 255}},
			{{R: 255, G: 240, B: 222, A: 255}, {R: 255, G: 242, B: 226, A: 255}}, // brighter at the end
		},
		night:  rl.Color{R: 56, G: 52, B: 96, A: 255},
		rays:   [2]float32{0.3, 0.5},
		flower: "candle", petals: [2]rl.Color{{R: 255, G: 246, B: 228, A: 255}, {R: 200, G: 190, B: 232, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 226, A: 255}, soul: rl.Color{R: 250, G: 246, B: 255, A: 255},
		air: []weather{{count: 10, vx: -2, vy: 2, size: 3, color: rl.Color{R: 250, G: 248, B: 255, A: 255}, flicker: 1}}, // feathers in the air
	}

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		places: map[string]scenery{"The Corridor": corridor},
		icons: map[string]string{
			"pillow_flop": "corridor_feathers", "pillow_big_flop": "corridor_swing",
		},
		looks: map[string]look{
			"Slipper": white("slipper"), "Left Slipper": white("slipper_big"),
			"Draught": white("draught"), "Coldest Draught": white("draught_big"),
			"The Pillow": white("thepillow"),
		},
		rings: map[string]float32{"thepillow": 110},                     // it is wide, its ring needs this radius
		hangs: map[string]rl.Vector2{"feather_glass": {X: 356, Y: 154}}, // between the window and the stove pipe, see art/galley.py
	}.join()
}
