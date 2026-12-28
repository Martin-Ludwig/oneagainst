package main

import (
	"testing"

	"oneagainst/core"
)

func TestRoamPeople(t *testing.T) {
	for _, name := range core.RoamNames() {
		if l, ok := looks[name]; !ok || atlas[l.figure]["idle"] == nil || !have(l.figure, l.figure+"_light") {
			t.Errorf("%s has no figure", name)
		}
	}
	for _, line := range core.RoamTalk() {
		if core.Speaker(line) == "" {
			t.Errorf("nobody says %q", line)
			continue
		}
		if !talkFits(line) {
			t.Errorf("%q does not fit", line)
		}
	}
	for _, name := range append(picturesOf(core.LastLot), roamPictures...) {
		if !have(name) {
			t.Errorf("no picture %s", name)
		}
	}
}
