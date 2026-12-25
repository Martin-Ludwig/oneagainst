//go:build !js

package main

import "embed"

// Desktop and handheld carry all pictures inside the program.

//go:embed assets
var assets embed.FS

func awaitPictures() {}

func picture(name string) []byte {
	data, _ := assets.ReadFile("assets/" + name + ".png")
	return data
}

func fetch([]string) {}

func coming([]string) bool { return false }
