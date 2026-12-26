package main

import (
	"testing"

	"oneagainst/core"
)

func TestTheGalleyHasAPlaceForEverySouvenir(t *testing.T) {
	for _, s := range core.Souvenirs {
		if _, ok := souvenirsAt[s.Key]; !ok {
			t.Errorf("%q hangs nowhere", s.Key)
		}
	}
	for key := range galleyLight {
		if picture("story_"+key) == nil {
			t.Errorf("there is no picture %q", key)
		}
	}
	if picture("galley") == nil {
		t.Error("the souvenirs have no picture")
	}
}
