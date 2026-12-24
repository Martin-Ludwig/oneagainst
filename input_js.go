package main

import (
	"syscall/js"

	"oneagainst/core"
)

// Browser: touch only. The file name suffix _js builds it for the web alone.

const canQuit = false

// newInputReader returns a function that reads the input of the current frame.
// It listens to the browser directly, so that a short tap between two frames
// is not lost.
func newInputReader() func() core.Input {
	var taps []core.Point

	canvas := js.Global().Get("document").Call("getElementById", "canvas")
	canvas.Call("addEventListener", "pointerdown", js.FuncOf(func(_ js.Value, args []js.Value) any {
		e := args[0]
		rect := canvas.Call("getBoundingClientRect") // the canvas is scaled by CSS
		x := (e.Get("clientX").Float() - rect.Get("left").Float()) * screenWidth / rect.Get("width").Float()
		y := (e.Get("clientY").Float() - rect.Get("top").Float()) * screenHeight / rect.Get("height").Float()
		taps = append(taps, core.Point{X: int32(x), Y: int32(y)})
		return nil
	}))

	return func() core.Input {
		if len(taps) == 0 {
			return core.Input{}
		}
		p := taps[0]
		taps = taps[1:]
		return core.Input{Tap: &p}
	}
}
