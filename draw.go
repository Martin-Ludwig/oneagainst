package main

import (
	"fmt"
	"math"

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

func drawRun(r *core.Run) {
	rl.DrawText(r.Area.Name, 12, 12, 24, rl.DarkGray)
	rl.DrawText(fmt.Sprintf("Stage %d/%d   Level %d", r.Stage, r.Area.Stages, r.Level), 12, 44, 20, rl.Gray)
	drawFighter(&r.Hero, 40, rl.DarkGreen)
	drawFighter(&r.Enemy, 400, rl.Maroon)
	drawCentered(r.Message, screenWidth/2, 360, 20, rl.DarkBlue)
	drawButtons(r.ButtonList, 26)
}

func drawTraining(t *core.Training) {
	hero, dummy := &t.Hero, &t.Dummy

	// The dummy: name and HP on top, its conditions next to it.
	drawCentered(dummy.Name, screenWidth/2, 6, 24, rl.Maroon)
	drawBar(170, 34, 300, 14, float32(dummy.HP)/float32(dummy.MaxHP), rl.Maroon)
	drawCentered(fmt.Sprintf("%d/%d HP", dummy.HP, dummy.MaxHP), screenWidth/2, 54, 20, rl.Maroon)
	rl.DrawRectangle(532, 92, 80, 80, rl.Maroon) // placeholder sprite
	drawConditions(dummy, 432, 92)
	drawHits(dummy, 572)

	// The hero.
	rl.DrawRectangle(28, 92, 80, 80, rl.DarkGreen) // placeholder sprite
	drawBar(120, 96, 110, 14, float32(hero.HP)/float32(hero.MaxHP), rl.DarkGreen)
	rl.DrawText(fmt.Sprintf("%d/%d HP", hero.HP, hero.MaxHP), 120, 116, 20, rl.DarkGreen)
	drawConditions(hero, 120, 140)
	drawHits(hero, 68)

	drawCentered(fmt.Sprint(hero.Bar.Counter), screenWidth/2, 92, 60, rl.DarkGray)
	if hero.Bar.Early {
		drawCentered("early!", screenWidth/2, 154, 20, rl.Orange)
	}
	drawCharge(&hero.Bar, rl.Rectangle{X: 40, Y: 186, Width: 560, Height: 36})

	// Energy as one field per point.
	for i := range int32(core.MaxEnergy) {
		if i < int32(hero.Energy) {
			rl.DrawRectangle(40+i*38, 238, 28, 18, rl.Blue)
		}
		rl.DrawRectangleLines(40+i*38, 238, 28, 18, rl.Gray)
	}

	for i, b := range t.Buttons {
		if i < len(hero.Chains) {
			drawSkill(b, hero, i, i == t.Selected)
		} else {
			drawButton(b, i == t.Selected, 22)
		}
	}
}

// drawCharge draws a charge bar with the early finish zone marked.
func drawCharge(b *core.Bar, r rl.Rectangle) {
	zone := r.Width * float32(max(b.Threshold(), 0)) / 100
	rl.DrawRectangleRec(rl.Rectangle{X: r.X + zone, Y: r.Y, Width: r.Width - zone, Height: r.Height}, rl.Gold)
	rl.DrawRectangleRec(rl.Rectangle{X: r.X, Y: r.Y, Width: r.Width * b.Progress(), Height: r.Height}, rl.Fade(rl.DarkGreen, 0.8))
	rl.DrawRectangleLinesEx(r, 1, rl.DarkGray)
}

// drawConditions lists what is working on a fighter.
func drawConditions(d *core.Duelist, x, y int32) {
	line := func(text string, color rl.Color) {
		rl.DrawText(text, x, y, 16, color)
		y += 20
	}
	if n := d.Poison(); n > 0 {
		line(fmt.Sprintf("Poison x%d", n), familyColors[core.Venom])
	}
	if d.Bleeding() {
		line("Bleeding", familyColors[core.Blood])
	}
	if d.Slowed > 0 {
		line("Slowed", rl.Blue)
	}
}

// drawHits lets the latest changes of HP rise over the sprite of a fighter.
func drawHits(d *core.Duelist, x int32) {
	for _, h := range d.Hits {
		age := float32(h.Age) / float32(core.HitShown)
		y := 140 - int32(44*age)
		color := rl.Fade(rl.RayWhite, 1-age*age)
		if h.Tick {
			drawCentered(fmt.Sprintf("%+d", h.HP), x+27, y+10, 18, color)
		} else {
			drawCentered(fmt.Sprintf("%+d", h.HP), x-14, y, 28, color)
		}
	}
}

var familyColors = [...]rl.Color{core.Steel: rl.Orange, core.Venom: rl.Lime, core.Blood: rl.Magenta}

// drawSkill draws the button of the i-th skill: its next move in the color of
// the family, what that costs, and one dash for every move of the chain.
func drawSkill(b core.Button, d *core.Duelist, i int, selected bool) {
	c, a := &d.Chains[i], b.Area
	m := c.Next()
	frame := rl.Rectangle{X: float32(a.X), Y: float32(a.Y), Width: float32(a.W), Height: float32(a.H)}
	family, text := familyColors[m.Family], rl.DarkGray
	thick, size := float32(3), int32(26)

	// A finisher that can be pressed right now lights up the whole button.
	glows := c.FinisherReady() && d.CanPress(i) && !d.Charging(i)
	switch {
	case c.Refused > 0:
		rl.DrawRectangleRec(frame, rl.Fade(rl.Red, 0.35))
		text = rl.Red
	case glows:
		pulse := float32(0.5 + 0.5*math.Sin(rl.GetTime()*4*math.Pi)) // twice a second
		rl.DrawRectangleRec(frame, rl.ColorLerp(family, rl.White, 0.45*pulse))
		text, thick, size = rl.Black, 8, 36
	case !d.CanPress(i):
		rl.DrawRectangleRec(frame, rl.LightGray)
		family, text = rl.Fade(family, 0.5), rl.Gray
	}
	rl.DrawRectangleLinesEx(frame, thick, family)
	if selected {
		rl.DrawRectangleLines(a.X+10, a.Y+10, a.W-20, a.H-20, rl.Fade(rl.Maroon, 0.4))
	}
	drawCentered(b.Label, a.X+a.W/2, a.Y+37-size/2, size, text)
	cost := fmt.Sprintf("%+d", m.Energy)
	rl.DrawText(cost, a.X+a.W-14-rl.MeasureText(cost, 20), a.Y+12, 20, text)

	// Done moves are filled and fade while the chain runs out.
	const w, gap = 56, 10
	x, y := a.X+(a.W-3*w-2*gap)/2, a.Y+a.H-22
	last := len(c.Skill.Stages)
	for stage := range last + 1 {
		dash := rl.Rectangle{X: float32(x + int32(stage)*(w+gap)), Y: float32(y), Width: w, Height: 6}
		color := familyColors[c.Skill.Stages[0].Family]
		if stage == last {
			dash.Y, dash.Height = dash.Y-3, 12
			color = familyColors[c.Skill.Finisher.Family]
		}
		if glows {
			color = rl.Black
		}
		if stage < c.Stage {
			rl.DrawRectangleRec(dash, rl.Fade(color, 0.15+0.85*c.Remaining()))
		}
		rl.DrawRectangleLinesEx(dash, 1, color)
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
