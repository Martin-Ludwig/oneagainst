package main

import (
	"strings"
	"syscall/js"

	"oneagainst/core"
)

// Browser: touch, and on a computer the keys that stand for the buttons of the
// handheld. The file name suffix _js builds it for the web alone.

const (
	canQuit = false
	hasKeys = false // until one is pressed

	pauseKey = "P" // written on the button
)

// keys are the inputs by the name the browser has for a key.
var keys = map[string]core.Input{
	"ArrowUp": {Up: true}, "ArrowDown": {Down: true}, "ArrowLeft": {Left: true}, "ArrowRight": {Right: true},
	"Enter": {Confirm: true}, " ": {Confirm: true}, "a": {Confirm: true},
	"Escape": {Back: true}, "Backspace": {Back: true}, "b": {Back: true},
	"p": {Pause: true},
	"1": {Key: core.KeyL}, "2": {Key: core.KeyX}, "3": {Key: core.KeyY}, "4": {Key: core.KeyR},
	"l": {Key: core.KeyL}, "x": {Key: core.KeyX}, "y": {Key: core.KeyY}, "r": {Key: core.KeyR},
}

// newInputReader returns a function that reads the input of the current frame.
// It listens to the browser directly, so that a short tap between two frames
// is not lost.
func newInputReader() func() core.Input {
	var waiting []core.Input

	document := js.Global().Get("document")
	canvas := document.Call("getElementById", "canvas")
	document.Call("addEventListener", "pointerdown", js.FuncOf(func(_ js.Value, args []js.Value) any {
		e := args[0]
		rect := canvas.Call("getBoundingClientRect") // the canvas is scaled by CSS
		x := (e.Get("clientX").Float() - rect.Get("left").Float()) * screenWidth / rect.Get("width").Float()
		y := (e.Get("clientY").Float() - rect.Get("top").Float()) * screenHeight / rect.Get("height").Float()
		// The borders beside and below the picture belong to the buttons there.
		if y >= 330 {
			x, y = min(max(x, 0), screenWidth-1), min(y, screenHeight-1)
		}
		waiting = append(waiting, core.Input{Tap: &core.Point{X: int32(x), Y: int32(y)}})
		return nil
	}))

	document.Call("addEventListener", "keydown", js.FuncOf(func(_ js.Value, args []js.Value) any {
		e := args[0]
		key := e.Get("key").String()
		if len(key) == 1 { // caps lock may be on
			key = strings.ToLower(key)
		}
		in, known := keys[key]
		if !known || e.Get("ctrlKey").Bool() || e.Get("metaKey").Bool() || e.Get("altKey").Bool() {
			return nil
		}
		e.Call("preventDefault")
		if !e.Get("repeat").Bool() {
			waiting = append(waiting, in)
		}
		return nil
	}))

	return func() core.Input {
		if len(waiting) == 0 {
			return core.Input{}
		}
		in := waiting[0]
		waiting = waiting[1:]
		return in
	}
}
