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
