package main

import "testing"

func TestTheUncleStaysDownWhenHeIsHit(t *testing.T) {
	carat := atlas["told_carat"]
	down := carat["trips"]
	for _, f := range carat["fallen_hurt"] {
		if f != down[len(down)-1] {
			t.Error("a hit puts him back on his feet")
		}
	}
	if len(carat["fallen_hurt"]) == 0 {
		t.Error("there is no picture for a hit while he lies there")
	}
}
