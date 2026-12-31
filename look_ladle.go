package main

import (
	"slices"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "ladle" looks. Its rules lie in core/ladle.go.

func init() {
	deck := scenery{
		layers: "queueup", stands: queueupStands,
		light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 240, B: 214, A: 255}, {R: 255, G: 242, B: 222, A: 255}},
		},
		night:  rl.Color{R: 80, G: 84, B: 128, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "white", petals: [2]rl.Color{{R: 255, G: 250, B: 232, A: 255}, {R: 168, G: 164, B: 148, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 216, A: 255}, soul: rl.Color{R: 255, G: 250, B: 232, A: 255},
		air: []weather{{count: 10, vx: -5, vy: -3, size: 3, color: rl.Color{R: 255, G: 252, B: 236, A: 255}, flicker: 0.8}}, // steam of the soup
	}

	figure := func(name string) look { return look{name, rl.White} }
	before := onMaps["sevencourses"] // the roadside of the first course stays
	actLook{
		places: map[string]scenery{"The Long Queue": deck},
		looks: map[string]look{
			"Second Spoon": figure("secondspoon"), "Luckiest Spoon": figure("secondspoon_big"),
			"Bread Heel": figure("breadheel"), "Hardest Heel": figure("breadheel_big"),
			"The Critic": figure("thecritic"),
		},
		icons: map[string]string{"the_critic_sniff": "queueup_pot", "the_critic_bad_review": "queueup_review"},
		onMap: map[string]func(*hud, *core.Profile){"sevencourses": func(h *hud, p *core.Profile) {
			if before != nil {
				before(h, p)
			}
			queueRoadside(p)
		}},
		steps:   []mapStep{{"sevencourses", "nobody_asked_for_mine", "map_sevencourses_2"}},
		planets: []mapStep{{"sevencourses", "nobody_asked_for_mine", "sevencourses_2"}},
	}.join()
}

// queueRoadside is the chair in the middle of the queue, once the queue has formed.
func queueRoadside(p *core.Profile) {
	for i := range core.Worlds {
		w := &core.Worlds[i]
		if w.ID == "sevencourses" && slices.ContainsFunc(p.Areas(w), func(a core.Area) bool { return a.ID == "queueup" }) {
			trifle("thirdchair", "idle", 622, 316, 0.5, rl.White)
		}
	}
}
