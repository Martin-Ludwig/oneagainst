package main

import (
	"testing"

	"oneagainst/core"
)

// Every world shows its scenes, its evenings and its towns.
func TestEverySceneIsPainted(t *testing.T) {
	need := func(name string) {
		t.Helper()
		if !have(name) {
			t.Errorf("no picture %s", name)
		}
	}
	scenes := []core.Scene{}
	for _, w := range core.Worlds {
		scenes = append(scenes, w.Arrival, w.Meeting, w.Ending)
		for _, a := range w.Areas {
			scenes = append(scenes, a.Opening)
		}
		need("story_" + w.Table)
		need(pictureOf(w.Blanket))
	}
	for _, s := range scenes {
		for _, slide := range s.Slides {
			for _, next := range slide.Again {
				need("story_" + next.Label)
			}
			if slide.After == "" { // else the player has chosen it
				need(pictureOf(slide))
				if slide.Beaten != "" {
					need(pictureOf(slide) + "_too")
				}
			}
		}
	}
	for _, name := range append(mapPictures(), "story_stamp1", "story_stamp2", "story_stamp3", "story_board") {
		need(name)
	}
}
