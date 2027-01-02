package main

import (
	"slices"
	"strconv"

	"oneagainst/core"
)

// This file says which pictures belong together. Every device answers these
// questions about them, in pictures_native.go and pictures_js.go:
//
//	awaitPictures()  returns once those the game starts with are there
//	picture(name)    the PNG file, or nil as long as it is not there
//	fetch(names)     asks for those that are missing
//	coming(names)    tells whether one of them is on its way

// startPictures are needed for the town and as stand-ins for all others.
// The browser stores them first, from the list in web/start.txt.
var startPictures = append([]string{
	"ui", "map_signs", "font", "skills", "gear", "glow", "shadow", "ring", "star", "burst", "slash", "props", "vignette", "puddles",
	"ship", "parts", "tin", "hero", "hero_light", "partner", "partner_light", "hopper", "hopper_light",
}, meadow.pictures()...)

// mapPictures are the maps and their towns, the first that are needed after
// the start.
func mapPictures() []string {
	names := []string{"skills_fine", "gear_fine", "chart", "moods", "map_pair", galleyTown, boxTown}
	for i := range core.Worlds {
		w := &core.Worlds[i]
		names = append(names, mapsOf(w)...)
		for j := range w.Spots {
			if w.Spots[j].Town() {
				names = append(names, townOf(&w.Spots[j]))
			}
		}
	}
	for _, name := range tiltedMaps {
		names = append(names, feetOf(name))
	}
	return names
}

// roamPictures are the free map and the heroes on it.
var roamPictures = []string{"acres", "acres_things", "acres_map", "acres_clouds", "walkers", "chest"}

// townOf names the picture of a town.
func townOf(s *core.Spot) string {
	if s.Market {
		return "village_" + s.Key
	}
	return "town_" + s.Key
}

// changingMaps are the worlds whose map looks different after everything that was brought back.
var changingMaps = []string{"depot", "august", openMap, coast, serious, waitingRoom, blotted, silent, floor}

// openMap is the one of them where the order is free: its pictures count in bits, and a
// town of ants shows up when the story leads back there, and later there is fog around a
// house or a view behind it.
const openMap = "rounds"

var openMaps = []string{"1", "2", "3", "1_ants", "3_ants", "5", "7", "7_fog", "7_view"}

// coast has a tower that gets painted between two trips, and two skies in the end.
const coast = "bay"

// serious is a town that looks different once it can laugh again.
const serious = "guffaw"

// waitingRoom is the world where people queue until somebody has read the note to them.
const waitingRoom = "postoffice"

// blotted is the world that is glued together from postcards, until it rains on them.
const blotted = "yesterday"

// silent is the world that is grey until people there talk to each other again.
const silent = "evenfield"

// queue is the world where nobody goes through an open door until somebody pushes in.
const queue = "smooth"

// floor is the bottom of a sea that is gone. Somebody has rowed out to where it is not.
const floor = "low"

// laughs reports whether it can.
func laughs(w *core.World, p *core.Profile) bool { return p.Freed(w) == len(w.Areas) }

// mapOf names the map of a world as it looks now.
func mapOf(w *core.World, p *core.Profile) string {
	name := "map_" + w.ID
	if w.ID == openMap {
		const ants, house = 2, 3 // of its areas
		homes := p.Homes(w) &^ (1 << house)
		if homes > 0 {
			name += "_" + strconv.Itoa(homes)
		}
		switch a := &w.Areas[house]; {
		case p.Ended(a):
			name += "_view"
		case p.Reached(a):
			name += "_fog"
		case p.Reached(&w.Areas[ants]) && homes < 1<<ants:
			name += "_ants"
		}
		return name
	}
	if w.ID == coast {
		if n := p.Coast(); n > 0 {
			name += "_" + strconv.Itoa(n)
		}
		return name
	}
	if w.ID == serious {
		if laughs(w, p) {
			name += "_1"
		}
		return name
	}
	changes := slices.Contains(overWorlds, w.ID)
	over := changes && p.Over(w)
	if over || w.ID == floor && p.Reached(&w.Areas[len(w.Areas)-1]) {
		name += "_1"
	}
	for _, s := range mapSteps { // its own areas are steps on the way to its end, those of later acts come after it
		if s.world == w.ID && p.Passed(s.after) && !(over && within(w, s.after)) {
			name = s.picture
		}
	}
	if changes || w.ID == floor {
		return name
	}
	if n := p.Freed(w); slices.Contains(changingMaps, w.ID) && n > 0 {
		name += "_" + strconv.Itoa(n)
	}
	return name
}

// within reports whether the area with this key lies in the world.
func within(w *core.World, area string) bool {
	return w.Finale.Set != nil && w.Finale.ID == area || slices.ContainsFunc(w.Areas, func(a core.Area) bool { return a.ID == area })
}

// mapsOf names all maps of a world.
func mapsOf(w *core.World) []string {
	names := []string{"map_" + w.ID}
	if slices.Contains(changingMaps, w.ID) {
		if w.ID == openMap {
			for _, n := range openMaps {
				names = append(names, "map_"+w.ID+"_"+n)
			}
			return names
		}
		last := len(w.Areas) + 1
		if w.ID == coast {
			last = core.CoastLooks
		}
		if w.ID == serious || w.ID == floor || slices.Contains(overWorlds, w.ID) {
			last = 1
		}
		for i := range last {
			names = append(names, "map_"+w.ID+"_"+strconv.Itoa(i+1))
		}
	}
	for _, s := range mapSteps {
		if s.world == w.ID {
			names = append(names, s.picture)
		}
	}
	return names
}

// pictures are the layers of a scenery.
func (s scenery) pictures() []string {
	names := []string{}
	for _, layer := range [...]string{"far", "mid", "ground", "near", "rays"} {
		names = append(names, s.layers+"_"+layer)
	}
	if s.lava[1] > 0 {
		names = append(names, s.layers+"_lava")
	}
	if s.twice {
		names = append(names, s.layers+"_two_ground")
	}
	if s.low != nil {
		names = append(names, s.layers+"_low_mid", s.layers+"_pull_ground")
	}
	if s.votes {
		names = append(names, s.layers+"_votes_far")
	}
	for _, name := range s.fars {
		names = append(names, s.layers+"_"+name+"_far")
	}
	if s.nears {
		names = append(names, s.closer()...)
	}
	if s.freed {
		names = append(names, s.layers+"_home_far")
	}
	if s.blue != "" {
		names = append(names, s.blue)
	}
	if s.drift.ground != "" {
		names = append(names, s.drift.ground)
	}
	if s.drift.blades != "" {
		names = append(names, s.drift.blades)
	}
	if s.cloud != "" {
		names = append(names, s.cloud)
	}
	if s.wall != "" {
		names = append(names, s.wall, s.layers+"_folk")
	}
	if s.crowd != "" {
		names = append(names, s.crowd)
	}
	if len(s.hangs) > 0 {
		names = append(names, "house")
	}
	for _, room := range [...]string{s.stairs, s.yard, s.later} {
		if room != "" {
			names = append(names, sceneries[room].pictures()...)
		}
	}
	return names
}

// extras are the other figures of a boss: what it looks like in another form, or what
// belongs to it.
var extras = map[string][]string{"The Surveyor": {"surveyor_short"}, "The Archivist": {"cabinet"},
	"The Packer":              {"packer_3", "packer_2", "packer_1", "packer_0"},
	"The Stopper":             {"stopper_leak"},
	"The Claimant":            {"claimant_3", "claimant_2", "claimant_1", "claimant_0"},
	"The Nose Dealer":         {"nosedealer_4", "nosedealer_3", "nosedealer_2", "nosedealer_1", "nosedealer_0"},
	"Nana Flake":              {"summerbox"},
	"The Undertow":            {"undertow_helm", "undertow_beard", "undertow_plumes", "undertow_empty", "somebody"},
	"The Lighthouse Painter":  {"lightpainter_1", "lightpainter_2", "lightpainter_3", "lightpainter_4"},
	"The Flag Bearer":         {"flagbearer_3", "flagbearer_2", "flagbearer_1", "flagbearer_0"},
	"Old Blue":                {"oldblue_1", "oldblue_2"},
	"The String":              {"thestring_quick", "thestring_slow"},
	"Quarry Prince, aged six": {"sandtower"},
	"The Nod":                 neighbours,
	"The Old Oven":            {"oven_1", "oven_2", "oven_3", "oven_4"},
}

// figuresOf names everybody who lives in an area.
func figuresOf(area *core.Set) []string {
	names := []string{lookIn(area.Place, area.Boss.Name).figure}
	names = append(names, extras[area.Boss.Name]...)
	for _, e := range core.FoesOf(area) {
		names = append(names, lookIn(area.Place, e.Name).figure)
	}
	for _, n := range core.NightsOf(area) {
		for _, e := range append([]core.EnemyKind{n.Champion}, n.Foes...) {
			if f := lookIn(area.Place, e.Name).figure; !slices.Contains(names, f) {
				names = append(names, f)
			}
		}
	}
	return names
}

// picturesOf are all pictures of an area.
func picturesOf(area *core.Set) []string {
	names := sceneryOf(area.Place).pictures()
	for _, f := range figuresOf(area) {
		names = append(names, f, f+"_light")
	}
	if core.LandsTwice(area) {
		for _, k := range kids {
			names = append(names, k, k+"_light")
		}
	}
	if behindTheStove(area.ID) {
		for _, k := range behind {
			names = append(names, k, k+"_light")
		}
	}
	return names
}

// have tells whether all of these pictures are there.
func have(names ...string) bool {
	for _, name := range names {
		if picture(name) == nil {
			return false
		}
	}
	return true
}
