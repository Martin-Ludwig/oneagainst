package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

const (
	screenWidth  = 640
	screenHeight = 480
)

func main() {
	awaitPictures()
	rl.InitWindow(screenWidth, screenHeight, core.Title)
	defer rl.CloseWindow()
	rl.SetTargetFPS(60)
	rl.SetExitKey(rl.KeyNull) // Esc means "back", quitting goes through the menu

	g := core.NewGame(core.Options{CanQuit: canQuit, Keys: hasKeys, Store: newStore(), Newer: newer, Renew: renew})
	g.Open()
	input := newInputReader()
	var speaker speaker
	defer speaker.close()
	view, hud := newScene(), newHUD()

	for !rl.WindowShouldClose() && !g.Done() {
		probe(g)
		in, waits := input(), view.awaits(g)
		if !waits {
			g.Update(in, time.Duration(rl.GetFrameTime()*float32(time.Second)))
			speaker.play(g)
		}

		rl.BeginDrawing()
		rl.ClearBackground(rl.Black)
		if waits {
			drawArrival(g.Screen.(*core.Run), view, hud)
		} else {
			draw(g, view, hud)
		}
		rl.EndDrawing()
	}
}
