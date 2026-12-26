package core

import (
	"testing"
	"time"
)

// atBoss starts a run that has reached the boss of an area.
func atBoss(t *testing.T, id string) (*Game, *Run) {
	t.Helper()
	g := NewGame(Options{})
	for _, a := range Areas {
		if a.ID == id {
			g.Profile.Supplies = a.Supplies
			g.startRun(a)
			r := g.Screen.(*Run)
			r.Stage = a.Stages - 1
			r.nextStage()
			if r.Speaking() {
				r.heard()
			}
			return g, r
		}
	}
	t.Fatalf("no area %s", id)
	return nil, nil
}

// The little ones fight in her place, and then she goes on where she was.
func TestLittleOnesComeFirst(t *testing.T) {
	g, r := atBoss(t, "fire")
	r.Hero.HP, r.Hero.MaxHP = 5000, 5000
	boss, left := r.Enemy.Name, r.Enemy.MaxHP/2-1
	r.Enemy.HP = left
	wait(g, frame)
	for n := range 2 {
		if r.Enemy.Name != littleWick.Name || r.Enemy.Boss || !r.Twist.Shown() && n == 0 {
			t.Fatalf("%s steps up, twist %+v", r.Enemy.Name, r.Twist)
		}
		r.Enemy.HP = 0
		wait(g, frame)
		if r.Outcome != Fighting || !r.Between() || r.Stage != r.Area.Stages {
			t.Fatal("a little one ended the stage")
		}
		wait(g, littlePause)
	}
	if r.Enemy.Name != boss || r.Enemy.HP > left || r.Enemy.HP < left-60 {
		t.Fatalf("%s is back with %d HP, want %d", r.Enemy.Name, r.Enemy.HP, left)
	}
	wait(g, time.Second)
	if r.aside != nil || r.Enemy.Name != boss {
		t.Error("they came twice")
	}
	r.Enemy.HP = 0
	wait(g, 2*frame)
	if r.Outcome != Won || g.Profile.Tallies["green"].Foes != 1 {
		t.Errorf("outcome %v, %d foes; want a victory over one", r.Outcome, g.Profile.Tallies["green"].Foes)
	}
}

// Midnight gives both the HP they had, unless somebody interrupts it.
func TestMidnightTurnsBack(t *testing.T) {
	for _, stopped := range []bool{false, true} {
		g, r := atBoss(t, "clockwork")
		r.Hero.MaxHP, r.Hero.HP = 9000, 9000
		wait(g, time.Second)
		full := r.Enemy.MaxHP
		r.Enemy.HP, r.Hero.HP = full/2-1, 4000
		for range 60 * 4 {
			if m := r.Enemy.Bar.Move; m != nil && m.Rewinds() {
				break
			}
			wait(g, frame)
		}
		if m := r.Enemy.Bar.Move; m == nil || !m.Rewinds() || r.Twist.Text != textMidnight {
			t.Fatal("no midnight after half of the HP")
		}
		if stopped && !r.Enemy.interrupted() {
			t.Fatal("cannot be interrupted")
		}
		wait(g, 3*time.Second+2*frame)
		if back := r.Enemy.HP > full/2 && r.Hero.HP > 8000; back == stopped {
			t.Errorf("stopped %v: %d of %d HP, the hero %d", stopped, r.Enemy.HP, full, r.Hero.HP)
		}
	}
}

// Frames never take the same time. The hit that puts the boss to sleep is no reason to
// wake up again, however long the next frame is.
func TestTheNapOutlastsItsHit(t *testing.T) {
	g, r := atBoss(t, "shadow")
	r.Hero.HP, r.Hero.MaxHP = 5000, 5000
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	r.Hero.Last = Landing{Move: &SkillByID("basic_blade").Stages[0], Damage: NapHit}
	for i := range 60 {
		g.Update(Input{}, frame-time.Duration(i%7)*time.Millisecond)
		if r.Enemy.Asleep == 0 {
			t.Fatalf("awake after %d frames", i)
		}
	}
	r.Hero.Last = Landing{Move: &SkillByID("basic_blade").Stages[0], Damage: NapHit}
	wait(g, 2*frame)
	if r.Enemy.Asleep > 0 {
		t.Error("a hard hit does not wake it")
	}
}

func TestNightsTakeTurns(t *testing.T) {
	for id, all := range nights {
		g := NewGame(Options{})
		a := Area{Set: setByID(id), Stages: 12}
		if g.Profile.tonight(a) != nil {
			t.Errorf("%s: something is going on before the boss is beaten", id)
		}
		g.Profile.Challenges = append(g.Profile.Challenges, id+"/"+bossKey)
		for range 2 {
			for i := range all {
				if n := g.Profile.tonight(a); n != &all[i] {
					t.Errorf("%s: %v instead of %s", id, n, all[i].Name)
				}
			}
			if n := g.Profile.tonight(a); n != nil {
				t.Errorf("%s: %s instead of a plain trip", id, n.Name)
			}
		}
	}
}

// The champion waits halfway, and the boss is always the same.
func TestNightHasAChampion(t *testing.T) {
	g := NewGame(Options{})
	for _, a := range Areas {
		for i := range NightsOf(a.Set) {
			n := &NightsOf(a.Set)[i]
			r := &Run{Area: a, Night: n, game: g}
			for r.Stage = 1; r.Stage <= a.Stages; r.Stage++ {
				k := r.opponent()
				if (k.Name == n.Champion.Name) != (r.Stage == a.Stages/2) || (k.Name == a.Boss.Name) != (r.Stage == a.Stages) {
					t.Errorf("%s, %s: %s on stage %d", a.Place, n.Name, k.Name, r.Stage)
				}
			}
		}
	}
}

// Every night can be won about as well as a plain trip.
func TestNightsAreFair(t *testing.T) {
	const runs = 24
	for _, a := range Areas {
		for i, n := range NightsOf(a.Set) {
			t.Run(n.Name, func(t *testing.T) {
				t.Parallel()
				for _, b := range bots {
					b.beaten = append(before(a), a)
					wins := 0
					for seed := range uint64(runs) {
						if b.run(a, defaultLoadout, seed*uint64(len(nights[a.ID])+1)+uint64(i)).won() {
							wins++
						}
					}
					t.Logf("%s, %s: the %s player won %d of %d", a.Place, n.Name, b.name, wins, runs)
					if least := map[string]int{"slow": runs / 4, "average": runs * 9 / 10, "good": runs * 9 / 10}[b.name]; wins < least {
						t.Errorf("want at least %d", least)
					}
				}
			})
		}
	}
}

// The mirror turns the four buttons around, with the keys that belong to the places.
func TestTheMirrorSwapsTheButtons(t *testing.T) {
	g, r := atBoss(t, "illusion")
	wait(g, frame)
	left, right := r.Hero.chain("basic_kick")-1, r.Hero.chain("basic_guard")-1
	first, last := r.Buttons[left].Area, r.Buttons[right].Area
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	wait(g, 2*frame)
	if !r.Twist.Shown() || r.Buttons[left].Area != last || r.Buttons[right].Area != first {
		t.Fatalf("twist %+v, the first button is at %v", r.Twist, r.Buttons[left].Area)
	}
	if r.Buttons[left].Key != KeyR || r.Buttons[right].Key != KeyL {
		t.Errorf("keys %v and %v", r.Buttons[left].Key, r.Buttons[right].Key)
	}
	x, y := last.X+last.W/2, last.Y+last.H/2
	g.Update(Input{Tap: &Point{x, y}}, frame)
	if m := r.Hero.Last.Move; m == nil || m.Skill.ID != "basic_kick" {
		t.Error("a tap on the right does not use the skill of the shoes")
	}
}

// The held note takes the energy of the hero, second after second, until it is stopped.
func TestTheHeldNoteDrains(t *testing.T) {
	g, r := atBoss(t, "mesmer")
	r.Hero.MaxHP, r.Hero.HP = 9000, 9000
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	for range 60 * 4 {
		if m := r.Enemy.Bar.Move; m != nil && m.Holds() {
			break
		}
		wait(g, frame)
	}
	if m := r.Enemy.Bar.Move; m == nil || !m.Holds() || r.Twist.Text != textNote {
		t.Fatal("no note after half of the HP")
	}
	r.Hero.Bar.Move, r.Hero.Tireless, r.Hero.Energy = nil, false, 10
	wait(g, 2*time.Second+2*frame)
	if r.Hero.Energy > 8 {
		t.Errorf("still %d energy", r.Hero.Energy)
	}
	if !r.Enemy.interrupted() || r.Enemy.Bar.Move != nil {
		t.Error("the note cannot be stopped")
	}
}
