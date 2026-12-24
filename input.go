package main

import rl "github.com/gen2brain/raylib-go/raylib"

// Action is something the player wants to do, independent of the device.
type Action int

const (
	ActionUp Action = iota
	ActionDown
	ActionConfirm
	ActionBack
)

// binding lists every key and gamepad button that triggers one action.
type binding struct {
	keys    []int32
	buttons []int32
}

var bindings = map[Action]binding{
	ActionUp:      {keys: []int32{rl.KeyUp, rl.KeyW}, buttons: []int32{rl.GamepadButtonLeftFaceUp}},
	ActionDown:    {keys: []int32{rl.KeyDown, rl.KeyS}, buttons: []int32{rl.GamepadButtonLeftFaceDown}},
	ActionConfirm: {keys: []int32{rl.KeyEnter, rl.KeySpace}, buttons: []int32{rl.GamepadButtonRightFaceDown}},
	ActionBack:    {keys: []int32{rl.KeyEscape, rl.KeyBackspace}, buttons: []int32{rl.GamepadButtonRightFaceRight}},
}

const gamepad = 0 // first connected gamepad

// Pressed reports whether the action was triggered this frame.
func Pressed(a Action) bool {
	b := bindings[a]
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
