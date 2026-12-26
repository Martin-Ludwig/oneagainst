package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The gallery is where the audience of the finale sits, above the fight. Its
// picture has the sleeping ones in the first row and the same awake in the second.
// See art/gallery.py.

const (
	seatWide, seatTall = 42, 40
	seatsLeft          = 320 - core.HallSeats*seatWide/2
	pillowFlies        = 520 * time.Millisecond
	wakesFor           = 380 * time.Millisecond // how long somebody jumps up
)

// gallery cuts a cell out of the picture.
func gallery(column int, y, h float32) rl.Rectangle {
	return rl.Rectangle{X: float32(column) * seatWide, Y: y, Width: seatWide, Height: h}
}

var (
	railing = gallery(0, 2*seatTall, 18)
	jarFull = gallery(0, 2*seatTall+18, seatTall)
	jarDull = gallery(1, 2*seatTall+18, seatTall)
	pillow  = gallery(2, 2*seatTall+18, seatTall)
)

// invited loads the picture of the audience or of its buckets, once it is there.
func (s *scene) invited() bool {
	name := s.here.crowd
	if !have(name) {
		return false
	}
	if s.crowdOf != name {
		if s.crowd.ID != 0 {
			rl.UnloadTexture(s.crowd)
		}
		s.crowd, s.crowdOf = loadTexture(name, rl.FilterPoint), name
	}
	return true
}

// audience shows who is awake, the jars that the foe carries and what flies at it.
func (s *scene) audience(hall *core.Hall, h *hud) {
	if !s.invited() {
		return
	}
	t := float32(s.now.Seconds())
	rl.DrawRectangleGradientV(seatsLeft, 0, core.HallSeats*seatWide, seatTall, with(ink, 0.75), with(ink, 0.5))
	for i, seat := range hall.Seats {
		x, row, y, tint := float32(seatsLeft+i*seatWide), float32(0), float32(6), rl.Color{R: 118, G: 112, B: 168, A: 255}
		if seat.Awake {
			row, y, tint = 1, 2, rl.White
			if q := float32(seat.Since) / float32(wakesFor); q < 1 { // it starts up
				y -= 12 * sin(q*3.14)
				h.shine(x+seatWide/2, 20, 110, 90, with(gold, 1-q))
			} else if hall.Thrown.Seat == i && hall.Thrown.Nth > 0 && hall.Thrown.Age < pillowFlies {
				y -= 4
			}
		} else {
			y += 1.5 * sin(t*1.8+float32(i)*1.7)
		}
		src := gallery(i, row*seatTall, seatTall)
		rl.DrawTextureRec(s.crowd, src, rl.Vector2{X: x, Y: round(y)}, tint)
	}
	for i := range core.HallSeats {
		rl.DrawTextureRec(s.crowd, railing, rl.Vector2{X: float32(seatsLeft + i*seatWide), Y: seatTall - 2}, rl.White)
	}
	for i, seat := range hall.Seats {
		if !seat.Awake { // one Z after the other rises
			q := t*0.5 + float32(i)*0.37
			q -= float32(int(q))
			h.text("z", float32(seatsLeft+i*seatWide)+30+4*q, 24-18*q, 1+q, 0.5, with(ivory, 3*(1-q)))
		}
	}
	for i := range core.HallJars { // they hang from the last part of the rail
		x, y := [...]float32{548, 580, 612}[i], [...]float32{74, 96, 78}[i]
		y += 2 * sin(t*1.3+float32(i))
		box(x-1, 48, 2, y-48, with(gold, 0.8))
		src := jarFull
		if i < hall.Broken {
			src = jarDull
		} else {
			h.shine(x, y+22, 74, 74, with(gold, 0.35+0.15*sin(t*2+float32(i)*2)))
		}
		rl.DrawTextureRec(s.crowd, src, rl.Vector2{X: round(x - seatWide/2), Y: round(y)}, rl.White)
	}
	if p := hall.Thrown; p.Nth > 0 && p.Age < pillowFlies {
		q := float32(p.Age) / float32(pillowFlies)
		from, to := rl.Vector2{X: float32(seatsLeft+p.Seat*seatWide) + seatWide/2, Y: 26}, rl.Vector2{X: foeX, Y: 190}
		x, y := from.X+(to.X-from.X)*q, from.Y+(to.Y-from.Y)*q*q-34*sin(q*3.14)
		size := seatWide * (1 + 0.5*q)
		rl.DrawTexturePro(s.crowd, pillow, rl.Rectangle{X: x, Y: y, Width: size, Height: size}, rl.Vector2{X: size / 2, Y: size / 2}, 500*q, rl.White)
	}
}

// quiet lets the skills fade while nobody should press them, and says so.
func (h *hud) quiet(hall *core.Hall) {
	if q := hall.Fading(); q > 0 {
		box(0, 340, screenWidth, screenHeight-340, with(rl.Color{R: 14, G: 11, B: 22, A: 255}, 0.86*q))
		h.text(core.TextLetSleep, 320, 402, 4, 0.5, with(ivory, q))
	}
}
