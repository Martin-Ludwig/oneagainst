package core

import (
	"math/rand/v2"
	"slices"
	"strings"
	"testing"
	"time"
)

// goalAreas are all places with challenges, listed or not.
func goalAreas() []Area {
	return append(slices.Clone(Areas), firstLight, goodNight, twoSkies)
}

func TestChallengesAreWellFormed(t *testing.T) {
	for _, a := range goalAreas() {
		if len(a.Challenges) != 5 {
			t.Errorf("%s has %d challenges, the briefing shows 5", a.Place, len(a.Challenges))
		}
		first := "Beat the " + strings.TrimPrefix(a.Boss.Name, "The ")
		if a.Duel || strings.HasPrefix(a.Boss.Name, "Miss ") || strings.HasPrefix(a.Boss.Name, "Sir ") { // a name of its own
			first = "Beat " + a.Boss.Name
		}
		if actOf(a) != nil || a.Boss.Name == "Foundry Mother" { // nobody has to write down how each of them is called
			first = beatBoss(a.Boss.Name).Text
		}
		if a.Hall {
			first = "Put " + a.Boss.Name + " to sleep"
		}
		if a.Lid {
			first = "Shut the lid" // she cannot be beaten
		}
		if a.ID == "shore" {
			first = "Beat the Painter" // the whole name is too long for the briefing
		}
		if a.ID == "picnic" {
			first = "Beat King Ant" // too long as well
		}
		if a.ID == "post" {
			first = "Beat Night Mail"
		}
		if a.ID == "house" {
			first = "Beat Number 44"
		}
		if a.ID == "lane" || a.ID == "noon" { // how old they are is another matter
			first, _, _ = strings.Cut(first, ",")
		}
		if a.ID == lastCollection.ID {
			first = textRing // nobody beats him either
		}
		if a.ID == twoSkies.ID {
			first = "Calm Old Blue down" // nobody beats a sky
		}
		if actOf(a) != nil { // the acts in one file say it as they like, as long as the name is in it
			name := strings.Fields(strings.TrimSuffix(a.Boss.Name, ","))
			if !slices.ContainsFunc(name, func(part string) bool {
				return part != "The" && strings.Contains(a.Challenges[0].Goal.Text, strings.Trim(part, ","))
			}) {
				t.Errorf("%s: %q does not name the boss, %s", a.Place, a.Challenges[0].Goal.Text, a.Boss.Name)
			}
			first = a.Challenges[0].Goal.Text
		}
		if a.Challenges[0].Goal.Text != first {
			t.Errorf("%s: %q, but the boss is %s", a.Place, a.Challenges[0].Goal.Text, a.Boss.Name)
		}
		if WorldOf(a) == nil {
			t.Errorf("%s belongs to no world", a.Place)
		}
		var keys []string
		tough := 0
		for _, c := range a.Challenges {
			tough += one(c.Goal.Hard)
			if slices.Contains(keys, c.Key) {
				t.Errorf("%s: the key %q is there twice", a.Place, c.Key)
			}
			keys = append(keys, c.Key)
		}
		if tough != 1 {
			t.Errorf("%s has %d hard challenges, want one", a.Place, tough)
		}
	}
	for _, w := range Worlds {
		var keys []string
		for _, a := range w.Achievements {
			if slices.Contains(keys, a.Key) {
				t.Errorf("%s: the key %q is there twice", w.Name, a.Key)
			}
			keys = append(keys, a.Key)
			if _, need := a.Progress(&Profile{}, &w); need == 0 {
				t.Errorf("%s: %q needs nothing", w.Name, a.Name)
			}
		}
	}
}

// A challenge pays at once and only once, and a defeat does not take it back.
func TestChallengeOutlastsDefeat(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	area := Areas[0]
	i := slices.IndexFunc(area.Challenges, func(c Challenge) bool { return c.Key == "poison" })
	poison := area.Challenges[i]
	for range 2 {
		g.startRun(area)
		r := g.Screen.(*Run)
		r.Enemy.give(Poison, 9, &r.Hero)
		wait(g, 2*frame)
		if n, _ := r.Headline(); g.Profile.Gold != area.Reward() || !g.Profile.Done(area, poison) {
			t.Fatalf("gold %d, headline %v; want %d once", g.Profile.Gold, n, area.Reward())
		}
		r.Hero.HP = 0
		wait(g, 2*frame)
	}
	if p := NewGame(Options{Store: store}).Profile; !p.Done(area, poison) || p.Gold != area.Reward() {
		t.Errorf("saved: %v, %d gold", p.Challenges, p.Gold)
	}
}

func TestNewsComeOneAfterTheOther(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	r.News = []News{{Text: "a"}, {Text: "b"}}
	for _, want := range []string{"a", "b"} {
		if n, _ := r.Headline(); n == nil || n.Text != want {
			t.Fatalf("headline %v, want %s", n, want)
		}
		wait(g, NewsShown)
	}
	if n, _ := r.Headline(); n != nil {
		t.Errorf("headline %v stays", n)
	}
}

func TestStreakOfPerfects(t *testing.T) {
	hero, foe := newHero(defaultLoadout), newHero(defaultLoadout)
	press := func(share int) { // when the bar is so full
		hero.press(0, &foe)
		hero.Bar.Charged = hero.Bar.Time * time.Duration(share) / 100
	}
	press(95)
	press(95)
	press(95)
	if d := hero.Deeds; d.Streak != 2 || d.Perfects != 2 {
		t.Errorf("deeds = %+v, want 2 in a row", d)
	}
	hero.press(1, &foe)
	press(10)
	hero.press(0, &foe) // too early
	if d := hero.Deeds; d.Streak != 0 || d.Perfects < 3 {
		t.Errorf("deeds = %+v, a move thrown away ends the streak", d)
	}
}

func TestOnlyBigMovesCountAsStopped(t *testing.T) {
	hero, foe := newHero(defaultLoadout), newHero(defaultLoadout)
	kick := 4
	for _, stage := range []int{0, 2} { // of the blade, the last is big
		hero.Chains[kick].Cooldown, hero.Energy = 0, MaxEnergy
		foe.steady, foe.Chains[0].Stage = 0, stage
		foe.press(0, &hero)
		hero.press(kick, &foe)
	}
	if hero.Deeds.Stopped != 1 {
		t.Errorf("stopped %d big moves, want 1", hero.Deeds.Stopped)
	}
}

func TestCloseCallCountsForTheWorld(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	r.Hero.HP, r.Enemy.HP = narrowHP, 0
	wait(g, 2*frame)
	w := WorldOf(r.Area)
	if got := g.Profile.Tallies[w.ID]; got.Narrow != 1 || got.Foes != 1 {
		t.Errorf("tally = %+v", got)
	}
	if n := g.Profile.AchievementsEarned(w); n != 1 || g.Profile.Supplies != AchievementReward {
		t.Errorf("%d achievements and %d supplies", n, g.Profile.Supplies)
	}
}

func TestBriefingShowsAreasWithoutSupplies(t *testing.T) {
	g := NewGame(Options{Store: &memStore{data: []byte(`{"rank":3}`)}})
	tap(t, g, textExplore)
	tap(t, g, Areas[1].Place)
	tap(t, g, textGo)
	m := g.Screen.(*Menu)
	if m.Kind != Briefing || !m.Buttons[0].Disabled {
		t.Errorf("kind %v, start disabled %v; want a briefing that cannot start", m.Kind, m.Buttons[0].Disabled)
	}
	g.Update(Input{Back: true}, 0)
	tap(t, g, textTrophies)
	if m := g.Screen.(*Menu); m.Kind != Trophies {
		t.Errorf("kind %v, want the achievements", m.Kind)
	}
}

// Whoever saves up energy can stack the poison of three casts.
func TestPoisonChallengeWorksWithTheBasicSkills(t *testing.T) {
	hero, foe := newHero(classic), newHero(classic)
	const poison = 2
	hero.Energy = MaxEnergy
	cast := func() {
		hero.press(poison, &foe)
		for hero.Bar.Move != nil {
			hero.advance(frame, &foe)
		}
	}
	cast()
	cast()
	cast()
	if n := foe.Has(Poison); n < 9 {
		t.Errorf("%d stacks, want 9", n)
	}
}

// trying is the casual player who goes for a challenge: with an eye on the clock.
var trying = func() bot {
	b := casual
	b.name, b.early, b.parries = "trying", 70, 60
	return b
}()

// Every challenge must be possible with a loadout that suits it, and only
// beating the boss may happen by the way for an average player with the first
// skills.
func TestChallengesAreFair(t *testing.T) {
	const runs = 30
	noHeal := func(r *Run) { // spares the healing skill as the goal asks for
		most := 1 // only once
		for _, c := range r.Area.Challenges {
			if _, after, ok := strings.Cut(c.Goal.Text, "heal at most "); ok {
				if most = int(after[0] - '0'); after[0] == 't' { // twice
					most = 2
				}
			}
		}
		if r.Hero.Deeds.Heals >= most {
			r.Hero.Chains[1].Cooldown = time.Minute
		}
	}
	calmly := func(r *Run) { // spares the strongest skill, so that the foes live to load big moves
		r.Hero.Chains[2].Cooldown = time.Minute
	}
	patient := func(r *Run) { // lets Finnick build, and only heals meanwhile
		if r.Area.ID != "bottleneck" || !r.Enemy.Boss {
			return
		}
		for i := 2; i < len(r.Hero.Chains); i++ {
			r.Hero.Chains[i].Cooldown = time.Minute
		}
	}
	for _, c := range []struct {
		area, key string
		loadout   Loadout
		each      []func(*Run)
		least     int // of the runs of a good player
	}{
		{"basic", "boss", defaultLoadout, nil, 25},
		{"basic", "perfects", defaultLoadout, nil, 15},
		{"basic", "stops", Loadout{"basic_jab", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}, []func(*Run){calmly}, 12},
		{"basic", "poison", Loadout{"basic_blade", "basic_breather", "basic_poison", "basic_guard", "basic_kick"}, nil, 20},
		{"basic", "healthy", Loadout{"basic_blade", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}, nil, 10},
		{"fire", "boss", defaultLoadout, nil, 15},
		{"fire", "burn", Loadout{"fire_gloves", "fire_sear", "fire_kindling", "basic_guard", "fire_flash"}, nil, 10},
		{"fire", "hit", Loadout{"fire_gloves", "fire_sear", "fire_kindling", "basic_guard", "fire_flash"}, nil, 10},
		{"fire", "stops", Loadout{"basic_jab", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}, []func(*Run){calmly}, 8},
		{"fire", "time", defaultLoadout, nil, 10},
		{"wild", "boss", defaultLoadout, nil, 15},
		{"wild", "wolves", Loadout{"wild_claw", "wild_bear", "wild_croc", "wild_wolves", "basic_kick"}, nil, 15},
		{"wild", "counter", Loadout{"basic_jab", "wild_bear", "wild_croc", "basic_guard", "wild_roar"}, nil, 10},
		{"wild", "unhurt", Loadout{"clock_gears", "wild_bear", "basic_heavy", "clock_shell", "basic_kick"}, nil, 20},
		{"wild", "noheal", Loadout{"wild_claw", "wild_bear", "wild_croc", "wild_shell", "basic_kick"}, []func(*Run){noHeal}, 5},
		{"ritual", "boss", defaultLoadout, nil, 15},
		{"ritual", "perfects", defaultLoadout, nil, 5},
		{"ritual", "helpers", Loadout{"ritual_bell", "ritual_meal", "ritual_howl", "ritual_call", "basic_kick"}, nil, 10},
		{"ritual", "time", defaultLoadout, nil, 10},
		{"clockwork", "boss", defaultLoadout, nil, 15},
		{"clockwork", "perfects", defaultLoadout, nil, 5},
		{"clockwork", "stops", Loadout{"basic_jab", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}, []func(*Run){calmly}, 15},
		{"clockwork", "time", defaultLoadout, nil, 10},
		{"clockwork", "set", Loadout{"clock_gears", "clock_oil", "clock_pendulum", "clock_shell", "basic_kick"}, nil, 10},
		{"neon", "boss", defaultLoadout, nil, 15},
		{"neon", "counter", Loadout{"neon_pistol", "ritual_meal", "basic_heavy", "wild_wolves", "basic_kick"}, nil, 12},
		{"neon", "time", defaultLoadout, nil, 10},
		{"neon", "cracked", Loadout{"basic_blade", "wild_bear", "basic_heavy", "clock_shell", "basic_kick"}, nil, 5},
		{"neon", "set", Loadout{"neon_pistol", "neon_patch", "neon_rail", "basic_guard", "neon_glitch"}, nil, 10},
		{"dawn", "boss", defaultLoadout, nil, 25},
		{"dawn", "perfects", defaultLoadout, nil, 5},
		{"dawn", "noheal", Loadout{"wild_claw", "basic_breather", "wild_croc", "basic_guard", "basic_kick"}, []func(*Run){noHeal}, 5},
		{"dawn", "time", defaultLoadout, nil, 10},
		{"dawn", "healthy", defaultLoadout, nil, 5},
		{"ritual", "set", Loadout{"ritual_bell", "ritual_meal", "ritual_howl", "basic_guard", "ritual_ward"}, nil, 10},
		{"shadow", "boss", defaultLoadout, nil, 15},
		{"shadow", "unhurt", Loadout{"clock_gears", "wild_bear", "basic_heavy", "clock_shell", "basic_kick"}, nil, 15},
		{"shadow", "perfects", defaultLoadout, nil, 5},
		{"shadow", "time", defaultLoadout, nil, 10},
		{"shadow", "set", Loadout{"shadow_dagger", "shadow_sip", "shadow_end", "basic_guard", "shadow_smoke"}, nil, 10},
		{"illusion", "boss", defaultLoadout, nil, 15},
		{"illusion", "hit", Loadout{"fire_gloves", "fire_sear", "fire_kindling", "basic_guard", "fire_flash"}, nil, 5},
		{"illusion", "interrupt", Loadout{"basic_jab", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}, []func(*Run){calmly}, 12},
		{"illusion", "counter", Loadout{"neon_pistol", "ritual_meal", "basic_heavy", "wild_wolves", "basic_kick"}, nil, 10},
		{"illusion", "set", Loadout{"illusion_shard", "illusion_tea", "illusion_mirage", "basic_guard", "illusion_door"}, nil, 10},
		{"mesmer", "boss", defaultLoadout, nil, 15},
		{"mesmer", "noheal", Loadout{"wild_claw", "wild_bear", "wild_croc", "wild_shell", "basic_kick"}, []func(*Run){noHeal}, 5},
		{"mesmer", "healthy", Loadout{"basic_blade", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}, nil, 5},
		{"mesmer", "burn", Loadout{"fire_gloves", "fire_sear", "fire_kindling", "basic_guard", "fire_flash"}, nil, 10},
		{"mesmer", "time", defaultLoadout, nil, 10},
		{"hush", "boss", defaultLoadout, nil, 25},
		{"hush", "hall", defaultLoadout, nil, 10},
		{"hush", "almost", defaultLoadout, nil, 25},
		{"hush", "noheal", Loadout{"wild_claw", "basic_breather", "wild_croc", "basic_guard", "basic_kick"}, []func(*Run){noHeal}, 10},
		{"hush", "time", defaultLoadout, nil, 10},
		{"shore", "dry", defaultLoadout, nil, 10},
		{"shore", "perfects", defaultLoadout, nil, 5},
		{"shore", "healthy", defaultLoadout, nil, 10},
		{"shore", "time", defaultLoadout, nil, 5},
		{"paint", "flag", defaultLoadout, nil, 2},
		{"paint", "perfects", defaultLoadout, nil, 5},
		{"paint", "unhurt", Loadout{"clock_gears", "wild_bear", "basic_heavy", "clock_shell", "basic_kick"}, nil, 10},
		{"paint", "stops", Loadout{"basic_jab", "basic_breather", "basic_heavy", "basic_guard", "basic_kick"}, []func(*Run){calmly}, 10},
		{"skies", "waves", Loadout{"wild_claw", "wild_bear", "basic_poison", "wild_shell", "wild_roar"}, []func(*Run){calmly}, 5},
		{"skies", "noheal", Loadout{"wild_claw", "basic_breather", "wild_croc", "basic_guard", "basic_kick"}, []func(*Run){noHeal}, 5},
		{"skies", "healthy", defaultLoadout, nil, 5},
		{"skies", "time", defaultLoadout, nil, 5},
		{"lane", "excuses", Loadout{"lane_rope", "lane_scrape", "lane_kart", "basic_guard", "lane_catapult"}, nil, 2},
		{"lane", "perfects", defaultLoadout, nil, 5},
		{"lane", "healthy", defaultLoadout, nil, 5},
		{"noon", "perfects", defaultLoadout, nil, 5},
		{"noon", "noheal", Loadout{"wild_claw", "wild_bear", "wild_croc", "wild_shell", "basic_kick"}, []func(*Run){noHeal}, 5},
		{"noon", "time", defaultLoadout, nil, 5},
		{"supper", "glasses", defaultLoadout, nil, 5},
		{"supper", "perfects", defaultLoadout, nil, 5},
		{"supper", "healthy", defaultLoadout, nil, 5},
		{"bottleneck", "patience", defaultLoadout, []func(*Run){patient}, 5},
		{"bottleneck", "noheal", Loadout{"wild_claw", "wild_bear", "wild_croc", "wild_shell", "basic_kick"}, []func(*Run){noHeal}, 5},
		{"shelf", "boss", defaultLoadout, nil, 15},
		{"shelf", "perfects", defaultLoadout, nil, 5},
		{"shelf", "healthy", defaultLoadout, nil, 5},
		{"shelf", "unhurt", Loadout{"clock_gears", "wild_bear", "basic_heavy", "clock_shell", "basic_kick"}, nil, 10},
	} {
		t.Run(c.area+"/"+c.key, func(t *testing.T) {
			t.Parallel()
			areas := goalAreas()
			area := areas[slices.IndexFunc(areas, func(a Area) bool { return a.ID == c.area })]
			goal := area.Challenges[slices.IndexFunc(area.Challenges, func(x Challenge) bool { return x.Key == c.key })]
			count := func(b bot, l Loadout, each ...func(*Run)) (done int) {
				b.level = Normal      // the goals are made for it
				if c.key != bossKey { // whoever comes back knows everything
					b.beaten = Places()
					b.knows = b.name == "good"
					// The goals of these areas are for players who come before both can act at once.
					// Harder ones for those who come back with it would be out of reach for the others.
					b.apart = slices.IndexFunc(Places(), func(a Area) bool { return a.ID == area.ID }) < slices.IndexFunc(Places(), func(a Area) bool { return a.ID == cherryFinale.ID })
				}
				b.saves = b.name != "average" && (c.key == "stops" || c.key == "interrupt") // goes for it
				for seed := range uint64(runs) {
					if b.run(area, l, seed, each...).game.Profile.Done(area, goal) {
						done++
					}
				}
				return done
			}
			good, average, usual := count(bots[2], c.loadout, c.each...), count(bots[1], defaultLoadout), count(trying, c.loadout, c.each...)
			t.Logf("%-12s %-28s good %2d, average by the way %2d, casual %2d of %d, hard %v", area.Place, goal.Goal.Text, good, average, usual, runs, goal.Goal.Hard)
			if !goal.Goal.Hard && usual < runs/4 {
				t.Errorf("%s: %q is not marked as hard, but a casual player who goes for it did it in only %d of %d runs", area.Place, goal.Goal.Text, usual, runs)
			}
			if good < c.least {
				t.Errorf("%s: %q was reached in only %d of %d runs", area.Place, goal.Goal.Text, good, runs)
			}
			// The average player does wait for big moves to interrupt them, so that is no accident.
			// One foe without losing HP is meant as an easy goal, and waves come to whoever waits.
			if !slices.Contains([]string{"boss", "almost", "stops", "interrupt", "unhurt", "waves"}, c.key) && average > runs*9/10 {
				t.Errorf("%s: %q happens by the way", area.Place, goal.Goal.Text)
			}
		})
	}
}

// Whoever keeps winning finds every skill of the world, those of the bosses too.
// Scouts for hire only make it faster.
func TestEverySkillOfTheWorldComes(t *testing.T) {
	const most = 40 // victories in one area, most players need far fewer
	for seed := range uint64(20) {
		g := NewGame(Options{Store: &memStore{}})
		g.rng = rand.New(rand.NewPCG(seed, 1))
		p, w := &g.Profile, &Worlds[0]
		for _, a := range w.places() {
			p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
		}
		p.learn()
		wins := 0
		for _, a := range w.Areas {
			for n := 0; ; n++ {
				found, all := p.Found(a.Set)
				if found == all {
					wins += n
					break
				}
				if n == most {
					t.Fatalf("%s: %d of %d skills after %d victories", a.Place, found, all, n)
				}
				g.scout(a)
				g.bossLoot(a)
				g.openPack(func() {})
				if pack, ok := g.Screen.(*Pack); ok && !pack.Open {
					pack.open()
				}
			}
		}
		if have, need := skillsFound(p, w); have != need {
			t.Fatalf("%d of %d skills", have, need)
		}
		t.Logf("%d victories for all skills", wins)
	}
}

func TestCompletionOfAWorld(t *testing.T) {
	w := &Worlds[0]
	p := &Profile{Tallies: map[string]Tally{}}
	for _, a := range w.Areas {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	if n := p.Completion(w); n != 0 {
		t.Errorf("%d%% before the finale is won, want 0", n)
	}
	p.Challenges = append(p.Challenges, "dawn/"+bossKey)
	last := p.Completion(w)
	if last <= 0 || last > 20 {
		t.Errorf("%d%% with nothing but the bosses", last)
	}
	more := func(what string) {
		t.Helper()
		if n := p.Completion(w); n <= last || n >= 100 {
			t.Errorf("%s: %d%% after %d%%", what, n, last)
		} else {
			last = n
		}
	}

	for _, s := range Skills {
		if slices.ContainsFunc(w.Areas, func(a Area) bool { return a.ID == s.Set }) && s.ready(w.lore()) {
			p.Skills = append(p.Skills, s.ID)
		}
	}
	more("all skills")
	need := func(key string) int {
		return w.Achievements[slices.IndexFunc(w.Achievements, func(a Achievement) bool { return a.Key == key })].Need
	}
	foes, perfects := need("foes"), need("perfects")
	p.Tallies[w.ID] = Tally{Foes: foes / 2}
	more("half the foes")
	p.Tallies[w.ID] = Tally{Foes: foes, Perfects: perfects - 1, Narrow: 1}
	p.Challenges = nil
	for _, a := range w.places() {
		for _, c := range a.Challenges {
			p.Challenges = append(p.Challenges, a.ID+"/"+c.Key)
		}
	}
	more("one perfect missing")
	p.Tallies[w.ID] = Tally{Foes: foes, Perfects: perfects, Narrow: 1}
	if n := p.Completion(w); n != 100 {
		t.Errorf("%d%% with everything, want 100", n)
	}
	if have, all := p.SkillsFound(w); have != all || all == 0 {
		t.Errorf("%d of %d skills with everything", have, all)
	}
}

// Whatever a later world teaches does not make an earlier one incomplete.
func TestLaterWorldsDoNotCount(t *testing.T) {
	w := &Worlds[0]
	before := w.lore()
	was := teachers
	defer func() { teachers = was }()
	teachers = append(slices.Clone(was), Area{Set: &Set{ID: "later"}, Teaches: Bleed})
	if !someday()[Bleed] || w.lore() != before {
		t.Error("a later world changes what counts for the first one")
	}
}

func TestOnlyATitleHasAnArticle(t *testing.T) {
	for goal, want := range map[string]string{
		beatBoss("The Baker").Text:    "Beat the Baker",
		beatBoss("Lich").Text:         "Beat the Lich",
		beatNamed("Miss Beige").Text:  "Beat Miss Beige",
		beatNamed("Ada, aged 7").Text: "Beat Ada",
	} {
		if goal != want {
			t.Errorf("%q, want %q", goal, want)
		}
	}
}
