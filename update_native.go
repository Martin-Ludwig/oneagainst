//go:build !js

package main

// Here a new version comes as a new file.
var (
	newer func() bool
	renew func()
)
