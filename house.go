package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of core/house.go: rooms that lean, and the house that falls.

const (
	leanAngle = 4  // degrees that a crooked room turns around the line of the fight
	hangAngle = 15 // degrees that what hangs in it is out of line, painted by art/house.py

	cupX, cupY   = 346, 272                // its middle, beside the HP of the house
	cupW, cupH   = 24, 22                  // as painted
	cupTop       = 218                     // where the four of them are in the picture
	caughtShown  = 900 * time.Millisecond  // how long one sees that it was caught
	spilledShown = 1400 * time.Millisecond // or not
	teaRuns      = 800 * time.Millisecond  // until the tea is past the heroes
)

var (
	teaDark  = rl.Color{R: 112, G: 60, B: 28, A: 255}
	teaBrown = rl.Color{R: 166, G: 100, B: 46, A: 255}
	teaLight = rl.Color{R: 244, G: 212, B: 156, A: 255}
)

// hanging is something on a nail. The nail belongs to the wall, what hangs on it does not.
type hanging struct {
	what hung
	x, y float32 // of the nail while the room is straight
}

// hung is a picture in assets/house.png: three of a kind, for a room that leans away, a
// straight one and one that leans towards the heroes.
type hung struct {
	x, y, w, h float32
	bright     bool
}

var (
	lampHangs = hung{0, 0, 150, 74, true}
	bulbHangs = hung{0, 74, 150, 74, true}
	hillsHang = hung{0, 148, 84, 70, false}
	teaHangs  = hung{252, 148, 84, 70, false}
)

// layerNames are the layers of all rooms of a place.
func (s scenery) layerNames() []string {
	names := []string{s.layers}
	for _, room := range [...]string{s.stairs, s.yard} {
		if room != "" {
			names = append(names, sceneries[room].layers)
		}
	}
	return names
}

// slant lets the room lean as the floor of the foe does. The house itself leans in front
// of its door, and there the ground is level.
func (s *scene) slant(h *core.House) {
	s.tea = nil
	want := float32(0)
	switch {
	case h == nil:
	case h.Tips:
		s.tea = h
	case h.Lean == core.Forward:
		want = 1
	case h.Lean == core.Backward:
		want = -1
	}
	if s.tilt = approach(s.tilt, want, 7, rl.GetFrameTime()); want-s.tilt < 0.02 && s.tilt-want < 0.02 {
		s.tilt = want
	}
}

// housePose names how the house stands.
func housePose(e *core.Enemy) string {
	h := e.House
	switch {
	case h.Falling():
		return "edge"
	case h.Fell && h.Caught && h.Since < caughtShown:
		return "caught"
	case h.Fell && !h.Caught && h.Since < spilledShown:
		return "spilled"
	case e.Bar.Move != nil:
		return ""
	case h.Lean == core.Backward:
		return "backward"
	}
	return "forward"
}

// cup is the sign of the house: the fuller it is, the sooner the house falls. While it
// falls, the ring around it is the time that is left to catch it.
func (h *hud) cup(house *core.House) {
	filling := min(int(house.Full()*4), 2)
	x, y := float32(cupX), float32(cupY)
	switch {
	case house.Falling():
		filling = 3
		x += 2 * round(1.4*sin(float32(rl.GetTime())*40))
		h.shine(cupX, cupY, 170, 170, with(gold, 0.45+0.35*pulse(3)))
		middle := rl.Vector2{X: cupX, Y: cupY}
		rl.DrawRing(middle, 35, 45, 0, 360, 40, with(ink, 0.85))
		rl.DrawRing(middle, 37, 43, -90, -90+360*house.Left(), 40, rl.ColorLerp(gold, rl.White, pulse(3)))
	case house.Fell && house.Caught && house.Since < caughtShown: // the heroes get it
		q := smooth(float32(house.Since) / float32(caughtShown) * 1.4)
		x, y = cupX+(heroX+40-cupX)*q, cupY-20*q-90*sin(q*3.1416)
		filling = 2
	}
	h.teacup(filling, x, y, 1)
}

// teacup draws one of the cups around x, y.
func (h *hud) teacup(filling int, x, y, alpha float32) {
	if h.cups.ID == 0 {
		if !have("house") {
			fetch([]string{"house"})
			return
		}
		h.cups = loadTexture("house", rl.FilterPoint)
	}
	rl.DrawTexturePro(h.cups, rl.Rectangle{X: float32(filling) * cupW, Y: cupTop, Width: cupW, Height: cupH},
		rl.Rectangle{X: round(x - cupW), Y: round(y - cupH), Width: cupW * pixel, Height: cupH * pixel}, rl.Vector2{}, 0, white(alpha))
}

// drawTea lets the tea of a house that nobody caught run over the ground to the heroes.
func (s *scene) drawTea() {
	h := s.tea
	if h == nil || !h.Fell || h.Caught || h.Since > teaRuns {
		return
	}
	q := float32(h.Since) / float32(teaRuns)
	front := foeX - 60 - (foeX+100)*q // where the wave is highest
	const step, floor = 4, groundY + 16
	for x := max(front-24, 0); x < min(front+230, foeX+40); x += step {
		behind := x - front
		high := 46 * (1 - behind/230)
		if behind < 0 { // it breaks
			high = 46 * (1 + behind/24)
		}
		high = round((high+5*sin(x*0.07+q*30))*(1-q*q)/2) * 2
		if high < 2 {
			continue
		}
		box(x, floor-high, step, high, teaBrown)
		box(x, floor-high, step, 4, teaLight)
		box(x, floor-4, step, 4, teaDark)
	}
}

// drawHangs draws what hangs in the room and shows how crooked it is.
func (s *scene) drawHangs(light rl.Color) {
	if len(s.here.hangs) == 0 || s.layersOf(&s.here) == nil {
		return
	}
	if s.decor.ID == 0 {
		s.decor = loadTexture("house", rl.FilterPoint)
	}
	const nail = 4 // pixels below the upper edge
	turn := leanAngle * s.tilt * rl.Deg2rad
	for _, h := range s.here.hangs {
		px, py, _ := s.project(h.x, 0)
		py += h.y - horizonY
		dx, dy := px-320, py-groundY
		x, y := 320+dx*cos(turn)+dy*sin(turn), groundY-dx*sin(turn)+dy*cos(turn)
		p := h.what
		src := rl.Rectangle{X: p.x + p.w*float32(1+sign(s.tilt)), Y: p.y, Width: p.w, Height: p.h}
		if p.bright {
			swing := hangAngle * s.tilt * rl.Deg2rad
			s.light(func() {
				drawAround(s.glow, x-78*sin(swing), y+86, 300, 190, 0, rl.Fade(rl.Color{R: 255, G: 200, B: 112, A: 255}, 0.2))
			})
		}
		rl.DrawTexturePro(s.decor, src, rl.Rectangle{X: round(x - p.w), Y: round(y - nail*pixel), Width: p.w * pixel, Height: p.h * pixel}, rl.Vector2{}, 0, light)
	}
}

func sign(v float32) int {
	switch {
	case v > 0:
		return 1
	case v < 0:
		return -1
	}
	return 0
}
