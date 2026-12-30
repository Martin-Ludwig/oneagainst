package core

import (
	"slices"
	"strings"
)

// From the end of one act to that of another the small door behind the stove is locked. The
// heroes cannot leave the map beyond it meanwhile: the fallen box is their shop and their
// smithy, and nobody from above is at the table.

const (
	doorShut  = "twelve_people_out" // the scene that locks it
	doorOpens = "six_o_clock"       // the one that opens it again
	fingers   = "from_his_scarf"    // the one in which she holds out her hand again

	TextFallenBox  = "The Fallen Box"
	textDoorLocked = "The small door is locked"
)

// inTheBox is what one hears there.
var inTheBox = []string{
	"Shopkeeper: The prices are the same as up there. The coins are bigger, so bring somebody to help.",
	"Small Smith: My anvil's only a fingernail, so this takes a bit longer.",
}

// locksIn is off until the act is there that opens the door again.
var locksIn = false

// Locked reports whether the heroes are locked in.
func (p *Profile) Locked() bool { return locksIn && p.has(doorShut) && !p.has(doorOpens) }

// near reports whether the quests of a day can be in an area while the door is locked.
func (p *Profile) near(area string) bool {
	return slices.ContainsFunc(p.venuesIn(p.Here()), func(a Area) bool { return a.ID == area })
}

// among reports whether nobody but the two says something there.
func (l *lineOfDay) among() bool {
	for _, line := range l.Lines {
		if who, _, _ := strings.Cut(line, ":"); who != HeroName && who != PartnerName {
			return false
		}
	}
	return true
}
