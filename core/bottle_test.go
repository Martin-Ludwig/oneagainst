package core

import (
	"testing"
	"time"
)

// roll lets the fight go on and keeps what the heroes load, unlike letPass.
func roll(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		r.Update(Input{}, frame)
	}
}

// untilBuilding goes on until he begins the next part.
func untilBuilding(t *testing.T, r *Run, s *Shipwright) {
	t.Helper()
	for s.Building > 0 {
		roll(r, frame)
	}
	for n := 0; s.Building == 0; n++ {
		if n > int(time.Minute/frame) {
			t.Fatal("he does not build")
		}
		roll(r, frame)
	}
}

// part lets him build one part to its end.
func part(t *testing.T, r *Run, s *Shipwright) {
	t.Helper()
	untilBuilding(t, r, s)
	for s.Building > 0 {
		roll(r, frame)
	}
}

// load presses a costly skill that hits, and lets it begin to load.
func load(t *testing.T, r *Run) {
	t.Helper()
	i := r.Hero.chain("basic_heavy")
	r.Hero.Energy, r.Hero.Chains[i].Cooldown = MaxEnergy, 0
	r.Hero.press(i, &r.Enemy.Fighter)
	if r.Hero.charging != i || r.Hero.Bar.Move == nil {
		t.Fatal("the skill does not load")
	}
	roll(r, frame)
}

func TestThreePartsInPeaceWin(t *testing.T) {
	r, s := ring[*Shipwright](t, newShipwright)
	part(t, r, s)
	part(t, r, s)
	if s.Parts != 2 || r.Outcome != Fighting {
		t.Fatalf("%d parts, %v", s.Parts, r.Outcome)
	}
	part(t, r, s)
	if s.Parts != 3 || r.Outcome != Won || r.Enemy.HP == 0 {
		t.Errorf("%d parts, %v", s.Parts, r.Outcome)
	}
	if n := r.game.Profile.Counts[finishedKey]; n != 1 {
		t.Errorf("finished %d times, want 1", n)
	}
}

func TestTheShipwrightKeepsHisTimes(t *testing.T) {
	r, s := ring[*Shipwright](t, newShipwright)
	for r.Intro > 0 {
		roll(r, frame)
	}
	clock := func(until func() bool) (d time.Duration) {
		for ; !until() && d < time.Minute; d += frame {
			roll(r, frame)
		}
		return d
	}
	near := func(got, want time.Duration) bool { return got > want-3*frame && got < want+3*frame }
	s.Wait = buildsFirst
	if d := clock(func() bool { return s.Reaching }); !near(d, buildsFirst-reachesFor) {
		t.Errorf("he reaches after %v", d)
	}
	if d := clock(func() bool { return s.Building > 0 }); !near(d, reachesFor) || s.Reaching {
		t.Errorf("he builds %v later", d)
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	charged := r.Enemy.Bar.Charged
	roll(r, time.Second)
	if r.Enemy.Bar.Move == nil || r.Enemy.Bar.Charged != charged {
		t.Error("his bar does not stand")
	}
	if d := clock(func() bool { return s.Building == 0 }); !near(d+time.Second, BuildsFor) {
		t.Errorf("he builds for %v", d+time.Second)
	}
	if d := clock(func() bool { return s.Building > 0 }); !near(d, buildsEvery) {
		t.Errorf("the next part comes after %v", d)
	}
}

func TestADisturbedPartComesToNothing(t *testing.T) {
	r, s := ring[*Shipwright](t, newShipwright)
	part(t, r, s)
	part(t, r, s)
	untilBuilding(t, r, s)
	usual := r.Enemy.edge(foeForce, heroForce)
	load(t, r)
	load(t, r)
	if !s.Spoiled || !s.Cross || r.Enemy.edge(foeForce, heroForce) != usual+crossForce {
		t.Fatalf("spoiled %v, cross %v", s.Spoiled, s.Cross)
	}
	if len(r.Enemy.said) != 1 || r.Enemy.said[0] != textHoldingRope {
		t.Errorf("he says %q", r.Enemy.said)
	}
	for s.Building > 0 {
		roll(r, frame)
	}
	if s.Parts != 2 || r.Outcome != Fighting {
		t.Fatalf("%d parts, %v", s.Parts, r.Outcome)
	}
	for range int(buildsEvery / frame) {
		if !s.Cross || s.Building > 0 {
			break
		}
		roll(r, frame)
	}
	if s.Cross || r.Enemy.edge(foeForce, heroForce) != usual {
		t.Error("he stays cross after his next move")
	}
	part(t, r, s)
	if s.Parts != 3 || r.Outcome != Won {
		t.Errorf("%d parts, %v", s.Parts, r.Outcome)
	}
}

func TestASkillThatLoadedBeforeDoesNotDisturb(t *testing.T) {
	r, s := ring[*Shipwright](t, newShipwright)
	for r.Intro > 0 {
		roll(r, frame)
	}
	s.Wait = 100 * time.Millisecond
	load(t, r)
	if s.Building > 0 {
		t.Fatal("he builds too early")
	}
	hp, costly := r.Enemy.HP, r.Hero.Bar.Move
	untilBuilding(t, r, s)
	for r.Hero.Bar.Move == costly {
		roll(r, frame)
	}
	if r.Hero.Last.Move != costly || s.Building == 0 || s.Spoiled || s.Cross || r.Enemy.HP >= hp {
		t.Errorf("it lands %v into the part, spoiled %v", BuildsFor-s.Building, s.Spoiled)
	}
}

func TestOnlyCostlySkillsDisturb(t *testing.T) {
	r, s := ring[*Shipwright](t, newShipwright)
	untilBuilding(t, r, s)
	press(r, 0, false)
	press(r, 0, true)
	roll(r, time.Second)
	free := &Move{Time: time.Second, Effects: []Effect{{Do: doDamage, Amount: 5}}}
	own := &Move{Time: time.Second, Energy: -2, Effects: []Effect{{Do: doApply, Status: Shield, Amount: 5, To: bySelf}}}
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	s.disturb(b, free)
	s.disturb(b, own)
	if s.Spoiled || s.Cross {
		t.Error("something disturbs him")
	}
	// One that lands at once is never in the bar.
	s.Feel(b, Blow{Pressed: true, Move: &Move{Energy: -2, Effects: free.Effects}})
	if !s.Spoiled {
		t.Error("a costly skill that lands at once does not disturb")
	}
}

func TestTheShipwrightMayFallWhileBuilding(t *testing.T) {
	r, s := ring[*Shipwright](t, newShipwright)
	part(t, r, s)
	part(t, r, s)
	untilBuilding(t, r, s)
	r.Enemy.HP = 1
	press(r, 0, false)
	roll(r, BuildsFor+time.Second)
	if r.Outcome != Won || s.Parts != 2 || r.game.Profile.Counts[finishedKey] != 0 {
		t.Errorf("%v with %d parts", r.Outcome, s.Parts)
	}
}

func TestNearlyAlmostAtHalfHP(t *testing.T) {
	r, _ := ring[*Shipwright](t, newShipwright)
	roll(r, time.Second)
	r.Enemy.HP = r.Enemy.MaxHP / 2
	roll(r, time.Second)
	if len(r.Enemy.said) != 1 || r.Enemy.said[0] != textNearlyAlmost {
		t.Errorf("he says %q", r.Enemy.said)
	}
}

// The knot of the act before holds here too, and what the two do together disturbs as well.
func TestTheStrikeOfTheTwoDisturbs(t *testing.T) {
	a := bottleAreas[0]
	if len(a.Also) != 1 {
		t.Fatal("the knot is missing")
	}
	if _, ok := a.Also[0]().(*Knot); !ok {
		t.Fatal("it is not the knot")
	}
	r, s := ring[*Shipwright](t, newShipwright)
	k := &Knot{Tied: true, Turns: KnotTurns}
	r.Enemy.Tricks = append(r.Enemy.Tricks, k)
	untilBuilding(t, r, s)
	load(t, r)
	if !s.Spoiled {
		t.Error("it does not disturb")
	}
}

// Once he has finished it, the usual fights there show the ship. He himself begins a new one.
func TestTheFinishedShipStaysBehindTheOthers(t *testing.T) {
	r, _ := ring[*Shipwright](t, newShipwright)
	r.Area, r.Enemy.Boss = bottleAreas[0], false
	if r.ShipDone() {
		t.Error("it is done too early")
	}
	r.game.Profile.Counts = map[string]int{finishedKey: 1}
	if !r.ShipDone() {
		t.Error("it is gone")
	}
	if r.Enemy.Boss = true; r.ShipDone() {
		t.Error("he has nothing left to build")
	}
}
