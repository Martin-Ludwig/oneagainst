package main

import (
	"testing"

	"oneagainst/core"
)

// Every rule of an act can be seen: a file here calls show for the type of its trick.
func TestEveryTrickHasADisplay(t *testing.T) {
	for _, trick := range core.EveryTrick() {
		found := false
		for _, of := range signs {
			_, ok := of(trick, &core.Run{})
			found = found || ok
		}
		if !found {
			t.Errorf("nobody shows %T, see docs/akte/anzeige.md", trick)
		}
	}
}

// TestEveryMoveOfABossHasAPicture: without one only a letter stands on it.
func TestEveryMoveOfABossHasAPicture(t *testing.T) {
	for _, a := range core.Places() {
		for _, s := range a.Boss.Own() {
			if len(skillIcons[iconOf(s)]) == 0 {
				t.Errorf("%s of %s has no picture: put it into ICONS or icons, see art/acts.py and act.go", s.ID, a.Boss.Name)
			}
		}
	}
}

func TestTheLastActHasTheLastWordOnTheMaps(t *testing.T) {
	last := map[string]string{}
	for _, s := range mapSteps {
		last[s.world] = s.picture
	}
	for world, want := range map[string]string{"quietside": "map_quietside_4", "green": "map_green", "dusk": "map_dusk", floor: "map_low_1", "littledoor": "map_littledoor_4", "sevencourses": "map_sevencourses_2"} {
		if last[world] != want {
			t.Errorf("%s ends as %s, want %s", world, last[world], want)
		}
	}
}
