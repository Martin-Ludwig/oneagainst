package main

import rl "github.com/gen2brain/raylib-go/raylib"

const (
	screenWidth  = 640
	screenHeight = 480
)

func main() {
	rl.InitWindow(screenWidth, screenHeight, "One Against")
	defer rl.CloseWindow()
	rl.SetTargetFPS(60)
	rl.SetExitKey(rl.KeyNull) // Esc means "back", quitting goes through the menu

	g := NewGame()

	for !rl.WindowShouldClose() && !g.quit {
		g.Update()

		rl.BeginDrawing()
		rl.ClearBackground(rl.RayWhite)
		g.Draw()
		rl.EndDrawing()
	}
}
