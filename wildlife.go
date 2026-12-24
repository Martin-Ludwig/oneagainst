package main

import rl "github.com/gen2brain/raylib-go/raylib"

// This file moves what is painted into the layers of a scenery: water that
// falls far away, and eyes that watch the fight from the dark.

// drawFall lets light run down a waterfall, and a cloud breathe at its foot.
func (s *scene) drawFall(sky rl.Color) {
	f := s.here.fall
	if f.Height == 0 {
		return
	}
	t, x := float32(s.now.Seconds()), f.X-s.sway
	const streaks = 9
	for i := range streaks {
		n := float32(i)
		q := t*(0.42+0.05*float32(i%3)) + n*0.618
		q -= float32(int(q))
		side := n/(streaks-1) - 0.5
		w := f.Width * (0.8 + 0.4*q) // it widens on its way down
		drawAround(s.glow, x+side*w, f.Y+f.Height*q, 7+4*float32(i%2), 46, 0, rl.Fade(sky, 0.6*sin(q*3.14)*(1-q*q)))
	}
	drawAround(s.glow, x, f.Y+f.Height, 150+16*sin(t*0.8), 54+6*sin(t*1.1), 0, rl.Fade(sky, 0.26+0.06*sin(t*0.6)))
}

// drawEyes shows who else is there. More of them come the closer the boss is,
// and none of them blinks while a big move is charging.
func (s *scene) drawEyes(progress float32) {
	t := float32(s.now.Seconds())
	calm, wild := rl.Color{R: 255, G: 214, B: 92, A: 255}, rl.Color{R: 255, G: 84, B: 56, A: 255}
	c := rl.ColorLerp(calm, wild, max(progress*2-1, 0))
	seen := 3 + progress*float32(len(s.here.eyes)-3)
	for i, at := range s.here.eyes {
		if float32(i) >= seen {
			break
		}
		n := float32(i)
		life := t/(5.5+0.7*float32(i%4)) + n*0.37 // comes, blinks twice and is gone
		life -= float32(int(life))
		wide := min(life*24, (0.78-life)*24, abs(life-0.3)*60-0.4, abs(life-0.55)*60-0.4, 1)
		wide = max(wide, min(s.hush*3-n*0.2, 1.4))
		if wide <= 0.2 {
			continue
		}
		w := float32(8 + 2*((i+1)%2)) // some are closer
		h := max(round(w*0.4*wide)*2, 2)
		x, y := round((at.X-s.sway*0.6)/2)*2, at.Y+round(sin(t*0.5+n))*2
		look := w/2 + 1 // towards the fight
		if at.X > screenWidth/2 {
			look = w/2 - 3
		}
		for _, side := range [...]float32{-1, 1} {
			left := x + side*(w/2+3) - w/2
			rl.DrawRectangleRec(rl.Rectangle{X: left, Y: y - max(h-4, 2)/2, Width: w, Height: max(h-4, 2)}, c)
			rl.DrawRectangleRec(rl.Rectangle{X: left + 2, Y: y - h/2, Width: w - 4, Height: h}, c)
			rl.DrawRectangleRec(rl.Rectangle{X: left + look, Y: y - h/2, Width: 2, Height: h}, ink)
		}
	}
}
