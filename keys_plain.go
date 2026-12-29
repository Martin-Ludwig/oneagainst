//go:build !rg35

package main

const keyInset = 18 // from the right edge of a button to the middle of its key

func padKey(string, float32, float32) bool { return false }
