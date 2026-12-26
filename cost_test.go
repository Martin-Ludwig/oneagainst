package main

import (
	"testing"

	"oneagainst/core"
)

// The costs of every skill have room in the lists, below its piece and beside its name.
func TestCostsFit(t *testing.T) {
	for _, s := range core.Skills {
		all := costs(s)
		if w := costWidth(all); w > 140 {
			t.Errorf("%s: %v is %.0f wide", s.ID, all, w)
		}
		if all[0].sign == "" {
			all = all[1:]
		}
		if w := costWidth(all); w > 104 {
			t.Errorf("%s: %v is %.0f wide below its piece", s.ID, all, w)
		}
		left := 620 - 38*float32(len(s.Stages)) - textWidth(loadTime(s)+"s", 3) - 42
		if s.Cooldown > 0 {
			left -= textWidth(seconds(s.Cooldown.Seconds())+"s", 3) + 42
		}
		if right := 80 + textWidth(s.Name, 4); right > left {
			t.Errorf("%s ends at %.0f, its price begins at %.0f", s.Name, right, left)
		}
	}
}
