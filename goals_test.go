package main

import (
	"testing"

	"oneagainst/core"
)

// The words of every challenge have room beside what it pays, without getting tiny.
func TestChallengesFit(t *testing.T) {
	for _, a := range core.Places() {
		for _, c := range a.Challenges {
			room := 612 - goalAside(a, c.Goal, &core.Profile{}, false) - goalText
			if z := 3 * room / textWidth(c.Goal.Text, 3); z < 2.1 {
				t.Errorf("%s: %q has room for size %.1f only", a.ID, c.Goal.Text, z)
			}
			if w := textWidth(c.Goal.Text, 2); w > 480 {
				t.Errorf("%s: %q is too long for the news in a fight", a.ID, c.Goal.Text)
			}
		}
	}
}
