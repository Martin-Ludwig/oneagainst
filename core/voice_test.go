package core

import (
	"os"
	"path/filepath"
	"regexp"
	"slices"
	"strings"
	"testing"
)

// Whoever speaks in a text is known, so that the name gets its color.
func TestEverySpeakerIsKnown(t *testing.T) {
	silent := []string{"Log", "Next", "Rule 13"} // nobody speaks here
	files, err := filepath.Glob("*.go")
	if err != nil {
		t.Fatal(err)
	}
	quoted := regexp.MustCompile(`"([A-Z][\w.]*(?: [A-Z0-9][\w.]*)*): [A-Z]`)
	for _, file := range files {
		if strings.HasSuffix(file, "_test.go") {
			continue
		}
		source, err := os.ReadFile(file)
		if err != nil {
			t.Fatal(err)
		}
		for _, m := range quoted.FindAllStringSubmatch(string(source), -1) {
			name := m[1]
			if !slices.Contains(silent, name) && Speaker(name+": Hello") == "" {
				t.Errorf("%s: add %q to voices in content.go, or to silent in this test if it is nobody", file, name)
			}
		}
	}
}

func TestSpeaker(t *testing.T) {
	for text, want := range map[string]string{
		"Riva: You start things: I finish them.":  "Riva",
		"Night Mayor: Five more minutes, please.": "Night Mayor",
		"Next: A hit does 3 more.":                "",
		"Scout is back: 2 of 3":                   "",
		"Two worlds argue.":                       "",
	} {
		if got := Speaker(text); got != want {
			t.Errorf("%q: %q speaks, want %q", text, got, want)
		}
	}
}
