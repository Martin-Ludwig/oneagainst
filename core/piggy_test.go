package core

import (
	"slices"
	"testing"
)

func TestTheBasicAttackShakesNothingOutOfClink(t *testing.T) {
	r, p := ring[*Piggy](t, newPiggy)
	r.Hero.Energy = 0
	for range 20 {
		press(r, 0, true)
	}
	if p.Out != 0 || r.Hero.Deeds.Counts[coinsKey] != 0 || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Errorf("%d coins are out", p.Out)
	}
}

func TestClinkLosesCoins(t *testing.T) {
	r, p := ring[*Piggy](t, newPiggy)
	costly := r.Hero.chain("basic_heavy")
	price := r.Hero.Price(r.Hero.Chains[costly].Next())
	r.Hero.Energy = -price
	r.Hero.Chains[costly].Cooldown = 0
	if press(r, costly, false); p.Out != 2 || r.Hero.Energy != coinEnergy {
		t.Errorf("%d coins and %d energy after a costly hit", p.Out, r.Hero.Energy)
	}
	if got := r.Enemy.edge(foeSpeed, heroSpeed); got != 2*coinFaster {
		t.Errorf("it is %d%% faster", got)
	}
	for range 10 {
		r.Hero.Chains[costly].Cooldown, r.Hero.Energy = 0, MaxEnergy
		press(r, costly, false)
	}
	if p.Out != CoinsInside || r.Enemy.edge(foeSpeed, heroSpeed) != coinFastest {
		t.Errorf("%d coins out, %d%% faster", p.Out, r.Enemy.edge(foeSpeed, heroSpeed))
	}
	if n := r.Hero.Deeds.Counts[coinsKey]; n != 1 {
		t.Errorf("counted %d times", n)
	}
	r.tally()
	if r.game.Profile.Counts[coinsKey] != 1 {
		t.Error("the challenge is not kept")
	}
}

// A move with several hits shakes out one coin, and full energy does not hold it.
func TestOneCoinForEveryMove(t *testing.T) {
	r, p := ring[*Piggy](t, newPiggy)
	twice := &Skill{ID: "twice", Name: "Twice", Stages: []Move{{Name: "Twice", Effects: []Effect{{Do: doDamage, Amount: 10, Hits: 3}, {Do: doDamage, Amount: 10}}}}}
	twice.link()
	r.Hero.Chains[1].Skill = twice
	r.Hero.Energy = MaxEnergy
	if press(r, 1, false); p.Out != 1 || r.Hero.Energy != MaxEnergy {
		t.Errorf("%d coins, %d energy", p.Out, r.Hero.Energy)
	}
}

func TestClinkIsLightAtTheEnd(t *testing.T) {
	r, p := ring[*Piggy](t, newPiggy)
	if letPass(r, frame); p.Light || r.Hero.edge(foeForce, heroForce) != 0 {
		t.Error("it is light from the start")
	}
	r.Enemy.HP = r.Enemy.MaxHP / 4
	letPass(r, frame)
	if !p.Light || r.Hero.edge(foeForce, heroForce) != lightMore {
		t.Error("it does not take more")
	}
}

func TestClinkSaysNotToGuess(t *testing.T) {
	r, _ := ring[*Piggy](t, newPiggy)
	if letPass(r, frame); slices.Contains(r.Enemy.said, textDontGuess) {
		t.Error("too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP/2 - 1
	if letPass(r, 2*frame); !slices.Contains(r.Enemy.said, textDontGuess) {
		t.Error("it says nothing")
	}
}

func TestClinkFallsBeforeItIsEmpty(t *testing.T) {
	r, p := ring[*Piggy](t, newPiggy)
	r.Enemy.HP = 1
	press(r, r.Hero.chain("basic_heavy"), false)
	letPass(r, frame)
	r.tally()
	if p.Out == CoinsInside || r.game.Profile.Counts[coinsKey] != 0 {
		t.Errorf("%d coins count as all", p.Out)
	}
}

// The hit that fells it may be the one that empties it.
func TestTheLastCoinFallsWithClink(t *testing.T) {
	r, p := ring[*Piggy](t, newPiggy)
	p.Out, r.Enemy.HP = CoinsInside-1, 1
	press(r, r.Hero.chain("basic_heavy"), false)
	if r.Enemy.Alive() || r.Hero.Deeds.Counts[coinsKey] != 1 {
		t.Errorf("counted %d times", r.Hero.Deeds.Counts[coinsKey])
	}
}

// Only what the last move shook out falls, all other coins lie still.
func TestOnlyFreshCoinsFall(t *testing.T) {
	r, p := ring[*Piggy](t, newPiggy)
	costly := r.Hero.chain("basic_heavy")
	hit := func() {
		r.Hero.Chains[costly].Cooldown, r.Hero.Energy = 0, MaxEnergy
		press(r, costly, false)
	}
	if hit(); p.Fresh != costlyCoins {
		t.Errorf("%d coins fall after a costly hit", p.Fresh)
	}
	p.Out = CoinsInside - 1
	if hit(); p.Fresh != 1 {
		t.Errorf("%d coins fall, one was left", p.Fresh)
	}
	if hit(); p.Fresh != 0 {
		t.Errorf("%d coins fall out of an empty bank", p.Fresh)
	}
	p.Fresh = 1
	if p.Feel(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, Blow{Move: &Move{}, Pressed: true}); p.Fresh != 0 {
		t.Error("a coin falls without any damage")
	}
}
