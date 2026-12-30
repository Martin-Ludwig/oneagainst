package core

import (
	"slices"
	"testing"
	"time"
)

// foeLands lands a move of the foe, big or usual, and lets the tricks see it.
func foeLands(r *Run, big bool) {
	s := &Skill{ID: "test_foe", Name: "Test", Slot: Free, Stages: []Move{{Name: "Test", Time: time.Second, Big: big, Effects: []Effect{{Do: doDamage, Amount: 10}}}}}
	s.link()
	old := r.Enemy.Chains[1]
	r.Enemy.Chains[1] = Chain{Skill: s}
	r.Enemy.land(1, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
	r.Enemy.Chains[1] = old
}

// pressable is a skill that does damage, costly or not, of the given hero if not Nobody.
func pressable(t *testing.T, r *Run, i int, costly bool, who Hero) {
	t.Helper()
	energy, amount := 2, 10
	if costly {
		energy = -2
	}
	piece := slices.IndexFunc(Pieces[1:], func(p Piece) bool { return p.Hers == (who == Riva) }) + 1
	old := Skills
	kind := old[slices.IndexFunc(old, func(s *Skill) bool { return PieceFor(s) == piece })]
	s := *kind
	s.Lasting, s.Stages = nil, []Move{{Name: "Test", Time: time.Second, Energy: energy, Effects: []Effect{{Do: doDamage, Amount: amount}}}}
	s.link()
	r.Hero.Chains[i] = Chain{Skill: &s}
	r.Hero.Energy = 5
	if heroOf(&s) != who {
		t.Fatalf("the skill is of %v, want %v", heroOf(&s), who)
	}
}

func TestBellsRing(t *testing.T) {
	r, l := ring[*Bells](t, newBells)
	press(r, 0, false)
	press(r, 0, true)
	foeLands(r, false)
	if l.Rung != 0 {
		t.Fatal("a usual move or the basic attack rings")
	}
	r.Hero.states[Shield] = state{n: 9999}
	if foeLands(r, true); l.Rung != 0 {
		t.Error("a swallowed move rings")
	}
	r.Hero.states[Shield] = state{}
	r.Enemy.Parried, r.Enemy.Weight = true, 1
	if foeLands(r, true); l.Rung != 0 {
		t.Error("a parried move rings")
	}
	r.Enemy.Parried = false
	foeLands(r, true)
	l.robbed(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, nil)
	if l.Rung != 0 || !l.Stopped || r.Hero.Deeds.Counts[quietKey] != 0 {
		t.Errorf("a stolen move leaves %d bells, stopped %v", l.Rung, l.Stopped)
	}
	foeLands(r, true)
	if foeLands(r, true); l.Rung != BellsMost {
		t.Errorf("%d bells ring", l.Rung)
	}
	l.Begin(nil)
	if l.Rung != 0 {
		t.Error("two ringing bells do not fall silent")
	}
	l.robbed(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, nil)
	if r.Hero.Deeds.Counts[quietKey] != 1 {
		t.Error("a theft before the bell does not count")
	}
}

func TestTheBellsCallAGuard(t *testing.T) {
	a := cabinetAreas[0]
	g := NewGame(Options{Store: &memStore{}})
	r := started(g, a)
	r.Area.Stages = a.Stages // started leaves only one fight
	r.Hero.HP, r.Hero.MaxHP = 9999, 9999
	l := r.place[0].(*Bells)
	win := func() {
		r.Enemy.HP = 0
		r.fallen()
		r.cleared()
		r.next()
	}
	win()
	if r.Guard {
		t.Fatal("a guard after the first fight")
	}
	win()
	if !r.Guard || !l.Guard || r.Stage != 2 {
		t.Fatalf("no first guard: %v at stage %d", r.Guard, r.Stage)
	}
	win()
	if r.Guard || r.Hero.Deeds.Counts[guardKey] != 1 || r.Hero.Deeds.Counts[silentKey] != 3 {
		t.Errorf("after the guard: %v, %v", r.Guard, r.Hero.Deeds.Counts)
	}
	foeLands(r, true)
	foeLands(r, true)
	win()
	if !r.Guard || l.Rung != 0 || r.Hero.Deeds.Counts[silentKey] != 3 {
		t.Errorf("two bells: guard %v, %d still ring", r.Guard, l.Rung)
	}
}

func TestNoGuardBeforeTheBoss(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Seen = append(g.Profile.Seen, firstGuardSeen)
	r := started(g, cabinetAreas[0])
	r.Area.Stages = 10
	r.Stage = r.Area.Stages - 1
	r.place[0].(*Bells).Rung = BellsMost
	if r.guarded() {
		t.Error("a guard comes before the boss")
	}
}

func TestTheKillingMoveRings(t *testing.T) {
	r, l := ring[*Bells](t, newBells)
	r.Hero.HP = 1
	foeLands(r, true)
	letPass(r, 2*frame)
	if l.Rung != 1 || r.Outcome != Lost {
		t.Errorf("%d bells, outcome %v", l.Rung, r.Outcome)
	}
}

func TestTheAttendantHandsOutNumbers(t *testing.T) {
	r, a := ring[*Attendant](t, newAttendant)
	press(r, 0, true)
	if letPass(r, handsInEvery-time.Second); a.Taken != 0 {
		t.Fatal("too early")
	}
	letPass(r, time.Second+2*frame)
	i := a.Taken
	if i == 0 || !a.Hung || r.Hero.CanPress(i) {
		t.Fatalf("nothing is taken: %+v", a)
	}
	press(r, 0, true)
	if a.Taken != i {
		t.Error("the basic attack brings it back")
	}
	r.Hero.Chains[i].Cooldown = time.Minute
	if letPass(r, HandsInFor); a.Taken != 0 || r.Hero.Chains[i].Rests || r.Hero.Chains[i].Cooldown != 0 {
		t.Errorf("it does not come back ready: %+v", a)
	}
	letPass(r, handsInEvery-HandsInFor)
	i = a.Taken
	other := 1 + i%(len(r.Hero.Chains)-1)
	pressable(t, r, other, true, Tau)
	if press(r, other, false); a.Taken != 0 || r.Hero.Chains[i].Rests {
		t.Error("a costly hit does not bring it back")
	}
	letPass(r, handsInEvery)
	i = a.Taken
	r.Enemy.HP = 0
	if letPass(r, frame); i == 0 || r.Hero.Chains[i].Rests {
		t.Error("she keeps it after losing")
	}
}

func TestALoadingSkillIsFinishedFirst(t *testing.T) {
	r, a := ring[*Attendant](t, newAttendant)
	for i := 2; i < len(r.Hero.Chains); i++ {
		r.Hero.Chains[i].Empty = true
	}
	pressable(t, r, 1, false, Tau)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: handsInEvery, Rng: r.game.rng}
	r.Hero.press(1, &r.Enemy.Fighter)
	if a.Pass(b); a.Taken != 1 || a.Hung || r.Hero.Chains[1].Rests {
		t.Fatalf("a loading skill: %+v", a)
	}
	r.Hero.Bar.Move, b.Dt = nil, frame
	if a.Pass(b); !a.Hung || !r.Hero.Chains[1].Rests {
		t.Error("the number does not follow")
	}
	// With only one skill it is only every second time.
	for _, taken := range []bool{false, true} {
		a.back(b)
		b.Dt = handsInEvery
		if a.Pass(b); (a.Taken > 0) != taken {
			t.Errorf("taken %v, want %v", a.Taken > 0, taken)
		}
	}
}

func TestTheClauseHasExceptions(t *testing.T) {
	r, c := ring[*Clause](t, newClause)
	hit := func(i int) int {
		r.Enemy.HP, r.Hero.Energy, r.Hero.Waiting = r.Enemy.MaxHP, 5, nil
		r.Hero.Chains[i].Cooldown = 0
		press(r, i, false)
		return r.Enemy.MaxHP - r.Enemy.HP
	}
	third := func(n int) {
		r.Enemy.HP = r.Enemy.MaxHP * n / 3
		letPass(r, frame)
		r.Enemy.HP = r.Enemy.MaxHP
	}
	pressable(t, r, 1, false, Tau)
	pressable(t, r, 2, true, Tau)
	pressable(t, r, 3, false, Riva)
	press(r, 0, true)
	plain := hit(2)
	press(r, 0, true)
	if r.Hero.Deeds.Counts[exceptionKey] != 0 || c.Golden[2] {
		t.Fatal("the basic attack makes an exception")
	}
	hit(1)
	if !c.Golden[2] || c.Golden[1] {
		t.Errorf("golden: %v", c.Golden)
	}
	if more := hit(2); more <= plain || r.Hero.Deeds.Counts[exceptionKey] != 1 {
		t.Errorf("no big moves: %d and %d", plain, more)
	}
	third(2)
	if c.Rule != 1 {
		t.Fatal("the second rule does not come")
	}
	hit(2)
	plain = hit(1)
	hit(3)
	if !c.Golden[1] || hit(1) <= plain {
		t.Error("no small moves, except after Riva")
	}
	third(1)
	hit(1)
	plain = hit(1)
	hit(3)
	if c.Rule != 2 || !c.Golden[1] || c.Golden[3] || hit(1) <= plain {
		t.Error("nobody goes twice, except after the other one")
	}
}

func TestMrTareWeighs(t *testing.T) {
	r, s := ring[*Tare](t, newTare)
	press(r, 0, true)
	foeLands(r, false)
	if s.His != 0 || s.Ours != 0 {
		t.Fatal("something is on the scales")
	}
	pressable(t, r, 1, true, Tau)
	press(r, 1, false)
	foeLands(r, true)
	if s.His != 2 || s.Ours != 1 {
		t.Fatalf("%d and %d", s.His, s.Ours)
	}
	weigh := func(theirs bool) int { return s.Weigh(nil, Blow{Move: &Move{}, Damage: 100, Theirs: theirs}) }
	if weigh(false) != 105 || weigh(true) != 100 {
		t.Errorf("%d and %d", weigh(false), weigh(true))
	}
	if s.His, s.Ours = 12, 2; weigh(false) != 125 {
		t.Errorf("more than the most: %d", weigh(false))
	}
	if s.Ours = 12; weigh(false) != 100 || weigh(true) != 100 {
		t.Error("a tie is not a tie")
	}
	// A costly hit stops the swap.
	s.His, s.Ours = 6, 2
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, time.Second)
	press(r, 1, false)
	if letPass(r, SwapShows); s.His != 8 || s.Turning != 0 { // the foe goes on, so only his side is sure
		t.Errorf("stopped: %d and %d", s.His, s.Ours)
	}

	r, s = ring[*Tare](t, newTare)
	s.His, s.Ours = 1, 6
	r.Enemy.Halt = time.Hour // so that nothing else is put on the scales
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, SwapShows+2*frame)
	if s.His != 6 || s.Ours != 1 || weigh(false) != 125 || weigh(true) != 100 {
		t.Errorf("after the swap: %d and %d", s.His, s.Ours)
	}
	if letPass(r, 2*SwapShows); s.His != 6 || s.Fast {
		t.Error("he swaps twice, or hurries early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 4
	if letPass(r, frame); s.Edges().FoeSpeed != tareFaster {
		t.Error("he does not hurry below a third")
	}
}
