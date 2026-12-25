package main

import "testing"

func TestPace(t *testing.T) {
	run := func(p *pace, seconds float32, cost func(less int) float32) {
		for s := float32(0); s < seconds; {
			dt := cost(p.less)
			p.tick(dt)
			s += dt
		}
	}
	for name, c := range map[string]struct {
		cost func(less int) float32
		less int
	}{
		"fast":          {func(int) float32 { return 1.0 / 60 }, 0},
		"slow":          {func(less int) float32 { return [...]float32{0.04, 0.021, 0.015}[less] }, 1},
		"very slow":     {func(less int) float32 { return [...]float32{0.06, 0.045, 0.03}[less] }, 2},
		"saves battery": {func(int) float32 { return 1.0 / 30 }, 0},
	} {
		var p pace
		run(&p, 30, c.cost)
		if p.less != c.less {
			t.Errorf("%s: %d steps less, want %d", name, p.less, c.less)
		}
	}
}

func TestPaceIgnoresPauses(t *testing.T) {
	var p pace
	for range 50 {
		p.tick(2)
	}
	if p.less != 0 {
		t.Error("a hidden page is not a slow one")
	}
}
