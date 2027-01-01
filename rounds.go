package main

import (
	"math"
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of the two bosses on the rounds, see core/oven.go and
// core/echo.go, and what the harder roads look like there.

var ringing = rl.Color{R: 150, G: 244, B: 228, A: 255}

// roundsPose names what these bosses do that others do not.
func roundsPose(e *core.Enemy) string {
	m := e.Bar.Move
	if o := e.Oven; o != nil {
		switch {
		case o.Open > 0:
			return "open"
		case m != nil && m.Skill.Vents:
			return "steam"
		}
		return ""
	}
	switch s := e.Ears; {
	case s.Up:
		return "listen"
	case s.Spoken() > 0 && s.Said < 380*time.Millisecond:
		return "cast"
	case s.Rising() > 0:
		return "rise"
	case len(s.Held) > 1:
		return "two"
	case len(s.Held) > 0:
		return "hold"
	}
	return ""
}

// heatForms are how many pictures there are of an oven besides the cold one.
const heatForms = 4

// thermometer repeats the strokes at the side of the oven, so large that one sees them
// from the corner of the eye. While its door is open a sign says that every hit cools it.
func (h *hud) thermometer(o *core.Oven) {
	const x, y, wide, high, gap = 606, 98, 22, 9, 3
	const all = core.OvenHeat
	box(x-5, y-5, wide+10, all*(high+gap)-gap+10, with(ink, 0.88))
	for i := range int(all) {
		c := rl.Color{R: 74, G: 68, B: 92, A: 255}
		if i < o.Strokes() {
			c = rl.ColorLerp(rl.Color{R: 240, G: 128, B: 40, A: 255}, rl.Color{R: 255, G: 250, B: 206, A: 255}, float32(i)/(all-1))
		}
		box(x, y+float32((all-1-i)*(high+gap)), wide, high, c)
	}
	if o.Open == 0 {
		return
	}
	left := float32(o.Open) / float32(core.OvenOpen)
	h.shine(tokenX, tokenY, 170, 170, with(aqua, 0.4+0.25*pulse(3)))
	token(with(locked, 0.6))
	rl.DrawRing(rl.Vector2{X: tokenX, Y: tokenY}, tokenR+1, tokenR+6, -90, -90+360*left, 40, aqua)
	for i := range 3 { // a flake: here one can cool something down
		a := float64(i) * math.Pi / 3
		dx, dy := float32(math.Cos(a))*16, float32(math.Sin(a))*16
		rl.DrawLineEx(rl.Vector2{X: tokenX - dx, Y: tokenY - dy}, rl.Vector2{X: tokenX + dx, Y: tokenY + dy}, 4, rl.White)
		for _, side := range [...]float32{-1, 1} {
			rl.DrawCircleV(rl.Vector2{X: tokenX + side*dx, Y: tokenY + side*dy}, 4, rl.White)
		}
	}
}

// ears shows for how long the echo still listens, and what comes back: the signs lie in
// its mouth, and the left one comes first.
func (h *hud) ears(s *core.Ears) {
	if s.Up {
		h.shine(tokenX, tokenY, 170, 170, with(ringing, 0.35+0.25*pulse(3)))
		token(with(locked, 0.6))
		rl.DrawRing(rl.Vector2{X: tokenX, Y: tokenY}, tokenR+1, tokenR+6, -90, -90+360*s.Listens(), 40, ringing)
		for i := range 3 { // what one does now goes over to it
			on := 0.35 + 0.65*max(0, sin(float32(rl.GetTime())*7-float32(i)*1.2))
			rl.DrawRing(rl.Vector2{X: tokenX - 14, Y: tokenY}, float32(7+9*i), float32(11+9*i), -42, 42, 12, with(rl.White, on))
		}
		return
	}
	mouth := atlas["echo"]["hold"][0]
	x, y := foeX+mouth.OffX*pixel, groundY+mouth.OffY*pixel
	n := len(s.Held)
	size := float32(56)
	if n > 1 {
		size = 46
	}
	for i, a := range s.Held {
		at := x + (float32(i)-float32(n-1)/2)*(size+4)
		if a.Move == nil { // it heard nothing and will call for itself
			for k := range 3 {
				rl.DrawCircleV(rl.Vector2{X: at - 14 + float32(14*k), Y: y}, 4, with(ringing, 0.5+0.5*pulse(1)))
			}
			continue
		}
		rl.DrawCircleV(rl.Vector2{X: at, Y: y}, size/2+3, ink)
		h.round(a.Move.Skill, a.Move.Stage, at, y, size, rl.White)
		c := ringing
		if a.Due < 500*time.Millisecond { // now it comes
			c = rl.ColorLerp(ringing, rl.White, pulse(6))
		}
		rl.DrawRing(rl.Vector2{X: at, Y: y}, size/2-2, size/2+2, 0, 360, 40, c)
	}
}

// round draws the picture of a skill as a disc and with a tint, in strips, because the sheet is square.
func (h *hud) round(s *core.Skill, stage int, x, y, size float32, tint rl.Color) {
	cells := skillIcons[iconOf(s)]
	if len(cells) == 0 {
		rl.DrawCircleV(rl.Vector2{X: x, Y: y}, size/2, hue(s.Color))
		return
	}
	c, z := cells[min(stage, len(cells)-1)], size/skillCell
	sheet, c, k := h.skillSheet(c, size)
	strip := 1 / k
	for row := float32(0); row < skillCell; row += strip {
		dy := (row + strip/2) - skillCell/2
		half := round(float32(math.Sqrt(float64(skillCell*skillCell/4-dy*dy)))*k) / k
		rl.DrawTexturePro(sheet, rl.Rectangle{X: c.x + (skillCell/2-half)*k, Y: c.y + row*k, Width: 2 * half * k, Height: strip * k},
			rl.Rectangle{X: x - half*z, Y: y + (row-skillCell/2)*z, Width: 2 * half * z, Height: strip * z}, rl.Vector2{}, 0, tint)
	}
}

// splashes are where the mud sticks to a foe, as shares of its picture from below.
var splashes = [...]struct{ x, y, r float32 }{
	{.42, .10, 4}, {.58, .16, 5}, {.34, .24, 3}, {.50, .30, 6}, {.66, .27, 3}, {.40, .40, 4}, {.60, .44, 3}, {.52, .54, 2}, {.30, .12, 3}, {.70, .10, 4},
}

// splashed draws mud on the lower half of a figure. It takes the pixels of the figure, so
// nothing hangs in the air beside it.
func (d drift) splashed(t rl.Texture2D, f frame, x, y, alpha float32) {
	x, y = float32(int(x)), float32(int(y))
	for i, s := range splashes {
		px, py := round(f.W*s.x), round(f.H*(1-s.y))
		for row := -s.r; row < s.r; row++ {
			half := round(float32(math.Sqrt(float64(s.r*s.r - (row+0.5)*(row+0.5)))))
			left, top := px-half, py+row
			if left < 0 || top < 0 || left+2*half > f.W || top+1 > f.H {
				continue
			}
			c := d.dark
			if row == -s.r+float32(i%2) {
				c = d.light
			}
			rl.DrawTexturePro(t, f.piece(left, top, 2*half, 1),
				rl.Rectangle{X: x + (f.Left+left)*pixel, Y: y + (f.Top+top)*pixel, Width: 2 * half * pixel, Height: pixel}, rl.Vector2{}, 0, with(c, alpha))
		}
	}
}
