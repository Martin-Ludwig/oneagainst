//go:build !js

package main

import (
	"errors"
	"io/fs"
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
	data, err := os.ReadFile(string(f))
	if errors.Is(err, fs.ErrNotExist) {
		return nil, nil
	}
	return data, err
}

func (f fileStore) Aside(data []byte) error {
	return os.WriteFile(string(f)+".unreadable", data, 0o644)
}

// Save writes to a second file first, so that switching the device off while
// saving does not destroy the old save.
func (f fileStore) Save(data []byte) error {
	path := string(f)
	if err := os.MkdirAll(filepath.Dir(path), 0o755); err != nil {
		return err
	}
	if err := writeThrough(path+".tmp", data); err != nil {
		return err
	}
	return os.Rename(path+".tmp", path)
}

// writeThrough returns once the data is on the card and not only in memory. Otherwise
// the new name could be there before the data is.
func writeThrough(path string, data []byte) error {
	file, err := os.Create(path)
	if err != nil {
		return err
	}
	_, err = file.Write(data)
	if err == nil {
		err = file.Sync()
	}
	return errors.Join(err, file.Close())
}
