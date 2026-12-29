package core

import (
	"slices"
	"testing"
	"time"
)

// The buttons of the heroes in these fights: basic_breather and basic_guard are Riva's,
// basic_heavy and basic_kick are Tau's. Only the guard and the heavy swing cost energy,
// and of those only the heavy swing does damage.
const (
	onBreather = 1
	onHeavy    = 2
	onGuard    = 3
	onKick     = 4
)

// onMountain is a fight on the mountain with its rules in hand.
type mountainRules struct {
	*Snow
	Knot *Knot
}

// onHush is a fight with the snow and the knot, and with the rule of a boss if there is one.
// The foe has only its basic attack.
func onHush(t *testing.T, boss func() Trick) (*Run, mountainRules) {
	t.Helper()
	r, snow := ring[*Snow](t, newSnow)
	m := mountainRules{snow, newKnot().(*Knot)}
	r.Enemy.Chains = r.Enemy.Chains[:1]
	r.Enemy.Tricks = []Trick{m.Snow, m.Knot}
	if boss != nil {
		r.Enemy.Tricks = append([]Trick{boss()}, r.Enemy.Tricks...)
	}
	r.Hero.against = r.Enemy.Tricks
	for _, x := range r.Enemy.Tricks {
		x.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	}
	return r, m
}

// roar lets the foe land a move that costs energy.
func roar(r *Run) {
	s := &Skill{ID: "roar", Name: "Roar", Slot: Free, Stages: []Move{{Name: "Roar", Time: time.Second, Energy: -3, Effects: []Effect{{Do: doDamage, Amount: 10}}}}}
	s.link()
	r.Enemy.Chains = append(r.Enemy.Chains, Chain{Skill: s})
	r.Enemy.Energy = MaxEnergy
	r.Enemy.land(len(r.Enemy.Chains)-1, &r.Hero, false)
	r.Enemy.Chains = r.Enemy.Chains[:1]
}

// paid presses a skill with all the energy it needs.
func paid(r *Run, i int, early bool) {
	r.Hero.Energy = MaxEnergy
	press(r, i, early)
}

func heard(r *Run) { r.Enemy.feel(&r.Hero) }

// takes is what one use of a skill takes from the foe.
func takes(r *Run, i int) int {
	hp := r.Enemy.HP
	paid(r, i, false)
	return hp - r.Enemy.HP
}

func tighten(r *Run) {
	for range 2 {
		paid(r, onKick, false)
		paid(r, onBreather, false)
	}
}

func TestSnowCountsOnlyWhatCosts(t *testing.T) {
	r, m := onHush(t, nil)
	for range 8 {
		paid(r, 0, false)
		paid(r, 0, true)
		r.Enemy.land(0, &r.Hero, false)
		heard(r)
		paid(r, onKick, false)
		paid(r, onBreather, false)
	}
	if m.Rim != 0 || m.Last != LoudNone {
		t.Errorf("%d steps, last %d", m.Rim, m.Last)
	}
}

func TestSnowFallsOnWhoeverWasLoud(t *testing.T) {
	r, m := onHush(t, nil)
	m.Rim = 4
	hp, mine := r.Enemy.HP, r.Hero.HP
	paid(r, onGuard, false)
	if m.Buried == 0 || r.Hero.Halt != snowStops || r.Enemy.HP != hp || r.Hero.HP != mine || m.Rim != 0 {
		t.Fatalf("not on the two: %+v, drift %v", m, r.Hero.Halt)
	}
	r.Hero.Bar.start(r.Hero.Chains[onHeavy].Next(), time.Second)
	r.Hero.advance(snowStops/2, &r.Enemy.Fighter)
	if r.Hero.Bar.Charged != 0 {
		t.Error("the bar goes on under the snow")
	}
	r.Hero.advance(snowStops/2, &r.Enemy.Fighter)
	r.Hero.advance(frame, &r.Enemy.Fighter)
	if r.Hero.Bar.Charged == 0 || r.Hero.Bar.Move == nil {
		t.Error("the loaded move does not go on")
	}

	m.Rim, m.Last, hp = 4, LoudFoe, r.Enemy.HP
	paid(r, onGuard, true)
	if hp-r.Enemy.HP != snowHits || r.Hero.Deeds.Counts[fellKey] != 1 {
		t.Errorf("%d damage after a perfect move, the foe was loud", hp-r.Enemy.HP)
	}

	m.Rim, m.Last, hp = 4, LoudDuo, r.Enemy.HP
	roar(r)
	heard(r)
	if hp-r.Enemy.HP != snowHits {
		t.Errorf("%d damage from its own noise", hp-r.Enemy.HP)
	}

	hp = r.Enemy.HP
	for range SnowSteps {
		paid(r, onGuard, true)
	}
	if hp-r.Enemy.HP != snowHits {
		t.Errorf("%d damage after five perfect moves", hp-r.Enemy.HP)
	}

	m.Rim, m.Last, hp = 4, LoudNone, r.Enemy.HP
	strike(r, onGuard, false)
	roar(r)
	heard(r)
	if r.Enemy.HP != hp || m.Rim != 1 || m.Last != LoudFoe {
		t.Errorf("two in one frame: %d damage, %d steps", hp-r.Enemy.HP, m.Rim)
	}
}

func TestSnowWinsAndGoesOn(t *testing.T) {
	r, m := onHush(t, nil)
	m.Rim, r.Enemy.HP = 4, 10
	paid(r, onGuard, true)
	letPass(r, 2*frame)
	if r.Outcome != Won {
		t.Error("the snow does not win")
	}
	if n := r.Hero.Deeds.Counts[dryKey]; n != 1 {
		t.Errorf("%d fights without snow", n)
	}

	r, m = onHush(t, nil)
	m.Rim, m.Last, r.Enemy.HP = 4, LoudDuo, 1
	paid(r, onHeavy, false)
	if m.Rim != 0 || r.Hero.Halt != 0 || r.Hero.Deeds.Counts[fellKey] != 0 {
		t.Errorf("snow after the end: %+v", m)
	}

	r, m = onHush(t, nil)
	m.Rim, m.Knot.Turns = 3, 2
	m.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	m.Knot.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if m.Rim != 3 || m.Knot.Turns != 2 {
		t.Error("the next foe clears it")
	}
	m.Rim = 4
	paid(r, onGuard, false)
	m.Won(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if r.Hero.Deeds.Counts[dryKey] != 0 {
		t.Error("a fight with snow on their heads counts as dry")
	}
}

func TestTheRescuer(t *testing.T) {
	r, m := onHush(t, newRescuer)
	d := r.Enemy.Tricks[0].(*Rescuer)
	if letPass(r, earsEvery-time.Second); d.Ears != 0 {
		t.Error("he listens too early")
	}
	letPass(r, time.Second+frame)
	paid(r, 0, true)
	paid(r, onKick, false)
	paid(r, onBreather, false)
	if d.Ears == 0 || d.Protects != 0 {
		t.Fatal("something quiet disturbs him")
	}
	m.Rim, m.Last = 3, LoudNone
	hp := r.Enemy.HP
	paid(r, onHeavy, false)
	if d.Ears != 0 || d.Protects == 0 || r.Hero.Halt != DogProtects || hp == r.Enemy.HP {
		t.Fatalf("he does not jump: %+v", d)
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	letPass(r, time.Second)
	if r.Enemy.Bar.Charged != 0 {
		t.Error("its bar goes on")
	}
	left := d.Protects
	paid(r, onGuard, true)
	if d.Protects != left || m.Rim != 0 {
		t.Errorf("a second loud move counts, or the snow has not fallen: %+v", m)
	}
	m.Rim, hp = 4, r.Enemy.HP
	paid(r, onGuard, false)
	if hp-r.Enemy.HP != snowHits || m.Buried != 0 {
		t.Errorf("the dog takes %d, the two are under it for %v", hp-r.Enemy.HP, m.Buried)
	}
	if r.Enemy.HP = r.Enemy.MaxHP / 3; true {
		letPass(r, 2*frame)
	}
	if !slices.Contains(r.Enemy.said, textNotSaved) {
		t.Error("he says nothing at half of his HP")
	}
}

func TestTheSentry(t *testing.T) {
	r, m := onHush(t, newSentry)
	s := r.Enemy.Tricks[0].(*Sentry)
	hide := func() {
		for s.Hidden == 0 {
			letPass(r, frame)
		}
	}
	letPass(r, hidesEvery-time.Second)
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Minute)
	hide()
	if r.Enemy.Bar.Move != nil {
		t.Error("what it loads is not gone")
	}
	hp := r.Enemy.HP
	paid(r, 0, true)
	if r.Enemy.HP != hp {
		t.Error("the basic attack finds him")
	}
	paid(r, onBreather, false)
	paid(r, onGuard, false)
	paid(r, onKick, false)
	if s.Hidden == 0 {
		t.Error("something cheap gets him out")
	}
	if letPass(r, HidesFor); s.Hidden != 0 || s.Out != 0 {
		t.Errorf("he does not come out: %+v", s)
	}

	plain, _ := onHush(t, nil)
	want := takes(plain, onHeavy) * (100 + comesTakes) / 100
	r, m = onHush(t, newSentry)
	s = r.Enemy.Tricks[0].(*Sentry)
	hide()
	if n := takes(r, onHeavy); n < want-1 || n > want+1 || s.Hidden != 0 || s.Out != Pause(ComesOut) {
		t.Errorf("%d damage, want %d: %+v", n, want, s)
	}
	if letPass(r, ComesOut+frame); s.Out != 0 {
		t.Error("he stays open")
	}
	hide()
	m.Rim, m.Last, hp = 4, LoudNone, r.Enemy.HP
	paid(r, onGuard, true)
	if hp-r.Enemy.HP != snowHits || s.Hidden != 0 {
		t.Errorf("the snow does %d: %+v", hp-r.Enemy.HP, s)
	}
}

func TestAuntWinterLaysAQuilt(t *testing.T) {
	r, m := onHush(t, newAuntWinter)
	w := r.Enemy.Tricks[0].(*AuntWinter)
	for range 8 {
		roar(r)
		heard(r)
	}
	if m.Rim != 0 || m.Last != LoudNone {
		t.Error("her moves push the snow")
	}
	hp := r.Hero.HP
	roar(r)
	bare := hp - r.Hero.HP
	if letPass(r, time.Second); w.Quilt != 0 {
		t.Error("a quilt at full health")
	}
	r.Enemy.HP = r.Enemy.MaxHP * 2 / 3
	letPass(r, frame)
	if w.Quilt == 0 || !slices.Contains(r.Enemy.said, textThickest) {
		t.Fatalf("at two thirds: %+v", w)
	}
	hp = r.Hero.HP
	roar(r)
	if n := hp - r.Hero.HP; n >= bare {
		t.Errorf("the quilt keeps nothing: %d of %d", n, bare)
	}
	for i, c := range r.Hero.Chains {
		move := &c.Skill.Stages[0]
		covered := r.Hero.speed(move)
		left := w.Quilt
		w.Quilt = 0
		bare := r.Hero.speed(move)
		w.Quilt = left
		if slower, want := covered < bare, i > 0 && heroOf(c.Skill) == Tau; slower != want {
			t.Errorf("%s is slower: %v, want %v", c.Skill.Name, slower, want)
		}
	}
	paid(r, onKick, false)
	if w.Quilt == 0 {
		t.Error("Tau pulls it off")
	}
	paid(r, onBreather, false)
	if w.Quilt != 0 {
		t.Error("Riva heals, and the quilt stays")
	}
	letPass(r, 3*TwistShown)
	if !slices.Contains(r.Enemy.said, textPullOff) {
		t.Error("Riva says nothing")
	}
	if letPass(r, quiltEvery-3*TwistShown); w.Quilt == 0 { // the clock goes on from the first one
		t.Error("no second quilt")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, frame)
	if w.Quilt == 0 || !w.Walks {
		t.Errorf("the quilt goes when Latch comes: %+v", w)
	}
}

func TestColonelLatchWalks(t *testing.T) {
	r, m := onHush(t, newAuntWinter)
	w := r.Enemy.Tricks[0].(*AuntWinter)
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, LatchWalks/2)
	at := w.Walked
	m.Rim, m.Last = 4, LoudNone
	paid(r, onGuard, true)
	if letPass(r, latchWaits-frame); w.Walked > at+frame {
		t.Error("the snow does not hold him")
	}
	letPass(r, 2*frame)
	tighten(r)
	m.Rim = 0
	hp := r.Enemy.HP
	n := takes(r, onHeavy)
	if r.Enemy.HP != hp-n || r.Hero.Deeds.Counts[fellKey] != 2 || w.Held != Pause(latchWaits) || m.Rim != 1 {
		t.Errorf("together: %d damage, %d falls, held %v, %d steps", n, r.Hero.Deeds.Counts[fellKey], time.Duration(w.Held), m.Rim)
	}
	if at = w.Walked; true {
		letPass(r, latchWaits-frame)
	}
	if w.Walked > at+frame {
		t.Error("the shared move does not hold him")
	}
	if letPass(r, 3*frame); w.Walked <= at {
		t.Error("the shared move holds him longer than one fall")
	}
	letPass(r, LatchWalks/2+time.Second)
	if !w.Arrived || w.Walks {
		t.Fatalf("he does not arrive: %+v", w)
	}
	if letPass(r, 3*TwistShown); !slices.Contains(r.Enemy.said, textThirdShut) || !slices.Contains(r.Enemy.said, textTheSnow) || r.Outcome != Fighting {
		t.Errorf("said %q, outcome %v", r.Enemy.said, r.Outcome)
	}

	r, _ = onHush(t, newAuntWinter)
	w = r.Enemy.Tricks[0].(*AuntWinter)
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, time.Second)
	at, r.Enemy.HP = w.Walked, 0
	if letPass(r, time.Second); w.Walks || w.Walked != at || r.Outcome != Won {
		t.Errorf("he goes on after the win: %+v", w)
	}
}

func TestTheBasicAttackStirsNothingOnTheMountain(t *testing.T) {
	for _, boss := range []func() Trick{newRescuer, newSentry, newAuntWinter} {
		r, m := onHush(t, boss)
		letPass(r, earsEvery+frame)
		rim := m.Rim
		for range 8 {
			paid(r, 0, false)
			paid(r, 0, true)
		}
		if m.Rim != rim || m.Knot.Turns != 0 || m.Last != LoudNone || r.Hero.Halt != 0 {
			t.Errorf("%T: %+v", r.Enemy.Tricks[0], m)
		}
		if d, ok := r.Enemy.Tricks[0].(*Rescuer); ok && d.Protects != 0 {
			t.Error("the basic attack is loud")
		}
	}
}

func TestTheMountainHasItsRules(t *testing.T) {
	for i, a := range append(slices.Clone(hatsAreas), hatsFinale) {
		var snow, knot int
		for _, x := range a.tricks() {
			switch x.(type) {
			case *Snow:
				snow++
			case *Knot:
				knot++
			}
		}
		if want := min(i, 1); snow != 1 || knot != want {
			t.Errorf("%s: %d snow, %d knot", a.ID, snow, knot)
		}
	}
	for area, want := range map[string]bool{"slope": true, "cable": true, "huts": false, "ridge": true} {
		if (hatsAct.Bosses[area].Trick != nil) != want {
			t.Errorf("the boss of %s: rule %v", area, !want)
		}
	}
}

// That the three scouts are one is told after the last hut, so no evening may say it before.
func TestNobodyTellsTooEarlyThatItIsOneScout(t *testing.T) {
	i := slices.IndexFunc(hatsEvenings, func(l lineOfDay) bool { return l.Key == "act24_one_hat" })
	p := &Profile{Challenges: []string{"slope/" + bossKey, "cable/" + bossKey}}
	if hatsEvenings[i].When(p) {
		t.Error("Emil knows it before the third hut")
	}
	if p.Challenges = append(p.Challenges, "huts/"+bossKey); !hatsEvenings[i].When(p) {
		t.Error("Emil never says it")
	}
}
