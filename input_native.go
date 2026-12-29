//go:build !js

package main

import (
	"slices"

	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// Desktop and RG 35: keyboard and gamepad, plus the mouse as a stand-in for touch.

const (
	canQuit = true
	hasKeys = true

	pauseKey = "Start" // written on the button, on a keyboard it is P
)

const gamepad = 0 // first connected gamepad

// binding lists every key and gamepad button that triggers one action.
type binding struct {
	keys    []int32
	buttons []int32
}

var (
	bindUp      = binding{keys: []int32{rl.KeyUp}, buttons: []int32{rl.GamepadButtonLeftFaceUp}}
	bindDown    = binding{keys: []int32{rl.KeyDown}, buttons: []int32{rl.GamepadButtonLeftFaceDown}}
	bindLeft    = binding{keys: []int32{rl.KeyLeft}, buttons: []int32{rl.GamepadButtonLeftFaceLeft}}
	bindRight   = binding{keys: []int32{rl.KeyRight}, buttons: []int32{rl.GamepadButtonLeftFaceRight}}
	bindConfirm = binding{
		keys:    []int32{rl.KeyEnter, rl.KeySpace, rl.KeyA},
		buttons: []int32{rl.GamepadButtonRightFaceDown},
	}
	bindBack = binding{
		keys:    []int32{rl.KeyEscape, rl.KeyBackspace, rl.KeyB},
		buttons: []int32{rl.GamepadButtonRightFaceRight},
	}
	bindPause = binding{keys: []int32{rl.KeyP}, buttons: []int32{rl.GamepadButtonMiddleRight}}
	// Skills have their own buttons, selecting them first takes too long in a
	// fight. On a keyboard the letters work too, because the screen shows them.
	bindKeys = [...]binding{
		core.KeyL: {keys: []int32{rl.KeyOne, rl.KeyL}, buttons: []int32{rl.GamepadButtonLeftTrigger1}},
		core.KeyX: {keys: []int32{rl.KeyTwo, rl.KeyX}, buttons: []int32{rl.GamepadButtonRightFaceLeft}},
		core.KeyY: {keys: []int32{rl.KeyThree, rl.KeyY}, buttons: []int32{rl.GamepadButtonRightFaceUp}},
		core.KeyR: {keys: []int32{rl.KeyFour, rl.KeyR}, buttons: []int32{rl.GamepadButtonRightTrigger1}},

		core.KeySelect: {keys: []int32{rl.KeyFive, rl.KeyS}, buttons: []int32{rl.GamepadButtonMiddleLeft}},
	}
)

func (b binding) pressed() bool {
	for _, k := range b.keys {
		if rl.IsKeyPressed(k) {
			return true
		}
	}
	if rl.IsGamepadAvailable(gamepad) {
		for _, btn := range b.buttons {
			if rl.IsGamepadButtonPressed(gamepad, btn) {
				return true
			}
		}
	}
	return false
}

// down reports whether one of them is held.
func (b binding) down() bool {
	return slices.ContainsFunc(b.keys, rl.IsKeyDown) || rl.IsGamepadAvailable(gamepad) &&
		slices.ContainsFunc(b.buttons, func(button int32) bool { return rl.IsGamepadButtonDown(gamepad, button) })
}

// newInputReader returns a function that reads the input of the current frame.
func newInputReader() func() core.Input {
	return func() core.Input {
		in := core.Input{
			Up:      bindUp.pressed(),
			Down:    bindDown.pressed(),
			Left:    bindLeft.pressed(),
			Right:   bindRight.pressed(),
			Confirm: bindConfirm.pressed(),
			Back:    bindBack.pressed(),
			Pause:   bindPause.pressed(),
			Held:    core.Pad{Up: bindUp.down(), Down: bindDown.down(), Left: bindLeft.down(), Right: bindRight.down()},
		}
		for key, b := range bindKeys {
			if b.pressed() {
				in.Key = core.Key(key)
			}
		}
		if rl.IsMouseButtonDown(rl.MouseButtonLeft) {
			in.Touch = &core.Point{X: rl.GetMouseX(), Y: rl.GetMouseY()}
		}
		if rl.IsMouseButtonPressed(rl.MouseButtonLeft) {
			in.Tap = &core.Point{X: rl.GetMouseX(), Y: rl.GetMouseY()}
		}
		return in
	}
}
