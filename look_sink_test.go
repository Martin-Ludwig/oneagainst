package main

import (
	"slices"
	"testing"
	"time"

	"oneagainst/core"
)

func TestTheSpongeStaysThickInABlow(t *testing.T) {
	a := &actor{fig: &figure{anims: atlas["spongeboss"]}}
	blow := core.Landing{Move: &core.Move{Skill: &core.Skill{ID: "x"}, Time: time.Second, Effects: []core.Effect{{Do: "damage", Amount: 5}}}, Damage: 5}
	for _, pose := range []string{"fat_1", "fat_4", "swallows", "wrings"} {
		for name, f := range map[string][2]core.Fighter{
			"strikes": {{HP: 1, MaxHP: 1, Last: blow}, {HP: 1, MaxHP: 1}},
			"is hit":  {{HP: 1, MaxHP: 1}, {HP: 1, MaxHP: 1, Last: blow}},
		} {
			s := &scene{foe: *a, pose: pose, firm: true}
			if !slices.Contains(a.fig.anims[pose], s.picture(&s.foe, &f[0], &f[1])) {
				t.Errorf("%s: he is thin when he %s", pose, name)
			}
		}
	}
}
