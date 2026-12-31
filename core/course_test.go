package core

import (
	"slices"
	"testing"
	"time"
)

// atTheTable is a fight with one of the bosses of the act, under the flame and nothing else.
func atTheTable[T Trick](t *testing.T, a Area) (*Run, T, *Flame) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	a.Also = nil
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 1000, 1000
	r.Hero.Energy = MaxEnergy
	var boss T
	var flame *Flame
	found := 0
	for _, x := range r.Enemy.Tricks {
		switch x := x.(type) {
		case *Flame:
			flame = x
			found++
		case T:
			boss = x
			found++
		}
	}
	if found != 2 {
		t.Fatalf("the fight has %v", r.Enemy.Tricks)
	}
	return r, boss, flame
}

func flaming(t *testing.T) (*Run, *Flame, int) {
	t.Helper()
	r, f := ring[*Flame](t, newFlame)
	return r, f, r.Hero.chain("basic_heavy")
}

func bossCostly(r *Run) {
	r.Enemy.land(1, &r.Hero, false)
	r.Enemy.feel(&r.Hero)
}

func TestTheFlame(t *testing.T) {
	r, f, costly := flaming(t)
	press(r, 0, false)
	if press(r, 0, true); f.Step != flameStarts {
		t.Errorf("the basic attack turns it to %d", f.Step)
	}
	if force := r.Hero.edge(foeForce, heroForce); force != flameStarts*flameMore {
		t.Errorf("the heroes hit %d%% harder", force)
	}
	if press(r, costly, false); f.Step != 3 || r.Hero.Deeds.Counts[glowKey] != 0 || !slices.Contains(r.game.Profile.Seen, flameSeen) {
		t.Errorf("step %d, %d glows", f.Step, r.Hero.Deeds.Counts[glowKey])
	}
	if press(r, costly, false); f.Step != 4 || r.Hero.Deeds.Counts[glowKey] != 1 {
		t.Errorf("step %d, %d glows", f.Step, r.Hero.Deeds.Counts[glowKey])
	}
	hp, foe := r.Hero.HP, r.Enemy.HP
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	f.Feel(b, Blow{Move: &Move{Energy: -2}, Pressed: true})
	if f.Step != flameAfter || hp-r.Hero.HP != flameBurnsUs || r.Enemy.HP != foe || r.Hero.Deeds.Counts[boilKey] != 0 {
		t.Errorf("step %d, %d and %d HP lost", f.Step, hp-r.Hero.HP, foe-r.Enemy.HP)
	}
	f.Step, r.Hero.HP = 4, 1
	if f.Feel(b, Blow{Move: &Move{Energy: -2}, Pressed: true}); r.Hero.HP != 1 {
		t.Errorf("boiling over leaves %d HP", r.Hero.HP)
	}
}

func TestTheFoeBoilsOver(t *testing.T) {
	r, _, f := atTheTable[*OldOnion](t, courseAreas[0])
	f.Step = 4
	strikeAt := r.Enemy.HP
	bossCostly(r)
	if f.Step != flameAfter || strikeAt-r.Enemy.HP != flameBurnsIt || r.Hero.Deeds.Counts[boilKey] != 1 || !f.Theirs {
		t.Errorf("step %d, %d HP lost", f.Step, strikeAt-r.Enemy.HP)
	}
}

func TestBoilingOverWithTheLastHitWins(t *testing.T) {
	r, f, costly := flaming(t)
	f.Step, r.Enemy.HP = 4, 1
	press(r, costly, false)
	if letPass(r, 3*time.Second); r.Outcome != Won {
		t.Errorf("the run is %v", r.Outcome)
	}
	r, _, f = atTheTable[*OldOnion](t, courseAreas[0])
	f.Step, r.Enemy.HP = 4, flameBurnsIt
	bossCostly(r)
	if letPass(r, 3*time.Second); r.Outcome != Won {
		t.Errorf("the foe boils to death and the run is %v", r.Outcome)
	}
}

func TestOneStepForEveryMove(t *testing.T) {
	r, f, _ := flaming(t)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	three := &Move{Energy: -2, Effects: []Effect{{Do: doDamage, Amount: 4, Hits: 3}}}
	if f.Feel(b, Blow{Move: three, Pressed: true, Damage: 12}); f.Step != 3 {
		t.Errorf("three hits turn it to %d", f.Step)
	}
	if f.Feel(b, Blow{Move: &Move{Energy: -2}, Pressed: true}); f.Step != 4 || r.Hero.Deeds.Counts[glowKey] != 0 {
		t.Errorf("a move without damage turns it to %d", f.Step)
	}
}

func TestTheFlameCools(t *testing.T) {
	r, f, _ := flaming(t)
	f.Step = 3
	r.togglePause()
	if letPass(r, 2*flameCools); f.Step != 3 {
		t.Errorf("it cools to %d during a pause", f.Step)
	}
	r.togglePause()
	r.Enemy.Halt = time.Hour
	if letPass(r, flameCools+time.Second); f.Step != 2 {
		t.Errorf("step %d after a while", f.Step)
	}
	if letPass(r, 3*flameCools); f.Step != flameAfter {
		t.Errorf("the floor is %d", f.Step)
	}
}

func TestTheFlameStaysForTheNextFight(t *testing.T) {
	r, f, _ := flaming(t)
	f.Step, r.Enemy.HP = 4, 0
	r.next()
	if f.Step != 4 || !slices.Contains(r.Enemy.Tricks, Trick(f)) {
		t.Errorf("step %d", f.Step)
	}
}

func TestOldOnion(t *testing.T) {
	r, o, _ := atTheTable[*OldOnion](t, courseAreas[0])
	press(r, 0, true)
	if letPass(r, frame); o.Fallen != 0 {
		t.Error("the basic attack takes a coat")
	}
	r.Enemy.HP, r.Enemy.said = 1000-2*coatIs*10, nil
	letPass(r, frame)
	if o.Fallen != 2 || r.Enemy.edge(foeSpeed, heroSpeed) != 2*coatFaster || !slices.Equal(r.Enemy.said, []string{textLookAwayPlease}) {
		t.Errorf("%d coats, %q", o.Fallen, r.Enemy.said)
	}
	if o.Edges().Taken != 0 {
		t.Error("the core is bare too early")
	}
	r.Enemy.HP = 1000 - coats*coatIs*10
	letPass(r, frame)
	if o.Fallen != coats || o.Edges().Taken != coreTaken || r.Enemy.said[len(r.Enemy.said)-1] != textThatOneWasPrivate {
		t.Errorf("%d coats, %q", o.Fallen, r.Enemy.said)
	}
}

func TestTheCrust(t *testing.T) {
	r, c, f := atTheTable[*Crust](t, courseAreas[1])
	costly := r.Hero.chain("basic_heavy")
	press(r, 0, true)
	if f.Step != flameStarts || !c.cold() {
		t.Error("the basic attack warms it")
	}
	hit := func(step int) int {
		f.Step, r.Enemy.HP, r.Hero.Energy = step, 1000, MaxEnergy
		r.Hero.Chains[costly].Stage, r.Hero.Chains[costly].Cooldown = 0, 0
		strike(r, costly, false)
		return 1000 - r.Enemy.HP
	}
	cold, mild, hot := hit(2), hit(3), hit(4)
	if cold >= mild || hot <= mild*11/10 {
		t.Errorf("%d cold, %d mild, %d hot", cold, mild, hot)
	}
	if f.Step = 4; r.Enemy.edge(foeForce, heroForce) != crustForce {
		t.Error("it does not hit harder when golden")
	}
	f.Step, r.Enemy.said = 2, nil
	letPass(r, frame)
	f.Step = 4
	letPass(r, frame)
	if !c.Golden || c.Cold || !slices.Contains(r.Enemy.said, textNowImGolden) {
		t.Errorf("%q", r.Enemy.said)
	}
}

func TestMissThymesList(t *testing.T) {
	r, m, _ := atTheTable[*MissThyme](t, courseFinale)
	list := func() (big []bool) {
		for _, move := range m.Slip {
			big = append(big, move.Big)
		}
		return big
	}
	if !slices.Equal(list(), []bool{false, false, false}) {
		t.Fatalf("the slip is %v", list())
	}
	var did []bool
	for r.Intro > 0 || len(did) < 8 {
		done := m.moves
		r.Hero.Bar.Move = nil
		r.Update(Input{}, frame)
		if m.moves > done {
			did = append(did, r.Enemy.Last.Move.Big)
		}
		if r.Time > time.Minute {
			t.Fatalf("she only did %v", did)
		}
	}
	if !slices.Equal(did, []bool{false, false, false, true, false, false, false, true}) {
		t.Errorf("she does %v", did)
	}
	if !slices.Contains(r.Enemy.said, textThatsDone) {
		t.Error("she does not cross out")
	}
}

func TestMissThymeTurnsTheStoveAndLosesTheList(t *testing.T) {
	r, m, f := atTheTable[*MissThyme](t, courseFinale)
	press(r, 0, true)
	if letPass(r, frame); m.Turns || !m.Listed {
		t.Error("too early")
	}
	r.Enemy.Halt = 0
	r.Enemy.HP, f.Step = 600, 4
	for range int((thymeStove + time.Second) / frame) {
		if f.Cool = 0; m.Stove.Other { // it has turned
			break
		}
		r.Hero.Bar.Move = nil
		r.Enemy.Chains[1].Rests = true
		r.Update(Input{}, frame)
	}
	if !m.Turns || f.Step != flameAfter || r.Enemy.HP != 600-flameBurnsIt || !slices.Contains(r.Enemy.said, textNotOnTheList) || r.Hero.Deeds.Counts[boilKey] != 1 {
		t.Errorf("step %d, HP %d, %q", f.Step, r.Enemy.HP, r.Enemy.said)
	}
	r.Enemy.HP = 300
	if letPass(r, frame); m.Listed || m.Slip[0] != nil || r.Enemy.Bar.Move != nil || !slices.Contains(r.Enemy.said, textWhereToBuyThat) {
		t.Fatal("she keeps the list")
	}
	hp := r.Hero.HP
	if letPass(r, thymeStill+thymeBag-200*time.Millisecond); r.Hero.HP != hp || r.Enemy.Bar.Move != nil {
		t.Error("she does not stand still")
	}
	if letPass(r, 400*time.Millisecond); r.Hero.HP >= hp {
		t.Error("the handbag does not hit")
	}
	hp = r.Hero.HP
	if letPass(r, thymeBag); r.Hero.HP >= hp || r.Enemy.Bar.Move != nil {
		t.Error("not again")
	}
}

// The meal that a challenge asks for is there before the place where it counts.
func TestThePlateComesBeforeTheLarder(t *testing.T) {
	if courseVisits[0].Key != platesKey || courseVisits[0].After != "tasteless" || courseAreas[1].After != "tasteless" {
		t.Error("the plate comes too late")
	}
}
