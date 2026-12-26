//go:build !js

package main

import (
	"path/filepath"
	"testing"
)

func TestFileStore(t *testing.T) {
	s := fileStore(filepath.Join(t.TempDir(), "new", "save.json"))
	if data, err := s.Load(); data != nil || err != nil {
		t.Errorf("before the first save: %q, %v; want nothing and no error", data, err)
	}
	for _, game := range []string{`{"rank":2,"gold":100}`, `{"rank":3}`} {
		if err := s.Save([]byte(game)); err != nil {
			t.Fatal(err)
		}
		if data, err := s.Load(); string(data) != game || err != nil {
			t.Errorf("loaded %q, %v; want %q", data, err, game)
		}
	}
	if err := s.Aside([]byte("x")); err != nil {
		t.Error(err)
	}
	if data, _ := s.Load(); string(data) != `{"rank":3}` {
		t.Errorf("putting something aside changed the game to %q", data)
	}
}
