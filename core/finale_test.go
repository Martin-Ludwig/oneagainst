package core

import (
	"slices"
	"sync"
	"testing"
	"time"
)

func startFinale(g *Game) *Run {
	g.startRun(firstLight)
	return g.Screen.(*Run)
}

func TestRivalMirrorsTheHero(t *testing.T) {
	g := NewGame(Options{})
	l := Loadout{"fire_gloves", "wild_bear", "clock_spring", "neon_drone"}
	g.Profile.Loadout = l
	g.Profile.Sockets = map[string]string{Pieces[0].ID: "fire"}
	r := startFinale(g)
	for i, c := range r.Enemy.Chains {
		if c.Skill.ID != l[i] {
			t.Errorf("skill %d is %s, want %s", i, c.Skill.ID, l[i])
		}
		if c.Gem != nil {
			t.Errorf("%s has a gem, only the hero may", c.Skill.ID)
		}
	}
	if len(r.Enemy.Chains) != len(l) || len(r.Enemy.Traits) > 0 || r.Hero.Chains[0].Gem == nil {
		t.Errorf("%d skills, traits %v, hero's gem %v", len(r.Enemy.Chains), r.Enemy.Traits, r.Hero.Chains[0].Gem)
	}
	if r.Enemy.Name != "Another" || !r.Enemy.Boss {
		t.Errorf("the foe is %q, boss %v", r.Enemy.Name, r.Enemy.Boss)
	}
	r.Hero.press(0, &r.Enemy.Fighter)
	if r.Enemy.Bar.Move != nil {
		t.Error("the two must not share their bars")
	}
}

func TestFinaleIsNotListedYet(t *testing.T) {
	if slices.ContainsFunc(Areas, func(a Area) bool { return a.Mirror }) {
		t.Skip("it is listed now, with its roof and its figure")
	}
	g := NewGame(Options{Store: &memStore{data: []byte(`{"rank":50}`)}})
	for i := range Areas {
		g.showAreas(i)
		for _, b := range g.Screen.(*Menu).Buttons {
			if b.Label == firstLight.Place {
				t.Fatal("players can see the unfinished finale")
			}
		}
	}
}

// Winning pays little, because it takes only one fight, and there is nothing to
// find for scouts.
func TestFinalePaysForOneFight(t *testing.T) {
	g := NewGame(Options{})
	r := startFinale(g)
	r.Enemy.HP = 0
	wait(g, 2*frame)
	if r.Outcome != Won || r.XP != 100/fullRun || r.Gold != firstLight.Gold*bossGoldFactor {
		t.Errorf("outcome %v, %d XP, %d gold", r.Outcome, r.XP, r.Gold)
	}
	if r.Scouted != 0 || len(g.Profile.Scouts) > 0 || g.Profile.Loot != "" {
		t.Errorf("scouts did %d steps, loot %q", r.Scouted, g.Profile.Loot)
	}
	if boss := firstLight.Challenges[0]; !g.Profile.Done(firstLight, boss) {
		t.Errorf("%q is not done", boss.Goal.Text)
	}
}

// found lists the skills of a kind that players can get.
func found(kind string) (ids []string) {
	for _, s := range Skills {
		if s.Kind() == kind && slices.ContainsFunc(Areas, func(a Area) bool { return a.ID == s.Set }) {
			ids = append(ids, s.ID)
		}
	}
	return ids
}

// mirrors are loadouts to face the rival with: all there are for the search,
// otherwise some that have every skill in them several times.
func mirrors(all bool) []Loadout {
	autos, heals, elites, supports := found(Auto), found(Heal), found(Elite), found(Support)
	loadouts := []Loadout{defaultLoadout}
	if !all {
		for i := range 4 * len(supports) {
			loadouts = append(loadouts, Loadout{
				autos[i%len(autos)], heals[i%len(heals)], elites[i%len(elites)], supports[i%len(supports)],
			})
		}
		return loadouts
	}
	for _, a := range autos {
		for _, h := range heals {
			for _, e := range elites {
				for _, s := range supports {
					loadouts = append(loadouts, Loadout{a, h, e, s})
				}
			}
		}
	}
	return loadouts
}

// duels lets b face the rival with every loadout, on all cores.
func (b *bot) duels(loadouts []Loadout, seeds int) (wins []int, fighting time.Duration) {
	wins = make([]int, len(loadouts))
	times := make([]time.Duration, len(loadouts))
	var wg sync.WaitGroup
	next := make(chan int)
	for range 4 {
		wg.Go(func() {
			for i := range next {
				for seed := range uint64(seeds) {
					f := b.explore(firstLight, loadouts[i], seed)
					times[i] += f.fighting
					if f.won {
						wins[i]++
					}
				}
			}
		})
	}
	for i := range loadouts {
		next <- i
	}
	close(next)
	wg.Wait()
	for _, d := range times {
		fighting += d
	}
	return wins, fighting / time.Duration(len(loadouts)*seeds)
}

// The rival has the skills of the hero, so no choice of them may be hopeless
// for a good player and hardly any for an average one. Slow players need a
// chance as well. All loadouts there are:
// go test ./core -run Rival -search -v
func TestRivalIsBeatable(t *testing.T) {
	seeds, loadouts := 4, mirrors(*search)
	if *search {
		seeds = 2
	}
	for i, least := range []int{25, 80, 95} { // percent of the fights of all loadouts
		b := bots[i]
		wins, fighting := b.duels(loadouts, seeds)
		sum := 0
		var lost []Loadout
		for j, w := range wins {
			sum += w
			if w == 0 {
				lost = append(lost, loadouts[j])
			}
		}
		share := sum * 100 / (len(loadouts) * seeds)
		t.Logf("%-8s won %3d%%, %.1f s, not once with %d of %d loadouts", b.name, share, fighting.Seconds(), len(lost), len(loadouts))
		if b.name != "slow" && len(lost) > 0 { // bad luck or hopeless?
			never := 0
			again, _ := b.duels(lost, 24)
			for j, w := range again {
				if w == 0 {
					never++
					t.Logf("the %s player never wins with %v", b.name, lost[j])
				}
			}
			// Parting Howl does nearly nothing without Helpers. With two more
			// skills that only protect, the average player is too slow.
			if b.name == "good" && never > 0 || never*1000 > len(loadouts) {
				t.Errorf("%d loadouts are hopeless for the %s player", never, b.name)
			}
		}
		if share < least {
			t.Errorf("the %s player won only %d%%", b.name, share)
		}
		if b.name == "good" && (fighting < 20*time.Second || fighting > 45*time.Second) {
			t.Errorf("the fight took %v", fighting)
		}
		first, _ := b.duels(loadouts[:1], 40)
		t.Logf("%-8s won %d of 40 with the first skills", b.name, first[0])
		if first[0] < 40*least/100/2 {
			t.Errorf("the %s player won only %d of 40 with the first skills", b.name, first[0])
		}
	}
}

// The shortest way to gold and rank XP must not lead over the roof.
func TestFinaleIsNoShortcut(t *testing.T) {
	neon := Areas[slices.IndexFunc(Areas, func(a Area) bool { return a.ID == "neon" })]
	perMinute := func(a Area, l Loadout) (gold, xp float64) {
		var took time.Duration
		for seed := range uint64(12) {
			r := bots[2].run(a, l, seed)
			gold += float64(r.Gold)
			xp += float64(r.XP)
			took += r.Time + time.Duration(r.Stage-1)*stagePause
		}
		return gold / took.Minutes(), xp / took.Minutes()
	}
	for _, l := range []Loadout{
		defaultLoadout,
		{"neon_pistol", "neon_patch", "neon_rail", "neon_glitch"},
		{"fire_gloves", "fire_sear", "fire_kindling", "fire_flash"},
		{"wild_claw", "basic_breather", "wild_croc", "basic_kick"},
		{"wild_claw", "basic_breather", "basic_heavy", "neon_redline"}, // the fastest duel
	} {
		gold, xp := perMinute(firstLight, l)
		neonGold, neonXP := perMinute(neon, l)
		t.Logf("%v: roof %.0f gold, %.0f XP; %s %.0f gold, %.0f XP a minute", l, gold, xp, neon.Place, neonGold, neonXP)
		if gold > neonGold || xp > neonXP {
			t.Errorf("%v: the roof pays more than %s", l, neon.Place)
		}
	}
}
