package main

import (
	"fmt"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// draw renders the current screen of the game.
func draw(g *core.Game) {
	switch s := g.Screen.(type) {
	case *core.Menu:
		drawCentered("ONE AGAINST", screenWidth/2, 100, 40, rl.DarkGray)
		rl.DrawText("v"+core.Version, 10, screenHeight-26, 16, rl.Gray)
		drawButtons(s.ButtonList)
	case *core.Battle:
		drawFighter(s.Hero, 60, rl.DarkGreen)
		drawFighter(s.Enemy, 460, rl.Maroon)
		for i, line := range s.Log {
			drawCentered(line, screenWidth/2, int32(290+i*30), 20, rl.Blue)
		}
		drawButtons(s.ButtonList)
	}
}

func drawButtons(l core.ButtonList) {
	for i, b := range l.Buttons {
		color := rl.Gray
		if i == l.Selected {
			color = rl.Maroon
		}
		a := b.Area
		rl.DrawRectangleLines(a.X, a.Y, a.W, a.H, color)
		drawCentered(b.Label, a.X+a.W/2, a.Y+(a.H-30)/2, 30, color)
	}
}

func drawFighter(f core.Fighter, x int32, color rl.Color) {
	rl.DrawRectangle(x, 100, 120, 120, color) // placeholder sprite
	drawCentered(fmt.Sprintf("%s  %d/%d", f.Name, f.HP, f.MaxHP), x+60, 236, 20, color)
}

// drawCentered draws text horizontally centered on x.
func drawCentered(text string, x, y, size int32, color rl.Color) {
	rl.DrawText(text, x-rl.MeasureText(text, size)/2, y, size, color)
}
