package main

import (
	"math"
	"time"

	rl "github.com/gen2brain/raylib-go/raylib"

	"oneagainst/core"
)

// How the knot of core/knot.go looks, in every act that ties the two together: one piece of
// cloth from his neck to her shoulder, and above the clock the string that counts.

var (
	knotRed      = rl.Color{R: 216, G: 60, B: 64, A: 255}
	knotRedLight = rl.Color{R: 255, G: 140, B: 96, A: 255}
	knotRedDark  = rl.Color{R: 124, G: 28, B: 52, A: 255}
)

const (
	knotX, knotY = 320, 322 // on the floor between the two, above the clock
	knotJumps    = 600 * time.Millisecond
)

func init() {
	show(func(k *core.Knot, r *core.Run) display {
		return display{draw: func(h *hud, view *scene) {
			if !k.Tied {
				return
			}
			if r.Hero.Alive() && !r.Greeting().On() && !covered(r) && !view.away {
				bond(view)
			}
			h.knot(k)
		}}
	})
}

// covered reports whether something lies on the two, which the cloth must not cross.
func covered(r *core.Run) bool {
	for _, t := range r.Enemy.Tricks {
		switch t := t.(type) {
		case *core.Snow:
			if t.Buried > 0 {
				return true
			}
		case *core.Rescuer:
			if t.Protects > 0 {
				return true
			}
		}
	}
	return false
}

// cord draws a line of cloth through the points, on even pixels.
func cord(wide float32, ways ...[]rl.Vector2) {
	for _, layer := range [...]struct {
		size float32
		c    rl.Color
	}{{wide + 4, ink}, {wide, knotRed}, {2, knotRedLight}} {
		for _, way := range ways {
			for i := 1; i < len(way); i++ {
				a, b := way[i-1], way[i]
				steps := int(max(abs(b.X-a.X), abs(b.Y-a.Y))/2) + 1
				for n := range steps + 1 {
					q := float32(n) / float32(steps)
					x, y := a.X+(b.X-a.X)*q, a.Y+(b.Y-a.Y)*q
					box(2*round((x-layer.size/2)/2), 2*round((y-layer.size/2)/2), layer.size, layer.size, layer.c)
				}
			}
		}
	}
}

func loopAt(x, y, w, h float32) []rl.Vector2 {
	way := make([]rl.Vector2, 17)
	for i := range way {
		a := float32(i) / 16 * 2 * math.Pi
		way[i] = rl.Vector2{X: x + w*sin(a), Y: y - h*cos(a)}
	}
	return way
}

// bond hangs between the two, whatever they are doing.
func bond(view *scene) {
	tau, riva := pairAt(view)
	a, b := rl.Vector2{X: tau.X - 15, Y: tau.Y - 80}, rl.Vector2{X: riva.X - 8, Y: riva.Y - 74}
	low := rl.Vector2{X: (a.X + b.X) / 2, Y: (a.Y+b.Y)/2 + 22}
	sag := make([]rl.Vector2, 13)
	for i := range sag {
		t := float32(i) / 12
		sag[i] = rl.Vector2{X: (1-t)*(1-t)*a.X + 2*t*(1-t)*low.X + t*t*b.X, Y: (1-t)*(1-t)*a.Y + 2*t*(1-t)*(2*low.Y-(a.Y+b.Y)/2) + t*t*b.Y}
	}
	ways := [][]rl.Vector2{sag}
	for i := range 3 {
		ways = append(ways, loopAt(low.X+float32(10*(i-1)), low.Y+4, 4, 6))
	}
	cord(4, ways...)
}

// knot is one loop for every change, a dot where the next one will be, and pulled tight
// when the next strong skill is for both.
func (h *hud) knot(k *core.Knot) {
	const x, y = knotX, knotY
	if k.Jumped < knotJumps { // they have struck together
		q := 1 - float32(k.Jumped)/float32(knotJumps)
		h.shine(x, y, 220, 90, with(gold, q))
	}
	if !k.Tight() {
		string := make([]rl.Vector2, 25)
		for i := range string {
			string[i] = rl.Vector2{X: x - 56 + 112*float32(i)/24, Y: y + 6 + 2*sin(float32(i)*0.8)}
		}
		ways := [][]rl.Vector2{string}
		gap := float32(68) / float32(max(k.Needs()-1, 1))
		for i := range k.Turns {
			ways = append(ways, loopAt(x-34+gap*float32(i), y-4, 8, 10))
		}
		cord(6, ways...)
		for i := k.Turns; i < k.Needs(); i++ {
			at := x - 34 + gap*float32(i)
			box(at-4, y+2, 8, 8, ink)
			box(at-2, y+4, 4, 4, knotRedDark)
		}
		return
	}
	h.shine(x, y, 90, 60, with(gold, 0.2+0.3*pulse(2)))
	cord(6, []rl.Vector2{{X: x - 58, Y: y - 2}, {X: x - 18, Y: y + 2}}, []rl.Vector2{{X: x + 58, Y: y - 2}, {X: x + 18, Y: y + 2}})
	center := rl.Vector2{X: x, Y: y}
	rl.DrawEllipse(x, y, 20, 16, ink)
	rl.DrawEllipse(x, y, 17, 13, knotRed)
	for i := range 3 {
		at := float32(i-1) * 10
		rl.DrawLineEx(rl.Vector2{X: center.X + at - 6, Y: y - 6}, rl.Vector2{X: center.X + at + 6, Y: y + 6}, 2, knotRedDark)
	}
	box(x-10, y-8, 8, 4, knotRedLight)
	for i := range 6 { // short rays to both sides
		a := [...]float32{-0.45, 0, 0.45, math.Pi - 0.45, math.Pi, math.Pi + 0.45}[i]
		from := rl.Vector2{X: x + 24*cos(a), Y: y + 20*sin(a)}
		to := rl.Vector2{X: x + 33*cos(a), Y: y + 28*sin(a)}
		rl.DrawLineEx(from, to, 3, gold)
	}
}
