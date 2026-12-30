package core

import (
	"slices"
	"testing"
	"time"
)

func boutOf(r *Run) *Bout {
	return &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: frame, Rng: r.game.rng}
}

// run lets the whole fight go on, with whatever is loading.
func run(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		r.Update(Input{}, frame)
	}
}

func TestTracksInTheSnow(t *testing.T) {
	r, x := ring[*Tracks](t, newTracks)
	press(r, 0, false)
	if press(r, 0, true); x.Here != 0 {
		t.Fatal("the basic attack leaves a track")
	}
	i := r.Hero.chain("basic_heavy")
	b := boutOf(r)
	// begin starts the skill so long after a move of the foe, and it lands much later.
	begin := func(after time.Duration) {
		x.Struck(b, Blow{})
		b.Dt = after
		x.Pass(b)
		r.Hero.Bar.Move, r.Hero.Energy, r.Hero.Chains[i].Cooldown = nil, MaxEnergy, 0
		r.Hero.press(i, &r.Enemy.Fighter)
		if r.Hero.Bar.Move == nil {
			t.Fatal("nothing loads")
		}
		b.Dt = frame
		x.Pass(b)
		b.Dt = 3 * time.Second
		x.Pass(b)
		press(r, i, false)
		r.Hero.Bar.Move = nil
	}
	if begin(2 * time.Second); x.Here != 0 {
		t.Error("a late one leaves a track at once")
	}
	if begin(2 * time.Second); x.Here != 1 {
		t.Errorf("%d tracks, every second one leaves one", x.Here)
	}
	if begin(500 * time.Millisecond); x.Here != 2 {
		t.Errorf("%d tracks after a quick one", x.Here)
	}
	if begin(500 * time.Millisecond); x.Here != 3 {
		t.Errorf("%d tracks, both at once are only one", x.Here)
	}
	if n := r.Hero.Deeds.Counts[tracksKey]; n != 3 {
		t.Errorf("%d are counted", n)
	}
}

func TestCostlyMovesCount(t *testing.T) {
	r, _ := ring[*Costs](t, newCosts)
	press(r, 0, true)
	press(r, r.Hero.chain("basic_heavy"), false)
	if n := r.Hero.Deeds.Counts[bigHitKey]; n != 1 {
		t.Errorf("%d are counted", n)
	}
}

func TestTheEraserWipes(t *testing.T) {
	r, e := ring[*Eraser](t, newEraser)
	press(r, 0, true)
	if e.Braked || e.Wiped < time.Hour {
		t.Fatal("the basic attack does something")
	}
	b := boutOf(r)
	wipes := func(damage int) int {
		e.Feel(b, Blow{Damage: damage, Move: &Move{}})
		r.Enemy.HP, e.Clock = 100, 0
		b.Dt = WipesEvery - WipesShows - frame
		e.Pass(b)
		if e.Lowers {
			t.Error("the plow is down too early")
		}
		b.Dt = frame
		if e.Pass(b); !e.Lowers {
			t.Error("nobody sees it coming")
		}
		b.Dt = WipesShows
		e.Pass(b)
		return r.Enemy.HP - 100
	}
	if n := wipes(10); n != 5 {
		t.Errorf("%d HP back after a hit of 10", n)
	}
	if n := wipes(9999); n != wipesMost {
		t.Errorf("%d HP back after a huge hit", n)
	}
	tracks := &Tracks{Here: TracksSlow - 1}
	r.Enemy.Tricks = append(r.Enemy.Tricks, tracks)
	if wipes(10); e.Braked {
		t.Error("it brakes too early")
	}
	tracks.Here = TracksSlow
	r.Enemy.HP, e.Clock = 100, WipesEvery
	e.Feel(b, Blow{Damage: 20, Move: &Move{}})
	if e.Pass(b); !e.Braked || e.Lowers || r.Enemy.HP != 100 || e.Edges().FoeSpeed != -eraserSlow {
		t.Errorf("%+v with %d HP", e, r.Enemy.HP)
	}
}

// hats is a fight with the Reflection, with as many HP as it really has.
func hats(t *testing.T) (*Run, *Reflection) {
	r, x := ring[*Reflection](t, newReflection)
	// It needs the chains of the boss.
	r.Enemy.Chains = []Chain{r.Enemy.Chains[0], {Skill: reflectionSkills[1]}}
	reflectionSkills[1].link()
	r.Enemy.MaxHP, r.Enemy.HP = 300, 300
	x.Begin(boutOf(r))
	return r, x
}

func TestNoHitSkipsAHat(t *testing.T) {
	r, x := hats(t)
	if press(r, 0, true); x.Hat != GreenHat || x.Edges() != (Edges{FoeSpeed: greenFaster, FoeForce: -greenSofter}) {
		t.Fatalf("%+v", x)
	}
	b := boutOf(r)
	b.Harm(9999)
	x.Feel(b, Blow{Move: &Move{}, Pressed: true})
	if r.Enemy.HP != 200 || x.Hat != HornHat || !slices.Contains(r.Enemy.said, textSignHere) {
		t.Fatalf("hat %d with %d HP", x.Hat, r.Enemy.HP)
	}
	b.Harm(9999)
	x.Pass(b)
	if r.Enemy.HP != 100 || x.Hat != BobbleHat || !slices.Contains(r.Enemy.said, textOnlyHums) || x.Edges().FoeForce != -bobbleSoft {
		t.Fatalf("hat %d with %d HP", x.Hat, r.Enemy.HP)
	}
	b.Harm(9999)
	if r.Enemy.Alive() {
		t.Error("the last hat does not fall")
	}
}

func TestTheHornAndTheBobble(t *testing.T) {
	r, x := hats(t)
	b := boutOf(r)
	b.Dt = 10 * time.Second
	if x.Pass(b); x.Raised || r.Enemy.Bar.Move != nil {
		t.Fatal("the green hat has a horn")
	}
	r.Enemy.HP = 200
	b.Dt = frame
	x.Pass(b)
	b.Dt = HornEvery - hornShows
	if x.Pass(b); !x.Raised || r.Enemy.Bar.Move != nil {
		t.Fatal("it does not raise the horn a second before")
	}
	b.Dt = hornShows
	if x.Pass(b); r.Enemy.Bar.Move == nil || !r.Enemy.Bar.Move.Big || !x.Raised {
		t.Fatal("no call")
	}
	r.Enemy.HP, r.Enemy.Bar.Move = 100, nil
	x.Feel(b, Blow{Move: &Move{}})
	b.Dt = BobbleEvery
	if x.Pass(b); !x.Ready {
		t.Fatal("the bobble is not ready")
	}
	hp := r.Enemy.HP
	if press(r, 0, false); r.Enemy.HP != hp || x.Ready {
		t.Error("it does not catch the basic attack")
	}
	if press(r, 0, false); r.Enemy.HP >= hp {
		t.Error("it catches twice")
	}
	x.Ready, hp = true, r.Enemy.HP
	if press(r, r.Hero.chain("basic_heavy"), false); r.Enemy.HP >= hp || !x.Ready {
		t.Error("it catches a skill")
	}
}

// colonel is a fight with Latch, with as many HP as he really has.
func colonel(t *testing.T) (*Run, *Latch) {
	r, l := ring[*Latch](t, newLatch)
	r.Enemy.MaxHP, r.Enemy.HP = 450, 450
	return r, l
}

func locked(r *Run) (which []int) {
	for i, c := range r.Hero.Chains {
		if c.Shut > 0 {
			which = append(which, i)
		}
	}
	return which
}

func TestTheColonelLocksOneSkill(t *testing.T) {
	r, l := colonel(t)
	knot := &Knot{Tied: true}
	r.Enemy.Tricks = append(r.Enemy.Tricks, knot)
	press(r, 0, true)
	if len(locked(r)) != 0 || l.Loud != 0 {
		t.Fatal("the basic attack does something")
	}
	if run(r, frame); knot.Turns != KnotTurns || !slices.Contains(r.Enemy.said, textLoudEverybody) {
		t.Errorf("%d turns, said %v", knot.Turns, r.Enemy.said)
	}
	knot.Tied, l.Clock = false, locksEvery
	run(r, frame)
	which := locked(r)
	if len(which) != 1 || which[0] == 0 || !slices.Contains(r.Enemy.said, textThatOneShut) {
		t.Fatalf("locked %v", which)
	}
	c := &r.Hero.Chains[which[0]]
	before := c.Shut
	if press(r, r.Hero.chain("basic_heavy"), false); c.Shut != before-lockShorter {
		t.Errorf("%v left of %v", c.Shut, before)
	}
	c.Shut = LocksFor
	l.pulled(boutOf(r))
	if len(locked(r)) != 0 || l.Fell < time.Hour {
		t.Error("a shared move does not burst it, or brings the snow too early")
	}
}

func TestFewSkillsAreLockedEverySecondTime(t *testing.T) {
	r, l := colonel(t)
	for i := 3; i < len(r.Hero.Chains); i++ {
		r.Hero.Chains[i].Empty = true
	}
	n := 0
	for range 6 {
		unlock(boutOf(r))
		if l.lock(boutOf(r)); len(locked(r)) > 0 {
			n++
		}
	}
	if n != 3 {
		t.Errorf("%d locks in 6 tries", n)
	}
}

func TestALockOnWhatLoads(t *testing.T) {
	r, _ := colonel(t)
	i := r.Hero.chain("basic_heavy")
	r.Hero.press(i, &r.Enemy.Fighter)
	r.Hero.Chains[i].Shut = LocksFor
	move := r.Hero.Bar.Move
	if move == nil {
		t.Fatal("nothing loads")
	}
	for range 600 {
		if r.Hero.Bar.Move != move {
			break
		}
		r.Update(Input{}, frame)
	}
	if r.Hero.Last.Move != move && r.Hero.Chains[i].Cooldown == 0 {
		t.Error("it may not finish")
	}
}

func TestTheSlopeAndTheDoors(t *testing.T) {
	r, l := colonel(t)
	i := r.Hero.chain("basic_heavy")
	press(r, i, false)
	if press(r, i, false); l.Doors != 0 || l.Fell < time.Hour {
		t.Fatal("snow above two thirds")
	}
	r.Enemy.HP = 299
	run(r, frame)
	if l.Part != 2 || !slices.Contains(r.Enemy.said, textWholeSlope) {
		t.Fatalf("%+v", l)
	}
	if press(r, i, false); l.Doors != 0 {
		t.Error("one costly skill is enough")
	}
	hp, hero := r.Enemy.HP, r.Hero.HP
	b := boutOf(r)
	l.Feel(b, Blow{Move: &r.Hero.Chains[i].Skill.Stages[0], Pressed: true})
	if hp-r.Enemy.HP != slideHits || r.Hero.HP != hero || l.Still != Pause(slideStops) || l.Doors != 1 {
		t.Fatalf("%d damage, %+v", hp-r.Enemy.HP, l)
	}
	if !l.Pass(b) {
		t.Error("his bar goes on")
	}
	if l.pulled(b); l.Doors != 2 || !slices.Contains(r.Enemy.said, textMyChimney) {
		t.Error("a shared move does not bring the snow at once")
	}
}

func TestTheLastThird(t *testing.T) {
	r, l := colonel(t)
	r.Hero.Chains[1].Shut = LocksFor
	b := boutOf(r)
	b.Harm(320)
	l.Pass(b)
	if l.Part != 3 || l.Doors != 2 || len(locked(r)) != 0 || l.Edges().FoeSpeed != lastFaster {
		t.Fatalf("%+v, locked %v", l, locked(r))
	}
	l.Clock = locksEvery
	if l.Pass(b); len(locked(r)) != 0 {
		t.Error("he still locks")
	}
}

func TestOneHitOpensBothDoors(t *testing.T) {
	r, l := colonel(t)
	r.Hero.Chains[1].Shut = LocksFor
	b := boutOf(r)
	b.Harm(9999)
	if l.Won(b); l.Doors != 2 || len(locked(r)) != 0 {
		t.Errorf("%+v", l)
	}
}
