package core

import (
	"slices"
	"testing"
	"time"
)

// tided is a fight with a boss of the act in the tide of its place.
func tided[T Trick](t *testing.T, boss func() Trick) (*Run, *Ebb, T) {
	t.Helper()
	a := Areas[0]
	a.Trick, a.Also = newEbb, []func() Trick{boss}
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	return r, r.Enemy.Tricks[0].(*Ebb), r.Enemy.Tricks[1].(T)
}

// dearButton is a button with a costly skill that does damage.
func dearButton(t *testing.T, r *Run) int {
	t.Helper()
	i := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool {
		m := c.Next()
		return m.Energy < 0 && slices.ContainsFunc(m.Effects, func(e Effect) bool { return e.Do == doDamage })
	})
	if i < 1 {
		t.Fatal("no costly skill")
	}
	return i
}

func castDear(r *Run, i int) {
	r.Hero.Energy, r.Hero.Chains[i].Cooldown, r.Hero.Chains[i].Stage = MaxEnergy, 0, 0
	press(r, i, false)
}

func harbourBout(r *Run) *Bout { return &Bout{Foe: &r.Enemy, Heroes: &r.Hero} }

func TestTheBasicAttackStartsNothingInTheHarbour(t *testing.T) {
	r, _, table := tided[*TideTable](t, newTideTable)
	for range 6 {
		press(r, 0, true)
	}
	if table.Corrections != 0 || table.Hits != 0 {
		t.Errorf("the Table: %+v", table)
	}
	r, c := ring[*BucketChain](t, newBucketChain)
	press(r, 0, true)
	letPass(r, 500*time.Millisecond)
	press(r, 0, true)
	letPass(r, 3*time.Second)
	if c.Jammed > 0 || c.Held > 0 {
		t.Errorf("the chain: %+v", c)
	}
}

func TestTheTideTurnsWithEveryFoe(t *testing.T) {
	r, e, _ := tided[*LoudestGull](t, newLoudestGull)
	big := &Move{Big: true}
	dearMove := &Move{Energy: -3}
	weigh := func(m Blow) int { m.Damage = 100; return e.Weigh(nil, m) }
	if e.Low || e.Edges() != (Edges{HeroSpeed: 20, FoeSpeed: 20}) || weigh(Blow{Move: dearMove, Pressed: true}) != 100 {
		t.Fatal("a run begins at high tide")
	}
	r.Enemy.HP = 1
	press(r, 0, false)
	letPass(r, frame)
	if !e.Low || e.Edges() != (Edges{}) {
		t.Fatal("the tide does not turn")
	}
	if weigh(Blow{Move: dearMove, Pressed: true}) != 150 || weigh(Blow{Move: big, Theirs: true}) != 125 ||
		weigh(Blow{Move: big, Pressed: true}) != 100 || weigh(Blow{Move: dearMove}) != 100 {
		t.Error("low tide weighs wrong")
	}
	e.Won(harbourBout(r))
	if d := r.Hero.Deeds.Counts; e.Low || d[bothTides] != 1 {
		t.Errorf("low %v, counted %v", e.Low, d)
	}
	e.Won(harbourBout(r))
	e.Won(harbourBout(r))
	if d := r.Hero.Deeds.Counts; d[bothTides] != 2 {
		t.Errorf("counted %v", d)
	}
}

func TestTheGullTurnsTheTideOnce(t *testing.T) {
	r, e, _ := tided[*LoudestGull](t, newLoudestGull)
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, time.Second)
	if !e.Low || e.Turns != 1 {
		t.Errorf("%+v", e)
	}
}

func TestTheThirdHitAndAnInterruptionCrossOutOnce(t *testing.T) {
	r, _, table := tided[*TideTable](t, newTideTable)
	letPass(r, frame)
	if table.Written == nil || table.Strength != table.force(harbourBout(r), table.Written) {
		t.Fatalf("nothing is written: %+v", table)
	}
	if nine := &r.Enemy.Chains[0].Skill.Stages[0]; table.force(harbourBout(r), nine) == 0 {
		t.Error("a hit has no strength")
	}
	blow := Blow{Move: &Move{Energy: -3}, Pressed: true, Damage: 5}
	table.Feel(harbourBout(r), blow)
	table.Feel(harbourBout(r), blow)
	blow.Stopped = true
	table.Hits = 2
	table.Feel(harbourBout(r), blow)
	if table.Corrections != 1 || table.Hits != 0 || r.Hero.Deeds.Counts[crossedKey] != 1 || r.Enemy.Bar.Move != nil {
		t.Errorf("%+v", table)
	}
	hp := r.Hero.HP
	if letPass(r, TableStops-2*frame); r.Hero.HP != hp || r.Enemy.Bar.Move != nil {
		t.Error("it does not stand still")
	}
	letPass(r, time.Second)
	table.Feel(harbourBout(r), blow)
	if !table.OnlyStrength || table.Corrections != 2 {
		t.Errorf("%+v", table)
	}
}

func TestEveryThirdCostlyHitCrossesOut(t *testing.T) {
	r, _, table := tided[*TideTable](t, newTideTable)
	i := dearButton(t, r)
	for n := 1; n <= tableHits; n++ {
		castDear(r, i)
		if want := n / tableHits; table.Corrections != want {
			t.Errorf("after %d hits %d corrections", n, table.Corrections)
		}
	}
}

func TestTheLastHitCrossesNothingOut(t *testing.T) {
	r, _, table := tided[*TideTable](t, newTideTable)
	letPass(r, frame)
	r.Enemy.HP, table.Hits, table.turned = 1, tableHits-1, true
	castDear(r, dearButton(t, r))
	if r.Enemy.Alive() || table.Corrections != 0 || r.Hero.Deeds.Counts[crossedKey] != 0 {
		t.Errorf("HP %d, %+v", r.Enemy.HP, table)
	}
}

func TestHitsTakeTheirTime(t *testing.T) {
	r, c := ring[*BucketChain](t, newBucketChain)
	press(r, 0, false)
	if r.Enemy.HP != r.Enemy.MaxHP || len(c.Way) != 1 {
		t.Fatalf("HP %d, way %v", r.Enemy.HP, c.Way)
	}
	want := c.Way[0].HP
	letPass(r, PassTakes-2*frame)
	if r.Enemy.HP != r.Enemy.MaxHP {
		t.Error("it is early")
	}
	if letPass(r, 3*frame); r.Enemy.HP != r.Enemy.MaxHP-want || len(c.Way) != 0 {
		t.Errorf("HP %d, want %d less", r.Enemy.HP, want)
	}
}

func TestTwoTogetherJamTheChain(t *testing.T) {
	for _, gap := range []time.Duration{100 * time.Millisecond, 500 * time.Millisecond} {
		r, c := ring[*BucketChain](t, newBucketChain)
		castDear(r, dearButton(t, r))
		letPass(r, gap)
		press(r, 0, false)
		letPass(r, PassTakes+frame)
		if jammed := c.Jammed > 0; jammed != (gap < passTogether) {
			t.Errorf("%v apart: jammed %v", gap, jammed)
		}
		if c.Jammed > 0 && r.Enemy.Bar.Move != nil {
			t.Error("its bar is not empty")
		}
	}
}

func TestAHitOnItsWayWhenTheChainFalls(t *testing.T) {
	r, c := ring[*BucketChain](t, newBucketChain)
	r.Enemy.HP = 1
	press(r, 0, false)
	letPass(r, 600*time.Millisecond)
	press(r, 0, false)
	letPass(r, PassTakes)
	if r.Outcome != Won || len(c.Way) != 0 || r.Enemy.HP != 0 {
		t.Errorf("outcome %v, HP %d, way %v", r.Outcome, r.Enemy.HP, c.Way)
	}
}

func TestAHitOnItsWayWhenAThirdIsReached(t *testing.T) {
	r, e, c := tided[*BucketChain](t, newBucketChain)
	r.Enemy.HP = r.Enemy.MaxHP*2/3 + 1
	press(r, 0, false)
	letPass(r, 600*time.Millisecond)
	press(r, 0, false)
	second := c.Way[1].HP
	letPass(r, PassTakes-600*time.Millisecond+frame)
	if !c.Low || !e.Low || !e.Stays {
		t.Fatalf("%+v %+v", c, e)
	}
	hp := r.Enemy.HP
	if letPass(r, 700*time.Millisecond); r.Enemy.HP != hp-second {
		t.Errorf("HP %d, want %d", r.Enemy.HP, hp-second)
	}
	e.turn()
	if !e.Low {
		t.Error("the water comes back")
	}
}

func TestAHugeHitTravelsToo(t *testing.T) {
	r, c := ring[*BucketChain](t, newBucketChain)
	r.Enemy.hurt(9999, 3)
	if r.Enemy.HP != r.Enemy.MaxHP {
		t.Fatal("it is not passed on")
	}
	letPass(r, PassTakes+2*frame)
	if r.Enemy.HP != 0 || len(c.Way) != 0 {
		t.Errorf("HP %d", r.Enemy.HP)
	}
}

func TestEverySecondBucketIsFull(t *testing.T) {
	r, c := ring[*BucketChain](t, newBucketChain)
	r.Enemy.HP = r.Enemy.MaxHP / 4
	letPass(r, frame)
	letPass(r, BucketEvery-BucketShows-100*time.Millisecond)
	if !c.Throws || c.Flies {
		t.Fatalf("%+v", c)
	}
	if letPass(r, 200*time.Millisecond); !c.Flies || c.Full {
		t.Fatalf("the first is shown and empty: %+v", c)
	}
	// The boss in its pause or jammed does not stop a bucket, a fight that stands still does.
	clock := c.Clock
	if c.Pass(harbourBout(r)); c.Clock != clock {
		t.Error("it flies without time")
	}
	c.Jammed = Pause(time.Second)
	letPass(r, BucketShows)
	if c.Arrived != 1 || c.Held > 0 || !c.Full {
		t.Fatalf("%+v", c)
	}
	letPass(r, BucketEvery)
	if c.Arrived != 2 || c.Held == 0 || r.Hero.Halt == 0 {
		t.Fatalf("the second holds them up: %+v", c)
	}
	press(r, 0, false)
	if c.Held == 0 {
		t.Error("the basic attack throws it back")
	}
	castDear(r, dearButton(t, r))
	if c.Held > 0 || r.Hero.Halt > 0 || c.Back == 0 {
		t.Errorf("not thrown back: %+v", c)
	}
}
