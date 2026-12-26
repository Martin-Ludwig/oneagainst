package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// This file shows the rule of King Ant, see core/picnic.go: what he holds over his head is
// what comes down on him.

// liftedAt is the share of the move after which the first load is up.
const liftedAt = 0.1

// loadPoses are the names of his pictures, by core.Load.
var loadPoses = [...]string{core.Biscuit: "biscuit", core.JamJar: "jar", core.Basket: "basket"}

// carries reports whether a pose repeats while he stands there with a load.
func carries(pose string) bool {
	for _, p := range loadPoses {
		if p == pose {
			return true
		}
	}
	return false
}

func liftPose(e *core.Enemy) string {
	load, fell := e.Carries()
	switch {
	case load == core.NoLoad:
		return ""
	case fell:
		return "under_" + loadPoses[load]
	case e.Bar.Progress() < liftedAt:
		return "raise"
	}
	return loadPoses[load]
}

// lifted shows how far the lift is. Two marks say where he takes the next load, and the
// three loads stand above, those he has not reached yet in grey.
func (h *hud) lifted(e *core.Enemy, load core.Load, fell, shaky bool) {
	share := e.Bar.Progress()
	if fell {
		share = e.Lost.Progress
	}
	h.around(share, amber, shaky || fell)
	d := dial{x: tokenX, y: tokenY, r: tokenR + 3.5}
	for i := 1; i < len(loadPoses); i++ {
		at := float32(i) / float32(len(loadPoses))
		x, y := d.at(at, d.r)
		c := ivory
		if share >= at {
			c = rl.White
		}
		diamond(x, y, 8, ink)
		diamond(x, y, 5, c)
	}
	sink := float32(0)
	if fell {
		sink = 6
	}
	drawLoad(load, tokenX, tokenY+sink, 2, 1)
	for i := range loadPoses {
		l := core.Load(i)
		if l == load && !fell && pulse(3) > 0.5 {
			box(tokenX+float32(i-1)*30-14, tokenY-tokenR-39, 28, 28, with(amber, 0.45))
		}
		drawLoad(l, tokenX+float32(i-1)*30, tokenY-tokenR-25, 1, map[bool]float32{true: 1, false: 0.35}[l <= load])
	}
}

// drawLoad paints a load in the middle of x, y, 20 to 24 pixels wide at size 1.
func drawLoad(l core.Load, x, y, z, alpha float32) {
	part := func(dx, dy, wide, high float32, c rl.Color) { box(x+dx*z, y+dy*z, wide*z, high*z, with(c, alpha)) }
	switch l {
	case core.Biscuit:
		crust, dough := rl.Color{R: 150, G: 92, B: 52, A: 255}, rl.Color{R: 240, G: 200, B: 112, A: 255}
		for i, half := range [...]float32{4, 7, 9, 9, 7, 4} { // rows of a disc
			part(-half-1, float32(i-3)*3-1, 2*half+2, 5, ink)
		}
		for i, half := range [...]float32{4, 7, 9, 9, 7, 4} {
			part(-half, float32(i-3)*3, 2*half, 3, dough)
		}
		for _, p := range [...]rl.Vector2{{X: -4, Y: -4}, {X: 2, Y: -5}, {X: -1, Y: 0}, {X: 5, Y: 0}, {X: -5, Y: 3}, {X: 2, Y: 4}} {
			part(p.X, p.Y, 2, 2, crust)
		}
	case core.JamJar:
		part(-8, -11, 16, 22, ink)
		part(-7, -10, 14, 4, rl.Color{R: 196, G: 232, B: 214, A: 255})
		part(-7, -5, 14, 15, rl.Color{R: 124, G: 72, B: 164, A: 255})
		part(-4, -2, 8, 8, cream)
		part(-1, 0, 3, 3, rl.Color{R: 90, G: 44, B: 120, A: 255})
	case core.Basket:
		wood, shade := rl.Color{R: 214, G: 158, B: 92, A: 255}, rl.Color{R: 150, G: 96, B: 56, A: 255}
		part(-8, -12, 16, 3, wood) // the handle
		part(-9, -10, 3, 9, wood)
		part(6, -10, 3, 9, wood)
		part(-12, -3, 24, 14, ink)
		part(-11, -2, 22, 4, wood)
		for i := range 5 {
			part(-10+float32(i)*4, 3, 3, 3, wood)
			part(-8+float32(i)*4, 6, 3, 4, shade)
		}
		part(-4, -3, 9, 6, cream) // the cloth
	}
}
