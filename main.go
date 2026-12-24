package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

const (
	screenWidth  = 640
	screenHeight = 480
)

func main() {
	rl.InitWindow(screenWidth, screenHeight, "One Against")
	defer rl.CloseWindow()
	rl.SetTargetFPS(60)
	rl.SetExitKey(rl.KeyNull) // Esc means "back", quitting goes through the menu

	g := core.NewGame(core.Options{CanQuit: canQuit})
	input := newInputReader()

	for !rl.WindowShouldClose() && !g.Done() {
		g.Update(input())

		rl.BeginDrawing()
		rl.ClearBackground(rl.RayWhite)
		draw(g)
		rl.EndDrawing()
	}
}
