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
	var (
		waiting []core.Input
		held    core.Pad
		finger  *core.Point
		pointer = -1 // the finger that came first
	)
	document := js.Global().Get("document")
	canvas := document.Call("getElementById", "canvas")
	listen := func(target js.Value, event string, do func(e js.Value)) {
		target.Call("addEventListener", event, js.FuncOf(func(_ js.Value, args []js.Value) any {
			do(args[0])
			return nil
		}))
	}
	place := func(e js.Value) *core.Point {
		rect := canvas.Call("getBoundingClientRect") // the canvas is scaled by CSS
		x := (e.Get("clientX").Float() - rect.Get("left").Float()) * screenWidth / rect.Get("width").Float()
		y := (e.Get("clientY").Float() - rect.Get("top").Float()) * screenHeight / rect.Get("height").Float()
		// The borders beside and below the picture belong to the buttons there.
		if y >= 330 {
			x, y = min(max(x, 0), screenWidth-1), min(y, screenHeight-1)
		}
		return &core.Point{X: int32(x), Y: int32(y)}
	}
	listen(document, "pointerdown", func(e js.Value) {
		at := place(e)
		waiting = append(waiting, core.Input{Tap: at})
		if finger == nil {
			finger, pointer = at, e.Get("pointerId").Int()
		}
	})
	listen(document, "pointermove", func(e js.Value) {
		if finger != nil && e.Get("pointerId").Int() == pointer {
			finger = place(e)
		}
	})
	for _, event := range [...]string{"pointerup", "pointercancel"} {
		listen(document, event, func(e js.Value) {
			if e.Get("pointerId").Int() == pointer {
				finger, pointer = nil, -1
			}
		})
	}

	pressed := func(e js.Value) (in core.Input, known bool) {
		key := e.Get("key").String()
		if len(key) == 1 { // caps lock may be on
			key = strings.ToLower(key)
		}
		in, known = keys[key]
		return in, known
	}
	hold := func(in core.Input, down bool) {
		held.Up = held.Up && !in.Up || in.Up && down
		held.Down = held.Down && !in.Down || in.Down && down
		held.Left = held.Left && !in.Left || in.Left && down
		held.Right = held.Right && !in.Right || in.Right && down
	}
	listen(document, "keydown", func(e js.Value) {
		in, known := pressed(e)
		if !known || e.Get("ctrlKey").Bool() || e.Get("metaKey").Bool() || e.Get("altKey").Bool() {
			return
		}
		e.Call("preventDefault")
		if !e.Get("repeat").Bool() {
			waiting = append(waiting, in)
			hold(in, true)
		}
	})
	listen(document, "keyup", func(e js.Value) {
		in, _ := pressed(e)
		hold(in, false)
	})
	listen(js.Global(), "blur", func(js.Value) { held, finger, pointer = core.Pad{}, nil, -1 }) // nobody tells when it ends

	return func() core.Input {
		var in core.Input
		if len(waiting) > 0 {
			in, waiting = waiting[0], waiting[1:]
		}
		in.Held, in.Touch = held, finger
		return in
	}
}
