package main

import (
	"os"
	"slices"
	"strings"
	"testing"
)

// The browser has to store everything the game starts with before an update counts as ready.
func TestStartPicturesAreStoredFirst(t *testing.T) {
	list, err := os.ReadFile("web/start.txt")
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Fields(string(list)); !slices.Equal(got, startPictures) {
		t.Errorf("web/start.txt should be:\n%s", strings.Join(startPictures, "\n"))
	}
}
