package main

import (
	"testing"

	"oneagainst/core"
)

func TestDishesFit(t *testing.T) {
	for _, d := range core.EveryDish() {
		if w := textWidth(d.Name, 4); w > dishWidth-38 {
			t.Errorf("%s is %.0f wide", d.Name, w)
		}
		for good := 1; good <= 40; good++ {
			if n := len(lines(d.Taste.Text(good), 2, dishWidth)); n > 2 {
				t.Errorf("%q needs %d lines", d.Taste.Text(good), n)
			}
		}
		if !talkFits(d.Words) {
			t.Errorf("%q does not fit", d.Words)
		}
		if w := textWidth(d.From+": "+d.Name, 2); w > 560 {
			t.Errorf("%s is %.0f wide on the last screen of a run", d.From, w)
		}
		if tasteLooks[d.Taste].mark == "" {
			t.Errorf("%s has no sign", d.Taste)
		}
	}
}
