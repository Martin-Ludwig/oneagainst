//go:build !js

package main

import (
	"os"
	"path/filepath"

	"oneagainst/core"
)

// fileStore keeps the saved game in a file in the user's config directory.
type fileStore string

func newStore() core.Store {
	dir, err := os.UserConfigDir()
	if err != nil {
		dir = "." // no home directory: save next to the game
	}
	return fileStore(filepath.Join(dir, "oneagainst", "save.json"))
}

func (f fileStore) Load() ([]byte, error) {
	return os.ReadFile(string(f))
}

// Save writes to a second file first, so that switching the device off while
// saving does not destroy the old save.
func (f fileStore) Save(data []byte) error {
	path := string(f)
	if err := os.MkdirAll(filepath.Dir(path), 0o755); err != nil {
		return err
	}
	if err := os.WriteFile(path+".tmp", data, 0o644); err != nil {
		return err
	}
	return os.Rename(path+".tmp", path)
}
