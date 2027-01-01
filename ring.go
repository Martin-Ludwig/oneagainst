package main

import (
	"time"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// In the last fight of the fourth world the whole world stands around the ring, and the
// foe has a stamp as large as a wardrobe. See art/bigstamp.py.

// gladly lets the people jump when an objection is heard, and when the case is won.
func (s *scene) gladly(r *core.Run) {
	s.cheer = max(s.cheer-rl.GetFrameTime(), 0)
	if s.here.cheers == 0 {
		return
	}
	if r.Outcome == core.Won || r.Stamps != nil && r.Stamps.Objected > 0 {
		s.cheer = 1
	}
}

// stampStays is how long the stamp stands where it came down.
const stampStays = 260 * time.Millisecond

// approved shows the shadow of the stamp while it is loading and how it comes down.
func (s *scene) approved(foe *core.Fighter) {
	if !s.invited() {
		return
	}
	const x, foot = heroX, groundY + 4
	high := float32(0) // above the ground
	switch last := foe.Last; {
	case foe.LoadsBig():
		q := foe.Bar.Progress()
		drawAround(s.shadow, x, foot-4, 60+150*q, 16+34*q, 0, white(0.35+0.6*q))
		if q < 0.55 {
			return
		}
		high = 330 - 200*smooth((q-0.55)/0.45)
	case last.Move != nil && last.Move.Big && last.Age < 2*stampStays && !last.Missed:
		if last.Age > stampStays {
			high = 330 * smooth(float32(last.Age-stampStays)/float32(stampStays))
		}
	default:
		return
	}
	stampMap(s.crowd, rl.Rectangle{Width: float32(s.crowd.Width) / mapFine, Height: float32(s.crowd.Height) / mapFine}, x, round(foot-high-float32(s.crowd.Height)), false, rl.White)
}
