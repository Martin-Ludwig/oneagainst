//go:build rg35

package main

import (
	_ "embed"
	"slices"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The build for the RG 35 (tag rg35) shows the buttons as they look on a handheld, painted
// by art/keys.py. All others write the letter on a plain sign.

//go:embed devices/rg35/keys.png
var keysPicture []byte

const keyInset = 14 // from the right edge of a button to the middle of its key, the pictures are a little larger

var keysSheet rl.Texture2D

// padKeys are the names that hud.key knows, in the order of the picture. Nothing listens
// to the last three yet.
var padKeys = []string{"A", "B", "X", "Y", "L", "R", "Start", "L2", "R2", "Select"}

// padKey draws the picture of a button around x, y and reports whether there is one.
func padKey(name string, x, y float32) bool {
	row := slices.Index(padKeys, name)
	if row < 0 {
		return false
	}
	if keysSheet.ID == 0 {
		keysSheet = textureOf(keysPicture, rl.FilterPoint)
	}
	const w, h = 32, 16
	x = min(x, screenWidth-19) // the ones on the shoulders are 36 wide
	src := rl.Rectangle{Y: float32(row * h), Width: w, Height: h}
	to := rl.Rectangle{X: round(x) - w*pixel/2, Y: round(y) - h*pixel/2, Width: w * pixel, Height: h * pixel}
	rl.DrawTexturePro(keysSheet, src, to, rl.Vector2{}, 0, rl.White)
	return true
}
