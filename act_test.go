package main

import (
	"testing"

	"oneagainst/core"
)

// Every rule of an act can be seen: a file here calls show for the type of its trick.
func TestEveryTrickHasADisplay(t *testing.T) {
	for _, trick := range core.EveryTrick() {
		found := false
		for _, of := range signs {
			_, ok := of(trick, &core.Run{})
			found = found || ok
		}
		if !found {
			t.Errorf("nobody shows %T, see docs/akte/anzeige.md", trick)
		}
	}
}
