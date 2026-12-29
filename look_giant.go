package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the act "giant" looks. Its rules lie in core/giant.go.

// ticklesX, ticklesY is the room above the end of the knot and left of the HP of the hand, which
// are large and red by then. The flowers there have fallen before he is ticklish.
const ticklesX, ticklesY = 356, 296

func init() {
	show(func(l *core.Little, r *core.Run) display {
		d := display{pose: handOf(l, &r.Enemy), draw: func(h *hud, _ *scene) { h.tickles(l) }}
		// The church behind lies on the ground, and then the village is half through with it.
		if l.Fallen {
			d.far = "down"
			if l.Since >= core.ChurchDown/2 {
				d.far = "half"
			}
		}
		return d
	})

	sleeve := scenery{
		layers: "tallorder", stands: tallorderStands, fars: []string{"sleeps", "down", "half"}, light: [2]rl.Color{rl.White, rl.White},
		day: [3][2]rl.Color{
			{rl.White, rl.White},
			{rl.White, rl.White},
			{{R: 255, G: 232, B: 220, A: 255}, {R: 255, G: 236, B: 224, A: 255}},
		},
		night:  rl.Color{R: 56, G: 64, B: 124, A: 255},
		rays:   [2]float32{0.4, 0.55},
		flower: "rime", petals: [2]rl.Color{{R: 255, G: 248, B: 232, A: 255}, {R: 148, G: 196, B: 168, A: 255}},
		bloom: rl.Color{R: 255, G: 244, B: 216, A: 255}, soul: rl.Color{R: 255, G: 250, B: 236, A: 255},
	}
	elbow := sleeve
	sleeve.stairs = "The Elbow"

	white := func(figure string) look { return look{figure, rl.White} }
	actLook{
		steps:  []mapStep{{"tracks", "high_street", "map_tracks_4"}},
		places: map[string]scenery{"Tall Order": sleeve, "The Elbow": elbow},
		looks: map[string]look{
			"Shoehorn": white("shoehorn"), "Longest Shoehorn": white("shoehorn_big"),
			"Doorstep": white("doorstep"), "Proudest Doorstep": white("doorstep_big"),
			"Little": white("little"),
		},
		icons: map[string]string{"little_one_finger": "tallorder_thumb", "little_little_wave": "tallorder_wave"},
		rings: map[string]float32{"little": 118},
	}.join()
}

// handOf is what the fingers say: one for the small move, the whole hand for the wave.
func handOf(l *core.Little, e *core.Enemy) string {
	switch {
	case l.Still > 0:
		return "tickle"
	case l.Forgot > 0:
		return "forgot"
	case l.Waving && e.Bar.Progress() < 0.3:
		return "flat"
	case l.Waving:
		return "wave"
	case e.Bar.Move != nil:
		return "one"
	}
	return ""
}

// tickles shows below half how many costly skills are missing until it tickles, and then how
// long he holds still.
func (h *hud) tickles(l *core.Little) {
	if !l.Ticklish || h.greeting {
		return
	}
	pink := rl.Color{R: 255, G: 156, B: 172, A: 255}
	if l.Still > 0 {
		h.shine(ticklesX+32, ticklesY+8, 90, 50, with(pink, 0.3+0.3*pulse(3)))
		h.timer(ticklesX+32, ticklesY+4, float32(time.Duration(l.Still))/float32(core.TickleHolds), pink)
		return
	}
	for i := range core.TickleHits {
		x := float32(ticklesX + 22*i)
		box(x-2, ticklesY-2, 20, 20, ink)
		c := hollow
		if i < l.Tickles {
			c = pink
		}
		box(x, ticklesY, 16, 16, c)
		// a small feather on each
		feather := with(rl.White, 0.85)
		box(x+2, ticklesY+12, 4, 2, feather)
		for n := range 4 {
			k := float32(n)
			box(x+4+2*k, ticklesY+8-2*k, 4, 6, feather)
		}
	}
}
