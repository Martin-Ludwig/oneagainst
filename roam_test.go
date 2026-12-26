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
		who := core.Speaker(line)
		if who == "" {
			t.Errorf("nobody says %q", line)
			continue
		}
		if n := len(lines(line[len(who)+2:], 3, 584)); n > 2 {
			t.Errorf("%q takes %d lines", line, n)
		}
	}
	for _, name := range append(picturesOf(core.LastLot), roamPictures...) {
		if !have(name) {
			t.Errorf("no picture %s", name)
		}
	}
}
