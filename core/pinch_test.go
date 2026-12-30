package core

import (
	"slices"
	"strings"
	"testing"
	"time"
)

// thief is a fight in which big moves can be taken, with one of the foe in its bar.
func thief(t *testing.T, full int) (*Run, *Pinch) {
	t.Helper()
	r, p := ring[*Pinch](t, newPinch)
	loading(r, full)
	return r, p
}

// loading puts a big move into the bar of the foe, that far.
func loading(r *Run, full int) {
	m := &Move{Name: "Big", Time: 10 * time.Second, Big: true, Skill: r.Enemy.Chains[0].Skill, Effects: []Effect{{Do: doDamage, Amount: 20}}}
	r.Enemy.Bar = Bar{Move: m, Time: m.Time, Charged: m.Time * time.Duration(full) / 100}
	(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}).Foe.play(0, &r.Hero, r.game.rng)
}

func TestTakingABigMove(t *testing.T) {
	for _, c := range []struct {
		full, skill int
		taken       bool
	}{{66, 1, false}, {67, 1, true}, {90, 0, false}, {90, 1, true}} {
		r, p := thief(t, c.full)
		i := c.skill
		if i > 0 {
			i = r.Hero.chain("basic_heavy")
		}
		press(r, i, i == 0)
		if got := p.Card != nil; got != c.taken || r.Hero.Deeds.Counts[stolenKey] != map[bool]int{true: 1}[c.taken] {
			t.Errorf("skill %d at %d %%: taken %t, counted %d", c.skill, c.full, got, r.Hero.Deeds.Counts[stolenKey])
		}
	}
}

func TestABigMoveIsTakenOnce(t *testing.T) {
	r, p := thief(t, 80)
	press(r, r.Hero.chain("basic_heavy"), false)
	press(r, r.Hero.chain("basic_heavy"), false)
	if p.Card != nil || r.Hero.Deeds.Counts[stolenKey] != 1 {
		t.Errorf("card %v, %d taken: the second hit only plays it", p.Card, r.Hero.Deeds.Counts[stolenKey])
	}
	loading(r, 10)
	loading(r, 80)
	press(r, r.Hero.chain("basic_heavy"), false)
	if p.Card == nil || r.Hero.Deeds.Counts[stolenKey] != 2 {
		t.Error("the next big move can be taken again")
	}
}

func TestInterruptingTakesItToo(t *testing.T) {
	r, p := thief(t, 20)
	m := r.Enemy.Bar.Move
	r.Enemy.Lost = Loss{Move: m}
	p.Feel(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}, Blow{Move: &Move{}, Pressed: true, Stopped: true})
	if p.Card != m {
		t.Error("an interrupted move is not taken")
	}
}

func TestTheCardStrikesHarderAndStays(t *testing.T) {
	r, p := thief(t, 80)
	press(r, r.Hero.chain("basic_heavy"), false)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	hit := Blow{Move: &Move{}, Pressed: true, Damage: 10}
	if n := p.Weigh(b, hit); n != 10+CardHits {
		t.Errorf("%d damage", n)
	}
	basic, heal := hit, hit
	basic.Pressed, heal.Damage = false, 0
	p.Feel(b, basic)
	p.Feel(b, heal)
	p.Begin(b) // the next foe
	if p.Card == nil || p.Weigh(b, basic) != 10 || p.Weigh(b, heal) != 0 {
		t.Error("only a pressed skill that does damage uses it")
	}
	p.Feel(b, hit)
	if p.Card != nil {
		t.Error("it is still there")
	}
}

// Whoever has not come that far does not have it, and whoever has can do it everywhere.
func TestPinchIsThereFromThenOn(t *testing.T) {
	has := func(r *Run) bool { return pinchOf(&Bout{Foe: &r.Enemy, Heroes: &r.Hero}) != nil }
	g := NewGame(Options{Store: &memStore{}})
	if has(started(g, Areas[0])) {
		t.Error("it is there from the beginning")
	}
	g.Profile.Seen = append(g.Profile.Seen, billDropOpening.Key)
	if !has(started(g, Areas[0])) || !has(started(NewGame(Options{Store: &memStore{}}), billAreas[0])) {
		t.Error("it is missing")
	}
}

func TestExtraCosts(t *testing.T) {
	r, _ := ring[*Pinch](t, newPinch)
	i := r.Hero.chain("basic_heavy")
	m := r.Hero.Chains[i].Next()
	r.Hero.Chains[i].Extra = 1
	if n := r.Hero.Price(m); n != m.Energy-1 {
		t.Errorf("it costs %d", -n)
	}
	r.Hero.Chains[i].Extra = 99
	if n := r.Hero.Price(m); n != -MaxEnergy {
		t.Errorf("it costs %d", -n)
	}
}

func TestShipless(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	p, ship := &g.Profile, &billWorld.Spots[0]
	if p.Shipless() || p.Title(ship) != textOurShip {
		t.Error("the ship is there at first")
	}
	p.Seen = append(p.Seen, billEnding.Key)
	if !p.Shipless() || p.Title(ship) != textPostBoat || p.evening().Key != onTheBranch {
		t.Errorf("without the ship: %q, evening %q", p.Title(ship), p.evening().Key)
	}
	p.Seen = append(p.Seen, shipBack)
	if p.Shipless() {
		t.Error("it is back")
	}
}

// Neither the ship nor its galley is there on an evening without it: they sit on the branch, and
// from the end of the next act on in the nursery.
func TestEveningsWithoutTheShip(t *testing.T) {
	p := upTo("")
	p.Seen = append(slices.DeleteFunc(p.Seen, func(key string) bool { return key == shipBack }), billEnding.Key)
	if !p.Shipless() {
		t.Fatal("the ship is there")
	}
	home := piggyVisits[0].Key
	for _, picture := range []string{onTheBranch, inTheRoom} {
		p.Seen = slices.DeleteFunc(p.Seen, func(key string) bool { return key == home })
		if picture == inTheRoom {
			p.Seen = append(p.Seen, home)
		}
		for range 3 * len(evenings) {
			e := p.evening()
			if e.Key != picture {
				t.Fatalf("the picture is %s, not %s", e.Key, picture)
			}
			for _, line := range e.Lines {
				if strings.HasPrefix(line, "Ship:") {
					t.Fatalf("it says %q", line)
				}
			}
		}
	}
}

func TestOnlyTheHatIsTaken(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	r := started(g, billAreas[0])
	g.Profile.Seen = append(g.Profile.Seen, billDropOpening.Key)
	if !r.WearsHat() {
		t.Error("no hat in The Drop")
	}
	g.Profile.Seen = append(g.Profile.Seen, billEveryWall.Key)
	if r.WearsHat() {
		t.Error("he still has the hat in his new clothes")
	}
}
