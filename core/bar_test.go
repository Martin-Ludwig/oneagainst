package core

import (
	"testing"
	"time"
)

func TestBar(t *testing.T) {
	move := &Move{Time: 400 * time.Millisecond}
	ms := func(n int) time.Duration { return time.Duration(n) * time.Millisecond }
	tests := []struct {
		name        string
		bonus       int
		pressAt     time.Duration
		wantLanded  bool
		wantCounter int
	}{
		{"before the zone aborts", 0, ms(359), false, 0},
		{"at the zone finishes early", 0, ms(360), true, 6},
		{"bonus widens the zone", 10, ms(320), true, 6},
		{"no upper limit", 120, 0, true, 6},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			b := Bar{Bonus: tt.bonus, Counter: 4}
			b.start(move, move.Time)
			b.advance(tt.pressAt)
			landed := b.stop() != nil
			if landed != tt.wantLanded || b.Counter != tt.wantCounter || b.Move != nil {
				t.Errorf("landed %v, counter %d, move %v; want %v, %d, nil",
					landed, b.Counter, b.Move, tt.wantLanded, tt.wantCounter)
			}
		})
	}
}

func TestFullBarLandsAndRests(t *testing.T) {
	move := &Move{Time: 400 * time.Millisecond}
	var b Bar
	b.start(move, move.Time)
	if b.advance(move.Time) != move || b.advance(move.Time) != nil {
		t.Error("a full bar should land its move exactly once")
	}
	if b.Counter != 1 || b.Move != nil {
		t.Errorf("counter %d, move %v; want 1, nil", b.Counter, b.Move)
	}
}
