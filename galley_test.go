package main

import (
	"bytes"
	"image/png"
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
	// The sheet has one cell for each, or everybody after a missing one gets the next picture.
	sheet, err := png.DecodeConfig(bytes.NewReader(picture("galley")))
	if err != nil {
		t.Fatal("the souvenirs have no picture: ", err)
	}
	if n := sheet.Width / (souvenirCell * souvenirFine); n != len(core.Souvenirs) {
		t.Errorf("%d pictures for %d souvenirs", n, len(core.Souvenirs))
	}
}
