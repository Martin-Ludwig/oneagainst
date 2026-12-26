package main

import (
	"testing"

	"oneagainst/core"
)

// The rows of the table have room for two lines, and all words have a sign.
func TestTermsFit(t *testing.T) {
	for _, s := range core.Skills {
		for _, term := range core.AllTerms(s) {
			if n := len(lines(term.Text, 2, termWidth)); n > 2 {
				t.Errorf("%s: %q needs %d lines", s.ID, term.Text, n)
			}
			if textWidth(term.Name, 2) > termText-termName {
				t.Errorf("%q is too wide", term.Name)
			}
			if _, ok := termMarks[term.Key]; term.Status == 0 && !ok {
				t.Errorf("%q has no sign", term.Name)
			}
		}
	}
}
