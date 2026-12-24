package core

// Input is what the player did in one frame, independent of the device.
// Every platform fills in only what it has: keys and gamepad use the
// booleans, touch screens use Tap.
type Input struct {
	Prev, Next    bool
	Confirm, Back bool
	Skill         int    // skill pressed directly, counted from 1, 0 for none
	Tap           *Point // position on the 640x480 screen, nil if not tapped
}

// Point is a position on the screen.
type Point struct {
	X, Y int32
}

// Rect is an area on the screen.
type Rect struct {
	X, Y, W, H int32
}

// Contains reports whether p lies inside r.
func (r Rect) Contains(p Point) bool {
	return p.X >= r.X && p.X < r.X+r.W && p.Y >= r.Y && p.Y < r.Y+r.H
}
