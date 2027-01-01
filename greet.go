package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// How the two heroes greet each other before a run, and what one does when the other
// one helped. The rules say when, see core/shake.go and core/gesture.go.

const (
	fistsMeet  = 140 * time.Millisecond // since the greeting began
	fistsPart  = 440 * time.Millisecond
	fistsAgain = 240 * time.Millisecond // since they met first, for those who do it twice
	aside      = 15                     // how much further they stand apart to meet behind their backs
)

// stand draws one of the two. dir is 1 for one who looks to the right.
func (s *scene) stand(fig *figure, f frame, x, y, dir float32) {
	drawAround(s.shadow, x-4, y+1, 120, 26, 0, white(0.75))
	drawShadow(fig.base, f, x, y, dir, 0.46)
	drawFacing(fig.base, f, x, y, dir, rl.White)
	s.light(func() {
		drawFacing(fig.light, f.dim(), x, y, dir, rl.Fade(keyLight, 0.22))
		if s.flash > 0.02 {
			drawFacing(fig.light, f.dim(), x, y, dir, rl.Fade(s.flashOf, s.flash*0.6))
		}
	})
}

// drawGreeting lets their fists meet, and then each of them touches the red cloth.
func (s *scene) drawGreeting(g core.Shake) {
	if g.Twice && g.Age >= fistsAgain {
		g.Age -= fistsAgain
	}
	if g.Alone {
		s.drawLonely(g)
		return
	}
	him, her, apiece := "fist", "fist", float32(0)
	left, right := float32(1), float32(-1) // where she looks, and he
	if g.Averse {
		him, her, apiece, left, right = "past", "past", aside, -1, 1
	}
	from, until := time.Duration(0), 2*fistsMeet
	if g.Age >= fistsPart {
		him, her, from, until = "cloth", "cloth", fistsPart, fistsPart+200*time.Millisecond
		if g.Arm {
			her = "arm"
		}
	}
	share := float32(g.Age-from) / float32(until-from)
	s.stand(s.pair.her, at(s.pair.her.anim(her), share), heroX-besides-apiece, groundY-6, left)
	s.stand(s.pair.him, at(s.pair.him.anim(him), share), heroX+apiece, groundY, right)

	if g.Age < fistsPart {
		s.spark(g.Age - fistsMeet)
		if g.Button && g.Age >= fistsMeet {
			drawButton(heroX-41, groundY-58)
		}
	} else if fade := g.Age - fistsPart; g.Button && fade < fistsPart { // it goes with her
		k := float32(fade) / float32(fistsPart)
		drawButton(heroX-41-round(k*30), groundY-58+round(k*10))
	}
}

// spark is the light between two fists, after the time since they met.
func (s *scene) spark(since time.Duration) {
	if age := float32(since.Seconds()); age >= 0 {
		k := max(1-age/0.28, 0)
		s.light(func() {
			drawAround(s.glow, heroX-41, groundY-58, 90*k, 90*k, 0, rl.Color{R: 255, G: 190, B: 100, A: 255})
			drawAround(s.star, heroX-41, groundY-58, 58*k, 58*k, age*160, rl.White)
		})
	}
}

// drawRest shows both on the ground, back to back.
func (s *scene) drawRest() {
	her, him := s.pair.her.anim("sit"), s.pair.him.anim("sit")
	s.stand(s.pair.her, loop(her, s.now, 260*time.Millisecond), heroX-98, groundY-2, -1)
	s.stand(s.pair.him, loop(him, s.now+300*time.Millisecond, 260*time.Millisecond), heroX+2, groundY, 1)
}

// gestureOf is what the one behind does.
func (s *scene) gestureOf(hers bool) (string, bool) {
	switch m := s.moment; {
	case !m.Shown():
	case m.Gesture == core.Thanks && !hers:
		return "cloth", true
	case m.Gesture == core.Praise && hers:
		return "thumb", true
	}
	return "", false
}

// breathe lets a small cloud leave his mouth.
func (s *scene) breathe() {
	x := s.hero.home + s.hero.x
	if s.pair.ahead {
		at, _ := s.mateAt()
		x = at.X
	}
	for i := range 7 {
		s.add(particle{x: x + 34 + float32(i)*3, y: groundY - 100 - float32(i%3)*4, vx: 26 + 9*float32(i), vy: -6 - 3*float32(i%4),
			life: 0.6 + 0.07*float32(i), size: 14 + 3*float32(i%3), color: rl.Color{R: 150, G: 160, B: 180, A: 255}, glows: true})
	}
}

// drawButton is the small gold button that he leaves in her hand, for as long as the fists touch.
func drawButton(x, y float32) {
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, 9, ink)
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, 7, gold)
	rl.DrawCircleV(rl.Vector2{X: x, Y: y}, 4, amber)
	box(x-3, y-1, 2, 2, ink)
	box(x+1, y-1, 2, 2, ink)
}
