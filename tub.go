package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// In the last fight of Low Tide the buckets of the town stand between the two, and
// every big move that lands fills one. See art/buckets.py.

const (
	bucketCell = 20
	bucketWide = 30  // from one to the next
	bucketFoot = 282 // of those behind, the others stand a bit closer
)

// buckets shows how many are full. The one that was filled last hops.
func (s *scene) buckets(r *core.Run) {
	if !s.invited() {
		return
	}
	full := r.Buckets()
	if full > s.filled {
		s.hop = 1
	}
	s.filled, s.hop = full, max(s.hop-3*rl.GetFrameTime(), 0)
	for i := range core.TubBuckets {
		src := rl.Rectangle{Width: bucketCell, Height: bucketCell}
		row, column := i/(core.TubBuckets/2), i%(core.TubBuckets/2)
		x, foot := 320+(float32(column)-1.75+0.5*float32(row))*bucketWide, float32(bucketFoot+18*row)
		y := foot
		if i < full {
			src.X = bucketCell
			if i == full-1 {
				y -= 12 * sin(s.hop*3.14)
			}
		}
		drawAround(s.shadow, x, foot-2, 34, 12, 0, white(0.6))
		stampMap(s.crowd, src, x, round(y-bucketCell), false, rl.White)
	}
}
