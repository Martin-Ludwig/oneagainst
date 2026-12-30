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
	textGoodNight  = "Good night"
	textKnock      = "Knock"
	textLayOut     = "Lay out a spoon"

	knocksKey  = "knocks_at_the_small_door" // saved, as is the next one: never rename them
	SpoonsKey  = "spoons_laid_out"
	spoonsMost = 3
)

// behindIt is what is going on behind the small door, one after the other.
var behindIt = [...]string{"cake", "dance", "lamps", "hopper"}

// inTheBox is what one hears there.
var inTheBox = []string{
	"Shopkeeper: The prices are the same as up there. The coins are bigger, so bring somebody to help.",
	"Small Smith: My anvil's only a fingernail, so this takes a bit longer.",
}

// Locked reports whether the heroes are locked in.
func (p *Profile) Locked() bool { return p.has(doorShut) && !p.has(doorOpens) }

// atTheSmallDoor adds to an evening in the galley what the two can do there once the door is
// open: knock, and now and then lay out a spoon that is a boat the next day. The world beyond
// has a table of its own, for the evenings with somebody from there.
func (p *Profile) atTheSmallDoor(evening Slide) Slide {
	if evening.Other != "" || !p.has(doorOpens) || !p.Together() || p.Shipless() || p.Here().ID == "oldsun" && evening.Key == p.Here().Table {
		return evening
	}
	evening.Button = textGoodNight
	if knocks, spoons := p.Counts[knocksKey], p.Counts[SpoonsKey]; spoons < spoonsMost && spoons < knocks {
		evening.Other, evening.Count = textLayOut, SpoonsKey
		evening.Again = []Look{{Label: "sunrise_one_short_again"}}
	} else {
		evening.Other, evening.Count = textKnock, knocksKey
		evening.Again = []Look{{Label: "sunrise_behind_" + behindIt[knocks%len(behindIt)]}}
	}
	return evening
}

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
