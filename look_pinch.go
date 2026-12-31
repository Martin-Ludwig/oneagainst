package main

import (
	"slices"
	"strconv"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "pinch" looks. Its rules lie in core/salt.go.

func init() {
	pinchRules()
	harbour := scenery{
		layers: "lowwater", stands: lowwaterStands, frees: "catchoftheday", // view.freed: the boats are up
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 222, A: 255}},
		},
		night:  rl.Color{R: 70, G: 84, B: 132, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "white", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 140, G: 190, B: 204, A: 255}},
		bloom: rl.Color{R: 224, G: 248, B: 252, A: 255}, soul: rl.Color{R: 240, G: 252, B: 252, A: 255},
		fars: []string{"up"}, // after the finale
		air:  []weather{{count: 10, vx: -6, vy: -2, size: 3, color: rl.Color{R: 240, G: 252, B: 252, A: 255}, flicker: 0.8}},
	}
	tower := harbour
	tower.layers, tower.stands, tower.fars, tower.frees = "saltworks", saltworksStands, nil, ""
	tower.night = rl.Color{R: 60, G: 68, B: 120, A: 255}
	tower.petals = [2]rl.Color{{R: 252, G: 254, B: 255, A: 255}, {R: 148, G: 168, B: 204, A: 255}}
	tower.air = []weather{{count: 16, vx: -2, vy: 7, size: 3, color: rl.Color{R: 252, G: 254, B: 255, A: 255}, flicker: 1}} // salt that trickles down
	nets := harbour
	nets.layers, nets.stands, nets.fars, nets.frees = "catchoftheday", catchofthedayStands, []string{"dark"}, ""
	nets.day = [3][2]rl.Color{{rl.White, rl.White}, {rl.White, rl.White}, {rl.White, rl.White}}
	nets.night = rl.Color{R: 56, G: 52, B: 112, A: 255}
	nets.air = []weather{{count: 12, vx: -3, vy: -4, size: 3, color: rl.Color{R: 255, G: 240, B: 208, A: 255}, glows: true, flicker: 1.2}}

	figure := func(name string) look { return look{name, rl.White} }
	before := onMaps["sevencourses"] // the roadsides of the first two courses stay
	actLook{
		places: map[string]scenery{"Low in the Water": harbour, "The Salt Works": tower, "The Nets": nets},
		looks: map[string]look{
			"Sunk Buoy": figure("sunkbuoy"), "Deepest Buoy": figure("sunkbuoy_big"),
			"Wettest Bucket": figure("slosh_big"),
			"Grain":          figure("grain"), "Number Eight": figure("grain_big"),
			"Dry Cough": figure("drycough"), "Politest Cough": figure("drycough_big"),
			"Salt Cellar": figure("saltcellar"), "The Big Lump": figure("thebiglump"), "The Catch": figure("thecatch"),
		},
		icons: map[string]string{
			"salt_cellar_sprinkle": "saltworks_grains", "salt_cellar_all_of_it": "saltworks_shaker",
			"the_big_lump_bump": "saltworks_crust", "the_big_lump_three_hundred": "saltworks_wash",
			"the_catch_bow": "lowwater_line", "the_catch_matinee": "lowwater_fish",
		},
		onMap: map[string]func(*hud, *core.Profile){"sevencourses": func(h *hud, p *core.Profile) {
			if before != nil {
				before(h, p)
			}
			pinchRoadside(p)
		}},
		steps:   []mapStep{{"sevencourses", "the_boats_are_up", "map_sevencourses_3"}},
		planets: []mapStep{{"sevencourses", "the_boats_are_up", "sevencourses_3"}},
	}.join()
}

// pinchRoadside is the wet boat and the tally marks on the map, both change after the finale.
func pinchRoadside(p *core.Profile) {
	state := "idle"
	if p.Passed("catchoftheday") {
		state = "after"
	}
	for i := range core.Worlds {
		w := &core.Worlds[i]
		if w.ID != "sevencourses" {
			continue
		}
		open := func(id string) bool {
			return slices.ContainsFunc(p.Areas(w), func(a core.Area) bool { return a.ID == id })
		}
		if open("lowwater") {
			trifle("wetboat", state, 504, 172, 0.5, rl.White)
		}
		if open("saltworks") {
			trifle("tally", state, 374, 150, 0.5, rl.White)
		}
	}
}

// floatHopper is the little Hopper who reads on his back, behind the fighters.
func floatHopper() {
	trifle("floathopper", "idle", floatX, floatY, 0, rl.White) // only fetches the picture
	if t, ok := trifles["floathopper"]; ok {
		at := time.Duration(rl.GetTime() * float64(time.Second))
		drawSized(t, loop(atlas["floathopper"]["idle"], at, 420*time.Millisecond), floatX, floatY, 1, 1, rl.White)
	}
}

// openNet hangs behind the Catch once he has lost, and the fish swim away.
func openNet() {
	trifle("opennet", "idle", netX, netY, 0, rl.White) // only fetches the picture
	if t, ok := trifles["opennet"]; ok {
		at := time.Duration(rl.GetTime() * float64(time.Second))
		drawSized(t, loop(atlas["opennet"]["idle"], at, 260*time.Millisecond), netX, netY, 1, 1, rl.White)
	}
}

const (
	floatX, floatY = 320, 250
	netX, netY     = 320, 180
	grainsY        = 325 // the row of grains, on the outer side of the HP
	grainsAside    = 72
	shakeY         = 22 // over the name of what the Salt Cellar loads
)

// grainSpots are where the grains stick, from the middle of a fighter, clear of the faces and
// of the flowers that show the HP.
var grainSpots = [...]rl.Vector2{{X: -30, Y: 262}, {X: 30, Y: 274}, {X: -4, Y: 246}, {X: 40, Y: 246}, {X: 2, Y: 286}}

// pinchSeen is what the last pictures showed.
var pinchSeen struct{ view *scene } // for what is drawn behind the fighters and for the sky

// salt draws the grains on a fighter, wherever a move takes it, and counts them in a row next
// to its HP.
func (h *hud) salt(n int, a *actor, x float32) {
	if n == 0 {
		return
	}
	stuck, row := "idle", "idle"
	if n == len(grainSpots) {
		stuck = "shine"
	}
	if n > 1 {
		row = "n" + strconv.Itoa(n)
	}
	for _, p := range grainSpots[:n] {
		trifle("onegrain", stuck, a.home+a.x-a.knock*a.dir+p.X, p.Y, 2, rl.White)
	}
	trifle("saltgrains", row, x, grainsY, 1, rl.White)
}

// pinchShape lets a boss stand in the shape whose animations begin with prefix.
func pinchShape(prefix string) display {
	return display{below: func(*hud) {
		if v := pinchSeen.view; v != nil && v.foe.fig != nil {
			arrayed(v.foe.fig, prefix)
		}
	}}
}

func pinchRules() {
	show(func(s *core.Salt, r *core.Run) display {
		d := display{below: func(*hud) {
			if r.Area.ID == "lowwater" {
				floatHopper()
			}
		}, draw: func(h *hud, view *scene) {
			pinchSeen.view = view
			if !h.greeting {
				if r.Hero.Alive() {
					h.salt(s.Heroes, &view.hero, heroX-grainsAside)
				}
				if r.Enemy.Alive() {
					h.salt(s.Foe, &view.foe, foeX+h.push+grainsAside)
				}
			}
		}}
		if v := pinchSeen.view; v != nil && v.freed {
			d.far = "up"
		}
		switch r.Enemy.Name { // how they go down
		case "The Big Lump":
			d.down = "breaks"
		case "Sunk Buoy", "Deepest Buoy":
			d.down = "swims"
		case "Grain", "Number Eight":
			d.down = "waves"
		case "Dry Cough", "Politest Cough":
			d.down = "coughs"
		}
		return d
	})
	show(func(c *core.SaltCellar, r *core.Run) display {
		prefix := ""
		if r.Enemy.HP*2 <= r.Enemy.MaxHP {
			prefix = "l_"
		}
		d := pinchShape(prefix)
		d.down = "thanks"
		d.draw = func(h *hud, view *scene) {
			pinchSeen.view = view
			if !h.greeting && c.Waits > 0 { // until the first skill is forgotten
				h.timeLeft(foeX, shakeY, float32(c.Waits)/float32(core.ShakeIn), amber)
			}
		}
		switch {
		case c.Trickles > 0:
			d.pose, d.firm = "trickles", true
		case c.Waits > 0:
			d.pose = "counts"
		}
		return d
	})
	show(func(c *core.Catch, r *core.Run) display {
		prefix := ""
		switch {
		case c.Out:
			prefix = "d_"
		case c.Lamp.Other:
			prefix = "f_"
		}
		d := pinchShape(prefix)
		d.down = "bows"
		if c.Out {
			d.far = "dark"
		}
		shape := d.below
		d.below = func(h *hud) {
			if r.Outcome == core.Won {
				openNet()
			}
			shape(h)
		}
		d.draw = func(h *hud, view *scene) {
			pinchSeen.view = view
			if !h.greeting && !c.Out && c.Lamp.Other { // it shines on the two
				h.shine(heroX, 250, 220, 220, with(gold, 0.2+0.1*pulse(2)))
			}
		}
		switch {
		case c.Flickers: // also while he floats: the light is about to change sides
			d.pose = "flickers"
		case c.Floats:
			d.pose = prefix + "floats"
		case c.Out && r.Enemy.Bar.Move == nil:
			d.pose = "looks"
		}
		return d
	})
}
