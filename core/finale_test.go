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

// called lets the foe start an auction and returns the skill that is up for sale.
func called(t *testing.T, r *Run) int {
	t.Helper()
	r.Enemy.fighting = firstCall
	for i, c := range r.Enemy.Chains {
		if c.Skill.Stages[0].Sells() {
			r.Enemy.press(i, &r.Hero)
			r.Enemy.call(&r.Hero, r.game.rng)
			r.Enemy.Bar.Time = time.Hour // the test says when the hammer falls
		}
	}
	i := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool { return c.Called })
	if i < 1 {
		t.Fatalf("skill %d is called", i)
	}
	return i
}

func TestMagpieSkillsAreSound(t *testing.T) {
	for _, s := range magpieSkills {
		if err := s.check(); err != nil {
			t.Errorf("%s: %v", s.ID, err)
		}
	}
}

func TestACalledSkillIsKeptByUsingIt(t *testing.T) {
	r := startFinale(NewGame(Options{}))
	i := called(t, r)
	if !r.Hero.Answers(i, &r.Enemy.Fighter) {
		t.Error("the button does not show that it helps")
	}
	r.Hero.press(i, &r.Enemy.Fighter)
	e := &r.Enemy
	if e.Bar.Move != nil || !e.Lost.Kept || e.Interrupted == 0 || e.Has(Cracked) != keptBreaks || e.Chains[1].Cooldown == 0 {
		t.Errorf("the auction goes on: %+v", e.Lost)
	}
	if c := r.Hero.Chains[i]; c.Called || c.Sold > 0 || r.Hero.Deeds.Kept != 1 {
		t.Errorf("the skill is not free: %+v", c)
	}
}

func TestACalledSkillIsSold(t *testing.T) {
	g := NewGame(Options{})
	r := startFinale(g)
	i := called(t, r)
	r.Enemy.Bar.Time = 2 * frame
	wait(g, 4*frame)
	if c := r.Hero.Chains[i]; c.Called || c.Sold == 0 || r.Hero.CanPress(i) || r.Enemy.Has(Shield) == 0 {
		t.Errorf("not sold: %+v", c)
	}
	r.Enemy.Bar.Move, r.Enemy.wait, r.Hero.HP = nil, time.Hour, 100
	wait(g, soldFor)
	if r.Hero.Chains[i].Sold > 0 {
		t.Error("the skill does not come back")
	}
}

func TestAnInterruptEndsAnAuction(t *testing.T) {
	g := NewGame(Options{})
	r := startFinale(g)
	i := called(t, r)
	if !r.Enemy.interrupted() {
		t.Fatal("it cannot be interrupted")
	}
	wait(g, 2*frame)
	if c := r.Hero.Chains[i]; c.Called || c.Sold > 0 || r.Enemy.Lost.Kept {
		t.Errorf("the tag is still there: %+v", c)
	}
}

func TestNothingIsCalledThatCannotBeUsed(t *testing.T) {
	r := startFinale(NewGame(Options{}))
	for i := range r.Hero.Chains {
		r.Hero.Chains[i].Cooldown = time.Second
	}
	r.Enemy.fighting = time.Minute
	if len(r.Hero.lots()) > 0 || r.Enemy.sensible(magpieSkills[1], &r.Hero) {
		t.Error("the foe calls a skill that the hero cannot use")
	}
}

func TestTheMorningComesBack(t *testing.T) {
	g := NewGame(Options{})
	r := startFinale(g)
	if r.Enemy.Morning() != 1 {
		t.Error("the morning is gone from the start")
	}
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	wait(g, 2*frame)
	if !r.Enemy.Late || r.Enemy.Morning() != 0 {
		t.Errorf("late %v, morning %v", r.Enemy.Late, r.Enemy.Morning())
	}
	r.Hero.Deeds.Kept += DawnSteps
	wait(g, 2*frame)
	if r.Enemy.Morning() != 1 {
		t.Errorf("morning %v", r.Enemy.Morning())
	}
}

// Winning pays little, because it takes only one fight, and there is nothing to
// find for scouts.
func TestFinalePaysForOneFight(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Rank = worldByID("dusk").Rank // else see TestAFinaleMakesUpForTheMissingRank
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
		if s.Kind() == kind && s.ready(knowing(teachers, func(id string) bool { return id != firstLight.ID })) && slices.ContainsFunc(Areas, func(a Area) bool { return a.ID == s.Set }) {
			ids = append(ids, s.ID)
		}
	}
	return ids
}

// manyLoadouts are those to win the finale with: all there are for the search,
// otherwise some that have every skill in them several times.
func manyLoadouts(all bool) []Loadout {
	autos, heals, elites, supports, attacks := found(Auto), found(Heal), found(Elite), found(Support), found(Attack)
	loadouts := []Loadout{defaultLoadout}
	if !all {
		for i := range 4 * max(len(supports), len(attacks)) {
			loadouts = append(loadouts, Loadout{
				autos[i%len(autos)], heals[i%len(heals)], elites[i%len(elites)], supports[i%len(supports)], attacks[i%len(attacks)],
			})
		}
		return loadouts
	}
	for _, a := range autos {
		for _, h := range heals {
			for _, e := range elites {
				for i := range max(len(supports), len(attacks)) {
					loadouts = append(loadouts, Loadout{a, h, e, supports[i%len(supports)], attacks[i%len(attacks)]})
				}
			}
		}
	}
	return loadouts
}

// duels lets b fight the finale with every loadout, on all cores.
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

// No choice of skills may be hopeless in the finale for a good player and hardly
// any for an average one. Slow players need a chance as well, and so does whoever
// never understands the auction. All loadouts there are:
// go test ./core -run FinaleIsWinnable -search -v
func TestFinaleIsWinnable(t *testing.T) {
	seeds, loadouts := 4, manyLoadouts(*search)
	if *search {
		seeds = 2
	}
	for i, least := range []int{25, 80, 95} { // percent of the fights of all loadouts
		b := bots[i]
		b.heeds = 0
		unaware, slower := b.duels(loadouts[:20], seeds)
		n := 0
		for _, w := range unaware {
			n += w
		}
		t.Logf("%-8s won %3d%%, %.1f s, without heeding the auction", b.name, n*100/(20*seeds), slower.Seconds())
		if n*100 < 20*seeds*least/2 {
			t.Errorf("the %s player has no chance without keeping a skill", b.name)
		}
		b = bots[i]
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
		b := bots[2]
		b.beaten = Places()
		for seed := range uint64(12) {
			r := b.run(a, l, seed)
			gold += float64(r.Gold)
			xp += float64(r.XP)
			took += r.Time + time.Duration(r.Stage-1)*stagePause
		}
		return gold / took.Minutes(), xp / took.Minutes()
	}
	for _, l := range []Loadout{
		defaultLoadout,
		{"neon_pistol", "neon_patch", "neon_rail", "basic_guard", "neon_glitch"},
		{"fire_gloves", "fire_sear", "fire_kindling", "basic_guard", "fire_flash"},
		{"wild_claw", "basic_breather", "wild_croc", "basic_guard", "basic_kick"},
		{"wild_claw", "basic_breather", "basic_heavy", "neon_redline", "basic_kick"}, // the fastest duel
	} {
		gold, xp := perMinute(firstLight, l)
		neonGold, neonXP := perMinute(neon, l)
		t.Logf("%v: roof %.0f gold, %.0f XP; %s %.0f gold, %.0f XP a minute", l, gold, xp, neon.Place, neonGold, neonXP)
		if gold > neonGold || xp > neonXP {
			t.Errorf("%v: the roof pays more than %s", l, neon.Place)
		}
	}
}
