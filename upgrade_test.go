package main

import (
	"testing"

	"oneagainst/core"
)

// What the smith makes of a skill fits wherever the skill itself does, and beside it.
func TestUpgradesFit(t *testing.T) {
	for _, s := range core.Skills {
		if s.Upgrade == nil {
			continue
		}
		p := core.Profile{Upgrades: []string{s.ID}}
		better := p.Upgraded(s)
		if !better.Upgraded {
			t.Fatalf("%s is not upgraded", s.ID)
		}
		all, height := aboutLines(better)
		if aboutTop-aboutRise+height > aboutFoot+3 {
			t.Errorf("%s needs %v below its piece", s.Name, height)
		}
		rows := 0
		for _, l := range all {
			rows += len(lines(l.text, 2, versionWide-28))
		}
		if high := 84 + rows*20 + 6*len(all); high > versionHigh {
			t.Errorf("%s needs %d on the screen of the smith", s.Name, high)
		}
		if w := costWidth(costs(better)); w > 140 {
			t.Errorf("the costs of %s are %.0f wide", s.Name, w)
		}
		for _, term := range core.AllTerms(better) {
			if _, ok := termMarks[term.Key]; term.Status == 0 && !ok {
				t.Errorf("%q has no sign", term.Name)
			}
			if n := len(lines(term.Text, 2, termWidth)); n > 2 {
				t.Errorf("%q needs %d lines", term.Text, n)
			}
		}
	}
	if w := textWidth(core.TextFoeSteady, 2); w > 130 {
		t.Errorf("%q is %.0f wide below a button", core.TextFoeSteady, w)
	}
}
