//go:build !(js && probe)

package main

import "oneagainst/core"

func probe(*core.Game) {}
