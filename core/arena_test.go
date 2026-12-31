package core

import (
	"math/rand/v2"
	"testing"
	"time"
)

// winner is a game in which every area up to the end of some worlds is won.
func winner(worlds int, seed uint64) *Game {
	g := NewGame(Options{})
	g.rng = rand.New(rand.NewPCG(seed, 5))
	for i := range Worlds[:worlds] {
		for _, a := range Worlds[i].places() {
			g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
			g.Profile.Seen = append(g.Profile.Seen, wordsKey(a))
		}
	}
	return g
}

func arena(t *testing.T, mode int) (*Game, *Arena, *Run) {
	t.Helper()
	g := winner(1, 1)
	g.showPrototypes()
	g.showArena(&Modes[mode], g.showPrototypes)
	m := g.Screen.(*Arena)
	tap(t, g, textStart)
	return g, m, g.Screen.(*Run)
}

func TestCrowd(t *testing.T) {
	g, m, r := arena(t, 0)
	all := crowdWaves*crowdWave + 1
	if n := len(r.Waiting()); n != crowdSeen {
		t.Errorf("%d wait in line", n)
	}
	if r.Before() != all-1 || r.Enemy.Boss {
		t.Fatalf("%d before the boss, boss %t", r.Before(), r.Enemy.Boss)
	}
	usual := newEnemy(m.Area.Enemies[0], 1, false).MaxHP
	if r.Enemy.MaxHP*2 > usual {
		t.Errorf("a weak foe has %d HP, a usual one %d", r.Enemy.MaxHP, usual)
	}

	// The damage that is left hits the next one, and the one after that.
	r.Hero.Power = 100
	r.Hero.give(Shield, 20, &r.Hero)
	r.Enemy.change(Hit{HP: -r.Enemy.HP - 10000})
	wait(g, 2*crowdPause+6*frame)
	if m.Beaten < 2 || m.Most < 2 {
		t.Errorf("%d fell, at most %d with one blow", m.Beaten, m.Most)
	}
	if r.Hero.Has(Shield) == 0 {
		t.Error("the shield is gone with the first foe")
	}

	for range 2 * all {
		if r.Outcome != Fighting {
			break
		}
		r.Enemy.spare, r.Enemy.HP, r.Hero.HP = 0, 0, r.Hero.MaxHP
		wait(g, stagePause+2*frame)
	}
	wait(g, backAfter+4*frame)
	if m.Outcome != Won || m.Beaten != all || g.Screen != Screen(m) {
		t.Errorf("after all of them: %v, %d beaten", m.Outcome, m.Beaten)
	}
}

func TestFeud(t *testing.T) {
	g, m, r := arena(t, 1)
	gold, xp := g.Profile.Gold, g.Profile.XP
	for met, others := range feudOthers {
		for range others {
			if r.Enemy.Boss {
				t.Fatalf("the boss is there too early at meeting %d", met)
			}
			r.Enemy.HP = 0
			wait(g, stagePause+2*frame)
		}
		e := &r.Enemy
		if want := e.MaxHP * (feudMeetings - met) / feudMeetings; !e.Boss || max(e.HP-want, want-e.HP) > 1 {
			t.Fatalf("meeting %d: %s with %d of %d HP", met, e.Name, e.HP, e.MaxHP)
		}
		if met == 1 && e.Has(Shield) == 0 {
			t.Error("it is back without the shield")
		}
		if met < feudMeetings-1 {
			e.states = [statusCount]state{}
			e.change(Hit{HP: -10000})
			g.Update(Input{}, frame)
			if !r.Leaves || !e.Alive() || r.Before() != 0 || m.Met != met+1 {
				t.Fatalf("meeting %d: it does not leave with %d HP", met, e.HP)
			}
			wait(g, feudPause+2*frame)
			if r.Leaves {
				t.Error("it still leaves while the next one fights")
			}
		}
	}
	r.aside, r.Enemy.little, r.Enemy.HP = nil, nil, 0
	wait(g, backAfter+6*frame)
	if m.Outcome != Won || g.Screen != Screen(m) {
		t.Errorf("after the last meeting: %v", m.Outcome)
	}
	if g.Profile.Gold != gold || g.Profile.XP != xp {
		t.Error("it changes the saved game")
	}
}

func TestArenaPages(t *testing.T) {
	g := winner(2, 1)
	g.showArena(&Modes[0], g.showPrototypes)
	m := g.Screen.(*Arena)
	m.turn(1)
	if m.World != &Worlds[1] || m.Area.ID != Worlds[1].Areas[0].ID {
		t.Errorf("the second page shows %s", m.World.Name)
	}
	if m.turn(1); m.World != &Worlds[0] {
		t.Errorf("after the last page comes %s", m.World.Name)
	}
	for _, r := range m.Result() {
		t.Errorf("a result before the first try: %c", r)
	}
}

// How hard the modes are, and how long they take.
func TestArenaBalance(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	const tries = 24
	for k := range Modes {
		for i := range Worlds[:arenaWorlds] {
			for j, a := range winner(i+1, 0).Profile.arenas(&Worlds[i]) {
				t.Run(Modes[k].Key+"/"+a.ID, func(t *testing.T) {
					t.Parallel()
					for _, level := range []string{Easy, Normal} {
						for _, b := range bots {
							won, met, beaten, most, took, hp := 0, 0, 0, 0, time.Duration(0), 0
							for seed := range uint64(tries) {
								b := b.fresh(seed)
								g := winner(i+1, seed)
								g.Profile.Difficulty = level
								g.showArena(&Modes[k], g.showTown)
								m := g.Screen.(*Arena)
								m.visit(&Worlds[i])
								m.Area = m.Areas[j]
								m.start()
								r := g.Screen.(*Run)
								for range 60 * 60 * 20 {
									if g.Screen != Screen(r) {
										break
									}
									in := Input{}
									if r.Outcome == Fighting && !r.Between() {
										in = b.press(r)
									}
									g.Update(in, frame)
								}
								took += m.Time
								met, beaten, most = met+m.Met, beaten+m.Beaten, most+m.Most
								if m.Outcome == Won {
									won++
									hp += r.Hero.HP * 100 / r.Hero.MaxHP
								}
							}
							t.Logf("%-6s %-10s %-6s %-8s wins %2d of %d, %4.1f beaten, met %.1f, most %.1f, %v, %d %% HP left", Modes[k].Key, a.ID, level, b.name, won, tries,
								float64(beaten)/tries, float64(met)/tries, float64(most)/tries, (took / tries).Round(time.Second), hp/max(won, 1))
						}
					}
				})
			}
		}
	}
}

// A boss whose own rule stops the loss of HP still leaves after every quarter.
func TestFeudStrongerThanRules(t *testing.T) {
	k := areaByID("lamps").Boss
	e := newEnemy(k, 10, true)
	e.least = e.MaxHP * 3 / 4
	e.floor = e.MaxHP / 4
	e.change(Hit{HP: -10000})
	if e.HP != e.least {
		t.Errorf("%d HP are left instead of %d", e.HP, e.least)
	}
}

// A boss who leaves takes along what its rule did to the skills of the heroes.
func TestFeudGivesTheSkillsBack(t *testing.T) {
	for _, id := range []string{"coatcheck", "pier"} {
		g := NewGame(Options{})
		g.Profile = upTo(id)
		m := &Arena{Area: areaByID(id), Mode: &Modes[1], game: g}
		m.start()
		r := g.Screen.(*Run)
		for i := range r.Hero.Chains {
			r.Hero.Chains[i].Rests, r.Hero.Chains[i].Shut = true, time.Second
		}
		r.nextStage()
		for i, c := range r.Hero.Chains {
			if c.Rests || c.Shut > 0 {
				t.Errorf("%s: skill %d is still locked", id, i)
			}
		}
	}
}
