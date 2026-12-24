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
		drawCentered(s.Heading, screenWidth/2, 36, 40, rl.DarkGray)
		for i, line := range s.Lines {
			drawCentered(line, screenWidth/2, int32(92+i*28), 20, rl.DarkGray)
		}
		if s.Heading == core.Title {
			rl.DrawText("v"+core.Version, 8, screenHeight-22, 16, rl.Gray)
		}
		drawButtons(s.ButtonList, 30)
	case *core.Run:
		drawRun(s)
	case *core.Training:
		drawTraining(s)
	}
}

func drawRun(r *core.Run) {
	rl.DrawText(r.Area.Name, 12, 12, 24, rl.DarkGray)
	rl.DrawText(fmt.Sprintf("Stage %d/%d   Level %d", r.Stage, r.Area.Stages, r.Level), 12, 44, 20, rl.Gray)
	drawFighter(&r.Hero, 40, rl.DarkGreen)
	drawFighter(&r.Enemy, 400, rl.Maroon)
	drawCentered(r.Message, screenWidth/2, 360, 20, rl.DarkBlue)
	drawButtons(r.ButtonList, 26)
}

func drawTraining(t *core.Training) {
	drawCentered(core.DummyName, screenWidth/2, 12, 24, rl.Maroon)
	rl.DrawRectangle(screenWidth/2-45, 42, 90, 90, rl.Maroon) // placeholder sprite
	if t.LastHit != 0 {
		drawCentered(fmt.Sprintf("-%d", t.LastHit), screenWidth/2, 74, 28, rl.RayWhite)
	}
	drawBar(170, 140, 300, 14, float32(t.DummyHP)/float32(t.DummyMax), rl.Maroon)
	drawCentered(fmt.Sprintf("%d/%d HP", t.DummyHP, t.DummyMax), screenWidth/2, 160, 20, rl.Maroon)

	drawCentered(fmt.Sprint(t.Bar.Counter), screenWidth/2, 196, 60, rl.DarkGray)
	if t.Early {
		drawCentered("early!", screenWidth/2+110, 218, 20, rl.Orange)
	}

	// The charge bar, with the early finish zone marked.
	const x, y, w, h = 40, 272, 560, 34
	zone := int32(w * max(t.Bar.Threshold(), 0) / 100)
	rl.DrawRectangle(x+zone, y, w-zone, h, rl.Gold)
	rl.DrawRectangle(x, y, int32(w*t.Bar.Progress()), h, rl.Fade(rl.DarkGreen, 0.8))
	rl.DrawRectangleLines(x, y, w, h, rl.DarkGray)

	// Energy as one field per point.
	for i := range int32(core.MaxEnergy) {
		if i < int32(t.Energy) {
			rl.DrawRectangle(x+i*38, 326, 28, 18, rl.Blue)
		}
		rl.DrawRectangleLines(x+i*38, 326, 28, 18, rl.Gray)
	}
	drawButtons(t.ButtonList, 30)
}

func drawButtons(l core.ButtonList, size int32) {
	for i, b := range l.Buttons {
		color := rl.DarkGray
		if b.Disabled {
			color = rl.LightGray
		}
		a := b.Area
		rl.DrawRectangleLines(a.X, a.Y, a.W, a.H, color)
		if i == l.Selected {
			rl.DrawRectangleLines(a.X+3, a.Y+3, a.W-6, a.H-6, rl.Maroon)
		}
		drawCentered(b.Label, a.X+a.W/2, a.Y+(a.H-size)/2, size, color)
	}
}

// drawFighter draws one side of a fight in a column of 200 pixels.
func drawFighter(f *core.Fighter, x int32, color rl.Color) {
	const width = 200
	center := x + width/2

	drawCentered(f.Name, center, 86, 24, color)
	rl.DrawRectangle(center-45, 116, 90, 90, color) // placeholder sprite
	if f.LastHit != 0 {
		drawCentered(fmt.Sprintf("%+d", f.LastHit), center, 150, 28, rl.RayWhite)
	}

	drawBar(x, 216, width, 14, float32(f.HP)/float32(f.MaxHP), color)
	drawCentered(fmt.Sprintf("%d/%d HP", f.HP, f.MaxHP), center, 236, 20, color)

	drawBar(x, 264, width, 8, float32(f.Energy)/core.MaxEnergy, rl.Blue)
	drawCentered(fmt.Sprintf("Energy %d", f.Energy), center, 278, 16, rl.Blue)

	drawBar(x, 304, width, 8, f.Progress(), rl.Orange)
	drawCentered(f.Action.String(), center, 318, 16, rl.DarkGray)
	if f.Poisoned() {
		drawCentered("poisoned", center, 338, 16, rl.Purple)
	}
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
