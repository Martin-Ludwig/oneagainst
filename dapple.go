package main

import rl "github.com/gen2brain/raylib-go/raylib"

// This file lets the light of a scenery fall on the fighters, too: gaps between
// leaves, or the bars of a window. The pattern belongs to the place and not to
// the figure, so whoever jumps passes through light and shade. It needs no
// shader: the figure is drawn as a grid whose corners have their own color.

// dapple is the light that falls on whoever stands in a scenery.
type dapple struct {
	shade rl.Color // what is left of the light in the shade
	sun   rl.Color // what is added where it falls through
	size  float32  // of a patch; 0 for none
	wind  float32  // how fast the pattern moves
	bars  bool     // the straight bars of a window instead of leaves
}

// light is how much light falls on a point, from 0 to 1.
func (d *dapple) light(x, y, t float32) float32 {
	x, y, t = x/d.size, y/d.size, t*d.wind
	if d.bars {
		return smooth(abs(sin(x*1.1+y*0.7+t))*2.6 - 0.35)
	}
	sum := sin(x*2.1+y*0.9+t) + sin(y*2.4-x*0.8+t*0.7) + sin((x+y)*1.3-t*0.5+2)
	return smooth(0.65 + sum*0.6) // more light than shade, a dark face says nothing
}

// drawLit draws f like drawFrame, but colors every corner of a grid.
func drawLit(t rl.Texture2D, f frame, x, y float32, color func(x, y float32) rl.Color) {
	const cell = 5 // sprite pixels
	x, y = float32(int(x))+f.Left*pixel, float32(int(y))+f.Top*pixel
	src := f.source()
	corner := func(i, j float32) {
		c := color(x+i*pixel, y+j*pixel)
		rl.Color4ub(c.R, c.G, c.B, c.A)
		rl.TexCoord2f((src.X+i)/float32(t.Width), (src.Y+j)/float32(t.Height))
		rl.Vertex2f(x+i*pixel, y+j*pixel)
	}
	rl.SetTexture(t.ID)
	rl.Begin(rl.Quads)
	for j := float32(0); j < f.H; j += cell {
		for i := float32(0); i < f.W; i += cell {
			right, bottom := min(i+cell, f.W), min(j+cell, f.H)
			corner(i, j)
			corner(i, bottom)
			corner(right, bottom)
			corner(right, j)
		}
	}
	rl.End()
	rl.SetTexture(0)
}

// drawBody draws a figure in the light of the place, which goes out while a big
// move is charging.
func (s *scene) drawBody(fig *figure, f frame, x, y float32, tint rl.Color) {
	d, t := &s.here.dapple, float32(s.now.Seconds())
	if d.size == 0 {
		drawFrame(fig.base, f, x, y, tint)
		return
	}
	calm := 1 - s.hush
	drawLit(fig.base, f, x, y, func(x, y float32) rl.Color {
		c := times(tint, rl.ColorLerp(rl.White, d.shade, (1-d.light(x, y, t))*calm))
		c.A = tint.A
		return c
	})
	s.light(func() {
		drawLit(fig.light, f, x, y, func(x, y float32) rl.Color {
			return rl.Fade(d.sun, 0.36*d.light(x, y, t)*calm*float32(tint.A)/255)
		})
	})
}
