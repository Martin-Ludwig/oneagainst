package core

import (
	"strings"
	"testing"
	"time"
)

// pinchRing is a fight with the boss of a place of this act, with its real rules. Neither
// side can lose it by accident.
func pinchRing[T Trick](t *testing.T, a Area) (*Run, *Salt, T) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	var salt *Salt
	var boss T
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*Salt); ok {
			salt = x
		}
		if x, ok := x.(T); ok {
			boss = x
		}
	}
	if salt == nil || any(boss) == any(*new(T)) {
		t.Fatalf("the rules are %v", r.Enemy.Tricks)
	}
	return r, salt, boss
}

// bite lets the foe land a move, 0 is its basic attack.
func bite(r *Run, i int) {
	r.Enemy.land(i, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
}

func TestSaltOnBothSides(t *testing.T) {
	r, s, _ := pinchRing[*Salt](t, pinchAreas[1])
	if s.Foe != saltStarts || s.Heroes != 0 {
		t.Fatalf("the run begins with %d and %d grains", s.Foe, s.Heroes)
	}
	press(r, 0, false)
	if press(r, 0, true); s.Foe != saltStarts+2 || r.Hero.Deeds.Counts[rinseKey] != 0 {
		t.Errorf("%d grains after two basic attacks, %d washes", s.Foe, r.Hero.Deeds.Counts[rinseKey])
	}
	for range saltMost + 2 {
		bite(r, 0)
	}
	if s.Heroes != saltMost || r.Hero.edge(foeSpeed, heroSpeed) != saltHero {
		t.Errorf("%d grains on the heroes", s.Heroes)
	}
	if !r.game.Profile.has(saltSeen) {
		t.Error("nobody says that the salt holds them up")
	}
	big := Blow{Move: r.Enemy.Chains[1].Next(), Pressed: true, Theirs: true, Damage: 100}
	if n := s.Weigh(nil, big); n != 100+washFoe*saltMost {
		t.Errorf("their costly hit does %d", n)
	}
	if bite(r, 1); s.Heroes != 1 {
		t.Errorf("%d grains on the heroes after a costly hit, want 1", s.Heroes)
	}
}

func TestSaltWashedOffTheFoe(t *testing.T) {
	r, s, _ := pinchRing[*Salt](t, pinchAreas[1])
	costly := r.Hero.chain("basic_heavy")
	s.Foe = saltMost
	if r.Enemy.edge(foeSpeed, heroSpeed) != saltFoe {
		t.Error("a full load does not hurry the foe")
	}
	hit := Blow{Move: r.Hero.Chains[costly].Next(), Pressed: true, Damage: 100}
	if n := s.Weigh(nil, hit); n != 100+washHero*saltMost {
		t.Errorf("our costly hit does %d", n)
	}
	if press(r, costly, false); s.Foe != 1 {
		t.Errorf("%d grains after a costly hit, want one", s.Foe)
	}
	press(r, costly, false)
	if d := r.Hero.Deeds.Counts; d[rinseKey] != 2 || d[rinsedKey] != 1 {
		t.Errorf("counted %d washes and %d full ones", d[rinseKey], d[rinsedKey])
	}
}

func TestOneGrainForAMoveWithSeveralHits(t *testing.T) {
	r, s, _ := pinchRing[*Salt](t, pinchAreas[1])
	r.Hero.Chains[1].Skill = &Skill{ID: "twice", Name: "Twice", Stages: []Move{{Name: "Twice", Time: time.Second, Effects: []Effect{{Do: doDamage, Amount: 4, Hits: 3}, {Do: doDamage, Amount: 4}}}}}
	r.Hero.Chains[1].Skill.link()
	if press(r, 1, false); s.Foe != saltStarts+1 {
		t.Errorf("%d grains", s.Foe)
	}
}

func TestSaltStaysOnTheHeroes(t *testing.T) {
	a := pinchAreas[1]
	r := started(NewGame(Options{Store: &memStore{}}), a)
	var s *Salt
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*Salt); ok {
			s = x
		}
	}
	s.Heroes, s.Foe = 3, 4
	r.Enemy.HP = 1
	press(r, 0, false)
	r.next()
	if s.Heroes != 3 || s.Foe != 0 {
		t.Errorf("%d and %d grains for the next foe", s.Heroes, s.Foe)
	}
}

func TestTheSaltCellarIsShaken(t *testing.T) {
	r, s, c := pinchRing[*SaltCellar](t, pinchAreas[0])
	costly := r.Hero.chain("basic_heavy")
	press(r, 0, true)
	press(r, 0, false)
	if press(r, costly, false); c.Trickles != 0 {
		t.Error("one skill shakes it")
	}
	letPass(r, ShakeIn+frame)
	if press(r, costly, false); c.Trickles != 0 {
		t.Error("two skills far apart shake it")
	}
	letPass(r, ShakeIn/2)
	press(r, costly, false)
	letPass(r, frame)
	if c.Trickles == 0 || s.Foe != saltMost || r.Hero.edge(noEdge, heroForce) != trickleMore {
		t.Fatalf("it does not trickle: %d grains", s.Foe)
	}
	if r.Hero.Deeds.Counts[shakeKey] != 1 || r.Twist.Text != textLosingCount {
		t.Errorf("%d shakes, %q", r.Hero.Deeds.Counts[shakeKey], r.Twist.Text)
	}
	letPass(r, trickles/2)
	press(r, costly, false)
	press(r, costly, false)
	if c.Trickles != Pause(trickles) || r.Hero.Deeds.Counts[shakeKey] != 1 {
		t.Errorf("shaken again: %v left, %d counted", c.Trickles, r.Hero.Deeds.Counts[shakeKey])
	}
	if letPass(r, trickles+frame); c.Trickles != 0 || r.Hero.edge(noEdge, heroForce) != 0 {
		t.Error("it trickles for ever")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, TwistShown)
	if r.Twist.Text != textNineHundred {
		t.Errorf("%q at half of its HP", r.Twist.Text)
	}
}

func TestTheLampOfTheCatch(t *testing.T) {
	r, _, c := pinchRing[*Catch](t, pinchFinale)
	ours := func() int { return r.Hero.edge(foeForce, heroForce) }
	theirs := func() int { return r.Enemy.edge(foeForce, heroForce) }
	press(r, 0, true)
	if c.Lamp.Other || ours() != lampTaken || theirs() != lampOwn {
		t.Errorf("on him: %d and %d", ours(), theirs())
	}
	for c.Lamp.Left() > lampFlickers+2*frame {
		letPass(r, frame)
	}
	if c.Flickers {
		t.Error("it flickers too early")
	}
	if letPass(r, 3*frame); !c.Flickers {
		t.Error("it does not flicker")
	}
	letPass(r, lampFlickers)
	if !c.Lamp.Other || ours() != lampForce || theirs() != 0 || r.Twist.Text != textThatsMyLight {
		t.Errorf("on us: %d and %d, %q", ours(), theirs(), r.Twist.Text)
	}
}

func TestTheCatchFloatsAndGoesDark(t *testing.T) {
	r, s, c := pinchRing[*Catch](t, pinchFinale)
	costly := r.Hero.chain("basic_heavy")
	if letPass(r, frame); c.Floats || s.Foe != saltStarts {
		t.Fatal("it floats too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP * 6 / 10
	if letPass(r, frame); !c.Floats || s.Foe != saltMost {
		t.Fatalf("%d grains below two thirds", s.Foe)
	}
	press(r, costly, false)
	if letPass(r, washHolds-4*frame); s.Foe != 1 {
		t.Errorf("%d grains soon after a wash", s.Foe)
	}
	if letPass(r, 6*frame); s.Foe != saltMost {
		t.Errorf("%d grains when the wash is over", s.Foe)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 4
	letPass(r, frame)
	if !c.Out || c.Flickers || r.Hero.edge(foeForce, heroForce) != 0 || r.Enemy.edge(foeForce, heroForce) != 0 {
		t.Error("something still shines")
	}
	if letPass(r, lampEach*2); c.Flickers || s.Foe != saltMost {
		t.Error("it does not stay dark and afloat")
	}
}

// The challenge has to name the road on the right, where the stronger foe waits.
func TestTheRoadOfTheSaltChallenge(t *testing.T) {
	for _, a := range pinchAreas {
		for _, c := range a.Challenges {
			if hard := strings.ToLower(a.Forks.Names[1]); c.Key == "drifted" && !strings.Contains(strings.ToLower(c.Goal.Text), hard) {
				t.Errorf("%s: %q, but the harder road is %q", a.ID, c.Goal.Text, hard)
			}
		}
	}
}
