package core

import (
	_ "embed"
	"strings"
)

//go:embed VERSION
var version string

// Version is the game version, taken from the VERSION file.
var Version = strings.TrimSpace(version)
