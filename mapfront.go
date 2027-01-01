package main

import (
	"slices"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// A tilted map knows where the foot of everything on it stands. Its second picture has the
// row of that foot for every pixel, in steps of two rows, and 0 for the ground. So the
// heroes walk behind a tree or a house: what stands nearer is drawn once more over them.

// tiltedMaps are the maps that have one.
var tiltedMaps = []string{"map_green", "map_green_1", "map_dusk", "map_dusk_1", "map_low", "map_low_1", "map_low_2"}

func feetOf(name string) string { return name + "_feet" }

// survey looks up where everything on a map stands.
func (h *hud) survey(name string) {
	if h.feetFor == name {
		return
	}
	h.feet = canvas{}
	switch {
	case !slices.Contains(tiltedMaps, name):
		h.feetFor = name
	case have(feetOf(name)):
		h.feet, h.feetFor = canvasOf(picture(feetOf(name))), name
	default:
		fetch([]string{feetOf(name)})
	}
}

// run are pixels side by side.
type run struct{ x, y, w int }

// inFront are the runs inside of x, y, w, h that belong to what stands nearer than foot.
func (c canvas) inFront(x, y, w, h, foot int) []run {
	var all []run
	for row := max(y, 0); row < min(y+h, c.h); row++ {
		from := -1
		for col := max(x, 0); col <= min(x+w, c.w); col++ {
			covers := col < min(x+w, c.w) && int(c.pix[row*c.w+col].R)*2 > foot
			switch {
			case covers && from < 0:
				from = col
			case !covers && from >= 0:
				all, from = append(all, run{from, row, col - from}), -1
			}
		}
	}
	return all
}

// cover draws what stands in front of somebody with the feet at foot, who takes up area.
func (h *hud) cover(t rl.Texture2D, area core.Rect, foot int, tint rl.Color) {
	for _, r := range h.feet.inFront(int(area.X), int(area.Y), int(area.W), int(area.H), foot) {
		at := rl.Rectangle{X: float32(r.x), Y: float32(r.y), Width: float32(r.w), Height: 1}
		rl.DrawTexturePro(t, at, at, rl.Vector2{}, 0, tint)
	}
}
