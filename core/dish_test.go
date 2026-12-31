package core

import (
	"flag"
	"fmt"
	"slices"
	"strings"
	"testing"
	"time"
)

// everyDish puts the ingredients of all dishes into areas that are in the game, for a test.
func everyDish(t *testing.T) {
	t.Helper()
	was := dishes
	t.Cleanup(func() { dishes = was })
	dishes = slices.Clone(dishes)
	for i := range dishes {
		if !slices.ContainsFunc(teachers, func(a Area) bool { return a.ID == dishes[i].Area }) {
			dishes[i].Area = Areas[i].ID
		}
	}
}

func dishOf(key string) *Dish {
	return &dishes[slices.IndexFunc(dishes, func(d Dish) bool { return d.Key == key })]
}

// kitchen is a game in which the plate has just opened and everybody knows these dishes.
func kitchen(known ...string) *Game {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile = upTo("")
	g.Profile.Seen = append(g.Profile.Seen, platesKey)
	slices.Sort(g.Profile.Seen)
	g.Profile.Seen = slices.Compact(g.Profile.Seen)
	g.Profile.Dishes = known
	return g
}

// ate is the first fight in an area after a dish.
func ate(g *Game, a Area, key string) *Run {
	g.Profile.Dish, g.Profile.Cooked = key, true
	return walkedIn(g, a)
}

// walkedIn is started with all stages.
func walkedIn(g *Game, a Area) *Run {
	a.Words, a.Hails = nil, nil
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	r.layout()
	return r
}

func TestNobodyHearsOfDishesTooEarly(t *testing.T) {
	g := kitchen("lawn_salad", "quiet_pickle")
	g.Profile.Seen = slices.DeleteFunc(g.Profile.Seen, func(key string) bool { return key == platesKey })
	g.Profile.Dish, g.Profile.Cooked = "lawn_salad", true
	for _, a := range Places() {
		if g.showBriefing(a); g.Screen.(*Menu).Plate != 0 {
			t.Fatalf("there is a plate before %s", a.ID)
		}
	}
	r := walkedIn(g, Areas[0])
	if r.meal != nil || g.Profile.Meal() != nil {
		t.Error("they have eaten")
	}
	r.Stage, r.Outcome = r.Area.Stages, Won
	if r.digested(); len(r.News) > 0 || len(g.Profile.Dishes) != 2 {
		t.Error("an ingredient was found")
	}
}

func TestThePlateStandsBeforeRunsOnly(t *testing.T) {
	g := kitchen()
	plates := 0
	for _, a := range Places() {
		g.showBriefing(a)
		m := g.Screen.(*Menu)
		if (m.Plate > 0) == (a.Duel || a.Told || a.Stages < 2) {
			t.Errorf("%s: plate %d", a.ID, m.Plate)
		}
		if m.Plate == 0 {
			continue
		}
		plates++
		if b := m.Buttons[m.Plate]; b.Area.W < 72 || b.Area.H < 72 {
			t.Errorf("the plate is %v", b.Area)
		}
		for i, b := range m.Buttons { // nothing lies on anything else
			for _, c := range m.Buttons[i+1:] {
				if b.Area.X < c.Area.X+c.Area.W && c.Area.X < b.Area.X+b.Area.W && b.Area.Y < c.Area.Y+c.Area.H && c.Area.Y < b.Area.Y+b.Area.H {
					t.Errorf("%s: %s and %s overlap", a.ID, b.Label, c.Label)
				}
			}
		}
	}
	if plates < 60 {
		t.Errorf("only %d plates", plates)
	}
	for i := range Places() {
		if a := Places()[i]; a.Duel {
			if r := ate(g, a, "lawn_salad"); r.meal != nil || !g.Profile.Cooked {
				t.Fatalf("a meal works in %s", a.ID)
			}
			break
		}
	}
}

func TestDishesOfPlacesToComeAreNotThere(t *testing.T) {
	was := dishes
	defer func() { dishes = was }()
	dishes = append(slices.Clone(dishes), Dish{Key: "later", Area: "nowhere", Name: "Later", Taste: Bitter, First: true})
	g := kitchen("later")
	g.Profile.Dish, g.Profile.Cooked = "later", true
	if g.Profile.Meal() != nil || g.Profile.good(Bitter) != tastes[Bitter].Good {
		t.Error("it counts")
	}
	g.showDishes(func() {})
	for _, d := range g.Screen.(*Dishes).Dishes {
		if !slices.ContainsFunc(Places(), func(a Area) bool { return a.ID == d.Area }) {
			t.Errorf("%s stands there", d.Key)
		}
	}
	if len(g.Screen.(*Dishes).Dishes) < 3 {
		t.Error("the old areas have no dishes")
	}
}

func TestAMealIsForOneRun(t *testing.T) {
	g := kitchen("lawn_salad")
	r := ate(g, Areas[1], "lawn_salad")
	if r.meal == nil || g.Profile.Cooked {
		t.Fatal("nobody has eaten")
	}
	for i := 0; i < 5 && r.Outcome == Fighting; i++ { // somebody in the pocket may wake them once
		r.Hero.HP = 0
		r.advance(frame)
	}
	if r.Outcome != Lost {
		t.Fatal("they stand")
	}
	if g.Profile.Meal() != nil || g.Profile.Suggested() != dishOf("lawn_salad") {
		t.Error("the dish is not only suggested")
	}
	if r = walkedIn(g, Areas[1]); r.meal != nil {
		t.Error("it works twice")
	}
	if g.Profile.Counts[mealKey] != 0 {
		t.Error("a lost run counts")
	}
}

func TestIngredientsLieInTheirAreas(t *testing.T) {
	g := kitchen()
	a := Areas[0]
	if !g.Profile.beaten(a.ID) || g.Profile.Cooks(dishOf("lawn_salad")) {
		t.Fatal("a victory from before counts")
	}
	for i, meal := range []string{"", "lawn_salad"} {
		r := walkedIn(g, a)
		if meal != "" {
			r = ate(g, a, meal)
		}
		for range 80 {
			if r.Outcome != Fighting {
				break
			}
			r.win(g)
		}
		found := slices.ContainsFunc(r.News, func(n News) bool { return n.Dish == dishOf("lawn_salad") })
		if r.Outcome != Won || found != (i == 0) || !g.Profile.Cooks(dishOf("lawn_salad")) || len(g.Profile.Dishes) != 1 {
			t.Fatalf("run %d: outcome %v, found %v, %v", i, r.Outcome, found, g.Profile.Dishes)
		}
		if g.Profile.Counts[mealKey] != i {
			t.Errorf("run %d: %d meals", i, g.Profile.Counts[mealKey])
		}
	}
	loaded, _, err := loadProfile(g.options.Store)
	if err != nil || !loaded.Cooks(dishOf("lawn_salad")) || loaded.Suggested() != dishOf("lawn_salad") || loaded.Cooked {
		t.Errorf("loaded: %v %q %v", loaded.Dishes, loaded.Dish, loaded.Cooked)
	}
}

func TestThroughTheBackDoorAfterAMeal(t *testing.T) {
	everyDish(t)
	g := kitchen("lemon_face")
	g.Profile.Dish, g.Profile.Cooked = "lemon_face", true
	g.startBehind(Areas[0])
	r := g.Screen.(*Run)
	full := heroHP + (r.Level-1)*heroHPPerLevel
	if r.meal == nil || r.Hero.MaxHP != full-full*tastes[Sour].Bad/100 || r.Hero.HP != r.Hero.MaxHP {
		t.Errorf("%d of %d HP", r.Hero.HP, r.Hero.MaxHP)
	}
}

func TestOldGamesHaveNoDishes(t *testing.T) {
	p, _, err := loadProfile(&memStore{data: []byte(`{"rank":3}`)})
	if err != nil || p.Dishes != nil || p.Dish != "" || p.Meal() != nil || p.Plate() {
		t.Errorf("%v %q", p.Dishes, p.Dish)
	}
}

func TestEveryFurtherDishHelps(t *testing.T) {
	everyDish(t)
	for i, want := range []string{"Foes hit for 1 less, heal 25% less", "Foes hit for 1 less, heal 25% less"} {
		p := kitchen([]string{"captains_noodles", "salted_toast"}[:i+1]...).Profile
		if got := p.Describe(dishOf("captains_noodles")); got != want {
			t.Errorf("%d dishes: %s", i+1, got)
		}
	}
	dishes = append(dishes, Dish{Key: "third", Area: "basic", Taste: Salty})
	if p := kitchen("captains_noodles", "salted_toast", "third").Profile; p.good(Salty) != 2 {
		t.Errorf("three salty dishes: %d", p.good(Salty))
	}
	p := kitchen().Profile
	if got := p.Describe(dishOf("radish_surprise")); got != "Everybody loads 10% faster" {
		t.Error(got)
	}
	p.Dishes = []string{"thimble_stew", "pocket_lunch"}
	if good := p.good(Hot); good != (tastes[Hot].Good*6+2)/4 {
		t.Errorf("three hot dishes: %d", good)
	}
}

func TestTastes(t *testing.T) {
	everyDish(t)
	of := func(key string) (*Run, *Run) {
		with, without := kitchen(key), kitchen()
		return ate(with, Areas[0], key), walkedIn(without, Areas[0])
	}
	rule := func(taste Taste) tasteRule { return tastes[taste] }

	r, plain := of("pea_for_two")
	if got := r.Hero.modifier(statHealing, &r.Enemy.Fighter) - plain.Hero.modifier(statHealing, &plain.Enemy.Fighter); got != rule(Sweet).Good {
		t.Errorf("sweet heals %d%% more", got)
	}
	if got := r.Hero.speed(nil) - plain.Hero.speed(nil); got != -time.Duration(rule(Sweet).Bad) {
		t.Errorf("sweet changes the pace by %d", got)
	}

	r, _ = of("captains_noodles")
	if got := r.Hero.modifier(statHealing, &r.Enemy.Fighter) - plain.Hero.modifier(statHealing, &plain.Enemy.Fighter); got != -rule(Salty).Bad {
		t.Errorf("salty heals %d%% more", got)
	}
	twice := &Move{Effects: []Effect{{Do: doDamage, Hits: 2}}}
	for _, c := range []struct {
		m         *Move
		has, want int
	}{{&Move{}, 9, 8}, {&Move{}, 1, 1}, {&Move{}, 0, 0}, {twice, 9, 7}, {twice, 3, 2}, {twice, 2, 2}, {twice, 1, 1}} {
		if got := r.meal.Weigh(nil, Blow{Move: c.m, Damage: c.has, Theirs: true}); got != c.want {
			t.Errorf("a hit of %d does %d, not %d", c.has, got, c.want)
		}
	}
	if got := r.meal.Weigh(nil, Blow{Move: &Move{}, Damage: 9}); got != 9 {
		t.Errorf("their own hit does %d", got)
	}
	hp := r.Hero.HP
	r.Hero.drop(Shield)
	b := Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	r.Enemy.Tricks = []Trick{r.meal}
	want := int(float64(20)*r.Enemy.factor(&r.Hero)+0.5) - 1
	if b.Strike(20); hp-r.Hero.HP != want {
		t.Errorf("a blow took %d HP, not %d", hp-r.Hero.HP, want)
	}

	r, _ = of("lawn_salad")
	for _, c := range []struct {
		m    Blow
		want int
	}{
		{Blow{Move: &Move{Big: true}, Pressed: true}, 100 + rule(Bitter).Good},
		{Blow{Move: &Move{}, Pressed: true}, 100},
		{Blow{Move: &Move{}}, 100 - rule(Bitter).Bad},
		{Blow{Move: &Move{Big: true}}, 100 - rule(Bitter).Bad},
		{Blow{Move: &Move{Big: true}, Pressed: true, Theirs: true}, 100},
	} {
		if c.m.Damage = 100; r.meal.Weigh(nil, c.m) != c.want {
			t.Errorf("bitter: %d, not %d", r.meal.Weigh(nil, c.m), c.want)
		}
	}

	r, plain = of("radish_surprise")
	if hero, foe := r.Hero.speed(nil)-plain.Hero.speed(nil), r.Enemy.edge(foeSpeed, heroSpeed); hero != time.Duration(rule(Hot).Good) || foe != rule(Hot).Bad {
		t.Errorf("hot: %d and %d", hero, foe)
	}

	r, plain = of("lemon_face")
	if r.Hero.Energy != plain.Hero.Energy+rule(Sour).Good {
		t.Errorf("sour starts with %d", r.Hero.Energy)
	}
	r.Hero.Energy = 0
	r.nextStage()
	plain.Hero.Energy = 0
	plain.nextStage()
	if r.Hero.Energy != plain.Hero.Energy+rule(Sour).Good {
		t.Errorf("the second fight starts with %d", r.Hero.Energy)
	}
	if r.Hero.MaxHP != plain.Hero.MaxHP-plain.Hero.MaxHP*rule(Sour).Bad/100 || r.Hero.HP != r.Hero.MaxHP {
		t.Errorf("%d of %d HP", r.Hero.HP, r.Hero.MaxHP)
	}
	r.Hero.heal(999, false, &r.Enemy.Fighter)
	if r.Hero.HP != r.Hero.MaxHP {
		t.Error("healed too much")
	}
}

// One HP less at the most is not above it either.
func TestSourKeepsHPBelowTheMost(t *testing.T) {
	r := &Run{Hero: Fighter{HP: 13, MaxHP: 13}}
	r.dine(&Meal{Dish: &Dish{Taste: Sour}, Good: 2, Bad: 8})
	if r.Hero.MaxHP != 12 || r.Hero.HP != 12 {
		t.Errorf("%d of %d HP", r.Hero.HP, r.Hero.MaxHP)
	}
}

func TestChoosingADish(t *testing.T) {
	for _, pad := range []bool{false, true} {
		t.Run(fmt.Sprintf("pad %v", pad), func(t *testing.T) {
			everyDish(t)
			g := kitchen("pea_for_two")
			g.showBriefing(Areas[0])
			do := func(in Input) { g.Update(in, time.Second) }
			// use presses a button of the screen.
			use := func(i int) {
				b := buttonsOf(g.Screen).Buttons[i]
				if !pad {
					do(Input{Tap: middle(b.Area)})
					return
				}
				for n := 0; n < 20 && buttonsOf(g.Screen).Selected != i; n++ {
					at := buttonsOf(g.Screen).Buttons[buttonsOf(g.Screen).Selected].Area
					switch {
					case at.Y > b.Area.Y+8:
						do(Input{Up: true})
					case at.X < b.Area.X:
						do(Input{Right: true})
					default:
						do(Input{Left: true})
					}
				}
				do(Input{Confirm: true})
			}
			use(g.Screen.(*Menu).Plate)
			m, ok := g.Screen.(*Dishes)
			if !ok || len(m.Dishes) != len(dishes) || m.Focus != dishOf("radish_surprise") || !g.Profile.has(dishSeen) {
				t.Fatalf("%T, %v", g.Screen, m)
			}
			act := len(m.Dishes)
			use(2) // nobody knows it yet
			if m.Focus != &dishes[2] || !m.Buttons[act].Disabled {
				t.Fatal("it can be cooked")
			}
			do(Input{Tap: middle(m.Buttons[act].Area)})
			if note, _ := g.Note(); note != textEmilHasAnIdea {
				t.Errorf("the note is %q", note)
			}
			use(1)
			if g.Profile.Meal() != nil || m.Focus != dishOf("pea_for_two") {
				t.Fatal("a look already cooks")
			}
			g.Keys = pad
			if pad && m.Selected != act {
				t.Error("the button is not selected")
			}
			do(Input{Tap: middle(m.Buttons[act].Area)})
			if !m.Talk.Speaking() || !strings.HasPrefix(m.Talk.Lines[0], "Emil: ") {
				t.Fatal("Emil says nothing")
			}
			for range 50 {
				do(Input{Confirm: true})
				if g.Screen != Screen(m) {
					break
				}
			}
			menu, ok := g.Screen.(*Menu)
			if !ok || g.Profile.Meal() != dishOf("pea_for_two") || menu.Selected != 0 {
				t.Fatalf("%T with %v", g.Screen, g.Profile.Meal())
			}
			menu.Buttons[menu.Plate].Do()
			m = g.Screen.(*Dishes)
			if m.Selected != act || m.Buttons[act].Label != textClearPlate {
				t.Error("it cannot be cleared")
			}
			do(Input{Confirm: true})
			if g.Profile.Meal() != nil || g.Profile.Suggested() == nil {
				t.Error("it was not cleared")
			}
			do(Input{Confirm: true})
			if _, ok := g.Screen.(*Menu); !ok || g.Profile.Meal() == nil {
				t.Error("Emil talks again")
			}
			menu = g.Screen.(*Menu)
			menu.Buttons[menu.Plate].Do()
			do(Input{Back: true})
			if _, ok := g.Screen.(*Menu); !ok {
				t.Errorf("back leads to %T", g.Screen)
			}
		})
	}
}

// Players who press at random find the kitchen as well, and nothing gets lost there.
func TestMonkeysEat(t *testing.T) {
	g := kitchen("lawn_salad")
	g.Profile.Difficulty = Normal
	g.save()
	m := &monkeyPlayer{store: g.options.Store.(*memStore), rng: newMonkeyPlayer(5).rng, helped: true}
	m.start()
	chosen, meals := 0, 0
	for i := range 20_000 {
		if i%1500 == 0 {
			m.game.save()
			m.game.showBriefing(Areas[i/1500%3])
			menu := m.game.Screen.(*Menu)
			menu.Buttons[menu.Plate].Do()
		}
		cooked := m.game.Profile.Cooked
		if err := m.play(); err != nil {
			t.Fatalf("frame %d: %v\nthe last presses: %q", i, err, m.done[max(len(m.done)-20, 0):])
		}
		p := &m.game.Profile
		chosen += one(p.Cooked && !cooked)
		if r, ok := m.game.Screen.(*Run); ok && r.meal != nil && cooked && !p.Cooked {
			meals++
		}
		if p.Cooked && p.Meal() == nil {
			t.Fatalf("%q is cooked", p.Dish)
		}
	}
	if chosen < 3 || meals < 1 {
		t.Errorf("cooked %d times, eaten %d times", chosen, meals)
	}
}

var (
	meals = flag.Int("meals", 60, "how many runs with every taste")
	spicy = flag.Int("spicy", 100, "power of the foes in percent for them")
)

// No dish may be always right. How many of 60 runs each of them wins more or less, with
// every dish of its taste known: go test ./core -run DishesAreFair -search -v -meals 240
// Late foes hardly ever win against casual, so -spicy 140 shows more of what the tastes do.
func TestDishesAreFair(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	everyDish(t)
	of := []*Dish{nil, dishOf("pea_for_two"), dishOf("captains_noodles"), dishOf("lawn_salad"), dishOf("radish_surprise"), dishOf("lemon_face")}
	places := slices.DeleteFunc(Places(), func(a Area) bool { return a.Duel || a.Told || a.Peaceful != nil || a.Stages < 2 })
	places = places[len(places)-6:]
	won := make([][]int, len(places))
	t.Run("areas", func(t *testing.T) {
		for i, a := range places {
			won[i] = make([]int, len(of))
			for j, d := range of {
				t.Run(a.ID, func(t *testing.T) {
					t.Parallel()
					b := casual
					b.level, b.knows, b.dish = Normal, true, d
					for seed := range uint64(*meals) {
						won[i][j] += one(b.explore(tougher(a, *spicy), defaultLoadout, seed).won)
					}
				})
			}
		}
	})
	row := func(name string, n []int, runs int) {
		line := fmt.Sprintf("%-14s %5.1f", name, float64(n[0]*60)/float64(runs))
		for _, k := range n[1:] {
			line += fmt.Sprintf(" %+6.1f", float64((k-n[0])*60)/float64(runs))
		}
		t.Log(line)
	}
	t.Logf("%-14s %5s %6s %6s %6s %6s %6s", "of 60", "none", "sweet", "salty", "bitter", "hot", "sour")
	sum := make([]int, len(of))
	for i, a := range places {
		row(a.ID, won[i], *meals)
		for j, n := range won[i] {
			sum[j] += n
		}
	}
	row("all", sum, *meals*len(places))
	for j, d := range of[1:] {
		if diff := float64((sum[j+1]-sum[0])*60) / float64(*meals*len(places)); diff > 3 || diff < -3 {
			t.Errorf("%s changes %.1f of 60 runs", d.Taste, diff)
		}
	}
}
