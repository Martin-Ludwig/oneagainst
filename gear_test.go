package main

import (
	"testing"

	"oneagainst/core"
)

// What a skill does has to fit below the name of its piece.
func TestSkillsFitBelowTheirPiece(t *testing.T) {
	for _, s := range core.Skills {
		if _, height := aboutLines(s); aboutTop-aboutRise+height > aboutFoot+3 {
			t.Errorf("%s needs %v", s.Name, height)
		}
	}
}
