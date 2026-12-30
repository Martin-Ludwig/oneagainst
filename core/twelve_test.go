package core

import (
	"slices"
	"testing"
	"time"
)

func TestTheBasicAttackStartsNothingAtTwelve(t *testing.T) {
	r, e := ring[*ElevenFiftyNine](t, newElevenFiftyNine)
	press(r, 0, false)
	press(r, 0, true)
	press(r, 0, true)
	if e.Held || e.Hits != 0 || r.Hero.Deeds.Counts[lastHeldKey] != 0 {
		t.Errorf("held %v after the basic attack", e.Held)
	}
	r, p := ring[*ThePile](t, newThePile)
	letPass(r, frame)
	line := slices.Clone(p.Line)
	press(r, 0, false)
	press(r, 0, true)
	if !slices.Equal(line, p.Line) || p.Still != 0 {
		t.Errorf("the line is %v, was %v", p.Line, line)
	}
	r, o := ring[*OneMinute](t, newOneMinute)
	press(r, 0, true)
	if !o.Flashback || o.Fetched != [4]bool{} {
		t.Error("the basic attack ends something")
	}
}

// heldRing is a fight with the Jump and Eleven Fifty-Nine.
func heldRing(t *testing.T) (*Run, *ElevenFiftyNine, *Jump) {
	r, e := ring[*ElevenFiftyNine](t, newElevenFiftyNine)
	j := &Jump{Ago: time.Hour}
	r.Enemy.Tricks = append(r.Enemy.Tricks, j)
	r.Hero.against = r.Enemy.Tricks
	j.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	return r, e, j
}

func TestElevenFiftyNineIsHeld(t *testing.T) {
	for _, held := range []bool{false, true} {
		r, e, j := heldRing(t)
		costly := r.Hero.chain("basic_heavy")
		press(r, costly, false)
		if e.Held {
			t.Fatal("one hit holds her")
		}
		if held {
			press(r, costly, false)
		}
		if e.Held != held {
			t.Fatalf("held %v, want %v", e.Held, held)
		}
		// Only one step, or something else changes the HP.
		j.Clock = jumpEvery - frame/2
		before := r.Enemy.HP
		letPass(r, frame)
		if back := r.Enemy.HP > before; back == held || e.Held {
			t.Errorf("held %v: from %d to %d HP, still held %v", held, before, r.Enemy.HP, e.Held)
		}
	}
}

func TestHeldAndPerfectCountsOnce(t *testing.T) {
	r, e, _ := heldRing(t)
	costly := r.Hero.chain("basic_heavy")
	press(r, costly, false)
	press(r, costly, true)
	press(r, costly, true)
	if n := r.Hero.Deeds.Counts[lastHeldKey]; !e.Held || n != 1 {
		t.Errorf("counted %d times", n)
	}
}

// pileOf is a fight with the Pile and a line that is set by hand.
func pileOf(t *testing.T, line ...PilePicture) (*Run, *ThePile) {
	r, p := ring[*ThePile](t, newThePile)
	p.Line = line
	r.Enemy.Chains = []Chain{{Skill: thepileSkills[0]}, {Skill: thepileSkills[1]}}
	return r, p
}

// lineSkill is a button of one of the two.
func lineSkill(t *testing.T, r *Run, who Hero) int {
	for i, c := range r.Hero.Chains[1:] {
		if heroOf(c.Skill) == who {
			return i + 1
		}
	}
	t.Skip("no skill")
	return 0
}

func TestTheLineTurnsAndStumbles(t *testing.T) {
	r, p := pileOf(t, PileStrike, PileBig, PilePause)
	tau := lineSkill(t, r, Tau)
	press(r, tau, false)
	if !slices.Equal(p.Line, []PilePicture{PileBig, PilePause, PileStrike}) {
		t.Errorf("Tau: %v", p.Line)
	}
	p.Line = []PilePicture{PileStrike, PileBig, PileStrike}
	press(r, tau, false)
	if !slices.Equal(p.Line, []PilePicture{PileBig}) || p.Still != Pause(pushStops) || r.Hero.Deeds.Counts[stumbleKey] != 1 {
		t.Fatalf("%v, still %v", p.Line, p.Still)
	}
	letPass(r, frame)
	if len(p.Line) != 3 || p.Line[0] == p.Line[1] || p.Line[1] == p.Line[2] {
		t.Errorf("filled up to %v", p.Line)
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	charged := r.Enemy.Bar.Charged
	if letPass(r, pushStops/2); r.Enemy.Bar.Charged != charged {
		t.Error("it goes on although it has stumbled")
	}
}

func TestSkillsOfOneOfTheTwoAlsoStumble(t *testing.T) {
	r, p := pileOf(t, PileBig, PileStrike, PileBig)
	press(r, lineSkill(t, r, Riva), false)
	if len(p.Line) != 1 || p.Still == 0 {
		t.Errorf("Riva: %v", p.Line)
	}
}

func TestThereAreNeverThreeAlike(t *testing.T) {
	r, p := pileOf(t, PileStrike, PileBig, PilePause)
	tau, riva := lineSkill(t, r, Tau), lineSkill(t, r, Riva)
	for n := range 400 {
		p.Still, p.Clock = 0, pushEvery
		r.Hero.HP = 9999
		letPass(r, frame)
		if l := p.Line; len(l) != 3 || l[0] == l[1] || l[1] == l[2] {
			t.Fatalf("the line is %v", l)
		}
		r.Hero.Energy, r.Enemy.HP = MaxEnergy, r.Enemy.MaxHP
		press(r, []int{tau, riva}[n%3/2], false)
		if l := p.Line; len(l) == 3 && l[0] == l[1] && l[1] == l[2] {
			t.Fatalf("three alike: %v", l)
		}
	}
}

func TestThePileDoesWhatIsInFront(t *testing.T) {
	r, p := pileOf(t, PilePause, PileStrike, PileBig)
	if letPass(r, pushEvery-4*frame); r.Enemy.Bar.Move != nil {
		t.Error("it moves in its pause")
	}
	p.Line, p.Clock = []PilePicture{PileBig, PileStrike, PilePause}, 0
	big, after := 0, false
	for range int(pushEvery/frame) - 2 {
		r.Hero.HP = 9999
		letPass(r, frame)
		m := r.Enemy.Bar.Move
		if now := m != nil && m.Big; now && !after {
			big++
		}
		after = m != nil && m.Big
	}
	if big != 1 {
		t.Errorf("%d big moves under the picture of one", big)
	}
}

// finale is the fight with Rush Hour, once At Once is known.
func finale(t *testing.T) (*Run, *OneMinute, *AtOnce) {
	r, o := ring[*OneMinute](t, newOneMinute)
	a := newAtOnce(&r.game.Profile).(*AtOnce)
	r.Enemy.Tricks = append(r.Enemy.Tricks, a)
	r.Hero.against = r.Enemy.Tricks
	return r, o, a
}

// idle keeps the heroes from losing while time passes.
func idle(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		r.Hero.HP = 9999
		letPass(r, frame)
	}
}

func TestTheFinaleBeginsLikeTheFirstTime(t *testing.T) {
	r, o, a := finale(t)
	idle(r, time.Second)
	r.Enemy.HP = r.Enemy.MaxHP
	press(r, r.Hero.chain("basic_heavy"), false)
	if r.Enemy.HP == r.Enemy.MaxHP {
		t.Fatal("no damage")
	}
	if idle(r, throngMends+2*frame); r.Enemy.HP != r.Enemy.MaxHP || a.Full() || !o.Flashback {
		t.Errorf("%d HP, full %v", r.Enemy.HP, a.Full())
	}
	if idle(r, rushAlone); o.Flashback || !a.Full() || o.Now != SpellBreakfast {
		t.Fatalf("flashback %v, full %v, moment %v", o.Flashback, a.Full(), o.Now)
	}
	press(r, r.Hero.chain("basic_heavy"), false)
	hurt := r.Enemy.HP
	if idle(r, throngMends+2*frame); r.Enemy.HP > hurt+4 {
		t.Error("it still heals what it lost")
	}
}

func TestTheMomentsTakeTurns(t *testing.T) {
	r, o, _ := finale(t)
	idle(r, rushAlone+frame)
	for _, want := range []Spell{SpellBreakfast, SpellRain, SpellLanding, SpellBreakfast} {
		if o.Now != want || o.Soon {
			t.Fatalf("now %v, want %v, soon %v", o.Now, want, o.Soon)
		}
		slow, hard := r.Hero.edge(foeSpeed, heroSpeed), r.Enemy.edge(foeForce, heroForce)
		if (slow == -rainSlows) != (want == SpellRain) || (hard == landingHits) != (want == SpellLanding) {
			t.Errorf("%v: speed %d, force %d", want, slow, hard)
		}
		if idle(r, momentLasts-spellShows+2*frame); !o.Soon || o.Next == o.Now {
			t.Errorf("%v: the next one does not show", want)
		}
		idle(r, spellShows-2*frame)
	}
}

func TestEverybodyFetchesTheirMoment(t *testing.T) {
	r, o, a := finale(t)
	idle(r, rushAlone+frame)
	a.profile.Sparks = 0
	r.Enemy.hurt(9999, 1)
	if r.Enemy.HP != r.Enemy.MaxHP*oneMinuteKeeps/100 {
		t.Fatalf("%d HP left", r.Enemy.HP)
	}
	idle(r, frame)
	if !o.Fetched[SpellRain] || o.Fetched[SpellBreakfast] || !a.Full() {
		t.Fatalf("%v, full %v", o.Fetched, a.Full())
	}
	a.profile.Sparks = 0
	r.Hero.bothAtOnce()
	r.Hero.Duet.left = TwistShown + time.Second
	idle(r, TwistShown+2*frame)
	if !o.Fetched[SpellBreakfast] || o.Fetched[SpellLanding] || r.Hero.Duet.Left() < 0.99 {
		t.Fatalf("%v, %v of At Once", o.Fetched, r.Hero.Duet.Left())
	}
	if idle(r, TwistShown+2*frame); !o.Fetched[SpellLanding] || o.Now != NoSpell || o.Soon {
		t.Fatalf("%v, moment %v", o.Fetched, o.Now)
	}
	if o.Hand < 0.89 {
		t.Errorf("the hand is at %v", o.Hand)
	}
	r.Enemy.hurt(9999, 1)
	if r.Enemy.HP != 0 {
		t.Error("it cannot be beaten")
	}
}

func TestNearlyCountsDown(t *testing.T) {
	r, c := ring[*Countdown](t, newCountdown)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	r.Enemy.Boss, *c = false, Countdown{}
	if c.Begin(b); c.Left != countFrom {
		t.Fatalf("%d in the first fight", c.Left)
	}
	for range countFights - 2 {
		was := c.Left
		if c.Begin(b); c.Left >= was {
			t.Errorf("%d after %d", c.Left, was)
		}
	}
	r.Enemy.Boss = true
	if c.Begin(b); c.Left != 1 {
		t.Errorf("%d before the boss", c.Left)
	}
}

func TestFridayHasNoMoreThursday(t *testing.T) {
	p := &Profile{Challenges: []string{"rushhour/" + bossKey, "millworks/" + bossKey, "clockwork/" + bossKey}}
	for _, l := range slices.Concat(evenings, mornings) {
		if (l.Key == "any_door" || l.Key == "any_bowl" || l.Key == "act50_see_you_on_thursday" || l.Key == "morning_a_whole_extra_thursday") && l.When(p) {
			t.Errorf("%s still comes", l.Key)
		}
	}
}
