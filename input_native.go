//go:build !js

package main

import (
	"oneagainst/core"

	rl "github.com/gen2brain/raylib-go/raylib"
)

// Desktop and RG 35: keyboard and gamepad, plus the mouse as a stand-in for touch.

const canQuit = true

const gamepad = 0 // first connected gamepad

// binding lists every key and gamepad button that triggers one action.
type binding struct {
	keys    []int32
	buttons []int32
}

var (
	bindPrev = binding{
		keys:    []int32{rl.KeyUp, rl.KeyLeft, rl.KeyW, rl.KeyA},
		buttons: []int32{rl.GamepadButtonLeftFaceUp, rl.GamepadButtonLeftFaceLeft},
	}
	bindNext = binding{
		keys:    []int32{rl.KeyDown, rl.KeyRight, rl.KeyS, rl.KeyD},
		buttons: []int32{rl.GamepadButtonLeftFaceDown, rl.GamepadButtonLeftFaceRight},
	}
	bindConfirm = binding{
		keys:    []int32{rl.KeyEnter, rl.KeySpace},
		buttons: []int32{rl.GamepadButtonRightFaceDown},
	}
	bindBack = binding{
		keys:    []int32{rl.KeyEscape, rl.KeyBackspace},
		buttons: []int32{rl.GamepadButtonRightFaceRight},
	}
	// Skills have their own buttons, selecting them first takes too long in a fight.
	bindSkills = [...]binding{
		{keys: []int32{rl.KeyOne}, buttons: []int32{rl.GamepadButtonLeftTrigger1}},
		{keys: []int32{rl.KeyTwo}, buttons: []int32{rl.GamepadButtonRightFaceLeft}},
		{keys: []int32{rl.KeyThree}, buttons: []int32{rl.GamepadButtonRightFaceUp}},
		{keys: []int32{rl.KeyFour}, buttons: []int32{rl.GamepadButtonRightTrigger1}},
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

// newInputReader returns a function that reads the input of the current frame.
func newInputReader() func() core.Input {
	return func() core.Input {
		in := core.Input{
			Prev:    bindPrev.pressed(),
			Next:    bindNext.pressed(),
			Confirm: bindConfirm.pressed(),
			Back:    bindBack.pressed(),
		}
		for i, b := range bindSkills {
			if b.pressed() {
				in.Skill = i + 1
			}
		}
		if rl.IsMouseButtonPressed(rl.MouseButtonLeft) {
			in.Tap = &core.Point{X: rl.GetMouseX(), Y: rl.GetMouseY()}
		}
		return in
	}
}
