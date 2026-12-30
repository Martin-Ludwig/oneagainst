package core

import (
	"testing"
	"time"
)

// praised is a fight against a usual foe with a compliment in force.
func praised(t *testing.T) (*Run, *Compliments) {
	t.Helper()
	r, c := ring[*Compliments](t, newCompliments)
	r.Enemy.Boss = false
	letPass(r, praiseFirst+2*frame)
	if c.Kind == NoCompliment {
		t.Fatal("no compliment")
	}
	return r, c
}

// sugarFight is the boss of one of the areas of the act.
func sugarFight(t *testing.T, i int) *Run {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, sugarAreas[i])
	r.Hero.HP, r.Hero.MaxHP, r.Hero.Energy = 9999, 9999, MaxEnergy
	return r
}

func ruleOf[T Trick](t *testing.T, r *Run) T {
	t.Helper()
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(T); ok {
			return x
		}
	}
	t.Fatal("the fight does not have the trick")
	return *new(T)
}

// blow gives the heroes a move on the shoes and lets it land.
func blow(r *Run, energy, damage int, early bool) {
	striker(r, Move{Time: time.Second, Energy: energy, Effects: []Effect{{Do: doDamage, Amount: damage}}})
	r.Hero.Energy = MaxEnergy
	press(r, shoes, early)
}

func TestTheBasicAttackTurnsNoComplimentDown(t *testing.T) {
	r, c := praised(t)
	if c.Kind != PraiseStrong {
		t.Error("the first one in a saved game is not about strength")
	}
	kind := c.Kind
	for range 3 {
		press(r, 0, true)
	}
	if c.Kind != kind || r.Hero.Deeds.Counts[refusedKey] != 0 {
		t.Error("the compliment is gone")
	}
	if r.Hero.edge(foeForce, heroForce) != praiseGood || r.Hero.edge(foeSpeed, heroSpeed) != -praiseSlow {
		t.Error("it does not make strong and slow")
	}
}

func TestTwoSkillsTurnAComplimentDown(t *testing.T) {
	r, c := praised(t)
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	blow(r, 0, 1, false)
	press(r, 0, false)
	if c.Kind == NoCompliment || c.Skills != 1 || r.Enemy.Bar.Move == nil {
		t.Fatal("one skill is enough")
	}
	blow(r, 0, 1, false)
	if c.Kind != NoCompliment || r.Hero.Deeds.Counts[refusedKey] != 1 || r.Enemy.Bar.Move != nil {
		t.Error("the second one does not turn it down")
	}
	if r.Hero.edge(foeForce, heroForce) != 0 {
		t.Error("it still works")
	}
}

func TestOnePerfectSkillIsEnough(t *testing.T) {
	r, c := praised(t)
	blow(r, -3, 1, true)
	if c.Kind != NoCompliment || r.Hero.Deeds.Counts[refusedKey] != 1 {
		t.Error("a perfect skill is not enough")
	}
	r, c = praised(t)
	striker(r, Move{Time: time.Second, Effects: []Effect{{Do: doHeal, Amount: 1}}})
	press(r, shoes, true)
	if c.Kind != NoCompliment {
		t.Error("healing does not count")
	}
}

func TestANewComplimentCountsFromZero(t *testing.T) {
	r, c := praised(t)
	blow(r, 0, 1, false)
	letPass(r, praiseEvery)
	if c.Kind == NoCompliment || c.Skills != 0 {
		t.Fatalf("compliment %d with %d skills", c.Kind, c.Skills)
	}
	if blow(r, 0, 1, false); c.Kind == NoCompliment {
		t.Error("the skill from before counts")
	}
}

func TestAComplimentStaysBehindWithItsFoe(t *testing.T) {
	r, c := praised(t)
	blow(r, 0, 1, false)
	r.meet()
	if c.Kind != NoCompliment || c.Skills != 0 || c.Next != praiseFirst {
		t.Errorf("%+v is left", c)
	}
}

func TestWinningWhilePraisedCounts(t *testing.T) {
	r, _ := praised(t)
	r.Enemy.HP = 0
	letPass(r, 2*frame)
	if n := r.Hero.Deeds.Counts[praisedKey]; n != 1 {
		t.Errorf("%d wins while praised", n)
	}
}

func TestThePortraitPaysNoCompliment(t *testing.T) {
	r := sugarFight(t, 0)
	c := ruleOf[*Compliments](t, r)
	for range 3 {
		letPass(r, praiseEvery)
		if c.Kind != NoCompliment {
			t.Fatal("there is one")
		}
	}
}

func TestThePortraitPaints(t *testing.T) {
	r := sugarFight(t, 0)
	p := ruleOf[*Portrait](t, r)
	for i := range 3 {
		press(r, 0, i > 0)
	}
	if p.Gloss != 0 {
		t.Error("the basic attack makes it paint")
	}
	for _, c := range []struct {
		wait  time.Duration
		shine bool
	}{
		{glossFirst - 200*time.Millisecond, false},
		{400 * time.Millisecond, true},
		{glossLasts - 400*time.Millisecond, true},
		{400 * time.Millisecond, false},
		{glossEvery - glossLasts, true},
	} {
		letPass(r, c.wait)
		if (p.Gloss > 0) != c.shine {
			t.Fatalf("after %v more: shine %v", c.wait, p.Gloss > 0)
		}
	}
	e := r.Enemy.Tricks[0].Edges()
	if e.Pressed != glossSkill || e.Basic != -glossBasic || e.FoeForce != 0 || e.Big != 0 {
		t.Errorf("edges %+v", e)
	}
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	letPass(r, frame)
	if p.Gloss != 0 || !p.Empty || r.Enemy.said[len(r.Enemy.said)-1] != textNoPaint {
		t.Error("half of its HP does not use up the paint")
	}
	for range 3 {
		if letPass(r, glossEvery); p.Gloss != 0 {
			t.Fatal("it paints again")
		}
	}
}

func TestEveryLayerStopsAHit(t *testing.T) {
	r := sugarFight(t, 1)
	l := ruleOf[*SeventhLayer](t, r)
	for i := range 6 {
		blow(r, -3, 999, false)
		if want := r.Enemy.MaxHP * layersOf[i] / 100; r.Enemy.HP != want {
			t.Fatalf("layer %d: %d HP, want %d", i+1, r.Enemy.HP, want)
		}
		if letPass(r, frame); l.Layer != i+2 {
			t.Fatalf("it is at layer %d, want %d", l.Layer, i+2)
		}
	}
	blow(r, -3, 999, false)
	if letPass(r, 2*frame); r.Outcome != Won {
		t.Error("seven hits do not win")
	}
}

func TestBurnAndPoisonStopAtALayer(t *testing.T) {
	for _, s := range []Status{Burn, Poison} {
		r := sugarFight(t, 1)
		l := ruleOf[*SeventhLayer](t, r)
		r.Enemy.lose(999, s)
		if letPass(r, frame); l.Layer != 2 || r.Enemy.HP != r.Enemy.MaxHP*layersOf[0]/100 {
			t.Errorf("layer %d with %d HP", l.Layer, r.Enemy.HP)
		}
	}
}

// inLayer eats the cake down to a layer.
func inLayer(t *testing.T, n int) (*Run, *SeventhLayer) {
	t.Helper()
	r := sugarFight(t, 1)
	l := ruleOf[*SeventhLayer](t, r)
	for l.Layer < n {
		r.Enemy.lose(999, noStatus)
		letPass(r, frame)
	}
	return r, l
}

func TestEveryRuleEndsWithItsLayer(t *testing.T) {
	want := [...]Edges{{}, {Big: tideOfLayer}, {}, {Big: -stampOfLayer}, {}, {}, {FoeSpeed: -lastLayer}}
	for i, e := range want {
		_, l := inLayer(t, i+1)
		if l.Edges() != e {
			t.Errorf("layer %d: %+v", i+1, l.Edges())
		}
	}
}

func TestOnlyAPerfectSkillLiftsTheStamp(t *testing.T) {
	r, l := inLayer(t, stampLayer)
	press(r, 0, true)
	blow(r, -3, 1, false)
	blow(r, 0, 1, true)
	if l.Lifted {
		t.Fatal("it is lifted")
	}
	if blow(r, -3, 1, true); !l.Lifted || l.Edges().Big != 0 {
		t.Error("a perfect costly skill does not lift it")
	}
}

func TestTheSixthLayerPays(t *testing.T) {
	r, l := inLayer(t, praisingLayer-1)
	c := ruleOf[*Compliments](t, r)
	if letPass(r, praiseEvery); c.Kind != NoCompliment {
		t.Fatal("too early")
	}
	r.Enemy.lose(999, noStatus)
	if letPass(r, praiseInLayer-100*time.Millisecond); c.Kind != NoCompliment || l.Layer != praisingLayer {
		t.Fatal("it does not wait")
	}
	if letPass(r, 200*time.Millisecond); c.Kind == NoCompliment {
		t.Fatal("no compliment in the sixth layer")
	}
	r.Enemy.lose(999, noStatus)
	if letPass(r, 2*frame); c.Kind != NoCompliment || r.Hero.Deeds.Counts[refusedKey] != 0 {
		t.Error("it outlasts the layer")
	}
}

// contest is the finale.
func contest(t *testing.T) (*Run, *BakingContest) {
	t.Helper()
	r := sugarFight(t, 2)
	return r, ruleOf[*BakingContest](t, r)
}

func TestIngredients(t *testing.T) {
	r, c := contest(t)
	press(r, 0, true)
	if c.Ours != 0 {
		t.Fatal("the basic attack adds something")
	}
	for i, x := range []struct {
		energy int
		early  bool
		want   int
	}{{0, false, 1}, {-3, false, 2}, {0, true, 2}, {-3, true, 3}} {
		before := c.Ours
		if blow(r, x.energy, 999, x.early); c.Ours-before != x.want {
			t.Errorf("move %d adds %d, want %d", i, c.Ours-before, x.want)
		}
	}
	r.Enemy.lose(999, Poison)
	r.Enemy.lose(999, Burn)
	if r.Enemy.HP != r.Enemy.MaxHP {
		t.Errorf("the Baker has %d HP", r.Enemy.HP)
	}
	if n := r.Hero.Deeds.Counts[flawless]; n != 2 {
		t.Errorf("%d perfect ingredients", n)
	}
}

func TestTheBakerTastesAndWaits(t *testing.T) {
	r, c := contest(t)
	knead := Blow{Move: &bakerSkills[0].Stages[0]}
	recipe := Blow{Move: &bakerSkills[1].Stages[0]}
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	c.Struck(b, knead)
	if c.Theirs != 1 || c.ahead() || c.Edges() != (Edges{}) {
		t.Fatalf("%+v after kneading", c)
	}
	c.Struck(b, recipe)
	if c.Theirs != 3 || c.Edges().FoeSpeed != -bakeWaits {
		t.Fatalf("%+v, two or more in front", c)
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	c.Struck(b, recipe)
	if c.Tasting == 0 || r.Enemy.Bar.Move != nil {
		t.Fatal("he does not taste after five")
	}
	if letPass(r, bakeTastes/2); r.Enemy.Bar.Move != nil || r.Enemy.said[len(r.Enemy.said)-1] != textTakeTime {
		t.Error("he bakes while he tastes, or says nothing")
	}
}

func TestTheBakerWinsAgainstTheBasicAttack(t *testing.T) {
	r, c := contest(t)
	for i := 0; i < 20000 && r.Outcome == Fighting; i++ {
		r.Update(Input{}, frame)
	}
	if r.Outcome != Won || c.Theirs != BakeNeed || c.Ours != 0 || r.Hero.Deeds.Hurt != 0 {
		t.Fatalf("outcome %v, %d against %d", r.Outcome, c.Ours, c.Theirs)
	}
	if r.Hero.Deeds.Counts[betterKey] != 0 {
		t.Error("his cake counts as ours")
	}
}

func TestATieIsOurs(t *testing.T) {
	r, c := contest(t)
	c.Ours, c.Theirs = BakeNeed-1, BakeNeed-1
	c.Struck(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, Blow{Move: &bakerSkills[0].Stages[0]})
	blow(r, 0, 1, false)
	if letPass(r, 2*frame); r.Outcome != Won || r.Hero.Deeds.Counts[betterKey] != 1 {
		t.Errorf("outcome %v, better %d", r.Outcome, r.Hero.Deeds.Counts[betterKey])
	}
}

func TestGivingUpTheContestCountsNothing(t *testing.T) {
	r, _ := contest(t)
	blow(r, 0, 1, false)
	r.leave()
	if n := r.game.Profile.Counts[betterKey]; n != 0 || r.game.Profile.beaten(bakingContest) {
		t.Error("giving up counts")
	}
}
