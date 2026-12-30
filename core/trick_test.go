package core

import (
	"slices"
	"testing"
	"time"
)

// Lantern is the example for a trick, see docs/akte/regeln.md: a light goes from one side to
// the other. Whoever stands in it loads faster. Costly skills that hit in our own light
// count, and the third of them in one fight blinds the foe for a moment.
type Lantern struct {
	noTrick
	Side  Turns // Other is the side of the foe
	Hits  int   // that counted in this fight
	Blind Pause
}

const (
	lanternStays  = 6 * time.Second
	lanternSpeeds = 20 // percent
	lanternHits   = 3
	lanternBlinds = 3 * time.Second
	lanternKey    = "lantern_hits"
)

func newLantern() Trick { return &Lantern{Side: Turns{Every: lanternStays}} }

func (l *Lantern) Pass(b *Bout) (idle bool) {
	l.Side.Pass(b.Dt)
	if b.Halved() {
		b.Say("The light is getting low.")
	}
	return l.Blind.Pass(b.Dt)
}

func (l *Lantern) Feel(b *Bout, m Blow) {
	if l.Side.Other || !m.Pressed || !m.Costly() || m.Damage == 0 {
		return
	}
	b.Count(lanternKey)
	if l.Hits++; l.Hits == lanternHits {
		l.Blind = Pause(lanternBlinds)
		b.Empty()
	}
}

func (l *Lantern) Edges() Edges {
	if l.Side.Other {
		return Edges{FoeSpeed: lanternSpeeds}
	}
	return Edges{HeroSpeed: lanternSpeeds}
}

// ring is a fight with the trick, right before the first move, for the tests of all tricks.
// Neither side can lose it by accident.
func ring[T Trick](t *testing.T, make func() Trick) (*Run, T) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	g.Profile.Difficulty, g.Profile.Seen = Normal, append(g.Profile.Seen, parryKey)
	a := Areas[0]
	a.Trick = make
	r := started(g, a)
	r.Hero.HP, r.Hero.MaxHP, r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999, 9999, 9999
	r.Hero.Energy = MaxEnergy
	for _, x := range r.Enemy.Tricks {
		if x, ok := x.(T); ok {
			return r, x
		}
	}
	t.Fatal("the fight does not have the trick")
	return nil, *new(T)
}

// letPass lets the fight go on without a move of the heroes.
func letPass(r *Run, d time.Duration) {
	for ; d > 0; d -= frame {
		r.Hero.Bar.Move = nil
		r.Update(Input{}, frame)
	}
}

// press lands the skill of a button, 0 is the basic attack, and lets the trick see it.
func press(r *Run, i int, early bool) {
	strike(r, i, early)
	r.Enemy.feel(&r.Hero)
}

// scales are for the test of what the example does not need: they weigh, miss and offer.
type scales struct {
	noTrick
	Foes, Asked int
	Open        bool
}

func (s *scales) Begin(*Bout)                 { s.Foes++ }
func (s *scales) Misses(_ *Bout, m Blow) bool { return !m.Theirs && m.Pressed }
func (s *scales) Weigh(_ *Bout, m Blow) int {
	if m.Theirs {
		return 1
	}
	return min(m.Damage, 3)
}
func (s *scales) Edges() Edges { return Edges{Firm: true} }
func (s *scales) Offers() []string {
	if s.Open {
		return []string{"Yes", "No"}
	}
	return nil
}
func (s *scales) Pressed(b *Bout, i int) {
	if s.Asked++; i == 1 {
		b.Win()
	}
}

func TestATrickWeighsAndAsks(t *testing.T) {
	r, s := ring[*scales](t, func() Trick { return &scales{} })
	r.Enemy.HP = 100
	if press(r, r.Hero.chain("basic_heavy"), false); r.Enemy.HP != 100 {
		t.Error("a pressed skill hits")
	}
	if press(r, 0, false); r.Enemy.HP < 97 || r.Enemy.HP == 100 {
		t.Errorf("the basic attack does %d", 100-r.Enemy.HP)
	}
	hp := r.Hero.HP
	if r.Enemy.land(0, &r.Hero, false); r.Hero.HP != hp-1 && r.Hero.Has(Shield) == 0 {
		t.Errorf("the foe does %d", hp-r.Hero.HP)
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	if r.Enemy.interrupted() {
		t.Error("something interrupts it")
	}
	s.Open = true
	r.layout()
	if r.Offered() != 2 || r.Skills != 0 || r.Buttons[1].Label != "No" {
		t.Fatalf("the buttons are %v", r.Buttons)
	}
	hp = r.Hero.HP
	if letPass(r, 5*time.Second); r.Hero.HP != hp || r.Enemy.HP == 0 {
		t.Error("the fight goes on behind the buttons")
	}
	r.Buttons[0].Do()
	letPass(r, frame)
	if s.Asked != 1 || r.Outcome != Fighting {
		t.Error("the first button ends it")
	}
	r.Buttons[1].Do()
	if letPass(r, 2*frame); r.Outcome != Won || r.Enemy.HP == 0 {
		t.Error("the second one does not")
	}
}

// cap3 lets no move do more than its cap, and makes follow-ups twice as strong.
type cap3 struct {
	noTrick
	raw, coming int
}

func (c *cap3) Weigh(_ *Bout, m Blow) int { return min(m.Damage, 3) }
func (c *cap3) Edges() Edges              { return Edges{Follow: 100} }
func (c *cap3) Feel(_ *Bout, m Blow)      { c.raw = m.Raw }
func (c *cap3) Pass(b *Bout) bool {
	c.coming = b.Coming()
	return false
}

func TestATrickWeighsAWholeMove(t *testing.T) {
	r, c := ring[*cap3](t, func() Trick { return &cap3{} })
	twice := &Move{Name: "Twice", Time: time.Second, Effects: []Effect{{Do: doDamage, Amount: 40, Hits: 2}, {Do: doDamage, Amount: 40}}, Skill: r.Hero.Chains[1].Skill}
	r.Hero.Chains[1].Skill = &Skill{ID: "twice", Name: "Twice", Stages: []Move{*twice}}
	r.Hero.Chains[1].Skill.link()
	if press(r, 1, false); r.Enemy.HP != r.Enemy.MaxHP-3 || c.raw < 100 {
		t.Errorf("two effects do %d of %d, want 3", r.Enemy.MaxHP-r.Enemy.HP, c.raw)
	}
	if letPass(r, frame); r.Enemy.Bar.Move != nil {
		t.Fatal("the foe moves too early")
	}
	r.Enemy.Bar.start(r.Enemy.Chains[0].Next(), time.Second)
	if r.Enemy.charging = 0; c.coming != 0 {
		t.Errorf("%d is coming from a foe that rests", c.coming)
	}
	if letPass(r, frame); c.coming < 1 || c.coming > 3 {
		t.Errorf("%d is coming, want at most 3", c.coming)
	}
	follow := &Move{Skill: &Skill{ID: "before"}, Follow: &Follow{Effects: []Effect{{Do: doDamage, Amount: 8}}}}
	r.Hero.Waiting = follow
	list := r.Hero.read(r.Hero.Chains[1].Next(), &r.Enemy.Fighter, false)
	if n := list[len(list)-1].Amount; !r.Hero.follows(follow, r.Hero.Chains[1].Next(), &r.Enemy.Fighter, false) || n < 16 {
		t.Errorf("the follow-up does %d, want twice as much", n)
	}
}

func TestATrickRunsAFight(t *testing.T) {
	r, l := ring[*Lantern](t, newLantern)
	if l.Side.Other || r.Hero.edge(foeSpeed, heroSpeed) != lanternSpeeds || r.Enemy.edge(foeSpeed, heroSpeed) != 0 {
		t.Error("it does not begin on our side")
	}
	costly := r.Hero.chain("basic_heavy")
	press(r, 0, false)
	if press(r, 0, true); l.Hits != 0 {
		t.Error("the basic attack counts")
	}
	if press(r, costly, false); l.Hits != 1 || r.Hero.Deeds.Counts[lanternKey] != 1 {
		t.Errorf("%d hits after a costly one", l.Hits)
	}
	if letPass(r, lanternStays+frame); !l.Side.Other || r.Enemy.edge(foeSpeed, heroSpeed) != lanternSpeeds {
		t.Error("the light stays with us")
	}
	if press(r, costly, false); l.Hits != 1 {
		t.Error("a hit in their light counts")
	}
	letPass(r, lanternStays)
	press(r, costly, false)
	if press(r, costly, false); l.Blind == 0 || r.Enemy.Bar.Move != nil {
		t.Error("three hits do not blind it")
	}
	if letPass(r, lanternBlinds/2); r.Enemy.Bar.Move != nil {
		t.Error("it moves although it is blind")
	}
	if letPass(r, lanternBlinds/2); l.Blind != 0 {
		t.Error("it stays blind")
	}
	if r.Enemy.HP = r.Enemy.MaxHP / 3; len(r.Enemy.said) != 0 {
		t.Error("it says it too early")
	}
	if letPass(r, 2*frame); len(r.Enemy.said) != 1 {
		t.Error("it does not say how low the light is")
	}
	r.tally()
	if n := r.game.Profile.Counts[lanternKey]; n != 3 {
		t.Errorf("%d hits are kept, want 3", n)
	}
}

// Avalanche uses what works on both sides without a move.
type Avalanche struct {
	noTrick
	Still Pause
}

func (a *Avalanche) Pass(b *Bout) bool { return a.Still.Pass(b.Dt) }

func TestWhatWorksWithoutAMove(t *testing.T) {
	r, a := ring[*Avalanche](t, func() Trick { return &Avalanche{} })
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	hp := r.Enemy.HP
	b.Harm(25)
	if r.Enemy.HP != hp-25 {
		t.Errorf("the foe lost %d HP, want 25", hp-r.Enemy.HP)
	}
	pass := func(d time.Duration) {
		for ; d > 0; d -= frame {
			r.Update(Input{}, frame)
		}
	}
	for r.Intro > 0 || r.Hero.Bar.Charged == 0 || r.Enemy.Bar.Charged == 0 {
		pass(frame)
	}
	ours, theirs := r.Hero.Bar.Charged, r.Enemy.Bar.Charged
	a.Still = Pause(time.Second)
	b.Halt(time.Second)
	pass(900 * time.Millisecond)
	if slip := 60 * time.Millisecond; r.Hero.Bar.Charged > ours+slip || r.Enemy.Bar.Charged > theirs+slip {
		t.Errorf("the bars went on to %v and %v", r.Hero.Bar.Charged, r.Enemy.Bar.Charged)
	}
	pass(200 * time.Millisecond)
	if r.Hero.Bar.Charged == ours || r.Enemy.Bar.Charged == theirs { // a short move may be over
		t.Errorf("the bars do not go on: %v and %v", r.Hero.Bar.Charged, r.Enemy.Bar.Charged)
	}
	r.Hero.Bar.Move = &r.Hero.Chains[1].Skill.Stages[0]
	if want := heroOf(r.Hero.Chains[1].Skill); b.Loading() != want || want == Nobody {
		t.Errorf("%v loads, want %v", b.Loading(), want)
	}
}

func TestLinesWaitForEachOther(t *testing.T) {
	r, _ := ring[*Avalanche](t, func() Trick { return &Avalanche{} })
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	b.Say("One.", "Two.")
	b.Say("One.")
	letPass(r, time.Second)
	if r.Twist.Text != "One." {
		t.Errorf("%q is said first", r.Twist.Text)
	}
	letPass(r, TwistShown)
	if r.Twist.Text != "Two." {
		t.Errorf("%q is said afterwards", r.Twist.Text)
	}
}

// Quilt lies on one of the two only.
type Quilt struct {
	noTrick
	On bool
}

func (q *Quilt) Edges() Edges {
	if q.On {
		return Edges{Tau: -20}
	}
	return Edges{}
}

func TestOneOfTheTwoIsSlower(t *testing.T) {
	r, q := ring[*Quilt](t, func() Trick { return &Quilt{} })
	for i, c := range r.Hero.Chains {
		m := &c.Skill.Stages[0]
		q.On = false
		usual := r.Hero.speed(m)
		q.On = true
		if slower, want := r.Hero.speed(m) < usual, i > 0 && heroOf(c.Skill) == Tau; slower != want {
			t.Errorf("%s is slower: %v, want %v", c.Skill.Name, slower, want)
		}
	}
}

func TestAStrikeWithoutTheBar(t *testing.T) {
	r, _ := ring[*Avalanche](t, func() Trick { return &Avalanche{} })
	b := &Bout{Foe: &r.Enemy, Heroes: &r.Hero}
	hp := r.Hero.HP
	b.Strike(10)
	if lost := hp - r.Hero.HP; lost != int(10*r.Enemy.factor(&r.Hero)+0.5) || lost == 0 {
		t.Errorf("lost %d HP", lost)
	}
}

// A place may have a second rule, and both stay for the whole run.
func TestAPlaceHasTwoRules(t *testing.T) {
	a := Areas[0]
	a.Trick, a.Also = func() Trick { return &Quilt{} }, []func() Trick{func() Trick { return &Avalanche{} }}
	r := started(NewGame(Options{Store: &memStore{}}), a)
	first := slices.Clone(r.Enemy.Tricks)
	r.Enemy.HP = 1
	press(r, 0, false)
	r.next()
	if len(first) != 2 || !slices.Equal(first, r.Enemy.Tricks) {
		t.Errorf("%v, then %v", first, r.Enemy.Tricks)
	}
}

// A sure skill ends perfectly by itself. That parries nothing and counts for nobody.
func TestASureSkillNeedsNobody(t *testing.T) {
	for _, sure := range []bool{false, true} {
		r, _ := ring[*scales](t, func() Trick { return &scales{} })
		r.Hero.against = nil
		i := slices.IndexFunc(r.Hero.Chains[1:], func(c Chain) bool { return c.Next().Time > 0 }) + 1
		r.Hero.Chains[i].Sure, r.Hero.Energy = sure, 100
		r.Hero.press(i, &r.Enemy.Fighter)
		if r.Hero.Bar.Move == nil {
			t.Fatal("nothing loads")
		}
		for range 2000 {
			if r.Hero.Bar.Move == nil {
				break
			}
			r.Hero.advance(frame, &r.Enemy.Fighter)
		}
		if l := r.Hero.Last; l.Move == nil || l.Early != sure || l.Parries || r.Hero.Deeds.Perfects != 0 {
			t.Errorf("sure %v: %+v with %d perfects", sure, l, r.Hero.Deeds.Perfects)
		}
	}
}

func TestATrickedMoveCostsNothing(t *testing.T) {
	r, _ := ring[*scales](t, func() Trick { return &scales{} })
	i := slices.IndexFunc(r.Hero.Chains, func(c Chain) bool { return c.Next().Energy < 0 })
	r.Hero.Energy = 100
	press(r, i, true)
	if !r.Hero.Last.Missed || r.Hero.Energy != 100 {
		t.Errorf("%+v leaves %d energy", r.Hero.Last, r.Hero.Energy)
	}
}
