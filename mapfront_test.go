package main

import (
	"image/color"
	"slices"
	"strings"
	"testing"

	"oneagainst/core"
)

func TestOnlyWhatStandsNearerHidesTheHeroes(t *testing.T) {
	c := newCanvas(8, 3)
	for x, foot := range []uint8{0, 50, 50, 0, 90, 90, 90, 90} {
		c.pix[c.w+x] = color.RGBA{R: foot, A: 255}
	}
	got := c.inFront(-2, -2, 20, 20, 120)
	if len(got) != 1 || got[0] != (run{4, 1, 4}) {
		t.Errorf("%v", got)
	}
	if got := c.inFront(0, 0, 8, 3, 60); len(got) != 2 {
		t.Errorf("%v", got)
	}
}

// Trees may hide the two on their way, but never where they stop.
func TestNothingHidesTheHeroesAtAPlace(t *testing.T) {
	for _, name := range tiltedMaps {
		feet := canvasOf(picture(feetOf(name)))
		if feet.w != screenWidth || feet.h != mapHeight {
			t.Fatalf("%s: %d x %d", name, feet.w, feet.h)
		}
		for _, s := range worldOfMap(name).Spots {
			if s.Stop != nil && s.From != "" {
				continue
			}
			hidden := 0
			for _, r := range feet.inFront(int(s.At.X)-44, int(s.At.Y)-32, 62, 44, int(s.At.Y)+12) {
				hidden += r.w
			}
			if hidden > 62*44/12 {
				t.Errorf("%s: %d pixels hide the heroes at %q", name, hidden, s.Key)
			}
		}
	}
}

// worldOfMap is the world that a map such as map_low_1 belongs to.
func worldOfMap(name string) *core.World {
	id, _, _ := strings.Cut(strings.TrimPrefix(name, "map_"), "_")
	return &core.Worlds[slices.IndexFunc(core.Worlds, func(w core.World) bool { return w.ID == id })]
}
