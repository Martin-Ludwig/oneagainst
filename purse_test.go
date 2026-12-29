package main

import (
	"testing"

	"oneagainst/core"
)

func TestHoldingsFit(t *testing.T) {
	for _, text := range core.HoldingTexts() {
		if n := len(lines(text, 2, holdingWidth)); n > 2 {
			t.Errorf("%q needs %d lines", text, n)
		}
	}
}

func TestSignsOfHoldings(t *testing.T) {
	for _, key := range []string{core.HoldsGold, core.HoldsSupplies, core.HoldsRank, core.HoldsFavours} {
		if !marks[guideMarks[key]].painted {
			t.Errorf("%s has no painted sign", key)
		}
	}
}
