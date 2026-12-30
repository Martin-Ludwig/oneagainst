package core

import (
	"slices"
	"testing"
	"time"
)

// lazy are the players who hardly do anything.
var lazy = []bot{
	{name: "idle", idles: true},
	{name: "lazy", lazy: true},
}

// Pressing whatever is ready is enough for Easy, and on
// Normal not where the foes strike hardest. Whoever parries now and then gets through everything.
// Every place is measured with -search:
//
//	go test ./core -run Difficulties -v -search
func TestDifficulties(t *testing.T) {
	places, runs := []Area{Areas[0], Areas[3], Areas[5], Areas[7]}, 20
	if *search {
		places, runs = Places(), 24
	}
	all := slices.Concat(lazy, bots)
	for _, level := range []string{Easy, Normal} {
		for n, a := range places {
			t.Run(level+"/"+a.ID, func(t *testing.T) {
				t.Parallel()
				wins, hp := make([]int, len(all)), make([]int, len(all))
				var fighting time.Duration
				fights := 0
				for i, b := range all {
					b.level, b.knows = level, true
					for seed := range uint64(runs) {
						f := b.explore(a, defaultLoadout, seed)
						if b.name == "average" {
							fighting, fights = fighting+f.fighting, fights+f.stages
						}
						if f.won {
							wins[i]++
							hp[i] += f.hp
						}
					}
					hp[i] /= max(wins[i], 1)
				}
				t.Logf("idle, lazy, slow, average, good: won %2v of %d with %2v%% HP left, %.1f s per fight", wins, runs, hp, fighting.Seconds()/float64(max(fights, 1)))
				if *search {
					return
				}
				if wins[0] > 0 {
					t.Error("somebody won without pressing anything")
				}
				if wins[3] < runs*9/10 {
					t.Errorf("average players won only %d of %d", wins[3], runs)
				}
				if few := wins[1] < runs*3/4; (n == 1 || n == 2) && few != (level == Normal) {
					t.Errorf("lazy players won %d of %d", wins[1], runs)
				}
			})
		}
	}
}

// chooseEasy answers the question that a new game begins with.
func chooseEasy(t *testing.T, g *Game) {
	t.Helper()
	wait(g, slideAfter+frame)
	tap(t, g, textEasy)
}

func TestWhoeverKeepsLosingHearsOfEasy(t *testing.T) {
	for _, level := range []string{Easy, Normal} {
		g := NewGame(Options{})
		g.Profile.Difficulty = level
		for n := range tooManyLost + 1 {
			g.startRun(Areas[0])
			r := g.Screen.(*Run)
			r.Hero.HP = 0
			for range 60 * 20 {
				if r.Outcome == Lost && r.Ended > continueAfter {
					break
				}
				g.Update(Input{}, frame)
			}
			if want := level == Normal && n == tooManyLost-1; (r.Tip.Text == textEasier) != want {
				t.Errorf("%s, lost %d times: %q", level, n+1, r.Tip.Text)
			}
		}
	}
}

// duelists are a hero and a foe whose big move is in the bar.
func duelists(weight int) (hero, foe Fighter) {
	hero, foe = newHero(defaultLoadout), newHero(defaultLoadout)
	hero.HP, hero.MaxHP, foe.Weight = 500, 500, weight
	foe.Energy = MaxEnergy
	foe.press(foe.chain("basic_heavy"), &hero)
	return hero, foe
}

func (f *Fighter) chain(id string) int {
	return slices.IndexFunc(f.Chains, func(c Chain) bool { return c.Skill.ID == id })
}

func TestParry(t *testing.T) {
	loses := func(weight int, perfect bool) int {
		hero, foe := duelists(weight)
		if perfect {
			hero.press(0, &foe)
			hero.Bar.Charged = hero.Bar.Time * 95 / 100
			hero.press(0, &foe)
			if parried := weight > 0; hero.Last.Parries != parried || foe.Parried != parried || hero.MayParry(&foe) {
				t.Errorf("weight %d: parries %v", weight, hero.Last.Parries)
			}
		}
		foe.advance(2*time.Second, &hero)
		return 500 - hero.HP
	}
	plain := loses(0, false)
	if heavy, parried := loses(150, false), loses(150, true); heavy != plain*5/2 || parried != plain/2 {
		t.Errorf("a big move does %d, a heavy one %d and a parried one %d", plain, heavy, parried)
	}
	if loses(0, true) != plain {
		t.Error("something without weight was parried")
	}

	hero, foe := duelists(150)
	hero.parry(&foe)
	foe.Bar.interrupt()
	foe.Chains[2].Cooldown = 0
	foe.press(foe.chain("basic_heavy"), &hero)
	if !hero.MayParry(&foe) {
		t.Error("the next big move is parried already")
	}
}

// The first time that somebody can parry, the fight waits for it, also in an old game.
func TestParryIsPractised(t *testing.T) {
	for _, level := range []string{"", Easy, Normal} {
		g := NewGame(Options{})
		g.Profile.Difficulty, g.Profile.Seen = level, append(g.Profile.Seen, "parry", wordsKey(Areas[0]))
		g.startRun(Areas[0])
		r := g.Screen.(*Run)
		r.Stage = r.Area.Stages - 1
		r.nextStage()
		r.Hero.MaxHP, r.Hero.HP, r.Enemy.MaxHP, r.Enemy.HP = 9999, 9999, 9999, 9999
		for range 60 * 60 {
			if g.Update(Input{}, frame); r.Drills() {
				break
			}
		}
		if r.Drills() != (level != "") {
			t.Fatalf("%q: waits %v", level, r.Drills())
		}
		if level == "" {
			continue
		}
		at, foe := r.Time, r.Enemy.Bar.Charged
		wait(g, 10*time.Second)
		if !r.Drills() || r.Time != at || r.Enemy.Bar.Charged != foe {
			t.Errorf("%s: the fight went on by itself", level)
		}
		g.Update(Input{Confirm: true}, frame)
		if r.Drills() || !r.Enemy.Parried || r.Twist.Text != textParryDone || !g.Profile.has(parryKey) {
			t.Errorf("%s: parried %v, %q", level, r.Enemy.Parried, r.Twist.Text)
		}
		for range 60 * 60 {
			if g.Update(Input{}, frame); r.Drills() {
				t.Fatalf("%s: it waits again", level)
			}
		}
	}
}

func TestDifficultyIsChosen(t *testing.T) {
	first := func(g *Game) *Menu {
		t.Helper()
		g.Open()
		g.Update(Input{Tap: &Point{320, 160}}, frame) // the title
		m, ok := g.Screen.(*Menu)
		if !ok || m.Kind != DifficultyQuestion {
			t.Fatalf("%T instead of the question", g.Screen)
		}
		g.Update(Input{Tap: &Point{320, 160}}, frame)
		if g.Screen != Screen(m) || g.Profile.Difficulty != "" {
			t.Fatal("a double tap on the title has chosen")
		}
		wait(g, slideAfter)
		return m
	}

	store := &memStore{}
	g := NewGame(Options{Store: store})
	first(g)
	tap(t, g, textNormal)
	if _, ok := g.Screen.(*Story); !ok {
		t.Errorf("%T instead of the prologue", g.Screen)
	}
	if p := NewGame(Options{Store: store}).Profile; p.Difficulty != Normal {
		t.Errorf("%q was saved", p.Difficulty)
	}

	// Who has played before is asked once and loses nothing, not even by changing it.
	store = &memStore{data: []byte(`{"rank":3,"gold":70,"seen":["` + prologueKey + `"]}`)}
	g = NewGame(Options{Store: store})
	first(g)
	tap(t, g, textEasy)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Fatalf("%T instead of the town", g.Screen)
	}
	g.showOptions()
	tap(t, g, TextDifficulty+": "+textEasy)
	tap(t, g, TextDifficulty+": "+textNormal)
	tap(t, g, TextDifficulty+": "+textEasy)
	g = NewGame(Options{Store: store})
	if p := g.Profile; p.Difficulty != Normal || p.Rank != 3 || p.Gold != 70 {
		t.Errorf("saved %q, rank %d, %d gold", p.Difficulty, p.Rank, p.Gold)
	}
	g.Open()
	g.Update(Input{Confirm: true}, frame)
	if m, ok := g.Screen.(*Menu); !ok || m.Kind != Town {
		t.Errorf("asked again: %T", g.Screen)
	}
}
