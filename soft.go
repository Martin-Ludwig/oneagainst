package main

import (
	"image/color"
	"math"
	"slices"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file changes pictures once while they are loaded: what is far away in a fight gets
// a little out of focus, so that the fighters stand out, and maps in large pixels are
// smoothed (smooth.go). Then it costs nothing while the game draws, and a new area has it
// by itself.

const (
	unsharp = 2.1  // how far a pixel of the horizon spreads, in sprite pixels
	sharpAt = 0.58 // whatever stands as near as this is in focus
	bleed   = 10   // room around a soft thing
)

// canvas is a picture that Go can work with, row by row.
type canvas struct {
	w, h int
	pix  []color.RGBA
}

func newCanvas(w, h int) canvas { return canvas{w, h, make([]color.RGBA, w*h)} }

// canvasOf reads a PNG file.
func canvasOf(data []byte) canvas {
	img := rl.LoadImageFromMemory(".png", data, int32(len(data)))
	defer rl.UnloadImage(img)
	pix := rl.LoadImageColors(img)
	defer rl.UnloadImageColors(pix)
	return canvas{int(img.Width), int(img.Height), slices.Clone(pix)}
}

// texture hands the picture to the device.
func (c canvas) texture(filter rl.TextureFilterMode) rl.Texture2D {
	img := rl.GenImageColor(c.w, c.h, rl.Blank)
	defer rl.UnloadImage(img)
	t := rl.LoadTextureFromImage(img)
	rl.UpdateTexture(t, c.pix)
	rl.SetTextureFilter(t, filter)
	rl.SetTextureWrap(t, rl.WrapClamp)
	return t
}

// put copies the part of src that begins at x, y and is w by h large to dx, dy.
func (c canvas) put(src canvas, x, y, w, h, dx, dy int) {
	for row := range h {
		copy(c.pix[(dy+row)*c.w+dx:][:w], src.pix[(y+row)*src.w+x:][:w])
	}
}

// blurred is the picture out of focus. Colors count by how opaque they are, so nothing dark
// comes in from the empty parts.
func (c canvas) blurred(sigma float64) canvas {
	reach := int(math.Ceil(sigma * 2.5))
	weights, sum := make([]float32, 2*reach+1), float32(0)
	for i := range weights {
		d := float64(i-reach) / sigma
		weights[i] = float32(math.Exp(-d * d / 2))
		sum += weights[i]
	}
	from, to := make([][4]float32, len(c.pix)), make([][4]float32, len(c.pix))
	for i, p := range c.pix {
		a := float32(p.A) / 255
		from[i] = [4]float32{float32(p.R) * a, float32(p.G) * a, float32(p.B) * a, float32(p.A)}
	}
	pass := func(n, lines, step, next int) { // along every line of n pixels
		for l := range lines {
			for i := range n {
				var v [4]float32
				for j, w := range weights {
					p := &from[l*next+min(max(i+j-reach, 0), n-1)*step]
					for k := range v {
						v[k] += p[k] * w
					}
				}
				for k := range v {
					v[k] /= sum
				}
				to[l*next+i*step] = v
			}
		}
		from, to = to, from
	}
	pass(c.w, c.h, 1, c.w)
	pass(c.h, c.w, c.w, 1)
	out := newCanvas(c.w, c.h)
	for i, v := range from {
		if v[3] < 0.5 {
			continue
		}
		part := func(v, a float32) uint8 { return uint8(min(v*255/a+0.5, 255)) }
		out.pix[i] = color.RGBA{part(v[0], v[3]), part(v[1], v[3]), part(v[2], v[3]), uint8(v[3] + 0.5)}
	}
	return out
}

// loadSoft loads a sky or whatever else lies behind the whole place.
func loadSoft(name string) rl.Texture2D {
	return canvasOf(picture(name)).blurred(unsharp * 1.1).texture(rl.FilterBilinear)
}

// softened are the things that stand far away, out of focus, with a sheet of their own.
// stands go from back to front.
func softened(sheet canvas, stands []stand) (canvas, []stand) {
	n := 0
	for n < len(stands) && stands[n].k < sharpAt {
		n++
	}
	soft, wide := slices.Clone(stands[:n]), sheet.w+2*bleed
	x, y, row := 0, 0, 0
	for i := range soft { // side by side, in as many rows as it takes
		o := &soft[i]
		w, h := int(o.w)+2*bleed, int(o.h)+2*bleed
		if x+w > wide {
			x, y, row = 0, y+row, 0
		}
		o.u, o.v, x, row = float32(x), float32(y), x+w, max(row, h)
	}
	out := newCanvas(wide, max(y+row, 1))
	for i := range soft {
		o, from := &soft[i], stands[i]
		w, h := int(o.w), int(o.h)
		thing := newCanvas(w+2*bleed, h+2*bleed)
		thing.put(sheet, int(from.u), int(from.v), w, h, bleed, bleed)
		thing = thing.blurred(unsharp * 2 * (1.3 - float64(o.k))) // the sky has pixels twice as large
		out.put(thing, 0, 0, thing.w, thing.h, int(o.u), int(o.v))
		o.w, o.h, o.left, o.top = o.w+2*bleed, o.h+2*bleed, o.left-bleed, o.top-bleed
	}
	return out, soft
}
