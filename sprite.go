package main

import (
	"embed"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"
)

//go:embed assets
var assets embed.FS

// pixel is how many screen pixels one sprite pixel takes.
const pixel = 2

// frame is one picture of a figure in its atlas.
type frame struct {
	X, Y, W, H             float32
	Left, Top              float32 // from the point between the feet
	HiltX, HiltY           float32 // where the weapon begins
	TipX, TipY, OffX, OffY float32 // where it ends, and the other hand
}

func (f frame) source() rl.Rectangle {
	return rl.Rectangle{X: f.X, Y: f.Y, Width: f.W, Height: f.H}
}

// figure is a set of animations with its two textures: the painted sprite and
// its light twin, which holds what a light from the front would add.
type figure struct {
	base, light rl.Texture2D
	anims       map[string][]frame
}

func loadTexture(name string, filter rl.TextureFilterMode) rl.Texture2D {
	data, err := assets.ReadFile("assets/" + name + ".png")
	if err != nil {
		panic(err) // embedded, so only a typo gets here
	}
	img := rl.LoadImageFromMemory(".png", data, int32(len(data)))
	defer rl.UnloadImage(img)
	t := rl.LoadTextureFromImage(img)
	rl.SetTextureFilter(t, filter)
	rl.SetTextureWrap(t, rl.WrapClamp)
	return t
}

func loadFigure(name string) *figure {
	return &figure{
		base:  loadTexture(name, rl.FilterPoint),
		light: loadTexture(name+"_light", rl.FilterPoint),
		anims: atlas[name],
	}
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
}

func (f *figure) anim(name string) []frame {
	for f.anims[name] == nil {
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
	x, y = float32(int(x)), float32(int(y))
	rl.DrawTexturePro(t, f.source(), rl.Rectangle{
		X: x + f.Left*pixel, Y: y + f.Top*pixel, Width: f.W * pixel, Height: f.H * pixel,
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
func drawShadow(t rl.Texture2D, f frame, x, y, alpha float32) {
	corner := func(left, top float32) rl.Vector2 {
		up := -top * pixel
		return rl.Vector2{X: x + left*pixel - up*0.62, Y: y + up*0.24}
	}
	drawQuad(t, f.source(), [4]rl.Vector2{
		corner(f.Left, f.Top), corner(f.Left, f.Top+f.H), corner(f.Left+f.W, f.Top+f.H), corner(f.Left+f.W, f.Top),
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
