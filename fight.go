package main

import (
	"fmt"
	"math"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

var familyColors = [...]rl.Color{core.Steel: rl.Orange, core.Venom: rl.Lime, core.Blood: rl.Magenta}

func drawRun(r *core.Run) {
	rl.DrawText(r.Area.Name, 12, 8, 18, rl.DarkGray)
	rl.DrawText(fmt.Sprintf("Stage %d/%d", r.Stage, r.Area.Stages), 12, 32, 18, rl.Gray)
	rl.DrawText(fmt.Sprintf("Level %d", r.Level), 12, 54, 18, rl.Gray)
	drawDuel(&r.Hero, &r.Enemy.Fighter, r.ButtonList)
	drawCentered(r.Message, screenWidth/2, 92, 20, rl.DarkBlue) // the enemy has no bar then
}

func drawTraining(t *core.Training) {
	drawDuel(&t.Hero, &t.Dummy, t.ButtonList)
}

// drawDuel draws both fighters from top to bottom: the foe with its chain and
// bar, the figures, then the hero with bar, energy, HP and skills.
func drawDuel(hero, foe *core.Fighter, l core.ButtonList) {
	drawCentered(foe.Name, screenWidth/2, 6, 24, rl.Maroon)
	drawBar(170, 34, 300, 14, share(foe.HP, foe.MaxHP), rl.Maroon)
	drawCentered(fmt.Sprintf("%d/%d HP", foe.HP, foe.MaxHP), screenWidth/2, 52, 20, rl.Maroon)
	if foe.Alive() && foe.Current() != nil {
		drawFoeChain(foe)
	}

	drawFigures(hero, foe)
	drawConditions(hero, 122, false)
	drawConditions(foe, screenWidth-122, true)
	drawCentered(fmt.Sprint(hero.Bar.Counter), screenWidth/2, 132, 50, rl.DarkGray)
	if hero.Bar.Early {
		drawCentered("early!", screenWidth/2, 178, 16, rl.Orange)
	}

	drawCharge(hero, rl.Rectangle{X: 40, Y: 198, Width: 560, Height: 32})
	for i := range int32(core.MaxEnergy) { // one field per point
		if i < int32(hero.Energy) {
			rl.DrawRectangle(40+i*38, 238, 28, 16, rl.Blue)
		}
		rl.DrawRectangleLines(40+i*38, 238, 28, 16, rl.Gray)
	}
	drawBar(40, 265, 440, 14, share(hero.HP, hero.MaxHP), rl.DarkGreen)
	rl.DrawText(fmt.Sprintf("%d/%d HP", hero.HP, hero.MaxHP), 492, 262, 20, rl.DarkGreen)

	for i, b := range l.Buttons {
		switch {
		case i < len(hero.Chains) && i < l.Skills:
			drawSkill(b, hero, i, i == l.Selected)
		case i < l.Skills:
			drawInstant(b, hero, i == l.Selected)
		default:
			drawButton(b, i == l.Selected, 22)
		}
	}
}

func share(part, whole int) float32 {
	return float32(part) / float32(whole)
}

// glow is the pulsing color of something that calls for an answer right now.
func glow(color rl.Color) rl.Color {
	pulse := float32(0.5 + 0.5*math.Sin(rl.GetTime()*4*math.Pi)) // twice a second
	return rl.ColorLerp(color, rl.White, 0.45*pulse)
}

// drawFoeChain draws the chain the foe is using, move by move, and its bar.
// Both glow while the finisher is charging: that is the moment to interrupt.
func drawFoeChain(f *core.Fighter) {
	const w, gap = 180, 10
	c := f.Current()
	last := len(c.Skill.Stages)
	danger := f.Bar.Move != nil && c.FinisherReady()

	for stage := range last + 1 {
		m := c.Skill.Finisher
		if stage < last {
			m = &c.Skill.Stages[stage]
		}
		cell := rl.Rectangle{X: float32(40 + stage*(w+gap)), Y: 78, Width: w, Height: 22}
		color, text, thick := familyColors[m.Family], rl.Gray, float32(1)
		switch {
		case stage < c.Stage:
			rl.DrawRectangleRec(cell, rl.Fade(color, 0.1+0.4*c.Remaining()))
		case stage == c.Stage && danger:
			rl.DrawRectangleRec(cell, glow(color))
			text, thick = rl.Black, 3
		case stage == c.Stage:
			text, thick = rl.DarkGray, 3
		}
		rl.DrawRectangleLinesEx(cell, thick, color)
		drawCentered(m.Name, int32(cell.X)+w/2, 81, 16, text)
	}

	bar := rl.Rectangle{X: 40, Y: 104, Width: 560, Height: 20}
	if m := f.Bar.Move; m != nil {
		color := familyColors[m.Family]
		if danger {
			color = glow(color)
		}
		rl.DrawRectangleRec(rl.Rectangle{X: bar.X, Y: bar.Y, Width: bar.Width * f.Bar.Progress(), Height: bar.Height}, color)
	} else if f.Interrupted > 0 {
		drawCentered("interrupted!", screenWidth/2, 106, 16, rl.Red)
	}
	rl.DrawRectangleLinesEx(bar, 1, rl.DarkGray)
}

// drawCharge draws the bar of the hero with the early finish zone marked.
func drawCharge(f *core.Fighter, r rl.Rectangle) {
	b := &f.Bar
	zone := r.Width * float32(max(b.Threshold(), 0)) / 100
	rl.DrawRectangleRec(rl.Rectangle{X: r.X + zone, Y: r.Y, Width: r.Width - zone, Height: r.Height}, rl.Gold)
	rl.DrawRectangleRec(rl.Rectangle{X: r.X, Y: r.Y, Width: r.Width * b.Progress(), Height: r.Height}, rl.Fade(rl.DarkGreen, 0.8))
	rl.DrawRectangleLinesEx(r, 1, rl.DarkGray)
}

// drawConditions lists what is working on a fighter, next to its figure.
func drawConditions(f *core.Fighter, x int32, alignRight bool) {
	y := int32(132)
	line := func(text string, color rl.Color) {
		left := x
		if alignRight {
			left -= rl.MeasureText(text, 16)
		}
		rl.DrawText(text, left, y, 16, color)
		y += 20
	}
	if n := f.Poison(); n > 0 {
		line(fmt.Sprintf("Poison x%d", n), familyColors[core.Venom])
	}
	if f.Bleeding() {
		line("Bleeding", familyColors[core.Blood])
	}
	if f.Slowed > 0 {
		line("Slowed", rl.Blue)
	}
}

// impact is how hard a move looks when it takes effect.
type impact struct {
	freeze time.Duration // both figures hold still
	shake  time.Duration // then the one who was hit shakes
	size   float32
}

func impactOf(l core.Landing) impact {
	if l.Finisher {
		return impact{120 * time.Millisecond, 350 * time.Millisecond, 9}
	}
	return impact{50 * time.Millisecond, 150 * time.Millisecond, 4}
}

// drawFigures draws the fighters facing each other. They strike the air and
// the effect shows up at the other one. Nothing leaves the strip between the
// two bars.
func drawFigures(hero, foe *core.Fighter) {
	const top, bottom = 126, 196
	rl.BeginScissorMode(0, top, screenWidth, bottom-top)
	defer rl.EndScissorMode()
	drawFigure(hero, foe, 76, 1, rl.DarkGreen)
	drawFigure(foe, hero, screenWidth-76, -1, rl.Maroon)
	drawEffect(foe.Last, 76)
	drawEffect(hero.Last, screenWidth-76)
	drawHits(hero, 76)
	drawHits(foe, screenWidth-76)
}

// drawFigure draws f around x. dir is 1 if it looks to the right, else -1.
func drawFigure(f, foe *core.Fighter, x, dir float32, color rl.Color) {
	if !f.Alive() {
		rl.DrawRectangleRec(rl.Rectangle{X: x - 26, Y: 182, Width: 52, Height: 12}, rl.Fade(color, 0.5))
		return
	}
	if foe.Last.Move != nil {
		hit := impactOf(foe.Last)
		switch age := foe.Last.Age - hit.freeze; {
		case age < 0:
			color = rl.ColorLerp(color, rl.White, 0.6)
		case age < hit.shake:
			fading := 1 - float32(age)/float32(hit.shake)
			x += hit.size * fading * float32(math.Sin(age.Seconds()*90))
		}
	}

	// The arm goes back while the bar charges and shoots out with the move.
	reach := 14 - 22*f.Bar.Progress()
	kick := false
	if f.Last.Move != nil {
		hold := impactOf(f.Last).freeze
		const back = 120 * time.Millisecond
		if age := f.Last.Age; age < hold+back {
			out := 1 - float32(max(age-hold, 0))/float32(back)
			reach += (36 - reach) * out
			kick = f.Last.Move.Interrupt
		}
	}
	hip, neck := rl.Vector2{X: x, Y: 170}, rl.Vector2{X: x, Y: 150}
	frontFoot, hand := rl.Vector2{X: x + 9*dir, Y: 194}, rl.Vector2{X: x + reach*dir, Y: 156}
	if kick {
		frontFoot, hand = rl.Vector2{X: x + reach*dir, Y: 172}, rl.Vector2{X: x + 8*dir, Y: 162}
	}
	rl.DrawCircleV(rl.Vector2{X: x, Y: 138}, 10, color)
	rl.DrawLineEx(neck, hip, 12, color)
	rl.DrawLineEx(neck, hand, 6, color)
	rl.DrawCircleV(hand, 5, color)
	rl.DrawLineEx(hip, frontFoot, 7, color)
	rl.DrawLineEx(hip, rl.Vector2{X: x - 9*dir, Y: 194}, 7, color)
}

// drawEffect draws a burst at x in the color of the move that landed there.
func drawEffect(l core.Landing, x float32) {
	const shown = 300 * time.Millisecond
	if l.Move == nil || l.Age >= shown {
		return
	}
	age := float32(l.Age) / float32(shown)
	color := rl.Fade(familyColors[l.Move.Family], 1-age)
	center := rl.Vector2{X: x, Y: 160}
	radius, rays := 10+16*age, 0
	if l.Finisher {
		radius, rays = 14+26*age, 10
	}
	rl.DrawRing(center, radius-4, radius, 0, 360, 24, color)
	for i := range rays {
		sin, cos := math.Sincos(2 * math.Pi * float64(i) / float64(rays))
		to := func(r float32) rl.Vector2 {
			return rl.Vector2{X: center.X + r*float32(cos), Y: center.Y + r*float32(sin)}
		}
		rl.DrawLineEx(to(radius+4), to(radius+16), 4, color)
	}
}

// drawHits lets the latest changes of HP rise next to a figure.
func drawHits(f *core.Fighter, x int32) {
	for _, h := range f.Hits {
		age := float32(h.Age) / float32(core.HitShown)
		color := rl.Red
		if h.HP > 0 {
			color = rl.DarkGreen
		}
		color = rl.Fade(color, 1-age*age)
		y := 168 - int32(38*age)
		if h.Tick {
			drawCentered(fmt.Sprintf("%+d", h.HP), x+38, y+8, 18, color)
		} else {
			drawCentered(fmt.Sprintf("%+d", h.HP), x-42, y, 26, color)
		}
	}
}

// drawSkill draws the button of the i-th skill: its next move in the color of
// the family, what that costs, and one dash for every move of the chain.
func drawSkill(b core.Button, f *core.Fighter, i int, selected bool) {
	c, a := &f.Chains[i], b.Area
	m := c.Next()
	frame := rl.Rectangle{X: float32(a.X), Y: float32(a.Y), Width: float32(a.W), Height: float32(a.H)}
	family, text := familyColors[m.Family], rl.DarkGray
	thick, size := float32(3), int32(26)

	// A finisher that can be pressed right now lights up the whole button.
	glows := c.FinisherReady() && f.CanPress(i) && !f.Charging(i)
	switch {
	case c.Refused > 0:
		rl.DrawRectangleRec(frame, rl.Fade(rl.Red, 0.35))
		text = rl.Red
	case glows:
		rl.DrawRectangleRec(frame, glow(family))
		text, thick, size = rl.Black, 8, 36
	case !f.CanPress(i):
		rl.DrawRectangleRec(frame, rl.LightGray)
		family, text = rl.Fade(family, 0.5), rl.Gray
	}
	rl.DrawRectangleLinesEx(frame, thick, family)
	drawSelection(a, selected)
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

// drawInstant draws the button of the instant skill, with the seconds left
// while it is on cooldown.
func drawInstant(b core.Button, f *core.Fighter, selected bool) {
	a := b.Area
	frame := rl.Rectangle{X: float32(a.X), Y: float32(a.Y), Width: float32(a.W), Height: float32(a.H)}
	family := familyColors[f.Instant.Move.Family]
	if f.Cooldown > 0 {
		rl.DrawRectangleRec(frame, rl.LightGray)
		rl.DrawRectangleLinesEx(frame, 3, rl.Fade(family, 0.5))
		drawCentered(b.Label, a.X+a.W/2, a.Y+10, 20, rl.Gray)
		drawCentered(fmt.Sprint(int(math.Ceil(f.Cooldown.Seconds()))), a.X+a.W/2, a.Y+34, 40, rl.DarkGray)
	} else {
		rl.DrawRectangleLinesEx(frame, 3, family)
		drawCentered(b.Label, a.X+a.W/2, a.Y+30, 26, rl.DarkGray)
	}
	drawSelection(a, selected)
}

// drawSelection marks the skill that the confirm button would use.
func drawSelection(a core.Rect, selected bool) {
	if selected {
		rl.DrawRectangleLines(a.X+10, a.Y+10, a.W-20, a.H-20, rl.Fade(rl.Maroon, 0.4))
	}
}
