package core

import (
	"slices"
	"testing"
	"time"
)

// sunCostly is a button with a skill that costs energy and does damage.
func sunCostly(r *Run) int { return r.Hero.chain("basic_heavy") }

func TestTheBasicAttackStartsNothingOnTheStove(t *testing.T) {
	r, f := ring[*Flint](t, newFlint)
	for range 6 {
		press(r, 0, true)
	}
	if f.Sparks != 0 {
		t.Error("it lights lamps")
	}
	r, s := ring[*SootKing](t, newSootKing)
	if press(r, 0, true); s.Day != 0 || r.Hero.Deeds.Counts[dayKey] != 0 {
		t.Error("it lets daylight in")
	}
	r, c := ring[*Countess](t, newCountess)
	c.Out = true
	if press(r, 0, true); !c.Out {
		t.Error("it lights the candle")
	}
}

func TestTheLampSwings(t *testing.T) {
	r, s := ring[*Swing](t, newSwing)
	if s.Side.Other || r.Enemy.edge(foeForce, heroForce) != 0 || r.Hero.edge(foeForce, heroForce) != swingMore {
		t.Fatal("it does not begin on the foe")
	}
	if letPass(r, swingEvery-2*frame); s.Side.Other {
		t.Fatal("it swings too early")
	}
	if letPass(r, 3*frame); !s.Dark() || r.Hero.edge(foeForce, heroForce) != 0 || r.Hero.edge(foeSpeed, heroSpeed) != swingFast {
		t.Fatal("it is not on the heroes")
	}
	if r.Twist.Text != textWatchHisEyes || !r.game.Profile.has(swingSeen) {
		t.Error("nobody says what to watch")
	}
	if letPass(r, swingEvery); s.Side.Other {
		t.Error("it does not come back")
	}
}

// The side counts in which a move lands, not the one in which it began.
func TestTheLampCountsWhenItLands(t *testing.T) {
	lost := func(wait time.Duration) int {
		r, _ := ring[*Swing](t, newSwing)
		letPass(r, wait)
		hp := r.Enemy.HP
		press(r, sunCostly(r), false)
		return hp - r.Enemy.HP
	}
	if lit, dark := lost(swingEvery-2*frame), lost(swingEvery+2*frame); lit <= dark {
		t.Errorf("%d in the light, %d a moment later", lit, dark)
	}
}

func TestLampsShowTheBar(t *testing.T) {
	r, s := ring[*Swing](t, newSwing)
	for range lampsToSee {
		if s.Side.Other = true; !s.Dark() {
			t.Fatalf("the bar is seen with %d lamps", s.Lamps)
		}
		r.fallen()
		s.Begin(nil)
	}
	s.Side.Other = true
	if s.Lamps != lampsToSee || s.Dark() {
		t.Errorf("%d lamps, dark %v", s.Lamps, s.Dark())
	}
	r.tally()
	for _, key := range []string{lampKey, stoveLampKey} {
		if n := r.game.Profile.Counts[key]; n != lampsToSee {
			t.Errorf("%d of %s", n, key)
		}
	}
}

func TestTheWayHasTheLampAndTheFinaleHasNone(t *testing.T) {
	for _, a := range sunriseAct.Areas {
		if has := a.Trick != nil; has != (a.Set.ID != "hob") {
			t.Errorf("%s: lamp %v", a.Set.ID, has)
		}
	}
	// lamps from Match Street do not count up here
	p := &Profile{Counts: map[string]int{lampKey: 99}}
	for _, c := range sunriseAreas[0].Challenges {
		if c.Key == "lamps" && c.Goal.tally(p) != 0 {
			t.Error("old lamps count")
		}
	}
}

func TestEyesGlowInTheDarkAndCanBeRobbed(t *testing.T) {
	r, s := ring[*Swing](t, newSwing)
	p := pinchOf(&Bout{Foe: &r.Enemy, Heroes: &r.Hero})
	if p == nil {
		p = newPinch().(*Pinch)
		r.Enemy.Tricks = append(r.Enemy.Tricks, p)
	}
	letPass(r, swingEvery+frame)
	big := &Move{Name: "Big", Time: 3 * time.Second, Big: true, Skill: r.Enemy.Chains[0].Skill}
	r.Enemy.Bar.start(big, big.Time)
	if letPass(r, 2*frame); s.Eyes != EyesGlow {
		t.Fatalf("eyes %d", s.Eyes)
	}
	r.Enemy.Bar.Charged = big.Time * 8 / 10
	if letPass(r, 2*frame); s.Eyes != EyesBright || !s.Dark() {
		t.Fatalf("eyes %d in the golden third", s.Eyes)
	}
	if press(r, sunCostly(r), false); p.Card == nil {
		t.Error("nothing is taken in the dark")
	}
}

func TestFlintLightsLampsAndTakesOffHisHelmet(t *testing.T) {
	r, f := ring[*Flint](t, newFlint)
	i := sunCostly(r)
	if press(r, i, false); f.Sparks != 0 {
		t.Fatal("one hit is enough")
	}
	if press(r, i, false); f.Sparks != 1 || r.Hero.edge(foeForce, heroForce) != sparkMore {
		t.Fatalf("%d lamps", f.Sparks)
	}
	for range 12 {
		press(r, i, false)
	}
	if f.Sparks != SparksMost || r.Hero.edge(foeForce, heroForce) != SparksMost*sparkMore {
		t.Errorf("%d lamps", f.Sparks)
	}
	if got := f.Weigh(nil, Blow{Theirs: true, Damage: 200}); got != 220 {
		t.Errorf("he does %d of 200", got)
	}
	big := &flintSkills[1].Stages[0]
	r.Enemy.Bar.start(big, big.Time)
	if letPass(r, frame); f.Helmet || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Fatal("the helmet is off too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	r.Enemy.Bar.start(big, big.Time)
	if letPass(r, 2*frame); !f.Helmet || !slices.Contains(r.Enemy.said, textHelmetOff) || r.Enemy.edge(foeSpeed, heroSpeed) != -50 {
		t.Errorf("helmet %v, speed %d", f.Helmet, r.Enemy.edge(foeSpeed, heroSpeed))
	}
	small := &flintSkills[0].Stages[0]
	r.Enemy.Bar.start(small, small.Time)
	if letPass(r, frame); r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("small moves are slow as well")
	}
}

func TestDaylightForTheSootKing(t *testing.T) {
	r, s := ring[*SootKing](t, newSootKing)
	if got := s.Weigh(nil, Blow{Damage: 100}); got != sootSoftens {
		t.Errorf("the basic attack does %d of 100", got)
	}
	i := sunCostly(r)
	if press(r, i, false); s.Day != Pause(dayFor) || r.Hero.edge(foeForce, heroForce) != dayMore || r.Enemy.edge(foeSpeed, heroSpeed) != -daySlower {
		t.Fatalf("day for %v", time.Duration(s.Day))
	}
	if s.Weigh(nil, Blow{Damage: 100}) != 100 || !slices.Contains(r.Enemy.said, textNotSoBright) {
		t.Error("the daylight does not work")
	}
	letPass(r, time.Second)
	left := s.Day
	if press(r, i, false); s.Day != left || r.Hero.Deeds.Counts[dayKey] != 1 {
		t.Error("a hit in the light makes it longer")
	}
	if letPass(r, dayFor); s.Day != 0 || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("it stays light")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if letPass(r, frame); !slices.Contains(r.Enemy.said, textMyFingerprint) {
		t.Error("no fingerprint")
	}
}

func TestHushWakesInTheDaylight(t *testing.T) {
	r, _ := riding(t, smallHush)
	s := &SootKing{Day: Pause(dayFor)}
	r.Enemy.Tricks = append(r.Enemy.Tricks, s)
	r.Hero.HP = 0
	if letPass(r, frame); r.Outcome != Fighting || r.Hero.HP != hushWakes || s.Day == 0 {
		t.Errorf("%v with %d HP, day %v", r.Outcome, r.Hero.HP, time.Duration(s.Day))
	}
}

func TestTheCountessBlowsOutHerCandle(t *testing.T) {
	r, c := ring[*Countess](t, newCountess)
	if letPass(r, candleFirst-2*frame); c.Out {
		t.Fatal("too early")
	}
	if letPass(r, 3*frame); !c.Out || r.Enemy.edge(foeSpeed, heroSpeed) != candleFast || !slices.Contains(r.Enemy.said, textCosierLikeThis) {
		t.Fatal("the candle still burns")
	}
	if press(r, sunCostly(r), false); c.Out {
		t.Error("a costly hit does not light it")
	}
	if letPass(r, candleEvery-4*frame); c.Out {
		t.Error("out again too early")
	}
	if letPass(r, 6*frame); !c.Out {
		t.Error("she does not blow again")
	}
}

func TestTheCountessShrinks(t *testing.T) {
	r, c := ring[*Countess](t, newCountess)
	r.Enemy.HP = r.Enemy.MaxHP / 2
	if letPass(r, frame); c.Phase != 2 || r.Hero.edge(foeForce, heroForce) != crowdMore || !slices.Contains(r.Enemy.said, textSoManyOfYou) {
		t.Fatalf("phase %d", c.Phase)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 6
	letPass(r, frame)
	if c.Phase != 3 || r.Hero.edge(foeForce, heroForce) != 0 || r.Enemy.edge(foeSpeed, heroSpeed) != fleaFast || r.Enemy.edge(foeForce, heroForce) != -fleaSoft {
		t.Fatalf("phase %d", c.Phase)
	}
	if c.Near < 0.4 || c.Near > 0.6 || !slices.Contains(r.Enemy.said, textBetweenDresses) {
		t.Errorf("near %v", c.Near)
	}
	r.Enemy.HP = 1
	press(r, 0, false)
	r.fallen()
	if c.Near != 1 {
		t.Errorf("near %v at the end", c.Near)
	}
}

// Whoever had finished the act that locks the door, or the one after it, before it really was
// locked comes out again with this act. On the way it stays dark until the crank is turned.
func TestAnOldGameComesOutOfTheSmallDoor(t *testing.T) {
	for _, area := range []string{"floor", "ovendoor"} {
		p := upTo(area)
		p.Seen = slices.DeleteFunc(p.Seen, func(key string) bool { return key == sequelTo(area).Scene.Key })
		p.Difficulty = Easy
		if p.Rank = 70; !p.has(doorShut) || p.has(doorOpens) {
			t.Fatalf("%s: that is another game", area)
		}
		store := &memStore{}
		old := NewGame(Options{Store: store})
		old.Profile = p
		old.save()
		g := NewGame(Options{Store: store})
		g.Open()
		if !g.Profile.Locked() || g.Profile.Here().ID != "oldsun" {
			t.Fatalf("%s: locked %v in %s", area, g.Profile.Locked(), g.Profile.Here().ID)
		}
		b := bots[1]
		b.level, b.knows = Easy, true
		w := &walker{bot: &b, g: g}
		for n := 0; !g.Profile.has(doorOpens); n++ {
			if w.runs > 60 || n > 400_000 {
				t.Fatalf("%s: after %d runs the player is still at %T", area, w.runs, g.Screen)
			}
			if w.step(t); g.Profile.has(sunriseArrival.Key) && !g.Profile.Owns("ovendoor_berries") {
				t.Fatalf("%s: nobody has given them the Berry String", area)
			}
		}
		if g.Profile.Locked() || !g.Profile.beaten("hob") {
			t.Errorf("%s: the door is still shut", area)
		}
	}
}

func TestWhoeverSkipsTheArrivalHasTheBerries(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile = upTo("ovendoor")
	p := &g.Profile
	p.Seen = slices.DeleteFunc(p.Seen, func(key string) bool { return key == sunriseArrival.Key })
	if p.Owns("ovendoor_berries") {
		t.Fatal("they are there already")
	}
	g.tellOnce([]Scene{sunriseArrival}, g.goHome)
	s := g.Screen.(*Story)
	for n := 0; g.Screen == Screen(s); n++ {
		if n > 20 {
			t.Fatal("it cannot be skipped")
		}
		wait(g, 4*time.Second)
		s.skip()
	}
	if !p.Owns("ovendoor_berries") || !p.has(sunriseArrival.Key) {
		t.Error("they are missing")
	}
	if !slices.Contains(p.Imprints[Pieces[PieceFor(SkillByID("ovendoor_berries"))].ID], "ovendoor_berries") {
		t.Error("they cost material")
	}
}

// Nobody asks any more what the crank is for, or kicks the stove.
func TestNoOldEveningAfterSunrise(t *testing.T) {
	p := upTo("")
	for i := range evenings {
		l := &evenings[i]
		if slices.Contains([]string{"any_crank", "any_six", "any_kick"}, l.Key) && l.When(&p) {
			t.Errorf("%s: %s", l.Key, l.Lines)
		}
	}
}

func TestTackAndHushTravelAlongAfterTheChimney(t *testing.T) {
	aboard := func(p *Profile) (n int) {
		for _, s := range p.Smalls() {
			if s.Key == smallTack || s.Key == smallHush {
				n++
			}
		}
		return n
	}
	g := NewGame(Options{Store: &memStore{}})
	g.Profile = upTo("ovendoor")
	p := &g.Profile
	p.Challenges = append(p.Challenges, "ovendoor/"+bossKey)
	if aboard(p) != 0 {
		t.Error("they are there too early")
	}
	p.Challenges = append(p.Challenges, "flue/"+bossKey)
	g.tellOnce(p.visits(), g.goHome)
	s, ok := g.Screen.(*Story)
	if !ok || s.Slide().Key != "sunrise_how_this_ends" {
		t.Fatalf("%T after the chimney", g.Screen)
	}
	for n := 0; g.Screen == Screen(s) && n < 20; n++ {
		wait(g, 4*time.Second)
		s.skip()
	}
	if aboard(p) != 2 {
		t.Errorf("%d of them", aboard(p))
	}
}
