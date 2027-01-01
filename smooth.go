package main

import "image/color"

// Maps are painted half as large as they are shown. This file doubles them once while they
// are loaded and smooths the stairs at every slanted edge on the way, after the rules of the
// xBR filter by Hyllian: it looks in which direction the edge goes and fills the corner of
// a pixel with the color beyond it. Whatever moves on the map goes the same way, so that
// everything on it has pixels of one size.

// mapFine is how many pixels of a loaded map lie in one pixel of the unit in which
// mapart.go counts.
const mapFine = 2

// mapWide is how wide that unit makes a map. A picture that is wider was painted fine already.
const mapWide = 320

// mapCanvas is a map as it is drawn, see mapFine.
func mapCanvas(c canvas) canvas {
	strip := func(c canvas) canvas { // what moves on the map, it lies between the two parts
		p := newCanvas(c.w, mapOpen-mapLand)
		p.put(c, 0, mapLand, c.w, p.h, 0, 0)
		return p.smoothed()
	}
	if c.w > mapWide {
		if c.h > mapOpen*mapFine {
			c.put(strip(c.halved()), 0, 0, c.w, (mapOpen-mapLand)*mapFine, 0, mapLand*mapFine)
		}
		return c
	}
	part := func(top int) canvas {
		p := newCanvas(c.w, mapLand)
		p.put(c, 0, top, c.w, mapLand, 0, 0)
		return p
	}
	shut, open := part(0), part(mapOpen)
	way := newCanvas(c.w, mapLand) // with the pale road
	for i, p := range open.pix {
		if way.pix[i] = shut.pix[i]; p.A > 0 {
			way.pix[i] = p
		}
	}
	out := c.doubled()
	moving := strip(c)
	out.put(moving, 0, 0, out.w, moving.h, 0, mapLand*mapFine)
	smooth, paved := shut.smoothed(), way.smoothed()
	out.put(smooth, 0, 0, out.w, smooth.h, 0, 0)
	for i, p := range paved.pix { // only what differs lies above the road that is shut
		if p == smooth.pix[i] {
			p = color.RGBA{}
		}
		out.pix[mapOpen*mapFine*out.w+i] = p
	}
	return out
}

// doubled makes four pixels of every one.
func (c canvas) doubled() canvas {
	out := newCanvas(2*c.w, 2*c.h)
	for i := range out.pix {
		x, y := i%out.w, i/out.w
		out.pix[i] = c.pix[y/2*c.w+x/2]
	}
	return out
}

// halved takes one of every four pixels.
func (c canvas) halved() canvas {
	out := newCanvas(c.w/2, c.h/2)
	for i := range out.pix {
		out.pix[i] = c.pix[i/out.w*2*c.w+i%out.w*2]
	}
	return out
}

// smoothed is doubled without the stairs.
func (c canvas) smoothed() canvas {
	out := c.doubled()
	tones := make([][3]int32, len(c.pix)) // light and color, as an eye tells them apart
	for i, p := range c.pix {
		r, g, b := int32(p.R), int32(p.G), int32(p.B)
		tones[i] = [3]int32{(77*r + 150*g + 29*b) >> 8, (-43*r - 85*g + 128*b) >> 8, (128*r - 107*g - 21*b) >> 8}
	}
	at := func(x, y int) int { return min(max(y, 0), c.h-1)*c.w + min(max(x, 0), c.w-1) }
	apart := func(a, b int) int32 {
		if a == b {
			return 0
		}
		s, t := &tones[a], &tones[b]
		return max(s[0]-t[0], t[0]-s[0]) + max(s[1]-t[1], t[1]-s[1]) + max(s[2]-t[2], t[2]-s[2]) +
			max(int32(c.pix[a].A)-int32(c.pix[b].A), int32(c.pix[b].A)-int32(c.pix[a].A))
	}
	const alike = 40 // colors closer than this count as the same
	for y := range c.h {
		for x := range c.w {
			e := y*c.w + x
			for _, turn := range [...][4]int{{1, 0, 0, 1}, {0, 1, -1, 0}, {-1, 0, 0, -1}, {0, -1, 1, 0}} { // for each corner: which way is right, and down
				near := func(right, down int) int {
					return at(x+right*turn[0]+down*turn[2], y+right*turn[1]+down*turn[3])
				}
				f, h := near(1, 0), near(0, 1)
				if c.pix[e] == c.pix[f] || c.pix[e] == c.pix[h] {
					continue
				}
				b, d, cc, g, i := near(0, -1), near(-1, 0), near(1, -1), near(-1, 1), near(1, 1)
				f4, h5, i4, i5 := near(2, 0), near(0, 2), near(2, 1), near(1, 2)
				along := apart(e, cc) + apart(e, g) + apart(i, h5) + apart(i, f4) + 4*apart(h, f)
				across := apart(h, d) + apart(h, i5) + apart(f, i4) + apart(f, b) + 4*apart(e, i)
				if along >= across {
					continue
				}
				if !(apart(f, b) >= alike && apart(h, d) >= alike || apart(e, i) < alike && apart(f, i4) >= alike && apart(h, i5) >= alike ||
					apart(e, g) < alike || apart(e, cc) < alike) {
					continue
				}
				beyond := c.pix[h]
				if apart(e, f) <= apart(e, h) {
					beyond = c.pix[f]
				}
				// The corner itself, and how much of the two beside it a flat or a steep edge takes.
				corner, lower, upper := 128, 0, 0
				fg, hc := apart(f, g), apart(h, cc)
				flat, steep := 2*fg <= hc && c.pix[e] != c.pix[g] && c.pix[d] != c.pix[g], fg >= 2*hc && c.pix[e] != c.pix[cc] && c.pix[b] != c.pix[cc]
				switch {
				case flat && steep:
					corner, lower, upper = 224, 64, 64
				case flat:
					corner, lower = 192, 64
				case steep:
					corner, upper = 192, 64
				}
				paint := func(right, down, share int) { // of the four new pixels the one at right, down: 1 or -1
					if share > 0 {
						px, py := 2*x+(1+right*turn[0]+down*turn[2])/2, 2*y+(1+right*turn[1]+down*turn[3])/2
						p := &out.pix[py*out.w+px]
						*p = blended(*p, beyond, share)
					}
				}
				paint(1, 1, corner)
				paint(-1, 1, lower)
				paint(1, -1, upper)
			}
		}
	}
	return out
}

// blended takes share of 256 parts from b.
func blended(a, b color.RGBA, share int) color.RGBA {
	mix := func(a, b uint8) uint8 { return uint8((int(a)*(256-share) + int(b)*share) >> 8) }
	switch { // a hole has no color
	case a.A == 0:
		return color.RGBA{b.R, b.G, b.B, mix(a.A, b.A)}
	case b.A == 0:
		return color.RGBA{a.R, a.G, a.B, mix(a.A, b.A)}
	}
	return color.RGBA{mix(a.R, b.R), mix(a.G, b.G), mix(a.B, b.B), mix(a.A, b.A)}
}
