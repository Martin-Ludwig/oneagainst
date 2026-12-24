package core

import (
	"testing"
	"time"
)

func TestBar(t *testing.T) {
	ms := func(n int) time.Duration { return time.Duration(n) * time.Millisecond }
	tests := []struct {
		name        string
		bonus       int
		pressAt     time.Duration // second press, after this much charging
		wantLanded  int
		wantCounter int
	}{
		{"before the zone aborts", 0, ms(359), 0, 0},
		{"at the zone finishes early", 0, ms(360), 1, 6},
		{"bonus widens the zone", 10, ms(320), 1, 6},
		{"no upper limit", 120, 0, 1, 6},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			b := Bar{Bonus: tt.bonus, Counter: 4}
			landed := 0
			land := func(*Move) { landed++ }
			b.press(&Strike, land)
			b.advance(tt.pressAt, land)
			b.press(&Strike, land)
			if landed != tt.wantLanded || b.Counter != tt.wantCounter || b.Charged != 0 {
				t.Errorf("landed %d, counter %d, charged %v; want %d, %d, 0",
					landed, b.Counter, b.Charged, tt.wantLanded, tt.wantCounter)
			}
		})
	}
}

func TestFullBarLandsAndRests(t *testing.T) {
	var b Bar
	landed := 0
	land := func(*Move) { landed++ }
	b.press(&Strike, land)
	b.advance(Strike.Time, land)
	b.advance(Strike.Time, land)
	if landed != 1 || b.Counter != 1 || b.Move != nil {
		t.Errorf("landed %d, counter %d, move %v; want 1, 1, nil", landed, b.Counter, b.Move)
	}
}

func TestTrainingAutoRepeats(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.AutoAttack = true
	tap(t, g, textTraining)
	wait(g, time.Second)
	tr := g.Screen.(*Training)
	if tr.Bar.Counter != 2 || tr.DummyHP != dummyHP-2*Strike.Damage {
		t.Errorf("counter %d, dummy HP %d; want 2 and %d", tr.Bar.Counter, tr.DummyHP, dummyHP-2*Strike.Damage)
	}
}
