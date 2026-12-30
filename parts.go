package main

import rl "github.com/gen2brain/raylib-go/raylib"

// drawShip draws the ship with the parts that are back on it. x, y is the point
// on the ground below its middle, t the picture "ship".
func drawShip(t rl.Texture2D, x, y float32, has func(part string) bool, tint rl.Color) {
	drawFrame(t, shipHull, x, y, tint)
	for _, on := range shipOn {
		if has(on.part) {
			drawFrame(t, on.frame, x, y, tint)
		}
	}
	drawFrame(t, shipEarth, x, y, tint)
}

// drawPart draws a part by itself, z times as large, with the middle of its
// foot at x, y. t is the picture "parts".
func drawPart(t rl.Texture2D, part string, x, y, z float32, tint rl.Color) {
	f := shipParts[part]
	rl.DrawTexturePro(t, f.source(), rl.Rectangle{
		X: round(x + f.Left*z), Y: round(y + f.Top*z), Width: f.W * z, Height: f.H * z,
	}, rl.Vector2{}, 0, tint)
}

// The boat of the post, which takes the place of the ship while it is gone, painted by
// art/act_bill.py.
const (
	menuBoat = iota
	chartBoat
)

var boatPictures = [...]string{menuBoat: "boat_menu", chartBoat: "boat_chart"}

// postBoat draws it twice as large as painted, facing right unless left is set. In the main
// menu y is the ground below it, on the chart its middle.
func (h *hud) postBoat(which int, x, y float32, left bool) {
	name := boatPictures[which]
	if fetch([]string{name}); !have(name) {
		return
	}
	if h.boats[which].ID == 0 {
		h.boats[which] = loadTexture(name, rl.FilterPoint)
	}
	t := h.boats[which]
	w, height := float32(t.Width), float32(t.Height)
	src := rl.Rectangle{Width: w, Height: height}
	if left {
		src.Width = -w
	}
	if which == chartBoat {
		y += height
	}
	rl.DrawTexturePro(t, src, rl.Rectangle{X: round(x - w), Y: round(y - 2*height), Width: 2 * w, Height: 2 * height}, rl.Vector2{}, 0, rl.White)
}
