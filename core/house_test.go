package core

import (
	"slices"
	"testing"
	"time"
)

// beforeTheHouse is a player who has given Guffaw its laugh back.
func beforeTheHouse() *Game {
	g := afterTheHill()
	p := &g.Profile
	p.Told = append(p.Told, "halfhill")
	p.Seen = append(p.Seen, guffawArrival.Key, guffawEnding.Key)
	p.Challenges = append(p.Challenges, "fair/"+bossKey, "jokes/"+bossKey)
	p.Rank = houseAreas[0].Rank
	return g
}

// atTheHouse is a player who has met the lodgers.
func atTheHouse() *Game {
	g := beforeTheHouse()
	g.Profile.Seen = append(g.Profile.Seen, houseArrival.Key)
	return g
}

func TestTheWayToTheHouse(t *testing.T) {
	house := areaByID("house")
	g := beforeTheHouse()
	p := &g.Profile
	spot := rounds.spot("house")
	if p.Rank--; p.home() != nil || p.Spot(spot) != SpotShut {
		t.Error("it begins without the rank")
	}
	p.Rank++
	if step := p.home(); step == nil || step.Spot != "house" || p.Aim() != "Bring back a view" || p.MayEnter(house) || p.Spot(spot) != SpotOpen {
		t.Fatalf("step %+v, aim %q", step, p.Aim())
	}
	g.showChart(worldByID("guffaw"))
	if c := g.Screen.(*Chart); c.Site().World != "rounds" {
		t.Errorf("the ship flies to %q", c.Site().World)
	}
	p.Seen = append(p.Seen, houseArrival.Key)
	if !p.MayEnter(house) || p.wishIn("house") == nil || p.Aim() != "Bring back a view" {
		t.Errorf("after the arrival: wish %v, aim %q", p.wishIn("house"), p.Aim())
	}
	if there := p.spots(&rounds); slices.ContainsFunc(there, func(s *Spot) bool { return s.Key == "bed" }) {
		t.Error("the bed is there before the house was beaten")
	}
	p.Challenges = append(p.Challenges, "house/"+bossKey)
	if p.Aim() != "Serve tea on every floor" || p.home() != nil || p.past("house") {
		t.Errorf("the cups are still open, but the aim is %q", p.Aim())
	}
	if there := p.spots(&rounds); !slices.ContainsFunc(there, func(s *Spot) bool { return s.Key == "bed" }) {
		t.Error("nobody can use the bed")
	}
}

// TestTheEndWaitsForBoth: for the boss and for the cups, whatever comes first.
func TestTheEndWaitsForBoth(t *testing.T) {
	told := func(p *Profile) bool {
		return slices.ContainsFunc(p.untold(p.visits()), func(s Scene) bool { return s.Key == houseEnd.Key })
	}
	for _, last := range []string{"boss", "cups"} {
		g := atTheHouse()
		p := &g.Profile
		win := func() { p.Challenges = append(p.Challenges, "house/"+bossKey) }
		serve := func() {
			for range 28 {
				p.advance("house", deed{foe: true})
			}
			if !p.Rewards(&rounds, rounds.spot("house")) {
				t.Fatal("28 cups are not enough")
			}
			g.showMap("house")
			tap(t, g, TextLodger)
			a := g.Screen.(*Neighbors)
			a.answer() // paid
			wait(g, slideAfter+frame)
			g.Update(Input{Back: true}, 0) // and thanked
		}
		first, second := win, serve
		if last == "boss" {
			first, second = serve, win
		}
		if first(); told(p) {
			t.Errorf("%s: told too early", last)
		}
		if second(); last == "boss" && !told(p) {
			t.Error("nothing is told after the boss")
		}
		if _, ok := g.Screen.(*Story); last == "cups" && !ok {
			t.Errorf("after the cups comes %T", g.Screen)
		}
		if step := p.home(); step == nil || step.Spot != "house" {
			t.Errorf("%s: whoever leaves now does not find it again", last)
		}
		p.Seen = append(p.Seen, houseEnd.Key)
		if p.home() != nil || !p.past("house") || p.Aim() != "Rank 21 opens The Post Office" || !p.won(&rounds) {
			t.Errorf("%s: it is not over, aim %q", last, p.Aim())
		}
	}
}

// TestTwoWishes: the king and the lodgers do not wait for each other.
func TestTwoWishes(t *testing.T) {
	p := &atTheHouse().Profile
	p.Told = slices.DeleteFunc(p.Told, func(k string) bool { return k == "halfhill" })
	p.advance("house", deed{foe: true})
	p.advance("picnic", deed{foe: true})
	if a, b := p.wishIn("house"), p.wishIn("picnic"); a == nil || b == nil || a.Have != 1 || b.Have != 1 {
		t.Errorf("%+v and %+v", a, b)
	}
}

func TestTheBedCanBeUsedAgain(t *testing.T) {
	g := atTheHouse()
	p := &g.Profile
	p.Challenges = append(p.Challenges, "house/"+bossKey)
	supplies := p.Supplies
	for _, picture := range []string{"bedside", "bedside_after"} {
		g.showMap("bed")
		m := g.Screen.(*Map)
		m.focus(m.index("bed"))
		if m.do(m.Buttons[m.Action()]); g.Screen == Screen(m) {
			t.Fatal("nothing is to be seen")
		}
		s := g.Screen.(*Story)
		if len(s.Slides) != 4 || s.Slides[0].Key != picture {
			t.Errorf("%d pictures, the first is %q", len(s.Slides), s.Slides[0].Key)
		}
		s.then()
		p.Seen = append(p.Seen, houseEnd.Key)
	}
	if p.Supplies != supplies+4 {
		t.Errorf("%d supplies found", p.Supplies-supplies)
	}
}

func TestTheUpperFloorsLean(t *testing.T) {
	g := atTheHouse()
	g.startRun(houseAreas[0])
	r := g.Screen.(*Run)
	want := []Lean{Straight, Straight, Straight, Straight, Straight, Backward, Forward, Backward, Forward}
	for i, lean := range want {
		if h := r.Enemy.House; h == nil || h.Lean != lean || r.Floor() != i/2+1 {
			t.Errorf("fight %d on floor %d: %+v", i+1, r.Floor(), h)
		}
		r.nextStage()
	}
	if h := r.Enemy.House; !r.Enemy.Boss || !h.Tips || h.Lean != Forward || r.Floor() != 0 {
		t.Errorf("the house stands like %+v", h)
	}
	if r := started(g, picnicAreas[0]); r.Enemy.House != nil {
		t.Error("the hill leans")
	}
}

func TestLeaningWeighs(t *testing.T) {
	hero, foe := duel(0)
	foe.Power = 100
	i := foe.with(&Skill{Stages: []Move{{Time: time.Second, Effects: []Effect{hit(20)}}}})
	foe.Chains[i].Skill.link()
	for lean, want := range map[Lean]struct {
		damage int
		speed  time.Duration
	}{Straight: {20, 100}, Forward: {25, 83}, Backward: {17, 125}} {
		foe.House = &House{Lean: lean}
		if foe.land(i, hero, false); foe.Last.Damage != want.damage || foe.speed(nil) != want.speed {
			t.Errorf("lean %d: %d damage at %d%%, want %+v", lean, foe.Last.Damage, foe.speed(nil), want)
		}
	}
}

// falling is a fight with the house as it begins to fall.
func falling(t *testing.T) *Run {
	t.Helper()
	r := started(atTheHouse(), houseAreas[0])
	r.Hero.MaxHP, r.Hero.HP, r.Enemy.MaxHP, r.Enemy.HP = 9999, 500, 9999, 9000
	h := r.Enemy.House
	for _, step := range []struct {
		push int
		lean Lean
	}{{0, Forward}, {79, Forward}, {80, Backward}, {159, Backward}} {
		if h.Push = step.push; r.Enemy.sway(frame, &r.Hero) || h.Lean != step.lean {
			t.Fatalf("after %d damage it stands like %+v", step.push, *h)
		}
	}
	r.Enemy.press(0, &r.Hero)
	if h.Push = 160; !r.Enemy.sway(frame, &r.Hero) || h.Falls != catchIn || r.Enemy.Bar.Move != nil {
		t.Fatalf("it does not fall: %+v", *h)
	}
	return r
}

func TestTheHouseIsCaught(t *testing.T) {
	heal := slices.IndexFunc(equip(defaultLoadout[:]), func(c Chain) bool { return c.Skill.Slot == Heal })
	for _, c := range []struct {
		name   string
		skill  int
		early  bool
		caught bool
	}{{"his move", 0, false, false}, {"his perfect", 0, true, true}, {"her healing", heal, false, true}} {
		r := falling(t)
		strike(r, c.skill, c.early)
		foe, hero := r.Enemy.HP, r.Hero.HP
		r.Enemy.sway(frame, &r.Hero)
		h := r.Enemy.House
		if fell := h.Falls == 0; fell != c.caught {
			t.Errorf("%s: %+v", c.name, *h)
		}
		if c.caught && (foe-r.Enemy.HP != catchHurts || r.Hero.HP-hero != catchHeals || r.Hero.Deeds.Caught != 1 || h.Push != 0) {
			t.Errorf("%s: the house lost %d, the heroes got %d", c.name, foe-r.Enemy.HP, r.Hero.HP-hero)
		}
	}
	r := falling(t)
	for r.Enemy.sway(frame, &r.Hero) && r.Enemy.House.Falls > 0 {
	}
	if r.Hero.HP != 500-teaScalds || r.Hero.Deeds.Spilled != 1 || r.Enemy.House.Caught {
		t.Errorf("nobody caught it: %d HP", r.Hero.HP)
	}
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	r.Enemy.House.Push = tiptoeTips
	r.Enemy.sway(frame, &r.Hero)
	if r.Enemy.House.Falls == 0 {
		t.Error("on tiptoe it stands as firmly as before")
	}
}

func TestHouseLinesFit(t *testing.T) {
	for _, s := range []Scene{houseArrival, houseEnd} {
		for _, slide := range s.Slides {
			for _, l := range slide.Lines {
				if len(l) > 53 {
					t.Errorf("%s: %q has %d characters", slide.Key, l, len(l))
				}
			}
		}
	}
	p := &atTheHouse().Profile
	knows := func() bool {
		return slices.ContainsFunc(p.guideLater(), func(e Entry) bool { return e.Key == guideFloors.Key })
	}
	if knows() {
		t.Error("the guide is ahead of the player")
	}
	if p.Seen = append(p.Seen, floorsKey); !knows() {
		t.Error("the guide says nothing about the floors")
	}
}

// TestHouse measures the act on both roads, at every night and with improved pieces:
//
//	go test ./core -run TestHouse$ -search -v
func TestHouse(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	const runs = 180
	for _, geared := range []bool{false, true} {
		for _, b := range bots {
			b.beaten = Places()
			for _, b.drifts = range []bool{false, true} {
				type sum struct{ runs, won, hp, caught, spilled int }
				all := map[string]*sum{}
				for seed := range uint64(runs) {
					r := b.run(houseAreas[0], defaultLoadout, seed, func(r *Run) {
						for slot := range r.Hero.Traits { // three improvements and a tier, as after a while
							if geared {
								r.Hero.Traits[slot] = Pieces[slot].trait(3, 1)
							}
						}
					})
					name := "usual"
					if r.Night != nil {
						name = r.Night.Name
					}
					s := all[name]
					if s == nil {
						s = &sum{}
						all[name] = s
					}
					s.runs++
					s.caught, s.spilled = s.caught+r.Hero.Deeds.Caught, s.spilled+r.Hero.Deeds.Spilled
					if r.Outcome == Won {
						s.won++
						s.hp += r.Hero.HP * 100 / r.Hero.MaxHP
					}
				}
				for name, s := range all {
					n := float64(s.runs)
					t.Logf("geared %-5v %-8s back stairs %-5v %-12s won %2d of %d, %2d%% HP left, caught %.1f, spilled %.1f",
						geared, b.name, b.drifts, name, s.won, s.runs, s.hp/max(s.won, 1), float64(s.caught)/n, float64(s.spilled)/n)
				}
			}
		}
	}
}
