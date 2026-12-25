package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// Whoever has the animation "leap" is never beaten: instead of falling it jumps
// off the roof before the last hit and leaves a note behind.

const (
	leapCrouch = 260 * time.Millisecond
	leapFlight = 900 * time.Millisecond
	noteX      = foeX + 20 // where the note lies
)

func (a *actor) leaps() bool { return a.fig.anims["leap"] != nil }

// leap is where the jump has led to and its picture: over the gap in the
// balustrade and down behind it.
func (a *actor) leap() (away, up float32, f frame) {
	anim := a.fig.anim("leap")
	t := float32(a.dead-leapCrouch) / float32(leapFlight)
	if t < 0 {
		return 0, 0, anim[0]
	}
	t = min(t, 1)
	return 118 * t, 290*t - 330*t*t, anim[1+int(t*8)%(len(anim)-1)]
}

// drawNote paints what Another left behind. It is the brightest thing on the
// ground, because it is what this fight was for.
func (s *scene) drawNote() {
	fall := smooth(float32(s.foe.dead-leapCrouch) / float32(500*time.Millisecond))
	if fall == 0 {
		return
	}
	t := float32(s.now.Seconds())
	x, y := round(noteX+14*(1-fall)*sin(t*7)), round(groundY-2-96*(1-fall))
	s.light(func() {
		drawAround(s.glow, x, y-10, 120, 80, 0, rl.Fade(rl.Color{R: 255, G: 240, B: 192, A: 255}, fall*(0.55+0.1*sin(t*2))))
	})
	paper, line, edge := rl.Color{R: 255, G: 250, B: 236, A: 255}, rl.Color{R: 96, G: 80, B: 120, A: 255}, rl.Color{R: 30, G: 20, B: 44, A: 255}
	const rows, w = 12, 24 // it lies on the ground, so it leans away
	for i := -1; i <= rows; i++ {
		lean := float32((rows-i)/3) * pixel
		at := y - float32(rows-i)*pixel
		box(x-w/2+lean-pixel, at, w+2*pixel, pixel, edge)
		if i < 0 || i == rows {
			continue
		}
		box(x-w/2+lean, at, w, pixel, paper)
		if i%3 == 1 && i > 1 { // tidy writing
			box(x-w/2+lean+4, at, w-8-float32(i%4), pixel, line)
		}
	}
}
