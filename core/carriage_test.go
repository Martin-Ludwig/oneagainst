package core

import (
	"slices"
	"testing"
	"time"
)

// carriage is a fight in the night train, with a boss if one is given. The foe only has its
// basic attack, so that nothing of its own wakes anybody.
func carriage(t *testing.T, boss func() Trick) (*Run, *Passengers) {
	t.Helper()
	r, p := ring[*Passengers](t, newPassengers)
	r.Enemy.Chains = r.Enemy.Chains[:1]
	for i, id := range []string{"basic_heavy", "basic_recovery", "basic_guard", "basic_blood"} {
		r.Hero.Chains[i+1] = Chain{Skill: SkillByID(id), pace: r.Hero.Chains[i+1].pace}
	}
	if boss != nil {
		x := boss()
		r.Enemy.Tricks = append([]Trick{x}, r.Enemy.Tricks...)
		r.Hero.against = r.Enemy.Tricks
		x.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	}
	return r, p
}

const (
	heavyButton = iota + 1
	healButton
	guardButton
)

// use presses a button and lets a frame go by.
func playFrame(r *Run, i int) {
	spend(r, i)
	letPass(r, frame)
}

func conductorOf(r *Run) *Conductor { return r.Enemy.Tricks[0].(*Conductor) }

func TestTheBasicAttackWakesNobody(t *testing.T) {
	for _, boss := range []func() Trick{nil, newSqueakyDoor, newConductor} {
		r, p := carriage(t, boss)
		press(r, 0, false)
		press(r, 0, true)
		if letPass(r, frame); p.Awake != 0 || r.Hero.Deeds.Counts[awakeKey] != 0 {
			t.Errorf("%d are awake", p.Awake)
		}
		if boss != nil {
			if c, ok := r.Enemy.Tricks[0].(*Conductor); ok && (c.Busy != 0 || c.Dodged < time.Hour) {
				t.Error("the Conductor minds the basic attack")
			}
		}
	}
}

func TestTheThirdOneMakesAllOfThemHiss(t *testing.T) {
	r, p := carriage(t, nil)
	for range 3 {
		spend(r, healButton)
	}
	if p.Awake != 3 || p.Hiss == 0 || r.Hero.Halt != hissStops {
		t.Fatalf("%d awake, hiss %v", p.Awake, p.Hiss)
	}
	if letPass(r, hissStops/2); p.Awake != 3 || p.Hiss == 0 || r.Enemy.Bar.Charged != 0 {
		t.Error("they are done too soon")
	}
	if letPass(r, hissStops); p.Awake != 0 || p.Hiss != 0 {
		t.Error("they do not go back to sleep")
	}
}

func TestTheLastBlowMakesThemHiss(t *testing.T) {
	r, p := carriage(t, nil)
	p.Awake, r.Enemy.HP = 2, 1
	spend(r, heavyButton)
	if r.Enemy.Alive() || p.Hiss == 0 {
		t.Fatal("nobody hisses")
	}
	r.fallen()
	if r.Hero.Deeds.Counts[asleepKey] != 1 {
		t.Error("the win does not count")
	}
	r.next()
	if p.Awake != 0 {
		t.Errorf("%d are awake in the next fight", p.Awake)
	}
}

func TestWhoIsAwakeStaysAwake(t *testing.T) {
	r, p := carriage(t, nil)
	spend(r, healButton)
	r.Enemy.HP = 1
	press(r, 0, false)
	r.fallen()
	r.next()
	if p.Awake != 1 || r.Hero.Deeds.Counts[asleepKey] != 0 {
		t.Errorf("%d awake, %d counted", p.Awake, r.Hero.Deeds.Counts[asleepKey])
	}
}

func TestTheBonusWaitsForASkillThatDoesDamage(t *testing.T) {
	r, p := carriage(t, nil)
	hit := func() int {
		hp := r.Enemy.HP
		r.Enemy.states = [statusCount]state{} // what the last hit left would count as well
		spend(r, heavyButton)
		return hp - r.Enemy.HP
	}
	strong := hit()
	usual := hit()
	if strong <= usual || p.Awake != 2 {
		t.Fatalf("%d, then %d, %d awake", strong, usual, p.Awake)
	}
	p.Awake = 0
	if spend(r, healButton); p.Awake != 1 {
		t.Fatal("a heal wakes nobody")
	}
	p.Awake = 0
	if again := hit(); again != strong {
		t.Errorf("%d after they sleep again, want %d", again, strong)
	}
}

func TestBothSidesInOneFrameWakeTwo(t *testing.T) {
	r, p := carriage(t, nil)
	r.Enemy.Chains = append(r.Enemy.Chains, Chain{Skill: squeakyDoorSkills[1]})
	strike(r, healButton, false)
	r.Enemy.land(1, &r.Hero, false)
	if r.Enemy.feel(&r.Hero); p.Awake != 2 {
		t.Errorf("%d awake", p.Awake)
	}
}

func TestTheMoveOfBothWakesOne(t *testing.T) {
	r, p := carriage(t, nil)
	k := newKnot().(*Knot)
	r.Enemy.Tricks = append(r.Enemy.Tricks, k)
	r.Hero.against = r.Enemy.Tricks
	k.Tied, k.Turns = true, KnotTurns
	if spend(r, heavyButton); p.Awake != 1 || k.Turns != 0 {
		t.Errorf("%d awake, %d turns", p.Awake, k.Turns)
	}
}

func TestWhatTheFoeLoadsIsSeenWhileAllSleep(t *testing.T) {
	r, p := carriage(t, nil)
	r.Enemy.Chains = append(r.Enemy.Chains, Chain{Skill: squeakyDoorSkills[1]})
	r.Enemy.Bar.start(r.Enemy.Chains[1].Next(), time.Minute)
	if letPass(r, frame); p.Sees != GlimpseBig {
		t.Errorf("sees %v", p.Sees)
	}
	spend(r, healButton)
	if letPass(r, frame); p.Sees != NoGlimpse {
		t.Error("it is seen although one is awake")
	}
}

func TestTheDoorIsHalfHitWhileOpen(t *testing.T) {
	r, p := carriage(t, newSqueakyDoor)
	d := r.Enemy.Tricks[0].(*SqueakyDoor)
	p.Awake = 1
	hit := func() int {
		hp := r.Enemy.HP
		r.Enemy.states = [statusCount]state{}
		strike(r, heavyButton, false)
		return hp - r.Enemy.HP
	}
	shut := hit()
	if letPass(r, doorShutFor-doorShakes-2*frame); d.Side.Other || d.Shakes() {
		t.Fatal("it moves too early")
	}
	if letPass(r, 4*frame); !d.Shakes() {
		t.Error("it does not shake")
	}
	r.Hero.Energy, r.Hero.Chains[heavyButton].Cooldown = MaxEnergy, 0
	r.Enemy.states = [statusCount]state{}
	r.Hero.press(heavyButton, &r.Enemy.Fighter) // loads while it is shut
	r.Hero.Bar.Time = 2 * doorShakes
	hp := r.Enemy.HP
	for r.Hero.Bar.Move != nil {
		r.Update(Input{}, frame)
	}
	if open := hp - r.Enemy.HP; !d.Side.Other || open != shut/2 {
		t.Errorf("%d when it lands open, %d when shut", open, shut)
	}
	hp = r.Enemy.HP
	if press(r, 0, false); r.Enemy.HP == hp {
		t.Error("the basic attack does nothing")
	}
	if letPass(r, doorOpenFor); d.Side.Other {
		t.Error("it stays open")
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Minute)
	for d.Side.Left() > frame {
		letPass(r, frame)
	}
	charged := r.Enemy.Bar.Charged
	if letPass(r, time.Second); !d.Side.Other || r.Enemy.Bar.Charged <= charged {
		t.Error("its bar stands")
	}
}

func TestTheThirdSkillWakesTheThirdAndStillMisses(t *testing.T) {
	r, p := carriage(t, newConductor)
	c := conductorOf(r)
	for i := 1; i <= 3; i++ {
		r.Hero.Energy = MaxEnergy
		hp := r.Enemy.HP
		r.Hero.Chains[heavyButton].Cooldown = 0
		press(r, heavyButton, false)
		if !r.Hero.Last.Missed || r.Enemy.HP != hp || r.Hero.Energy != MaxEnergy {
			t.Fatalf("skill %d hits", i)
		}
		if letPass(r, frame); p.Awake != i {
			t.Fatalf("%d awake after %d skills", p.Awake, i)
		}
	}
	if c.Busy == 0 || p.Hiss != 0 || r.Hero.Deeds.Counts[awakeKey] != 1 {
		t.Fatalf("busy %v, hiss %v", c.Busy, p.Hiss)
	}
	hp := r.Enemy.HP
	r.Enemy.states = [statusCount]state{}
	spend(r, heavyButton)
	busy := hp - r.Enemy.HP
	if busy == 0 {
		t.Fatal("it still misses")
	}
	if letPass(r, BusyFor); c.Busy != 0 || p.Awake != 0 {
		t.Errorf("busy %v with %d awake", c.Busy, p.Awake)
	}
	p.Awake = 3
	hp = r.Enemy.HP
	r.Enemy.states = [statusCount]state{}
	spend(r, heavyButton)
	if usual := hp - r.Enemy.HP; busy <= usual {
		t.Errorf("%d while busy, %d usually", busy, usual)
	}
}

func TestTheConductorSaysHowToHitHim(t *testing.T) {
	r, _ := carriage(t, newConductor)
	said := func() bool { return slices.Contains(r.Enemy.said, textDodges) }
	r.Hero.HP = 100
	if playFrame(r, healButton); said() {
		t.Error("he says it although nobody has aimed at him")
	}
	if playFrame(r, heavyButton); !said() {
		t.Error("he steps aside and does not say why")
	}
}

func TestHealingNearTheConductor(t *testing.T) {
	r, p := carriage(t, newConductor)
	r.Hero.HP = 100
	r.Hero.Energy = MaxEnergy
	press(r, healButton, false)
	if letPass(r, frame); r.Hero.Last.Missed || r.Hero.HP <= 100 || r.Hero.Energy == MaxEnergy || p.Awake != 1 {
		t.Errorf("%+v, %d awake", r.Hero.Last, p.Awake)
	}
	r.Enemy.Chains = append(r.Enemy.Chains, Chain{Skill: conductorSkills[1]})
	r.Enemy.land(1, &r.Hero, false)
	if r.Enemy.feel(&r.Hero); p.Awake != 1 {
		t.Error("his own move wakes somebody")
	}
}

func TestTheTunnelEndsEverything(t *testing.T) {
	r, p := carriage(t, newConductor)
	c := conductorOf(r)
	p.Awake = 2
	playFrame(r, healButton)
	if c.Busy == 0 {
		t.Fatal("he is not busy")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 4
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	if c.Weigh(b, Blow{Damage: 100}) != 100 {
		t.Error("the bonus goes on in the tunnel")
	}
	if letPass(r, frame); !c.Tunnel || c.Busy != 0 || !p.Gone || p.Awake != 0 || p.Sees != NoGlimpse {
		t.Errorf("tunnel %v, busy %v, gone %v", c.Tunnel, c.Busy, p.Gone)
	}
	hp := r.Enemy.HP
	spend(r, heavyButton)
	if r.Hero.Last.Missed || r.Enemy.HP == hp || p.Awake != 0 {
		t.Error("a rule still holds")
	}
	r.fallen()
	if r.Hero.Deeds.Counts[asleepKey] != 0 {
		t.Error("nobody is there to sleep through it")
	}
}

func TestTheBasicAttackIsEnoughForTheConductor(t *testing.T) {
	r, _ := carriage(t, newConductor)
	r.Enemy.HP, r.Enemy.MaxHP = 320, 320
	for range 600 * int(time.Second/frame) {
		if r.Outcome != Fighting {
			break
		}
		for _, i := range []int{healButton, guardButton} {
			if r.Hero.Bar.Move == nil {
				r.Hero.press(i, &r.Enemy.Fighter)
			}
		}
		r.Update(Input{}, frame)
	}
	if r.Outcome != Won {
		t.Errorf("%v with %d HP left", r.Outcome, r.Enemy.HP)
	}
}

func TestTheNightTrainHasItsRules(t *testing.T) {
	for i, want := range []func() Trick{newSqueakyDoor, newConductor} {
		a := carriageAct.Areas[i]
		if len(a.tricks()) != 2 || carriageAct.Bosses[a.Set.ID].Trick == nil || want() == nil {
			t.Errorf("%s: %d rules", a.Set.ID, len(a.tricks()))
		}
	}
}
