package core

import (
	"testing"
	"time"
)

// shadowed lets the fight go on until a costly hit would bend a bristle.
func shadowed(t *testing.T, r *Run, b *Broom) {
	t.Helper()
	for range 3000 {
		if b.Ripe() {
			return
		}
		letPass(r, frame)
	}
	t.Fatal("no shadow")
}

// due lets the next sweep be due in the coming frame.
func due(r *Run, b *Broom) {
	b.Left = frame
	r.Update(Input{}, frame)
}

func TestBroomSweepsAfterItsShadow(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	if letPass(r, sweepFirst-2*frame); b.Shadow() != 0 {
		t.Fatal("the shadow comes too early")
	}
	if letPass(r, 4*frame); b.Shadow() != 1 || b.Ripe() || len(r.Enemy.said) != 1 {
		t.Fatalf("shadow %d, ripe %v, said %v", b.Shadow(), b.Ripe(), r.Enemy.said)
	}
	if letPass(r, sweepShows-sweepWindow); !b.Ripe() {
		t.Fatal("not ripe")
	}
	if letPass(r, sweepWindow); !b.Sweeping() {
		t.Error("it does not sweep")
	}
	if b.Shadow() != 0 || b.Left < sweepEvery-time.Second {
		t.Errorf("the next one is due in %v", b.Left)
	}
}

func TestBroomWipesWhatLoads(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	letPass(r, time.Second)
	m := r.Hero.Chains[1].Next()
	r.Hero.Bar.start(m, 10*time.Second)
	r.Hero.charging, r.Hero.held, r.Hero.Deeds.Streak = 1, time.Second, 3
	energy, hp := r.Hero.Energy, r.Hero.HP
	due(r, b)
	if r.Hero.Bar.Move == m || r.Hero.held != 0 || r.Hero.Lost.Move != m || r.Hero.Energy != energy || r.Hero.HP != hp || r.Hero.Deeds.Streak != 3 {
		t.Errorf("after the sweep %+v", r.Hero.Bar)
	}
	at := r.Hero.Bar.Charged
	for range int(sweepStops/frame) - 2 {
		r.Update(Input{}, frame)
	}
	if r.Hero.Bar.Charged != at {
		t.Errorf("the bar goes on to %v", r.Hero.Bar.Charged)
	}
}

func TestBroomSweepWithoutAMoveOnlyHalts(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	letPass(r, time.Second)
	r.Hero.Bar.Move, r.Hero.Interrupted, r.Hero.Lost = nil, 0, Loss{}
	b.sweep(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if r.Hero.Halt != sweepStops || r.Hero.Interrupted != 0 || r.Hero.Lost.Move != nil {
		t.Errorf("halt %v, %+v", r.Hero.Halt, r.Hero.Lost)
	}
}

func TestBroomBendsAndSkips(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	costly := r.Hero.chain("basic_heavy")
	hit := func() int {
		hp := r.Enemy.HP
		r.Hero.Energy = MaxEnergy
		r.Hero.Chains[costly].Cooldown = 0
		press(r, costly, false)
		return hp - r.Enemy.HP
	}
	usual := hit()
	if b.Bent != 0 {
		t.Fatal("a bristle bends without a shadow")
	}
	shadowed(t, r, b)
	if n := hit(); n < 2*usual-1 || b.Bent != 1 || b.Skips != 0 {
		t.Fatalf("%d damage for %d, %d bent", n, usual, b.Bent)
	}
	if hit(); b.Bent != 2 || b.Skips != 1 || b.Shadow() != 0 || r.Hero.Deeds.Counts[bristleKey] != 2 {
		t.Fatalf("%d bent, %d skips", b.Bent, b.Skips)
	}
	due(r, b)
	if b.Sweeping() || b.Skips != 0 {
		t.Error("it sweeps all the same")
	}
	due(r, b)
	if !b.Sweeping() {
		t.Error("the one after does not come")
	}
}

func TestBroomHitOfTheSameMomentCounts(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	letPass(r, time.Second)
	i := r.Hero.chain("basic_heavy")
	r.Hero.Energy = MaxEnergy
	r.Hero.Bar.start(r.Hero.Chains[i].Next(), time.Second)
	r.Hero.charging, r.Hero.Bar.Charged = i, time.Second-time.Millisecond
	b.Left = time.Millisecond
	r.Update(Input{}, frame)
	if b.Bent != 1 || !b.Sweeping() {
		t.Errorf("%d bent, sweeping %v", b.Bent, b.Sweeping())
	}
}

func TestBroomTwoBristlesAndHalfSkipTwo(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	shadowed(t, r, b)
	i := r.Hero.chain("basic_heavy")
	b.Bent = 1
	r.Enemy.HP = r.Enemy.MaxHP/2 + 1
	press(r, i, false)
	if !b.Kneels || b.Skips != 2 {
		t.Fatalf("kneels %v, %d skips", b.Kneels, b.Skips)
	}
	for n := range 2 {
		if due(r, b); b.Sweeping() {
			t.Fatalf("sweep %d comes", n+1)
		}
	}
	if due(r, b); !b.Sweeping() {
		t.Error("the third one does not come")
	}
}

func TestBroomKneelsOnce(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, 2*frame)
	letPass(r, time.Second)
	if !b.Kneels || b.Skips != 1 || len(r.Enemy.said) != 1 {
		t.Errorf("%d skips, said %v", b.Skips, r.Enemy.said)
	}
}

func TestBroomIgnoresTheBasicAttack(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	shadowed(t, r, b)
	press(r, 0, false)
	press(r, 0, true)
	if b.Bent != 0 || b.Skips != 0 || r.Hero.Deeds.Counts[bristleKey] != 0 {
		t.Errorf("%d bent by the basic attack", b.Bent)
	}
}

func TestBroomFalls(t *testing.T) {
	r, b := ring[*Broom](t, newBroom)
	shadowed(t, r, b)
	r.Enemy.HP = 1
	press(r, r.Hero.chain("basic_heavy"), false)
	r.fallen()
	if b.Shadow() != 0 || b.Ripe() || b.Sweeping() || b.Bent != 1 {
		t.Errorf("the fallen broom still sweeps: %+v", b)
	}
}
