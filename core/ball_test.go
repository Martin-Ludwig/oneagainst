package core

import (
	"slices"
	"testing"
	"time"
)

// atTheHat is a fight with the hat, and with a boss in front of it if there is one.
func atTheHat(t *testing.T, boss func() Trick) (*Run, *Hat, *Bout) {
	t.Helper()
	first := newHat
	also := []func() Trick{newKnot, newPinch}
	if boss != nil {
		first, also = boss, append([]func() Trick{newHat}, also...)
	}
	a := Areas[0]
	a.Trick, a.Also = first, also
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	for _, x := range r.Enemy.Tricks {
		if h, ok := x.(*Hat); ok {
			return r, h, &Bout{Foe: &r.Enemy, Heroes: &r.Hero, Dt: frame}
		}
	}
	t.Fatal("there is no hat")
	return nil, nil, nil
}

func trickOf[T Trick](r *Run) (found T) {
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(T); ok {
			found = x
		}
	}
	return found
}

// foeHits is a big move of a foe that lands, seen by all tricks.
func foeHits(r *Run, b *Bout) {
	m := Blow{Move: &Move{Big: true, Energy: -3}, Damage: 10, Theirs: true}
	for _, t := range r.Enemy.Tricks {
		t.Struck(b, m)
	}
}

func tick(r *Run, b *Bout) {
	for _, t := range r.Enemy.Tricks {
		t.Pass(b)
	}
}

func TestTheBasicAttackLeavesTheHatAlone(t *testing.T) {
	for _, boss := range []func() Trick{nil, newWallflower, newHighestBidder} {
		r, h, b := atTheHat(t, boss)
		h.Coins = HatTips - 1
		press(r, 0, false)
		press(r, 0, true)
		tick(r, b)
		if h.Coins != HatTips-1 || r.Hero.Deeds.Counts[hatKey] != 0 || r.Hero.HP != 9999 {
			t.Errorf("%+v after the basic attack", h)
		}
	}
}

func TestCostlyHitsFillTheHatAndAPerfectOneWinsIt(t *testing.T) {
	r, h, b := atTheHat(t, nil)
	i := r.Hero.chain("basic_heavy")
	if press(r, i, false); h.Coins != 1 {
		t.Fatalf("%d coins", h.Coins)
	}
	if press(r, i, false); h.Coins != 2 {
		t.Fatalf("%d coins", h.Coins)
	}
	hp := r.Enemy.HP
	press(r, i, false)
	plain := hp - r.Enemy.HP
	hp = r.Enemy.HP
	press(r, i, true)
	if h.Coins != 0 || h.Emptied != HatWon || hp-r.Enemy.HP < plain+4*coinHits {
		t.Errorf("%+v, %d damage against %d", h, hp-r.Enemy.HP, plain)
	}
	if c := r.Hero.Deeds.Counts; c[hatKey] != 1 || c[fullKey] != 1 {
		t.Errorf("counted %v", c)
	}
	h.Coins = 0
	if press(r, i, true); h.Coins != 1 || r.Hero.Deeds.Counts[hatKey] != 1 {
		t.Error("one coin can be won")
	}
	tick(r, b)
}

func TestWinningGoesBeforeTipping(t *testing.T) {
	r, h, b := atTheHat(t, nil)
	h.Coins = 4
	hp := r.Enemy.HP
	press(r, r.Hero.chain("basic_heavy"), true)
	tick(r, b)
	if h.Emptied != HatWon || r.Hero.HP != 9999 || hp-r.Enemy.HP < 5*coinHits {
		t.Errorf("%+v, the heroes have %d", h, r.Hero.HP)
	}
}

func TestTheFifthCoinTips(t *testing.T) {
	r, h, b := atTheHat(t, nil)
	h.Coins = 4
	press(r, r.Hero.chain("basic_heavy"), false)
	tick(r, b)
	if h.Coins != 0 || h.Emptied != HatTippedHeroes || r.Hero.HP != 9999-tipCosts {
		t.Errorf("%+v, the heroes have %d", h, r.Hero.HP)
	}
	h.Coins, r.Hero.HP = 4, 3
	press(r, r.Hero.chain("basic_heavy"), false)
	if tick(r, b); r.Hero.HP != 1 {
		t.Errorf("the hat leaves %d HP", r.Hero.HP)
	}
	h.Coins = 4
	hp := r.Enemy.HP
	foeHits(r, b)
	if tick(r, b); h.Emptied != HatTippedFoe || hp-r.Enemy.HP != 5*coinHits {
		t.Errorf("%+v, the foe lost %d", h, hp-r.Enemy.HP)
	}
}

func TestTheFoeNeverWinsTwiceInARow(t *testing.T) {
	r, h, b := atTheHat(t, nil)
	h.Coins = 2
	foeHits(r, b)
	if tick(r, b); h.Coins != 0 || h.Emptied != HatTaken || r.Hero.HP != 9999-3*coinCosts {
		t.Fatalf("%+v, the heroes have %d", h, r.Hero.HP)
	}
	h.Coins = 2
	foeHits(r, b)
	if tick(r, b); h.Coins != 3 || r.Hero.HP != 9999-3 {
		t.Errorf("twice in a row: %+v", h)
	}
	press(r, r.Hero.chain("basic_heavy"), true)
	h.Coins = 1
	foeHits(r, b)
	if tick(r, b); h.Emptied != HatTaken {
		t.Errorf("not after the heroes: %+v", h)
	}
}

func TestTheHeroesComeFirst(t *testing.T) {
	r, h, b := atTheHat(t, nil)
	h.Coins = 3
	foeHits(r, b)
	press(r, r.Hero.chain("basic_heavy"), true)
	if tick(r, b); h.Emptied != HatWon || r.Hero.HP != 9999 || h.Coins != 1 {
		t.Errorf("%+v, the heroes have %d", h, r.Hero.HP)
	}
}

func TestAStolenAndAJointMoveWinTheHat(t *testing.T) {
	r, h, _ := atTheHat(t, nil)
	i := r.Hero.chain("basic_heavy")
	knot := trickOf[*Knot](r)
	knot.Tied, knot.Turns = true, KnotTurns
	h.Coins = 4
	press(r, i, false)
	if h.Emptied != HatWon || r.Hero.Deeds.Counts[hatKey] != 1 {
		t.Errorf("the joint move: %+v", h)
	}
	knot.Turns = 0
	h.Coins, h.Emptied = 2, HatFull
	pinch := trickOf[*Pinch](r)
	big := *r.Enemy.Chains[0].Next()
	big.Big = true
	r.Enemy.Bar.start(&big, time.Second)
	pinch.Gold, pinch.taken = true, false
	press(r, i, false)
	if h.Emptied != HatWon || r.Hero.Deeds.Counts[hatKey] != 2 {
		t.Errorf("the stolen move: %+v", h)
	}
	knot.Turns, pinch.Gold, pinch.taken = KnotTurns, true, false
	h.Coins = 2
	press(r, i, true)
	if n := r.Hero.Deeds.Counts[hatKey]; n != 3 {
		t.Errorf("one move wins %d times", n-2)
	}
}

func TestTheHatOutlivesAFoeButNotARun(t *testing.T) {
	r, h, _ := atTheHat(t, nil)
	h.Coins, r.Enemy.HP = 3, 1
	press(r, 0, false)
	r.next()
	if got := trickOf[*Hat](r); got != h || got.Coins != 3 {
		t.Errorf("the next foe finds %+v", got)
	}
	if _, again, _ := atTheHat(t, nil); again.Coins != 0 {
		t.Error("a new run has coins")
	}
}

func TestTheHatCanBeatTheBoss(t *testing.T) {
	r, h, _ := atTheHat(t, newWallflower)
	i := r.Hero.chain("basic_heavy")
	hp := r.Enemy.HP
	press(r, i, true)
	h.Coins = 4
	r.Enemy.HP = hp - r.Enemy.HP + 5*coinHits // the move and the hat, to the last one
	r.Hero.Energy = MaxEnergy
	press(r, i, true)
	letPass(r, 2*frame)
	if r.Enemy.Alive() || h.Emptied != HatWon || r.Hero.Deeds.Counts[hatKey] != 1 {
		t.Errorf("the foe has %d, %+v", r.Enemy.HP, h)
	}
}

func TestTheLastBlowWinsTheHatAsWell(t *testing.T) {
	for name, ready := range map[string]func(*Run){
		"together": func(r *Run) { k := trickOf[*Knot](r); k.Tied, k.Turns = true, KnotTurns },
		"stolen": func(r *Run) {
			big := *r.Enemy.Chains[0].Next()
			big.Big = true
			r.Enemy.Bar.start(&big, time.Second)
			trickOf[*Pinch](r).Gold = true
		},
	} {
		r, h, _ := atTheHat(t, nil)
		ready(r)
		h.Coins, r.Enemy.HP = 4, 1
		press(r, r.Hero.chain("basic_heavy"), false)
		r.fallen()
		if r.Enemy.Alive() || h.Emptied != HatWon || r.Hero.HP != 9999 || r.Hero.Deeds.Counts[fullKey] != 1 {
			t.Errorf("%s: %+v, the heroes have %d", name, h, r.Hero.HP)
		}
	}
}

func TestTheWallflowerIsOffended(t *testing.T) {
	r, h, b := atTheHat(t, newWallflower)
	w := trickOf[*Wallflower](r)
	b.Dt = OffendedAfter - frame
	tick(r, b)
	if w.Offended {
		t.Error("too early")
	}
	b.Dt = frame
	if tick(r, b); !w.Offended || r.Enemy.edge(foeSpeed, heroSpeed) != offendedSpeed {
		t.Error("she is not offended")
	}
	if press(r, r.Hero.chain("basic_heavy"), false); w.Offended {
		t.Error("a coin does not turn her round")
	}
	h.Coins = 3
	b.Dt = OffendedAfter
	tick(r, b)
	b.Dt = frame
	foeHits(r, b)
	if tick(r, b); h.Coins != wallflowerKeeps || w.Offended || w.Quiet != 0 {
		t.Errorf("she puts nothing back: %+v", h)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	if tick(r, b); !slices.Contains(r.Enemy.said, textWasntHoping) {
		t.Error("nothing at half")
	}
}

func TestTheBidderThrowsTwo(t *testing.T) {
	r, h, b := atTheHat(t, newHighestBidder)
	foeHits(r, b)
	if tick(r, b); h.Emptied != HatTaken || r.Hero.HP != 9999-2 {
		t.Errorf("%+v", h)
	}
	h.Coins = 3
	hp := r.Enemy.HP
	foeHits(r, b)
	if tick(r, b); h.Emptied != HatTippedFoe || hp-r.Enemy.HP != 5*coinHits {
		t.Errorf("%+v, he lost %d", h, hp-r.Enemy.HP)
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	if tick(r, b); !slices.Contains(r.Enemy.said, textElevenHundred) {
		t.Error("nothing at half")
	}
}

func TestTheBallHasItsRules(t *testing.T) {
	for _, a := range ballAreas {
		if a.Trick == nil || ballAct.Bosses[a.ID].Trick == nil {
			t.Fatalf("%s has no rules", a.ID)
		}
		if _, ok := a.Trick().(*Hat); !ok {
			t.Errorf("%s has no hat", a.ID)
		}
	}
}

func TestTheGalleryLeadsToTheEnd(t *testing.T) {
	told := func(p *Profile) bool {
		return slices.ContainsFunc(p.untold(p.visits()), func(s Scene) bool { return s.Key == ballEnding.Key })
	}
	p := NewGame(Options{}).Profile
	p.Challenges = []string{"cheapfloor/" + bossKey}
	if told(&p) || p.shake().Button {
		t.Error("the end comes too early")
	}
	p.Challenges = append(p.Challenges, "gallery/"+bossKey)
	if !told(&p) {
		t.Error("nobody tells the end")
	}
}

func TestHeGivesHerFiveButtons(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Seen = append(g.Profile.Seen, ending.Key, ballEnding.Key)
	for i := range buttonsMost + 1 {
		if r := started(g, Areas[0]); r.Shake.Button != (i < buttonsMost) {
			t.Errorf("run %d: %t", i+1, r.Shake.Button)
		}
	}
	if n := g.Profile.Counts[buttonsKey]; n != buttonsMost {
		t.Errorf("%d buttons", n)
	}
}
