package main

import rl "github.com/gen2brain/raylib-go/raylib"

// This file draws a scenery whose things stand at their own distance. The
// distance is given by the scale it leads to: 1 on the line of the fight, 0 on
// the horizon. All pictures are painted for their distance, so the game only
// has to move them: that takes no shader and no 3D model.

// stand is something that stands on the ground.
type stand struct {
	u, v, w, h float32 // its picture in the sheet
	left, top  float32 // from its foot, in sprite pixels
	x          float32 // on the screen while the camera rests
	k          float32 // its scale; parts of one thing differ a little, which makes it round
	foot       float32 // the scale where the thing touches the ground
	sways      bool    // in the wind
}

// project tells where a point of the ground is seen that rests at x with the
// scale k, and how much larger everything there is than it was painted. The
// line of the fight never moves. The zoom of the camera, which is drawn on top
// of this, is taken back the more the further away something is: so the camera
// seems to go closer instead of enlarging a picture.
func (s *scene) project(x, k float32) (px, py, size float32) {
	size = (1 + s.push*k) / (1 + s.push)
	q := k * size
	return 320 + (x-320)*size + s.sway*(q-1), groundY - (groundY-horizonY+s.rise)*(1-q), size
}

// drawDepth paints sky, ground and all that stands on it, from back to front.
// between is painted where the far things end and the near ones begin.
func (s *scene) drawDepth(l *layers, place *scenery, sky, land rl.Color, between func()) {
	const skyTop, groundTop = -30, 216 // where the pictures begin on the screen
	x, y, size := s.project(-margin, 0)
	rl.DrawTexturePro(l.far, whole(l.far), rl.Rectangle{
		X: x, Y: y + (skyTop-horizonY)*size, Width: (screenWidth + 2*margin) * size, Height: float32(l.far.Height) * pixel * size,
	}, rl.Vector2{}, 0, sky)

	// The ground in strips, because perspective is not linear.
	edge := func(row float32) (left, right rl.Vector2) {
		k := (row + groundTop - horizonY) / (groundY - horizonY)
		a, y, _ := s.project(-margin, k)
		b, _, _ := s.project(screenWidth+margin, k)
		return rl.Vector2{X: a, Y: y}, rl.Vector2{X: b, Y: y}
	}
	rows := [...]float32{0, 6, 12, 20, 30, 42, 56, 74, 94, 120, 160, 210, float32(l.ground.Height)}
	for i := range len(rows) - 1 {
		a, b := edge(rows[i])
		c, d := edge(rows[i+1])
		drawQuad(l.ground, rl.Rectangle{Y: rows[i], Width: float32(l.ground.Width), Height: rows[i+1] - rows[i]}, [4]rl.Vector2{a, c, d, b}, land)
	}

	const near = 0.45
	n := 0
	for n < len(place.stands) && place.stands[n].k < near {
		n++
	}
	s.drawStands(l.mid, place.stands[:n], land)
	between()
	s.drawStands(l.mid, place.stands[n:], land)
	if s.flash > 0.05 { // a hit lights up what stands close to it
		s.light(func() { s.drawStands(l.mid, place.stands[n:], rl.Fade(s.flashOf, s.flash*0.4)) })
	}
}

func (s *scene) drawStands(sheet rl.Texture2D, stands []stand, tint rl.Color) {
	t := float32(s.now.Seconds())
	for _, o := range stands {
		x, _, size := s.project(o.x, o.k)
		_, y, _ := s.project(o.x, o.foot)
		p := pixel * size
		left, top := round(x+o.left*p), round(y+o.top*p)
		w, h := o.w*p, o.h*p
		bend := float32(0)
		if o.sways {
			bend = round((sin(t*1.1+o.x*0.02)*2.4 + s.flash*7*sin(t*30)) * o.k * (1 - s.hush))
		}
		drawQuad(sheet, rl.Rectangle{X: o.u, Y: o.v, Width: o.w, Height: o.h}, [4]rl.Vector2{
			{X: left + bend, Y: top}, {X: left, Y: top + h}, {X: left + w, Y: top + h}, {X: left + w + bend, Y: top},
		}, tint)
	}
}
