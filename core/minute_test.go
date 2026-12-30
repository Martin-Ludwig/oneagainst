package core

import (
	"slices"
	"testing"
	"time"
)

// jumping is a fight with the clock and a foe that does not attack.
func jumping(t *testing.T) (*Run, *Jump) {
	t.Helper()
	r, j := ring[*Jump](t, newJump)
	r.Enemy.Peaceful = true
	j.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	return r, j
}

// soon lets the next frame be the jump.
func soon(j *Jump) { j.Clock = jumpEvery - frame }

// opposite is a fight with a boss of this world, with the clock too if asked.
func opposite[T Trick](t *testing.T, make func() Trick, clock bool) (*Run, T, *Jump) {
	t.Helper()
	r, x := ring[T](t, make)
	r.Enemy.Peaceful = true
	var j *Jump
	if clock {
		j = newJump().(*Jump)
		r.Enemy.Tricks = append(r.Enemy.Tricks, j)
		r.Hero.against = r.Enemy.Tricks
		j.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	}
	return r, x, j
}

// buttonOf is a button of one of the two that costs energy and does damage.
func buttonOf(t *testing.T, r *Run, who Hero) int {
	t.Helper()
	for i := 1; i < len(r.Hero.Chains); i++ {
		if m := r.Hero.Chains[i].Next(); heroOf(r.Hero.Chains[i].Skill) == who && m.Energy < 0 && m.Time > 0 {
			return i
		}
	}
	for _, s := range Skills {
		if heroOf(s) == who && s.Stages[0].Energy < 0 && s.Stages[0].Time > 0 && slices.ContainsFunc(s.Stages[0].Effects, func(e Effect) bool { return e.Do == doDamage }) {
			r.Hero.Chains[1] = Chain{Skill: s}
			return 1
		}
	}
	t.Fatal("no skill")
	return 0
}

func TestTheHandJumpsBack(t *testing.T) {
	r, j := jumping(t)
	if j.Hand != 0.6 {
		t.Errorf("the hand begins at %v", j.Hand)
	}
	r.Hero.HP, r.Enemy.HP = 20, 500
	j.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	letPass(r, 2*time.Second)
	r.Hero.HP, r.Enemy.HP = 5, 400
	letPass(r, frame)
	if j.BackHero != 20 || j.BackFoe != 500 {
		t.Errorf("the lines are at %d and %d", j.BackHero, j.BackFoe)
	}
	letPass(r, 2*time.Second)
	if r.Hero.HP != 20 || r.Enemy.HP != 500 || r.Hero.Deeds.Counts[jumpKey] != 1 || j.Ago > time.Second {
		t.Errorf("%d and %d after %v", r.Hero.HP, r.Enemy.HP, r.Hero.Deeds.Counts)
	}
}

func TestTheHeroesNeverJumpDown(t *testing.T) {
	r, j := jumping(t)
	r.Hero.HP = 5
	j.Begin(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	letPass(r, time.Second)
	r.Hero.HP = 20
	soon(j)
	if letPass(r, frame); r.Hero.HP != 20 {
		t.Errorf("%d HP", r.Hero.HP)
	}
}

func TestAJumpAtFullHPChangesNothing(t *testing.T) {
	r, j := jumping(t)
	soon(j)
	if letPass(r, frame); r.Hero.HP != r.Hero.MaxHP || r.Enemy.HP != r.Enemy.MaxHP || r.Hero.Deeds.Counts[undoneKey] != 0 || r.Hero.Deeds.Counts[jumpKey] != 1 {
		t.Errorf("%d, %d, %v", r.Hero.HP, r.Enemy.HP, r.Hero.Deeds.Counts)
	}
}

func TestAJumpInAYoungFightGoesToTheStart(t *testing.T) {
	r, j := jumping(t)
	r.Hero.HP, r.Enemy.HP = 100, 100
	soon(j)
	j.Clock -= time.Second
	letPass(r, time.Second+frame)
	if r.Hero.HP != r.Hero.MaxHP || r.Enemy.HP != r.Enemy.MaxHP {
		t.Errorf("%d and %d", r.Hero.HP, r.Enemy.HP)
	}
}

func TestAHitOfTheFoeIsUndone(t *testing.T) {
	r, j := jumping(t)
	r.Enemy.land(0, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
	letPass(r, frame)
	soon(j)
	if letPass(r, frame); r.Hero.HP != r.Hero.MaxHP || r.Hero.Deeds.Counts[undoneKey] != 1 {
		t.Errorf("%d of %d HP, %v", r.Hero.HP, r.Hero.MaxHP, r.Hero.Deeds.Counts)
	}
}

func TestAWinStandsAgainstTheJump(t *testing.T) {
	r, j := jumping(t)
	r.Enemy.HP = 1
	soon(j)
	strike(r, 0, false)
	r.Update(Input{}, frame)
	if r.Outcome != Won || r.Enemy.HP > 0 || r.Hero.Deeds.Counts[jumpKey] != 0 {
		t.Errorf("%v with %d HP", r.Outcome, r.Enemy.HP)
	}
}

func TestBurnBeatsTheJump(t *testing.T) {
	r, j := jumping(t)
	r.Enemy.HP = 1
	r.Enemy.states[Burn] = state{n: 1, left: time.Minute, tick: 500, stacks: []stack{{ticks: 9, tick: 5}}}
	letPass(r, 3*time.Second)
	soon(j)
	j.Clock -= time.Second
	letPass(r, 2*time.Second)
	if r.Outcome != Won || r.Enemy.Alive() {
		t.Errorf("%v with %d HP", r.Outcome, r.Enemy.HP)
	}
}

func TestTheMillstoneTurnsIntoTheWall(t *testing.T) {
	r, s, _ := opposite[*Millstone](t, newMillstone, false)
	costly := r.Hero.chain("basic_heavy")
	if press(r, 0, true); s.Notches != 0 {
		t.Error("the basic attack turns it")
	}
	move := func() {
		r.Enemy.land(0, &r.Hero, false)
		r.Enemy.feel(&r.Hero)
	}
	move()
	move()
	if r.Enemy.edge(foeSpeed, heroSpeed) != 2*turnFast {
		t.Error("it is not faster")
	}
	if press(r, costly, false); s.Notches != 1 {
		t.Errorf("%d notches after a costly hit", s.Notches)
	}
	if press(r, 0, true); s.Notches != 1 {
		t.Error("the basic attack takes a notch")
	}
	for range 4 {
		move()
	}
	if s.Notches != 0 || s.Stopped == 0 || r.Hero.Deeds.Counts[wallKey] != 1 {
		t.Fatalf("%d notches, %v at the wall", s.Notches, s.Stopped)
	}
	r.Enemy.Peaceful = false
	if letPass(r, WallStops-2*frame); r.Enemy.Bar.Move != nil {
		t.Error("it moves at the wall")
	}
	if letPass(r, 2*time.Second); s.Stopped != 0 {
		t.Error("it stays there")
	}
	for range 5 {
		move()
	}
	if len(r.Enemy.said) != 2 || r.Enemy.said[1] != textWallAgain {
		t.Errorf("%q", r.Enemy.said)
	}
}

// card puts up a card and lands a skill of one of the two.
func card(t *testing.T, r *Run, p *Prompter, up, pressed Hero) {
	t.Helper()
	p.Card, p.Knew, p.Lost = up, 0, 0
	r.Hero.Energy = MaxEnergy
	press(r, buttonOf(t, r, pressed), false)
}

func TestThePrompterHoldsUpCards(t *testing.T) {
	r, p, _ := opposite[*Prompter](t, newPrompter, false)
	if letPass(r, cardFirst-2*frame); p.Card != Nobody {
		t.Error("too early")
	}
	if letPass(r, 3*frame); p.Card == Nobody {
		t.Fatal("no card")
	}
	up := p.Card
	if press(r, 0, true); p.Card != up {
		t.Error("the basic attack decides")
	}
	card(t, r, p, Tau, Tau)
	if p.Knew == 0 || p.Card != Nobody || r.Hero.edge(foeForce, heroForce) != -pageLess || p.Sharp {
		t.Errorf("%+v after the same one", p)
	}
	card(t, r, p, Tau, Riva)
	letPass(r, frame)
	if p.Lost == 0 || !p.Sharp || r.Hero.edge(foeForce, heroForce) != pageMore {
		t.Errorf("%+v after the other one", p)
	}
	m := Blow{Move: &Move{}, Theirs: true, Damage: 20}
	if n := p.Weigh(nil, m); n != 25 {
		t.Errorf("his next move does %d of 20", n)
	}
	r.Enemy.land(0, &r.Hero, false)
	if r.Enemy.feel(&r.Hero); p.Sharp {
		t.Error("the move after it is sharp too")
	}
	if letPass(r, PageStays); p.Lost != 0 || r.Hero.edge(foeForce, heroForce) != 0 {
		t.Error("the page stays lost")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, frame)
	if r.Enemy.said[len(r.Enemy.said)-1] != textAnybodyGotMyLine {
		t.Errorf("%q", r.Enemy.said)
	}
}

func TestAPressCountsForTheOldCard(t *testing.T) {
	r, p, _ := opposite[*Prompter](t, newPrompter, false)
	i := buttonOf(t, r, Tau)
	letPass(r, frame)
	p.Card, p.Next = Tau, frame
	r.Hero.press(i, &r.Enemy.Fighter)
	if r.Hero.Bar.Move == nil {
		t.Fatal("nothing loads")
	}
	r.Update(Input{}, frame)
	if p.Knew == 0 || p.Lost != 0 {
		t.Errorf("%+v", p)
	}
	up := p.Card
	for range 600 {
		r.Update(Input{}, frame)
		if (&Bout{Foe: &r.Enemy, Heroes: &r.Hero}).Loading() == Nobody {
			break
		}
	}
	if up == Nobody || p.Card != up {
		t.Errorf("the new card %v is gone: %v", up, p.Card)
	}
}

func TestAuntieForgets(t *testing.T) {
	r, a, j := opposite[*Auntie](t, newAuntie, true)
	if press(r, 0, true); a.Forgets {
		t.Error("the basic attack does something")
	}
	r.Enemy.HP = r.Enemy.MaxHP
	j.Clock = 0
	if letPass(r, glassEvery-2*frame); r.Hero.Deeds.Counts[jumpKey] != 0 {
		t.Error("too early")
	}
	if letPass(r, 3*frame); r.Hero.Deeds.Counts[jumpKey] != 1 || a.Greets != 0 {
		t.Fatalf("no jump after %v, or she forgets too early", glassEvery)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	letPass(r, 3*time.Second)
	j.Clock = glassEvery - frame
	letPass(r, 2*frame)
	if a.Greets == 0 || r.Enemy.edge(foeSpeed, heroSpeed) != 0 || r.Hero.edge(foeForce, heroForce) != greetsTaken {
		t.Errorf("%+v", a)
	}
	if letPass(r, GreetsFor); a.Greets != 0 {
		t.Error("she greets for ever")
	}
	r.Enemy.HP, r.Hero.HP = r.Enemy.MaxHP/4, 50
	j.past = []hpThen{{j.now - time.Minute, 500, r.Enemy.MaxHP / 2}}
	j.Clock = glassEvery - frame
	letPass(r, frame)
	if !a.HalfEmpty || r.Hero.HP != 50 || r.Enemy.HP != r.Enemy.MaxHP/2 || j.BackHero != 50 {
		t.Errorf("%d and %d with half a glass", r.Hero.HP, r.Enemy.HP)
	}
}

func TestWhoHasFallenStaysDown(t *testing.T) {
	r, j := jumping(t)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: frame}
	soon(j)
	r.Enemy.HP = 0
	if j.Pass(b); r.Enemy.HP != 0 {
		t.Errorf("the foe has %d HP again", r.Enemy.HP)
	}
	r.Enemy.HP, r.Hero.HP = r.Enemy.MaxHP, 0
	if j.Pass(b); r.Hero.HP != 0 {
		t.Errorf("the heroes have %d HP again", r.Hero.HP)
	}
}

// Emil asks for a run through a back door only once there are any.
func TestNobodyAsksForADoorThatIsNotThere(t *testing.T) {
	p := upTo("backmeadow")
	q := questByKey("in_through_the_back")
	if p.asks(q) {
		t.Error("asked before the first back door")
	}
	if p = upTo("goodevening"); !p.asks(q) {
		t.Error("not asked with back doors")
	}
}
