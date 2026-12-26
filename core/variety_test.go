package core

import "testing"

// kinds counts how many different foes there are.
func kinds(foes []EnemyKind) int {
	names := map[string]bool{}
	for _, k := range foes {
		names[k.Name] = true
	}
	return len(names)
}

// Nobody should fight the same one all the way to the boss.
func TestEveryAreaHasManyFoes(t *testing.T) {
	for _, a := range allAreas {
		if n := kinds(a.Foes()); n < 4 {
			t.Errorf("%s has only %d kinds of foes", a.Place, n)
		}
		for _, n := range NightsOf(a.Set) {
			if k := kinds(n.Foes); k < 3 {
				t.Errorf("%s, %s has only %d kinds of foes", a.Place, n.Name, k)
			}
		}
	}
}

func TestNobodyComesTwiceInARow(t *testing.T) {
	g := NewGame(Options{})
	for _, a := range allAreas {
		plans := []*Night{nil}
		for i := range NightsOf(a.Set) {
			plans = append(plans, &NightsOf(a.Set)[i])
		}
		for _, n := range plans {
			r := &Run{Area: a, Night: n, game: g}
			for range 20 {
				last := ""
				for r.Stage = 1; r.Stage <= a.Stages; r.Stage++ {
					k := r.opponent()
					if k.Name == last {
						t.Fatalf("%s: %s twice in a row", a.Place, last)
					}
					last, r.Enemy.Name = k.Name, k.Name
				}
			}
		}
	}
}
