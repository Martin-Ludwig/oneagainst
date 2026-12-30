package core

// Input is what the player did in one frame, independent of the device.
// Every platform fills in only what it has: keys and gamepad use the
// booleans, touch screens use Tap.
type Input struct {
	Up, Down, Left, Right bool // move the selection
	Confirm, Back         bool
	Pause                 bool   // stops a fight and goes on with it
	Key                   Key    // the button of a skill or of a menu item
	Tap                   *Point // position on the 640x480 screen, nil if not tapped

	Held  Pad    // the d-pad as long as it is down
	Touch *Point // where the first finger is, maybe beside the screen, nil while none is down
}

// Pad is the state of a d-pad.
type Pad struct {
	Up, Down, Left, Right bool
}

// moved reports whether the player moved the selection.
func (in Input) moved() bool {
	return in.Up || in.Down || in.Left || in.Right
}

// pressed reports whether the player pressed anything that is not the d-pad.
func (in Input) pressed() bool {
	return in.Confirm || in.Back || in.Key != NoKey || in.Tap != nil
}

// Key is one of the buttons besides the d-pad and B. In a fight each of them is a skill and A
// the clock, in a menu it is written on the item it triggers, and A confirms (Input.Confirm).
type Key int

const (
	NoKey Key = iota
	KeyL
	KeyX
	KeyY
	KeyR
	KeyA      // only in a fight
	KeySelect // the same
	KeyUp     // and the same: the d-pad, for At Once
)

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
