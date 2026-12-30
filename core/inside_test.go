package core

import (
	"reflect"
	"testing"
	"time"
)

// kit puts a skill of a piece on button 1: Heal and Support are Riva's, Attack is Tau's.
func kit(r *Run, slot string, energy int, effects ...Effect) {
	s := &Skill{ID: "kit", Name: "Kit", Slot: slot, Stages: []Move{{Name: "Kit", Time: time.Second, Energy: energy, Effects: effects}}}
	s.link()
	r.Hero.Chains[1] = Chain{Skill: s}
	r.Hero.Energy = MaxEnergy
}

var kitHit = Effect{Do: doDamage, Amount: 10}

// calm is a fight in which the clock of the tricks runs from the first frame.
func calm[T Trick](t *testing.T, make func() Trick) (*Run, T) {
	t.Helper()
	r, x := ring[T](t, make)
	r.Intro = 0
	return r, x
}

// nothing lets the basic attack do all it can.
func nothing(r *Run) {
	press(r, 0, false)
	press(r, 0, true)
}

func TestBlanketsPileUp(t *testing.T) {
	r, l := calm[*Blankets](t, newBlankets)
	if letPass(r, blanketEvery+frame); l.Lies != 1 || r.Hero.edge(foeSpeed, heroSpeed) != -blanketSlow {
		t.Fatalf("%d blankets after 8 s", l.Lies)
	}
	if letPass(r, 3*blanketEvery); l.Lies != blanketsMost {
		t.Errorf("%d blankets lie, want %d", l.Lies, blanketsMost)
	}
	if n := l.Weigh(nil, Blow{Theirs: true, Damage: 100}); n != 55 {
		t.Errorf("the foe does %d of 100 under three", n)
	}
	if n := l.Weigh(nil, Blow{Damage: 100}); n != 100 {
		t.Errorf("our damage is %d of 100", n)
	}
	if nothing(r); l.Lies != blanketsMost || l.Slowed != 0 {
		t.Error("the basic attack throws one")
	}
	kit(r, Attack, -1, kitHit)
	if press(r, 1, false); l.Lies != blanketsMost {
		t.Error("a skill of Tau throws one")
	}
}

func TestRivaThrowsABlanket(t *testing.T) {
	r, l := calm[*Blankets](t, newBlankets)
	kit(r, Heal, -1, Effect{Do: doHeal, Amount: 5})
	if press(r, 1, false); l.Slowed != 0 || r.Hero.Deeds.Counts[thrownKey] != 0 {
		t.Error("there is nothing to throw")
	}
	l.Lies = 3
	if press(r, 1, false); l.Lies != 2 || r.Hero.Deeds.Counts[thrownKey] != 1 || r.Enemy.edge(foeSpeed, heroSpeed) != -thrownSlow {
		t.Fatalf("one throw: %d lie, %d counted", l.Lies, r.Hero.Deeds.Counts[thrownKey])
	}
	letPass(r, 2*time.Second)
	if press(r, 1, false); l.Slowed != Pause(ThrownFor) || r.Enemy.edge(foeSpeed, heroSpeed) != -thrownSlow {
		t.Errorf("slowed for %v, %d percent", time.Duration(l.Slowed), r.Enemy.edge(foeSpeed, heroSpeed))
	}
	if letPass(r, ThrownFor+frame); r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("the foe stays slow")
	}
}

func TestBlanketsStayUntilABoss(t *testing.T) {
	r, l := calm[*Blankets](t, newBlankets)
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	l.Lies, l.Clock, r.Enemy.Boss = 3, time.Second, false
	l.Won(b)
	l.Begin(b)
	if l.Lies != 3 || l.Clock != time.Second || r.Hero.Deeds.Counts[sundayKey] != 1 || r.Hero.Deeds.Counts[lightKey] != 0 {
		t.Errorf("after a usual foe: %+v, %v", l, r.Hero.Deeds.Counts)
	}
	l.Lies, r.Enemy.Boss = 1, true
	l.Won(b)
	if l.Lies != 0 || r.Hero.Deeds.Counts[lightKey] != 1 {
		t.Errorf("after a boss: %d lie, %v", l.Lies, r.Hero.Deeds.Counts)
	}
}

func TestTheArmchair(t *testing.T) {
	r, a := calm[*Armchair](t, newArmchair)
	nothing(r)
	r.Hero.HP, r.Enemy.HP = r.Hero.MaxHP, 1
	if letPass(r, SitsAfter+frame); !a.Sits {
		t.Fatal("nobody sits down")
	}
	r.Hero.HP, r.Hero.states = r.Hero.MaxHP, [statusCount]state{} // some foes there poison
	if letPass(r, 3*time.Second); r.Hero.HP != r.Hero.MaxHP || r.Enemy.HP != 1+3*sitsHeals {
		t.Errorf("after 3 s: we have %d, it has %d", r.Hero.HP, r.Enemy.HP)
	}
	r.Hero.HP = 100
	if letPass(r, 2*time.Second); r.Hero.HP != 100+2*sitsHeals || r.Enemy.Bar.Charged > time.Second {
		t.Errorf("we have %d", r.Hero.HP)
	}
	if nothing(r); !a.Sits {
		t.Error("the basic attack stands up")
	}
	if letPass(r, SitsLongest); a.Sits && a.Sat > time.Second {
		t.Error("nobody slides down")
	}
}

func TestASkillStandsUpWhenItLands(t *testing.T) {
	r, a := calm[*Armchair](t, newArmchair)
	letPass(r, SitsAfter+frame)
	kit(r, Attack, -1, kitHit)
	r.Hero.press(1, &r.Enemy.Fighter)
	r.Update(Input{}, frame) // the halt of the basic attack is still running out
	r.Update(Input{}, frame)
	if !a.Sits || r.Hero.Bar.Charged == 0 {
		t.Fatalf("loading: sits %v, loaded %v", a.Sits, r.Hero.Bar.Charged)
	}
	for i := 0; a.Sits && i < 200; i++ {
		r.Update(Input{}, frame)
	}
	if a.Sits || r.Enemy.HP == r.Enemy.MaxHP {
		t.Error("it does not stand up when it lands")
	}
	a.Sits = true
	if n := a.Weigh(nil, Blow{Pressed: true, Damage: 100, Move: &Move{Energy: -1}}); n != 125 {
		t.Errorf("the costly skill does %d of 100", n)
	}
	if n := a.Weigh(nil, Blow{Pressed: true, Damage: 100, Move: &Move{}}); n != 100 {
		t.Errorf("a free one does %d of 100", n)
	}
}

func TestTheTailorsDollDresses(t *testing.T) {
	r, d := calm[*TailorsDoll](t, newTailorsDoll)
	nothing(r)
	if letPass(r, DressEvery-time.Second); d.Dressed != 0 {
		t.Error("too early")
	}
	if letPass(r, time.Second+frame); d.Dressed == 0 || r.Enemy.edge(foeSpeed, heroSpeed) != 0 || r.Hero.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("no costumes, or they change the fight")
	}
	if letPass(r, DressFor); d.Dressed != 0 {
		t.Error("they stay")
	}
}

func TestTheTailStrikes(t *testing.T) {
	r, s := calm[*Sausage](t, newSausage)
	r.Enemy.Power, r.Enemy.Halt = 100, time.Hour // only the tail does anything
	if r.Enemy.edge(foeSpeed, heroSpeed) != -headSlow {
		t.Error("the head is not slow")
	}
	hp := r.Hero.HP
	nothing(r)
	if s.Wave != 0 {
		t.Error("the basic attack sends a wave")
	}
	if letPass(r, TailEvery+frame); hp-r.Hero.HP != tailHurt {
		t.Errorf("the tail does %d", hp-r.Hero.HP)
	}
	kit(r, Attack, -1, kitHit)
	s.Tail = 2 * time.Second
	press(r, 1, false)
	letPass(r, time.Second)
	wave := s.Wave
	if press(r, 1, false); s.Wave != wave {
		t.Error("a second wave")
	}
	// The wave arrives in the frame in which the tail strikes.
	hp = r.Hero.HP
	s.Tail, s.Wave = TailEvery-frame, Pause(frame)
	letPass(r, frame)
	if hp == r.Hero.HP || s.Wave != 0 || s.Tail != 0 {
		t.Errorf("the blow does %d, then %v are loaded", hp-r.Hero.HP, s.Tail)
	}
	s.Tail, s.Wave = 4*time.Second, Pause(frame)
	if letPass(r, frame); s.Tail != (4*time.Second+frame)/2 {
		t.Errorf("the wave leaves %v", s.Tail)
	}
}

// atTheFrontDoor is the finale, with her and the blankets.
func atTheFrontDoor(t *testing.T) (*Run, *Housekeeper, *Blankets) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	r := started(g, insideFinale)
	r.Hero.HP, r.Hero.MaxHP, r.Intro = 9999, 9999, 0
	var h *Housekeeper
	var l *Blankets
	for _, x := range r.Enemy.Tricks {
		switch x := x.(type) {
		case *Housekeeper:
			h = x
		case *Blankets:
			l = x
		}
	}
	if h == nil || l == nil {
		t.Fatalf("the fight has %v", r.Enemy.Tricks)
	}
	return r, h, l
}

func TestAuntWinterArgues(t *testing.T) {
	r, h, l := atTheFrontDoor(t)
	kit(r, Attack, -1, kitHit)
	if press(r, 1, false); h.Door != 0 {
		t.Error("the door opens too early")
	}
	r.Enemy.HP = r.Enemy.MaxHP * 6 / 10
	letPass(r, frame)
	if h.Part != ArgueAt || r.Hero.edge(foeSpeed, heroSpeed) != argueHelps {
		t.Errorf("part %d, we are %d percent faster", h.Part, r.Hero.edge(foeSpeed, heroSpeed))
	}
	l.Lies = 2
	if r.Enemy.edge(foeSpeed, heroSpeed) != argueHelps {
		t.Error("she is not faster under two blankets")
	}
	r.Enemy.Scarf = false
	kit(r, Attack, -1, Effect{Do: doDamage, Amount: 9999})
	press(r, 1, false)
	letPass(r, frame)
	if r.Enemy.HP != r.Enemy.MaxHP/3 || h.Part != DoorAt || l.Lies != 0 || h.Door != 0 {
		t.Fatalf("after a hit of 9999: %d of %d, part %d, %d blankets, door %d", r.Enemy.HP, r.Enemy.MaxHP, h.Part, l.Lies, h.Door)
	}
	r.Enemy.lose(9999, Poison)
	if r.Enemy.HP != r.Enemy.MaxHP/3 {
		t.Error("poison takes her below a third")
	}
	if letPass(r, 3*blanketEvery); l.Lies != 0 {
		t.Error("blankets still come")
	}
}

func TestSheCanWinBeforeTheDoor(t *testing.T) {
	r, _, _ := atTheFrontDoor(t)
	r.Hero.HP = 1
	r.Enemy.HP = r.Enemy.MaxHP / 2
	r.Enemy.land(1, &r.Hero, false)
	if r.Update(Input{}, frame); r.Outcome != Lost {
		t.Error("she does not win")
	}
}

func TestTheDoorOpens(t *testing.T) {
	r, h, _ := atTheFrontDoor(t)
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, frame)
	big := func() {
		h.Struck(nil, Blow{Theirs: true, Move: &Move{Big: true}})
	}
	if big(); h.Door != 0 {
		t.Error("the door is more than shut")
	}
	if nothing(r); h.Door != 0 {
		t.Error("the basic attack opens it")
	}
	kit(r, Heal, -1, Effect{Do: doHeal, Amount: 5})
	press(r, 1, false)
	kit(r, Support, -1, Effect{Do: doApply, Status: Shield, Amount: 5, To: bySelf})
	if press(r, 1, false); h.Door != 2 {
		t.Fatalf("a heal and a shield open %d", h.Door)
	}
	if big(); h.Door != 1 {
		t.Errorf("her big move leaves %d", h.Door)
	}
	h.Feel(nil, Blow{Pressed: true})
	h.pulled(nil) // a shared move
	if big(); h.Door != 3 {
		t.Errorf("after a shared move and her big one it is %d", h.Door)
	}
	letPass(r, doorSharedFor+frame)
	if big(); h.Door != 2 {
		t.Error("it stays held")
	}
	press(r, 1, false)
	press(r, 1, false)
	hp := r.Hero.HP
	if letPass(r, time.Duration(doorEnds)+3*frame); r.Outcome != Won || r.Hero.HP < hp {
		t.Errorf("the door is open %d, outcome %v", h.Door, r.Outcome)
	}
}

// Every place there has the blankets and the knot, every boss its rule.
func TestTheHouseHasItsRules(t *testing.T) {
	for _, c := range []struct {
		area Area
		boss func() Trick
	}{{insideAreas[0], newArmchair}, {insideAreas[1], newTailorsDoll}, {insideAreas[2], newSausage}, {insideFinale, newHousekeeper}} {
		if list := c.area.tricks(); len(list) != 2 || reflect.TypeOf(list[0]) != reflect.TypeOf(newBlankets()) || reflect.TypeOf(list[1]) != reflect.TypeOf(newKnot()) {
			t.Errorf("%s has %v", c.area.Set.ID, list)
		}
		if made := insideAct.Bosses[c.area.Set.ID].Trick; made == nil || reflect.TypeOf(made()) != reflect.TypeOf(c.boss()) {
			t.Errorf("the boss of %s has the wrong rule", c.area.Set.ID)
		}
	}
}

func TestASharedMoveThrowsOneBlanket(t *testing.T) {
	r, h, l := atTheFrontDoor(t)
	var k *Knot
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(*Knot); ok {
			k = x
		}
	}
	r.Enemy.HP = r.Enemy.MaxHP / 3
	letPass(r, frame)
	kit(r, Heal, -1, kitHit) // a skill of Riva's
	k.Tied, k.Turns, l.Lies = true, KnotTurns, 3
	if press(r, 1, false); l.Lies != 2 || r.Hero.Deeds.Counts[thrownKey] != 1 || h.Door != 2 || h.Held == 0 {
		t.Errorf("%d lie, %d thrown, door %d", l.Lies, r.Hero.Deeds.Counts[thrownKey], h.Door)
	}
}

// While the village is locked its people sleep on board: nobody attacks it, and whoever got
// the warm place lies there until the dog comes.
func TestTheVillageIsAboard(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	g.Profile = upTo("whitepage") // the act that opens the village again
	p := &g.Profile
	if !p.Aboard() {
		t.Fatal("nobody is on board")
	}
	p.LostInARow, p.Seen = 0, append(p.Seen, promise.Key) // on good terms
	for range 10 * raidSurely {
		if g.raided() != nil {
			t.Fatal("a locked village is attacked")
		}
	}
	p.Seen = append(p.Seen, openAgain)
	attacked := false
	for range 10 * raidSurely {
		attacked = attacked || g.raided() != nil
	}
	if p.Aboard() || !attacked {
		t.Error("nothing goes on once it is open again")
	}
	early := upTo("halfopen")
	for label, want := range map[string]string{"Smith": "stove_smith", "Trader": "stove_trader", "The anvil": "stove_anvil"} {
		early.Answers = []string{answer(warmPlace, label)}
		if got := early.byTheStove(); got != want {
			t.Errorf("%s: %s", label, got)
		}
	}
	if got := p.byTheStove(); got != "stove_dog" {
		t.Errorf("after the finale: %s", got)
	}
}

func TestWhoSaysNothingKnocks(t *testing.T) {
	g := NewGame(Options{Store: &memStore{}})
	told := false
	g.showStory([]Slide{{Key: "a", Button: "Sorry", Other: "Yes", Quiet: "Knock.", Lines: []string{"Riva: Well?"}}}, func() { told = true })
	s := g.Screen.(*Story)
	wait(g, 3*time.Second)
	if !s.Asking() || s.Saying() == "Knock." {
		t.Fatal("it does not ask")
	}
	wait(g, quietFor)
	if s.Saying() != "Knock." || s.Asking() {
		t.Fatalf("after a long silence: %q", s.Saying())
	}
	wait(g, 2*time.Second)
	if g.Update(Input{Confirm: true}, frame); !told {
		t.Error("it does not go on")
	}
}
