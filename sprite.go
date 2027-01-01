package main

import (
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// pixel is how many screen pixels one sprite pixel takes.
const pixel = 2

// frame is one picture of a figure in its atlas. It counts in sprite pixels, also where the
// texture has several of its own for each of them.
type frame struct {
	X, Y, W, H             float32
	Left, Top              float32 // from the point between the feet
	HiltX, HiltY           float32 // where the weapon begins
	TipX, TipY, OffX, OffY float32 // where it ends, and the other hand
	Fine                   float32 // pixels of the texture in one sprite pixel, 0 for one
}

func (f frame) source() rl.Rectangle {
	return f.piece(0, 0, f.W, f.H)
}

// piece is a part of the frame in its texture.
func (f frame) piece(left, top, w, h float32) rl.Rectangle {
	k := max(f.Fine, 1)
	return rl.Rectangle{X: (f.X + left) * k, Y: (f.Y + top) * k, Width: w * k, Height: h * k}
}

// dim is the same frame in the light twin, which is soft and never painted finer.
func (f frame) dim() frame {
	f.Fine = 1
	return f
}

// figure is a set of animations with its two textures: the painted sprite and
// its light twin, which holds what a light from the front would add.
type figure struct {
	base, light rl.Texture2D
	anims       map[string][]frame
}

// loadTexture loads a picture that is there, see have.
func loadTexture(name string, filter rl.TextureFilterMode) rl.Texture2D {
	data := picture(name)
	if data == nil {
		panic("no picture " + name) // only a typo gets here
	}
	return textureOf(data, filter)
}

// textureOf makes a texture from a PNG file.
func textureOf(data []byte, filter rl.TextureFilterMode) rl.Texture2D {
	img := rl.LoadImageFromMemory(".png", data, int32(len(data)))
	defer rl.UnloadImage(img)
	t := rl.LoadTextureFromImage(img)
	rl.SetTextureFilter(t, filter)
	rl.SetTextureWrap(t, rl.WrapClamp)
	return t
}

func loadFigure(name string) *figure {
	filter := filterOf(name)
	return &figure{
		base:  loadTexture(name, filter),
		light: loadTexture(name+"_light", filter),
		anims: atlas[name],
	}
}

// filterOf is how a figure is enlarged: one that is painted fine has a pixel for each of the
// screen, and is only smoothed where it appears smaller than that.
func filterOf(name string) rl.TextureFilterMode {
	for _, a := range atlas[name] {
		if a[0].Fine > 1 {
			return rl.FilterBilinear
		}
	}
	return rl.FilterPoint
}

func (f *figure) unload() {
	rl.UnloadTexture(f.base)
	rl.UnloadTexture(f.light)
}

// standIns names a similar animation for those that a figure does not have.
var standIns = map[string]string{
	"stab": "slash", "kick": "slash", "draw": "wind",
	"summon": "gather", "gather": "raise", "raise": "wind",
	"erupt": "cast", "cast": "final", "final": "slash",
	"call": "gather", "come": "cast",
	"nap": "idle", "loaf": "cast",
}

func (f *figure) anim(name string) []frame {
	for f.anims[name] == nil {
		if name == "" { // nothing is similar, and it must not search forever
			return f.anims["idle"]
		}
		name = standIns[name]
	}
	return f.anims[name]
}

// at picks the frame of an animation at the given share from 0 to 1.
func at(a []frame, share float32) frame {
	return a[min(max(int(share*float32(len(a))), 0), len(a)-1)]
}

// loop picks the frame of an animation that repeats.
func loop(a []frame, now, step time.Duration) frame {
	return a[int(now/step)%len(a)]
}

// drawFrame draws f with the feet at x, y. Positions snap to whole pixels.
func drawFrame(t rl.Texture2D, f frame, x, y float32, tint rl.Color) {
	drawFacing(t, f, x, y, 1, tint)
}

// facing returns the part of the atlas and its left edge for a figure that looks to
// the right, which is how all of them are painted, or with dir -1 to the left.
func (f frame) facing(dir float32) (src rl.Rectangle, left float32) {
	src = f.source()
	if dir < 0 {
		src.Width = -src.Width
		return src, -f.Left - f.W
	}
	return src, f.Left
}

// drawFacing draws f as drawFrame does, turned around if dir is -1.
func drawFacing(t rl.Texture2D, f frame, x, y, dir float32, tint rl.Color) {
	drawSized(t, f, x, y, dir, pixel, tint)
}

// drawCell draws a part of a sheet that has two pixels for each of a sprite. src counts sprite pixels.
func drawCell(t rl.Texture2D, src, dst rl.Rectangle, origin rl.Vector2, angle float32, tint rl.Color) {
	src = rl.Rectangle{X: src.X * pixel, Y: src.Y * pixel, Width: src.Width * pixel, Height: src.Height * pixel}
	rl.DrawTexturePro(t, src, dst, origin, angle, tint)
}

// drawSized draws every pixel of f so many pixels large.
func drawSized(t rl.Texture2D, f frame, x, y, dir, size float32, tint rl.Color) {
	x, y = float32(int(x)), float32(int(y))
	src, left := f.facing(dir)
	rl.DrawTexturePro(t, src, rl.Rectangle{
		X: x + left*size, Y: y + f.Top*size, Width: f.W * size, Height: f.H * size,
	}, rl.Vector2{}, 0, tint)
}

// drawQuad draws a part of a texture between any four corners: top left,
// bottom left, bottom right, top right.
func drawQuad(t rl.Texture2D, src rl.Rectangle, corners [4]rl.Vector2, tint rl.Color) {
	w, h := float32(t.Width), float32(t.Height)
	u0, v0, u1, v1 := src.X/w, src.Y/h, (src.X+src.Width)/w, (src.Y+src.Height)/h
	uv := [4]rl.Vector2{{X: u0, Y: v0}, {X: u0, Y: v1}, {X: u1, Y: v1}, {X: u1, Y: v0}}
	rl.SetTexture(t.ID)
	rl.Begin(rl.Quads)
	rl.Color4ub(tint.R, tint.G, tint.B, tint.A)
	for i, c := range corners {
		rl.TexCoord2f(uv[i].X, uv[i].Y)
		rl.Vertex2f(c.X, c.Y)
	}
	rl.End()
	rl.SetTexture(0)
}

// drawShadow lets the sun behind the figure throw its outline on the ground.
func drawShadow(t rl.Texture2D, f frame, x, y, dir, alpha float32) {
	src, side := f.facing(dir)
	if dir < 0 { // the corners count from the other edge
		src.X -= src.Width
	}
	corner := func(left, top float32) rl.Vector2 {
		up := -top * pixel
		return rl.Vector2{X: x + left*pixel - up*0.62, Y: y + up*0.24}
	}
	drawQuad(t, src, [4]rl.Vector2{
		corner(side, f.Top), corner(side, f.Top+f.H), corner(side+f.W, f.Top+f.H), corner(side+f.W, f.Top),
	}, rl.Fade(rl.Color{R: 6, G: 18, B: 34, A: 255}, alpha))
}

func whole(t rl.Texture2D) rl.Rectangle {
	return rl.Rectangle{Width: float32(t.Width), Height: float32(t.Height)}
}

// drawAround draws all of t centered on x, y.
func drawAround(t rl.Texture2D, x, y, w, h, angle float32, tint rl.Color) {
	rl.DrawTexturePro(t, whole(t), rl.Rectangle{X: x, Y: y, Width: w, Height: h},
		rl.Vector2{X: w / 2, Y: h / 2}, angle, tint)
}
