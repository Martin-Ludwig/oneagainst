package core

import (
	"math/rand/v2"
	"slices"
	"testing"
	"time"
)

// besiege starts a raid in a game in which the first act is over.
func besiege(t *testing.T, level string, seed uint64) *Siege {
	t.Helper()
	g := NewGame(Options{})
	g.rng = rand.New(rand.NewPCG(seed, 1))
	g.Profile.Difficulty, g.Profile.Loadout = level, defaultLoadout
	for _, a := range Worlds[0].places() {
		g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
	}
	g.Profile.Seen = append(g.Profile.Seen, ending.Key)
	g.showRaid(&Raids[0], false, g.showTown)
	s := g.Screen.(*Siege)
	s.Talk = Talk{}
	return s
}

// taste says which helper a player takes.
type taste func(s *Siege) *Folk

func anybody(s *Siege) *Folk { return s.Offer[0] }

func only(guards bool) taste {
	return func(s *Siege) *Folk {
		if i := slices.IndexFunc(s.Offer, func(f *Folk) bool { return f.Guards == guards }); i >= 0 {
			return s.Offer[i]
		}
		return s.Offer[0]
	}
}

// defend lets b play the whole raid.
func (b *bot) defend(s *Siege, choose taste, seed uint64) (boss time.Duration) {
	b = b.fresh(seed)
	s.start()
	for range 60 * 600 {
		r, ok := s.game.Screen.(*Run)
		if !ok {
			return boss
		}
		if s.chooses {
			s.pick(choose(s))
			continue
		}
		if r.Enemy.Boss && r.Outcome == Fighting && !r.Speaking() {
			boss += frame
		}
		s.game.Update(b.press(r), frame)
	}
	return boss
}

// Whoever parries now and then holds the gate on both difficulties, and nobody does it
// without pressing anything. The people do most of the damage, but not all of it. All
// tastes are measured with -search:
//
//	go test ./core -run Raid -v -search
func TestRaidIsBalanced(t *testing.T) {
	runs := 24
	tastes := map[string]taste{"any": anybody}
	if *search {
		runs = 120
		tastes["strikers"], tastes["guards"] = only(false), only(true)
	}
	for _, level := range []string{Easy, Normal} {
		for _, b := range append(slices.Clone(lazy), bots...) {
			b.level = level
			for name, choose := range tastes {
				won, met, mine, all, fell, left := 0, 0, 0, 0, 0, 0
				var boss, took time.Duration
				for seed := range uint64(runs) {
					s := besiege(t, level, seed)
					d := b.defend(s, choose, seed)
					took, fell = took+s.Clock, fell+s.Fell
					met += one(s.Boss())
					if s.Outcome == Won {
						won++
						boss += d
						left += 100 * s.run.Hero.HP / s.run.Hero.MaxHP
					}
					mine, all = mine+s.Mine, all+s.Mine
					for _, h := range s.Team {
						all += h.Dealt
					}
				}
				share := 100 * mine / all
				t.Logf("%-6s %-7s %-8s won %3d, met the boss %3d of %d; heroes %d%%, %.1f foes, boss %.0fs, all %.0fs, %d%% left", level, b.name, name,
					won, met, runs, share, float64(fell)/float64(runs), boss.Seconds()/float64(max(won, 1)), took.Seconds()/float64(runs), left/max(won, 1))
				if name != "any" {
					continue
				}
				switch {
				case b.idles && won > runs/10:
					t.Errorf("%s: somebody who presses nothing holds the gate %d times of %d", level, won, runs)
				case b.name == "average" && won < runs/2, b.name == "good" && won < runs*3/4:
					t.Errorf("%s: the %s player holds it only %d times of %d", level, b.name, won, runs)
				case !b.idles && !b.lazy && (share < 20 || share > 50):
					t.Errorf("%s: the %s player does %d%% of the damage, want 20 to 50", level, b.name, share)
				}
			}
		}
	}
}

// Three different ones to choose from: somebody who strikes to begin with, one who protects
// afterwards, never more people than the wall has places for, nobody beyond the last step.
func TestRaidOffers(t *testing.T) {
	for seed := range uint64(200) {
		s := besiege(t, Easy, seed)
		s.start()
		for s.Picks < 12 {
			if !s.chooses {
				s.Clock = 0
				s.choose()
			}
			hits, guards, seen := 0, 0, map[string]bool{}
			for _, f := range s.Offer {
				hits, guards = hits+one(!f.Guards), guards+one(f.Guards)
				seen[f.Key] = true
				if h := s.Hand(f); h == nil && len(s.Team) == raidTeam || h != nil && h.Steps == RaidSteps {
					t.Fatalf("%s cannot come", f.Name)
				}
			}
			switch {
			case len(seen) != len(s.Offer):
				t.Fatal("somebody is offered twice")
			case s.Picks == 0 && (hits != 3 || guards != 0), len(s.Team) < raidTeam && len(s.Offer) != 3:
				t.Fatalf("pick %d offers %d strikers and %d guards", s.Picks, hits, guards)
			case len(s.Team) < 3 && s.Picks > 0 && s.Picks < 3 && (hits == 0 || guards == 0):
				t.Fatalf("pick %d offers %d strikers and %d guards", s.Picks, hits, guards)
			}
			s.pick(s.Offer[seed%uint64(len(s.Offer))])
		}
		if len(s.Team) != raidTeam || s.due() {
			t.Fatalf("%d on the wall, and more to choose: %v", len(s.Team), s.due())
		}
	}
}

// A big move that gets through knocks a helper over, a parried or interrupted one lets all
// of them strike at once.
func TestRaidAnswersBigMoves(t *testing.T) {
	land := func(before func(s *Siege)) *Siege {
		s := besiege(t, Easy, 1)
		s.start()
		s.pick(&Folk{Key: "a", Hit: 10, Every: time.Minute})
		s.pick(&Folk{Key: "b", Hit: 10, Every: time.Minute})
		s.run.Intro = 0
		s.Rally = time.Hour
		s.run.Enemy.Last = Landing{Move: &Move{Big: true, Effects: []Effect{{Do: doDamage, Amount: 5}}}, Damage: 5}
		before(s)
		for range 40 {
			s.act(s.run, frame)
			s.run.Enemy.Last.Age += frame
		}
		return s
	}
	hit := land(func(s *Siege) { s.run.Hero.Deeds.Hurt += 5 })
	if hit.Down() == nil || hit.Rally < time.Hour {
		t.Error("a hit knocks nobody over")
	}
	if s := land(func(s *Siege) {}); s.Down() != nil {
		t.Error("a hit that the shield took knocks somebody over")
	}
	parried := land(func(s *Siege) { s.run.Hero.Deeds.Hurt, s.run.Enemy.Parried = 2, true })
	if parried.Down() != nil || parried.Team[0].Dealt == 0 || parried.Team[1].Dealt == 0 {
		t.Error("not everybody strikes after a parry")
	}
	if left := parried.Team[0].Wait; left < 20*time.Second {
		t.Errorf("the usual strike comes after %v", left)
	}
	if s := land(func(s *Siege) { s.run.Hero.Deeds.Stopped++ }); s.Team[0].Dealt == 0 {
		t.Error("nobody strikes after an interruption")
	}
}

// Somebody comes on quiet evenings, never before the two are together or after a lost run.
func TestRaidsComeSomeEvenings(t *testing.T) {
	s := besiege(t, Easy, 3)
	g := s.game
	p := &g.Profile
	p.Raids = Raided{}
	var waits []int
	for days, i := 0, 0; i < 400; i++ {
		days++
		if g.raided() != nil {
			waits = append(waits, days)
			p.Raids.Seen++
			days = 0
		}
	}
	if waits[0] != raidFirst || slices.Min(waits[1:]) <= raidRest || slices.Max(waits) != raidSurely {
		t.Errorf("days between two of them: %v", waits)
	}
	p.Raids.Quiet, p.LostInARow = 9, 1
	if g.raided() != nil {
		t.Error("somebody comes after a lost run")
	}
	p.LostInARow, p.Seen = 0, nil
	if g.raided() != nil {
		t.Error("somebody comes while he is alone")
	}
}

// The evening goes on whatever the player does, and the victory pays.
func TestRaidEnds(t *testing.T) {
	s := besiege(t, Easy, 5)
	g, p := s.game, &s.game.Profile
	p.Day.Trips, p.Raids.Quiet = TripsPerDay, raidSurely
	back := false
	g.nightfall(func() { back = true })
	s = g.Screen.(*Siege)
	s.Talk = Talk{}
	gold := p.Gold
	s.decline()
	if _, ok := g.Screen.(*Story); !ok || back || p.Gold != gold || p.Raids.Quiet != 0 {
		t.Fatalf("after the alarm there is no evening but a %T", g.Screen)
	}
	for _, first := range []bool{true, false} {
		tins, xp := len(p.Tins), p.Rank*1000+p.XP
		g.showRaid(&Raids[0], false, func() { back = true })
		s = g.Screen.(*Siege)
		s.Talk = Talk{}
		s.start()
		s.pick(s.Offer[0])
		s.Clock = RaidLasts
		s.run.Enemy.HP = 0
		for range 600 {
			if s.Boss() {
				break
			}
			s.run.advance(frame)
		}
		if !s.Boss() || s.chooses {
			t.Fatal("the boss does not come")
		}
		s.run.Words, s.run.Enemy.HP = Words{}, 0
		for range 300 {
			g.Update(Input{}, frame)
		}
		if g.Screen != Screen(s) || s.Outcome != Won || s.First != first || s.Gold == 0 || p.Rank*1000+p.XP == xp || len(p.Tins)-tins != one(first) {
			t.Fatalf("%T: won %v, first %v, %d gold, %d tins more", g.Screen, s.Outcome == Won, s.First, s.Gold, len(p.Tins)-tins)
		}
	}
}

// Among the prototypes nothing is kept.
func TestRaidTrialKeepsNothing(t *testing.T) {
	g := besiege(t, Easy, 7).game
	p := &g.Profile
	p.Raids, p.Gold = Raided{}, 10
	g.showRaid(&Raids[0], true, g.showTown)
	s := g.Screen.(*Siege)
	s.Talk = Talk{}
	b := bots[1]
	b.level = Easy
	b.defend(s, anybody, 7)
	if p.Gold != 10 || p.Raids.Seen > 0 || len(p.Tins) > 0 || p.has(wordsKey(s.Raid.Area)) {
		t.Errorf("%d gold, %+v, %d tins, words heard %v", p.Gold, p.Raids, len(p.Tins), p.has(wordsKey(s.Raid.Area)))
	}
}
