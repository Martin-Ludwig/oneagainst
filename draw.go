package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// draw renders the current screen of the game.
func draw(g *core.Game) {
	switch s := g.Screen.(type) {
	case *core.Menu:
		drawCentered(s.Heading, screenWidth/2, 36, 40, rl.DarkGray)
		for i, line := range s.Lines {
			drawCentered(line, screenWidth/2, int32(92+i*28), 20, rl.DarkGray)
		}
		if s.Heading == core.Title {
			rl.DrawText("v"+core.Version, 12, screenHeight-34, 24, rl.DarkGray)
		}
		drawButtons(s.ButtonList, 30)
	case *core.Run:
		drawRun(s)
	case *core.Training:
		drawTraining(s)
	}
}

func drawButtons(l core.ButtonList, size int32) {
	for i, b := range l.Buttons {
		drawButton(b, i == l.Selected, size)
	}
}

func drawButton(b core.Button, selected bool, size int32) {
	color := rl.DarkGray
	if b.Disabled {
		color = rl.LightGray
	}
	a := b.Area
	rl.DrawRectangleLines(a.X, a.Y, a.W, a.H, color)
	if selected {
		rl.DrawRectangleLines(a.X+3, a.Y+3, a.W-6, a.H-6, rl.Maroon)
	}
	drawCentered(b.Label, a.X+a.W/2, a.Y+(a.H-size)/2, size, color)
}

// drawBar draws a frame filled to the given share from 0 to 1.
func drawBar(x, y, w, h int32, share float32, color rl.Color) {
	rl.DrawRectangle(x, y, int32(float32(w)*share), h, color)
	rl.DrawRectangleLines(x, y, w, h, rl.Gray)
}

// drawCentered draws text horizontally centered on x.
func drawCentered(text string, x, y, size int32, color rl.Color) {
	rl.DrawText(text, x-rl.MeasureText(text, size)/2, y, size, color)
}
