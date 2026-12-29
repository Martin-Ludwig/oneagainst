package core

import (
	"testing"
	"time"
)

// heavy gives a fighter a big move in this chain.
func heavy(f *Fighter, i int) {
	s := &Skill{ID: "heavy", Name: "Heavy", Slot: f.Chains[i].Skill.Slot, Stages: []Move{
		{Name: "Heavy", Time: 2 * time.Second, Big: true, Effects: []Effect{{Do: doDamage, Amount: 20}}},
	}}
	s.link()
	f.Chains[i].Skill, f.Chains[i].Cooldown = s, 0
}

// pillowFight is a fight with the Pillow in which both have a big move in chain 1.
func pillowFight(t *testing.T) (*Run, *SleeplessPillow) {
	r, p := ring[*SleeplessPillow](t, newPillow)
	heavy(&r.Hero, 1)
	heavy(&r.Enemy.Fighter, 1)
	r.Hero.Bar.Move, r.Enemy.Bar.Move = nil, nil
	return r, p
}

func theirs(r *Run, i int) {
	r.Enemy.land(i, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
}

func TestLightMovesStirNothing(t *testing.T) {
	r, p := pillowFight(t)
	for _, early := range []bool{false, true} {
		press(r, 0, early)
		theirs(r, 0)
	}
	if p.Ours.On || p.Theirs.On {
		t.Errorf("feathers on %v and %v", p.Ours.On, p.Theirs.On)
	}
}

func TestFeathersSlowOneMove(t *testing.T) {
	r, p := pillowFight(t)
	light := r.Enemy.Chains[0].Next()
	usual := r.Enemy.speed(light)
	press(r, 1, false)
	r.Hero.Chains[1].Cooldown = 0
	press(r, 1, false)
	if !p.Theirs.On || r.Enemy.speed(light) != usual-featherSlow {
		t.Fatalf("speed %d after two heavy moves, %d before", r.Enemy.speed(light), usual)
	}
	theirs(r, 0)
	if p.Theirs.On || r.Enemy.speed(light) != usual {
		t.Error("a second move is slow as well")
	}
}

func TestFeathersOnUsAreUsedByTheBasicAttack(t *testing.T) {
	r, p := pillowFight(t)
	m := r.Hero.Chains[0].Next()
	usual := r.Hero.speed(m)
	theirs(r, 1)
	if !p.Ours.On || r.Hero.speed(m) != usual-featherSlow {
		t.Fatalf("speed %d, %d before", r.Hero.speed(m), usual)
	}
	press(r, 0, false)
	if p.Ours.On || r.Hero.speed(m) != usual {
		t.Error("the basic attack leaves them")
	}
}

func TestTheMoveInTheBarIsNotTheNextOne(t *testing.T) {
	r, p := pillowFight(t)
	light := r.Enemy.Chains[0].Next()
	usual := r.Enemy.speed(light)
	r.Enemy.Bar.start(light, time.Minute)
	r.Enemy.Bar.Charged = time.Second
	press(r, 1, false)
	if r.Enemy.speed(light) != usual {
		t.Error("the running move is slowed")
	}
	theirs(r, 0)
	if !p.Theirs.On || r.Enemy.speed(light) != usual-featherSlow {
		t.Error("the one after it is not slowed")
	}
	theirs(r, 0)
	if p.Theirs.On {
		t.Error("they stay")
	}

	// A move that is thrown away counts for nothing.
	r.Enemy.Bar.start(light, time.Minute)
	r.Enemy.Bar.Charged = time.Second
	r.Hero.Chains[1].Cooldown = 0
	press(r, 1, false)
	r.Enemy.Bar.Move = nil
	letPass(r, frame)
	if !p.Theirs.On || r.Enemy.speed(light) != usual-featherSlow {
		t.Error("the move after a dropped one is not slowed")
	}
}

func TestFeathersSlowTheBar(t *testing.T) {
	r, p := pillowFight(t)
	press(r, 1, false)
	for r.Intro > 0 || r.Enemy.Bar.Move == nil {
		r.Update(Input{}, frame)
	}
	before, speed := r.Enemy.Bar.Charged, r.Enemy.speed(r.Enemy.Bar.Move)
	r.Update(Input{}, frame)
	if got, want := r.Enemy.Bar.Charged-before, frame*time.Duration(speed)/100; got != want || !p.Theirs.On || speed >= 100 {
		t.Errorf("the bar moved %v, want %v at %d", got, want, speed)
	}
}

func TestAParriedMoveBringsNoFeathers(t *testing.T) {
	r, p := pillowFight(t)
	r.Enemy.Parried = true
	theirs(r, 1)
	if p.Ours.On {
		t.Error("feathers after a parry")
	}
}

func TestThePillowGetsThin(t *testing.T) {
	r, p := pillowFight(t)
	if r.Enemy.edge(foeSpeed, heroSpeed) != 0 || r.Enemy.edge(foeForce, heroForce) != 0 {
		t.Fatal("it begins with something")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, 2*frame)
	if !p.Thin || r.Enemy.edge(foeSpeed, heroSpeed) != thinFast || r.Enemy.edge(foeForce, heroForce) != -thinSoft {
		t.Errorf("thin %v, speed %d, force %d", p.Thin, r.Enemy.edge(foeSpeed, heroSpeed), r.Enemy.edge(foeForce, heroForce))
	}
	if len(r.Enemy.said) != 1 {
		t.Error("it says nothing")
	}
}

// corridorRun is a run of the corridor on this profile.
func corridorRun(g *Game) *Run {
	a := nightAreas[0]
	a.Words, a.Hails = nil, nil
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	return r
}

// win lets the foe that stands fall and brings the next one.
func win(r *Run) {
	r.Enemy.HP = 0
	r.fallen()
	r.cleared()
}

func TestTheLinesThroughTheDoors(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	r := corridorRun(g)
	for i := range 5 {
		win(r)
		if r.Twist.Text != doorLines[i] || r.pause != stagePause {
			t.Fatalf("after fight %d: %q", i+1, r.Twist.Text)
		}
		r.next()
	}
	r = corridorRun(g) // the run was lost
	for i := 5; i < len(doorLines); i++ {
		win(r)
		if r.Twist.Text != doorLines[i] || g.Profile.DoorLines() != i+1 {
			t.Fatalf("%q, want line %d", r.Twist.Text, i+1)
		}
		r.next()
	}
	r = corridorRun(g)
	win(r)
	if r.Twist.Text != "" || g.Profile.DoorLines() != len(doorLines) {
		t.Errorf("a thirteenth line: %q", r.Twist.Text)
	}
}

func TestALineIsHeardBeforeTheParcel(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	r := corridorRun(g)
	r.Road = &Road{Foe: r.Area.Enemies[0], Drifted: true, Parcel: ScrapParcel}
	win(r)
	if r.Twist.Text != doorLines[0] {
		t.Fatalf("%q hides the line", r.Twist.Text)
	}
	for age := time.Duration(0); age < TwistShown; age += frame {
		r.Update(Input{}, frame)
	}
	if r.Twist.Text != ScrapParcel.Name() || !r.Twist.Shown() {
		t.Errorf("%q instead of the parcel", r.Twist.Text)
	}
}

func TestTheBossNeedsNoLines(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	r := corridorRun(g)
	r.Stage = r.Area.Stages - 1
	r.next()
	if !r.Enemy.Boss {
		t.Fatal("no boss")
	}
	win(r)
	if r.Outcome != Won || g.Profile.DoorLines() != 0 {
		t.Errorf("%v with %d lines", r.Outcome, g.Profile.DoorLines())
	}
}
