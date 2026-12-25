package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// Whoever has the animation "leap" is never beaten: instead of falling it takes
// off before the last hit, and what it wanted to sell rains down.

const (
	leapCrouch = 260 * time.Millisecond
	leapFlight = 1200 * time.Millisecond
)

func (a *actor) leaps() bool { return a.fig.anims["leap"] != nil }

// leap is where the flight has led to and its picture: up and away over the
// balustrade.
func (a *actor) leap() (away, up float32, f frame) {
	anim := a.fig.anim("leap")
	t := float32(a.dead-leapCrouch) / float32(leapFlight)
	if t < 0 {
		return 0, 0, anim[0]
	}
	t = min(t, 1)
	return 130 * t * t, 90*t + 260*t*t, anim[1+int(t*13)%(len(anim)-1)]
}

// drawTickets lets price tags rain on the roof until nothing is for sale any more.
func (s *scene) drawTickets() {
	const count, fall, over = 34, 2.6, 3.4 // tags, seconds for one of them, seconds in all
	paper, edge, line := rl.Color{R: 252, G: 236, B: 192, A: 255}, rl.Color{R: 58, G: 36, B: 64, A: 255}, rl.Color{R: 168, G: 132, B: 176, A: 255}
	t := float32((s.foe.dead - leapCrouch).Seconds())
	for i := range count {
		k := float32(i)
		start := mod(k*0.37, over-fall+1.4)
		p := (t - start) / fall
		if p <= 0 || p >= 1 {
			continue
		}
		x := round((mod(k*k*37+k*91, 600)+20+18*sin(t*3+k))/pixel) * pixel
		y := round((-20+350*p)/pixel) * pixel
		w, h := float32(10), float32(16)
		if int(t*4+k)%3 == 0 { // it turns while it falls
			w = 6
		}
		c := func(c rl.Color) rl.Color { return with(c, 5*(1-p)) }
		box(x-w/2-pixel, y-pixel, w+2*pixel, h+2*pixel, c(edge))
		box(x-w/2, y, w, h, c(paper))
		box(x-pixel/2, y+pixel, pixel, pixel, c(edge))
		box(x-w/2+pixel, y+8, w-2*pixel, pixel, c(line))
		box(x-w/2+pixel, y+12, w-2*pixel, pixel, c(line))
	}
}
