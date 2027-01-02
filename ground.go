package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// The debuffs of a fighter lie on the ground where it stands. They stay there when a foe falls,
// and the next one steps into them, see passOn in core/status.go.

// puddleOrder is how they lie on each other, the lowest first.
var puddleOrder = [...]core.Status{core.Blind, core.Cracked, core.Slow, core.Poison, core.Bleed, core.Weak, core.Hex, core.Burn}

// puddleRow is where each of them is in the picture, see ROWS in art/puddles.py.
var puddleRow = map[core.Status]float32{
	core.Poison: 0, core.Burn: 1, core.Bleed: 2, core.Slow: 3, core.Weak: 4, core.Cracked: 5, core.Blind: 6, core.Hex: 7,
}

const (
	puddleW, puddleH = 192, 52
	puddleMiddle     = 30 // from the upper edge
)

// drawPuddles draws what lies below a fighter. It spreads from the middle and fades away.
func (s *scene) drawPuddles(a *actor, f *core.Fighter, side int) {
	x, dt := round(a.home), min(rl.GetFrameTime(), 0.1)
	if side == 1 && s.leaves {
		x = foeX
	}
	if s.still {
		dt = 0
	}
	for i, st := range puddleOrder {
		share, there := &s.onGround[side][i], f.Has(st) > 0
		if there {
			*share = min(*share+4*dt, 1)
		} else {
			*share = max(*share-3*dt, 0)
		}
		if *share == 0 {
			continue
		}
		w, alpha := float32(puddleW), *share
		if there {
			w, alpha = 2*round(puddleW/2*smooth(*share)), 1
		}
		left := (puddleW - w) / 2
		rl.DrawTexturePro(s.puddles, rl.Rectangle{X: left, Y: puddleRow[st] * puddleH, Width: w, Height: puddleH},
			rl.Rectangle{X: x - w/2, Y: groundY - 5 - puddleMiddle, Width: w, Height: puddleH}, rl.Vector2{}, 0, white(alpha))
	}
}
