package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rules of core/mail.go: the way to the next curve, the two ends of
// the string, and the wind behind whoever is in haste.

const (
	sleeperH  = 26  // of one piece of the track
	trackFoot = 288 // its lower end

	endsY = 296 // of the two bars
	endW  = 74
)

var (
	kraft    = rl.Color{R: 228, G: 212, B: 168, A: 255}
	kraftDim = rl.Color{R: 164, G: 140, B: 100, A: 255}
	emptied  = rl.Color{R: 74, G: 58, B: 78, A: 255}
	dimmed   = rl.Color{R: 144, G: 136, B: 160, A: 255}
	hurried  = rl.Color{R: 255, G: 224, B: 122, A: 255}
)

// track is the way to the curve, seen from above, from the lowest piece to the bent one:
// what is behind him is dark, the piece he is on shines.
func (h *hud) track(r *core.Rails) {
	if r.At < 0 && !r.Fell { // he has not moved yet
		return
	}
	glows := func(i int) bool { return i == r.At }
	for _, rim := range [...]bool{true, false} {
		for i := range core.Sleepers {
			c := piece{tie: rl.Color{R: 124, G: 106, B: 128, A: 255}, rail: rl.Color{R: 176, G: 184, B: 208, A: 255}}
			switch {
			case i < r.At:
				c = piece{tie: rl.Color{R: 60, G: 52, B: 80, A: 255}, rail: rl.Color{R: 92, G: 100, B: 128, A: 255}}
			case glows(i):
				c = piece{tie: amber, rail: rl.White}
			}
			if rim {
				c = piece{tie: ink, rail: ink, grow: pixel}
				if glows(i) {
					glow := float32(0.5)
					if r.Curves() { // now
						glow = 0.6 + 0.4*pulse(3)
					}
					h.shine(tokenX, trackFoot-sleeperH*(float32(i)+0.5), 90, 70, with(hurried, glow))
				}
			}
			c.draw(trackFoot-sleeperH*float32(i), i == core.Sleepers-1)
		}
	}
}

// piece is how one piece of the track is painted. grow makes room for the rim.
type piece struct {
	tie, rail rl.Color
	grow      float32
}

// draw paints it from its lower edge on. A bent one turns away towards the heroes.
func (p piece) draw(foot float32, bent bool) {
	const wide, rows = 30, (sleeperH - 6) / pixel // some room is left to the next one
	for row := range rows {
		up := float32(row * pixel)
		x := float32(tokenX)
		if bent {
			x -= 2 * round(28*(up/sleeperH)*(up/sleeperH)/2)
		}
		y := foot - up - pixel
		if row%5 == 1 || row%5 == 2 {
			box(x-wide/2-4-p.grow, y-p.grow, wide+8+2*p.grow, pixel+2*p.grow, p.tie)
		}
		for _, side := range [...]float32{-wide / 2, wide/2 - 4} {
			box(x+side-p.grow, y-p.grow, 4+2*p.grow, pixel+2*p.grow, p.rail)
		}
	}
}

// What an end looks like: a tuft, a knot, or nothing but a slack bit of string.
var (
	tuft = [...]string{"w w w w ", " w w w w", "  wwww  ", "  wwww  ", "   ww   ", "   ww   ", "   w    "}
	knot = [...]string{"   ww   ", "  wwww  ", " wwwwww ", "ww ww ww", " wwwwww ", "ww ww ww", " wwwwww ", "  wwww  "}
	lies = [...]string{"", "", "", " www", "w   w  w", "     ww"}
)

// twoEnds are the HP of the string: a bar for each end and a string between them. The one
// that swings is the one a hit goes to, so it is bright, larger and has a frame.
func (h *hud) twoEnds(f *core.Fighter) {
	e := f.Ends
	for x := float32(-22); x < 22; x += 2 {
		y := endsY + 2*round(3*sin((x+22)/44*rl.Pi))
		box(foeX+x, y-2, 2, 8, ink)
		c := kraft
		if mod(x+44, 12) < 4 {
			c = kraftDim
		}
		box(foeX+x, y, 2, 4, c)
	}
	box(foeX-8, endsY, 16, 16, ink)
	box(foeX-6, endsY+2, 12, 12, kraft)
	box(foeX-6, endsY+6, 12, 2, kraftDim)
	box(foeX-1, endsY+2, 2, 12, kraftDim)

	whole := [...]int{f.MaxHP - f.MaxHP/2, f.MaxHP / 2}
	for i, hp := range e.HP {
		on := f.Bar.Move != nil && i == e.Active
		x, y, high := foeX+float32(118*i-96), float32(endsY), float32(6)
		full, c := rl.Color{R: 76, G: 124, B: 100, A: 255}, dimmed
		if on {
			y, high = y-6, 10
			full, c = rl.Color{R: 156, G: 240, B: 164, A: 255}, rl.White
			box(x-6, y-6, endW+12, high+12, ink)
			box(x-4, y-4, endW+8, high+8, rl.White)
		}
		box(x-2, y-2, endW+4, high+4, ink)
		box(x, y, endW, high, emptied)
		w := 2 * round(endW/2*float32(hp)/float32(whole[i]))
		if hp > 0 {
			w = max(w, 2)
		}
		box(x, y, w, high, full)
		sign := tuft[:]
		switch {
		case hp == 0:
			sign = lies[:]
		case i == 1:
			sign = knot[:]
		}
		sketch(sign, x+endW/2-8, y+high+8, c)
	}
}

// sketch draws a picture of letters in one color, with a dark rim.
func sketch(rows []string, x, y float32, c rl.Color) {
	for _, l := range [...]struct {
		grow float32
		c    rl.Color
	}{{pixel, ink}, {0, c}} {
		for j, row := range rows {
			for i, dot := range row {
				if dot == 'w' {
					box(x+float32(i)*pixel-l.grow, y+float32(j)*pixel-l.grow, pixel+2*l.grow, pixel+2*l.grow, l.c)
				}
			}
		}
	}
}

// mailForm names what the string looks like once one of its ends lies there.
func mailForm(e *core.Ends) string {
	switch {
	case e.HP[1] == 0:
		return "_quick"
	case e.HP[0] == 0:
		return "_slow"
	}
	return ""
}

// mailPose names what the two bosses of the post do that others do not.
func mailPose(e *core.Enemy) string {
	switch r := e.Rails; {
	case e.Ends != nil:
		if e.Bar.Move == nil {
			return ""
		}
		return [...]string{"quick", "slow"}[e.Ends.Active]
	case r.Off():
		return "off"
	case r.Curves():
		return "curve"
	case r.Sparks():
		return "brake"
	case r.At > 0 && e.Bar.Move == nil:
		return "fast"
	}
	return ""
}

// drawHaste draws the wind behind whoever is in haste: strokes that stay in their rows, and
// only their length changes. They point away from the foe, so they also tell haste from slow.
func (s *scene) drawHaste(a *actor, f *core.Fighter) {
	if f.Has(core.Haste) == 0 || !f.Alive() {
		return
	}
	back := a.home + a.x - (a.ring+52)*a.dir
	for i, row := range [...]struct{ in, y, long float32 }{{8, 26, 30}, {0, 52, 42}, {6, 78, 26}, {14, 104, 34}} {
		long := 2 * round(row.long*(0.7+0.3*sin(float32(s.now.Seconds())*5+float32(i)*1.9))/2)
		x, y := back+row.in*a.dir, groundY-row.y
		for k := float32(0); k < long; k += pixel {
			box(x-(k+1)*a.dir-1, y, pixel, 4, with(hurried, 0.9*(1-k/long)))
		}
	}
}
