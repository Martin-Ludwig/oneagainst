package core

import (
	"slices"
	"testing"
)

var knob, ball EnemyKind

// jailed is a fight in one of the jail's areas, against its boss.
func jailed[T Trick](t *testing.T, area int) (*Run, T) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, jailAreas[area])
	knob, ball = kindOf("outerdoors", "door_knob"), kindOf("outerdoors", "ball_chain")
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	return r, trickIn[T](t, r)
}

func trickIn[T Trick](t *testing.T, r *Run) T {
	t.Helper()
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(T); ok {
			return x
		}
	}
	t.Fatal("the fight does not have the trick")
	return *new(T)
}

func meetKind(r *Run, k EnemyKind) {
	r.Enemy = newEnemy(k, 1, false)
	r.meet()
	r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999
}

func jailChain(r *Run, id string) int {
	return slices.IndexFunc(r.Enemy.Chains, func(c Chain) bool { return c.Skill.ID == id })
}

func steal(r *Run, c *Cells, i int) { c.robbed(boutOf(r), &r.Enemy.Chains[i].Skill.Stages[0]) }

// bigMove is the chain of the first big move of the foe.
func bigMove(r *Run) int {
	return 1 + slices.IndexFunc(r.Enemy.Chains[1:], func(c Chain) bool { return c.Skill.Stages[0].Big })
}

// namesBegun are the names of the moves that the foe begins.
func namesBegun(r *Run, n int) (names []string) {
	var last *Move
	for range 10000 {
		r.Hero.Bar.Move, r.Hero.HP = nil, 9999
		r.Update(Input{}, frame)
		if m := r.Enemy.Bar.Move; m != last {
			if last = m; m != nil {
				if names = append(names, m.Name); len(names) == n {
					break
				}
			}
		}
	}
	return names
}

func TestAStolenMoveIsLockedUp(t *testing.T) {
	r, c := jailed[*Cells](t, 0)
	meetKind(r, knob)
	i := bigMove(r)
	m := &r.Enemy.Chains[i].Skill.Stages[0]
	r.Enemy.Bar.start(m, m.Time)
	steal(r, c, i)
	steal(r, c, i)
	if len(c.Held) != 1 || !r.Enemy.Chains[i].Rests || r.Enemy.Bar.Move != nil || r.Hero.Deeds.Counts[jailedKey] != 1 {
		t.Fatalf("%+v, loading %v", c.Held, r.Enemy.Bar.Move)
	}
	meetKind(r, knob)
	if !r.Enemy.Chains[i].Rests {
		t.Error("the next of its kind has the move")
	}
	for range 200 {
		r.Enemy.Energy = 100
		if r.Enemy.choose(&r.Hero, r.game.rng) == i {
			t.Fatal("it chooses what is locked up")
		}
	}
}

func TestTheBasicAttackAlwaysStays(t *testing.T) {
	r, c := jailed[*Cells](t, 0)
	meetKind(r, knob)
	for i := range r.Enemy.Chains {
		steal(r, c, i)
	}
	if r.Enemy.Chains[0].Rests || len(namesBegun(r, 3)) != 3 {
		t.Error("nothing is left")
	}
}

func TestTheThirdGoesFree(t *testing.T) {
	r, c := jailed[*Cells](t, 0)
	kinds := []EnemyKind{knob, ball, kindOf("innercell", "master_key")}
	var first int
	for n, k := range kinds {
		meetKind(r, k)
		if n == 0 {
			first = bigMove(r)
		}
		steal(r, c, bigMove(r))
	}
	if len(c.Held) != 2 || c.Held[0].Foe != ball.Name {
		t.Fatalf("%+v", c.Held)
	}
	if meetKind(r, knob); r.Enemy.Chains[first].Rests {
		t.Error("the first is not free")
	}
	c.Won(boutOf(r))
	if r.Hero.Deeds.Counts[bothKey] != 0 {
		t.Error("a usual foe ends the run")
	}
	r.Enemy.Boss = true
	if c.Won(boutOf(r)); r.Hero.Deeds.Counts[bothKey] != 1 {
		t.Error("both full do not count")
	}
}

func TestAPinchFillsACell(t *testing.T) {
	r, c := jailed[*Cells](t, 0)
	meetKind(r, knob)
	i := bigMove(r)
	m := &r.Enemy.Chains[i].Skill.Stages[0]
	r.Enemy.Bar.start(m, m.Time)
	r.Enemy.Bar.Charged = m.Time - frame
	p := trickIn[*Pinch](t, r)
	b := boutOf(r)
	b.Dt = 0
	p.Pass(b)
	if press(r, r.Hero.chain("basic_heavy"), false); len(c.Held) != 1 {
		t.Errorf("%+v", c.Held)
	}
}

func TestTheWardenKeepsHisOrder(t *testing.T) {
	r, w := jailed[*Wicket](t, 0)
	if w.Ahead[0].Name != "Slam" || w.Ahead[1].Name != "Closing Time" {
		t.Errorf("ahead are %s and %s", w.Ahead[0].Name, w.Ahead[1].Name)
	}
	want := []string{"Slam", "Closing Time", "Roll Call", "Lights Out", "Slam", "Closing Time"}
	if got := namesBegun(r, len(want)); !slices.Equal(got, want) {
		t.Errorf("he begins %v", got)
	}
}

func TestTheWardensCells(t *testing.T) {
	r, w := jailed[*Wicket](t, 0)
	c := trickIn[*Cells](t, r)
	c.Held = []Cell{{"x", &wicketSkills[2].Stages[0]}}
	if w.Begin(boutOf(r)); len(c.Held) != 0 {
		t.Error("the cells are not empty for him")
	}
	steal(r, c, jailChain(r, "wicket_closing_time"))
	want := []string{"Slam", "Roll Call", "Lights Out", "Slam"}
	if got := namesBegun(r, len(want)); !slices.Equal(got, want) || w.Fast {
		t.Errorf("he begins %v", got)
	}
	steal(r, c, jailChain(r, "wicket_lights_out"))
	r.Enemy.drowse()
	if got := namesBegun(r, 3); !slices.Equal(got, []string{"Slam", "Slam", "Slam"}) {
		t.Errorf("he begins %v", got)
	}
	if !w.Fast || r.Enemy.edge(foeSpeed, heroSpeed) != slapsFaster {
		t.Error("he is not faster")
	}
}

func TestLocksGatherAndBreak(t *testing.T) {
	r, u := jailed[*Tumbler](t, 1)
	b := boutOf(r)
	for b.Dt = LockEvery - frame; u.Locks == 0; b.Dt = frame {
		u.Pass(b)
	}
	for range 9 {
		b.Dt = LockEvery
		u.Pass(b)
	}
	if u.Locks != LocksMost {
		t.Fatalf("%d locks", u.Locks)
	}
	big := Blow{Move: &tumblerSkills[1].Stages[0], Theirs: true, Damage: 100}
	small := Blow{Move: &tumblerSkills[0].Stages[0], Theirs: true, Damage: 100}
	if u.Weigh(b, big) != 150 || u.Weigh(b, small) != 100 {
		t.Errorf("%d and %d", u.Weigh(b, big), u.Weigh(b, small))
	}
	r.Enemy.Bar.start(big.Move, big.Move.Time)
	b.Dt = 0
	if u.Pass(b); u.Edges().FoeSpeed != -15 {
		t.Errorf("edges %+v", u.Edges())
	}
	r.Enemy.Bar.start(small.Move, small.Move.Time)
	if u.Pass(b); u.Edges().FoeSpeed != 0 {
		t.Error("the small one is slower")
	}
	press(r, 0, false)
	if press(r, 0, true); u.Locks != LocksMost {
		t.Error("the basic attack breaks a lock")
	}
	if press(r, r.Hero.chain("basic_heavy"), false); u.Locks != LocksMost-1 || r.Hero.Deeds.Counts[brokenKey] != 1 {
		t.Errorf("%d locks after a costly hit", u.Locks)
	}
}

func TestASharedMoveBlowsUpAllLocks(t *testing.T) {
	r, u := jailed[*Tumbler](t, 1)
	k := trickIn[*Knot](t, r)
	k.Tied, k.Turns, u.Locks = true, KnotTurns, 4
	i := r.Hero.chain("basic_heavy")
	m := Blow{Move: &r.Hero.Chains[i].Skill.Stages[0], Pressed: true, Damage: 1}
	if !k.shares(m) || heroOf(r.Hero.Chains[i].Skill) == Nobody {
		t.Fatal("the move is not shared")
	}
	hp := r.Enemy.HP
	u.Feel(boutOf(r), m)
	k.Feel(boutOf(r), m)
	if u.Locks != 0 || hp-r.Enemy.HP != 4*lockBursts || r.Hero.Deeds.Counts[brokenKey] != 4 {
		t.Errorf("%d locks, %d damage", u.Locks, hp-r.Enemy.HP)
	}
}
