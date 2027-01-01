package main

import rl "github.com/gen2brain/raylib-go/raylib"

// This file draws a scenery whose things stand at their own distance. The
// distance is given by the scale it leads to: 1 on the line of the fight, 0 on
// the horizon. All pictures are painted for their distance, so the game only
// has to move them: that takes no shader and no 3D model.

// stand is something that stands on the ground.
type stand struct {
	u, v, w, h float32 // its picture in the sheet
	left, top  float32 // from its foot, in pixels of the screen like all of them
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
// between is painted where the far things end and the near ones begin, embers
// is the light of what glows in the ground.
func (s *scene) drawDepth(l *layers, place *scenery, sky, land, embers rl.Color, between func()) {
	mid, ground, stands, hazy, soft := l.mid, l.ground, place.stands, l.hazy, l.soft
	if l.lowMid.ID > 0 && s.pull.Lies() { // all the grass points to where it goes
		mid, ground, stands, hazy, soft = l.lowMid, l.lowGround, place.low, l.lowHazy, l.lowSoft
	}
	const skyTop = -30 // where the picture begins on the screen
	far := l.far
	if s.freed && l.home.ID > 0 {
		far = l.home
	}
	if step := min((s.fight-1)/fightsNearer, len(l.closer)); step > 0 && l.closer[step-1].ID > 0 {
		far = l.closer[step-1]
	}
	if other, ok := l.fars[s.far]; ok {
		far = other
	}
	if s.voting && l.votes.ID > 0 {
		far = l.votes
	}
	x, y, size := s.project(-margin, 0)
	above := rl.Rectangle{X: x, Y: y + (skyTop-horizonY)*size, Width: (screenWidth + 2*margin) * size, Height: float32(l.far.Height) * pixel * size}
	rl.DrawTexturePro(far, whole(far), above, rl.Vector2{}, 0, sky)
	both := l.blue.ID > 0 && s.slosh != nil
	if both {
		s.drawBlue(l, above, sky)
	}

	if l.cloud.ID > 0 && !s.boss {
		s.drawCloud(l.cloud, sky)
	}
	if place.fall.Height > 0 {
		s.light(func() { s.drawFall(place.fall, sky) })
	}
	if s.drifted && l.rough.ID > 0 {
		s.drawGround(l.rough, land)
	} else if s.again && l.twice.ID > 0 {
		s.drawGround(l.twice, land)
	} else {
		s.drawGround(ground, land)
	}
	if l.lava.ID > 0 && s.pace.less == 0 {
		s.light(func() { s.drawGround(l.lava, embers) })
	}

	if both {
		s.drawSurf(land)
	}
	const near = 0.45
	n := 0
	for n < len(soft) && stands[n].k < near {
		n++
	}
	closer := func(tint rl.Color) {
		s.drawStands(hazy, soft[n:], tint)
		s.drawStands(mid, stands[len(soft):], tint)
	}
	s.drawStands(hazy, soft[:n], land)
	between()
	closer(land)
	if s.flash > 0.05 { // a hit lights up what stands close to it
		s.light(func() { closer(rl.Fade(s.flashOf, s.flash*0.4)) })
	}
}

// drawGround draws a picture of the ground in strips, because perspective is
// not linear.
func (s *scene) drawGround(t rl.Texture2D, tint rl.Color) {
	const top, height = 216, 270 // on the screen
	const rim = 40               // more of it for a room that leans
	edge := func(row float32) (left, right rl.Vector2) {
		k := (row + top - horizonY) / (groundY - horizonY)
		a, y, _ := s.project(-margin, k)
		b, _, _ := s.project(screenWidth+margin, k)
		return rl.Vector2{X: a, Y: y}, rl.Vector2{X: b, Y: y}
	}
	rows := [...]float32{0, 6, 12, 20, 30, 42, 56, 74, 94, 120, 160, 210, height}
	fine := float32(t.Height) / height
	for i := range len(rows) - 1 {
		a, b := edge(rows[i])
		c, d := edge(rows[i+1])
		drawQuad(t, rl.Rectangle{Y: rows[i] * fine, Width: float32(t.Width), Height: (rows[i+1] - rows[i]) * fine}, [4]rl.Vector2{a, c, d, b}, tint)
	}
	if s.tilt != 0 {
		a, b := edge(height)
		c, d := edge(height + rim)
		drawQuad(t, rl.Rectangle{Y: height * fine, Width: float32(t.Width), Height: -rim * fine}, [4]rl.Vector2{a, c, d, b}, tint)
	}
}

func (s *scene) drawStands(sheet rl.Texture2D, stands []stand, tint rl.Color) {
	t := float32(s.now.Seconds())
	for i, o := range stands {
		x, _, size := s.project(o.x, o.k)
		_, y, _ := s.project(o.x, o.foot)
		tall := o.h
		if o.k < sharpAt { // out of focus, with room around it
			tall -= 2 * bleed
		}
		if s.cheer > 0 && s.here.cheers > 0 && tall < 96 {
			y -= max(sin(t*15+float32(i)*1.9), 0) * 22 * o.k * min(s.cheer*2, 1)
		}
		left, top := round(x+o.left*size), round(y+o.top*size)
		w, h := o.w*size, o.h*size
		bend := float32(0)
		if o.sways {
			bend = round((sin(t*1.1+o.x*0.02)*2.4 + s.flash*7*sin(t*30)) * o.k * (1 - s.hush))
		}
		drawQuad(sheet, rl.Rectangle{X: o.u, Y: o.v, Width: o.w, Height: o.h}, [4]rl.Vector2{
			{X: left + bend, Y: top}, {X: left, Y: top + h}, {X: left + w, Y: top + h}, {X: left + w + bend, Y: top},
		}, tint)
	}
}
