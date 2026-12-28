//go:build probe

package main

import (
	"strings"
	"syscall/js"

	"oneagainst/core"
)

// asked are the shots that the page wants to see, the next one first. See core/probe.go.
var asked []string

func init() {
	js.Global().Set("shots", js.FuncOf(func(_ js.Value, args []js.Value) any {
		return strings.Join(core.Shots(args[0].String()), " ")
	}))
	js.Global().Set("shoot", js.FuncOf(func(_ js.Value, args []js.Value) any {
		asked = append(asked, args[0].String())
		return nil
	}))
	js.Global().Set("quiet", js.FuncOf(func(js.Value, []js.Value) any { return len(asked) == 0 }))
}

// probe goes to the shot that was asked for.
func probe(g *core.Game) {
	if len(asked) > 0 {
		g.Shoot(asked[0])
		asked = asked[1:]
	}
}
