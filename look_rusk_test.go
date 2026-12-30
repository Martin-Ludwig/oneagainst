package main

import (
	"slices"
	"testing"
	"time"

	"oneagainst/core"
)

// What King Ant holds stays in his hands when he strikes or is hit.
func TestKingAntKeepsWhatHeHolds(t *testing.T) {
	a := &actor{fig: &figure{anims: atlas["kingantbig"]}}
	blow := core.Landing{Move: &core.Move{Skill: &core.Skill{ID: "x"}, Time: time.Second, Effects: []core.Effect{{Do: "damage", Amount: 5}}}, Damage: 5}
	for holds, name := range hoists {
		stills(a.fig, "lifts_"+name, "holds_"+name)
		var d display
		for _, of := range signs {
			if s, ok := of(&core.KingAnt{Holds: holds, Left: time.Second, Lifts: 1}, nil); ok {
				d = s
			}
		}
		if d.away != (holds == core.LiftsRiva) {
			t.Errorf("%s: Riva is missing: %v", name, d.away)
		}
		for what, f := range map[string][2]core.Fighter{
			"strikes": {{HP: 1, MaxHP: 1, Last: blow}, {HP: 1, MaxHP: 1}},
			"is hit":  {{HP: 1, MaxHP: 1}, {HP: 1, MaxHP: 1, Last: blow}},
		} {
			s := &scene{foe: *a, pose: d.pose, firm: d.firm, away: d.away}
			if !slices.Contains(a.fig.anims[d.pose], s.picture(&s.foe, &f[0], &f[1])) {
				t.Errorf("%s: his hands are empty when he %s", name, what)
			}
		}
	}
}
