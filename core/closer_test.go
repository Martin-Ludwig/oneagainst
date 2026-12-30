package core

import (
	"slices"
	"strings"
	"testing"
	"time"
)

// lose loses a run into an area and goes home.
func lose(t *testing.T, g *Game, a Area) {
	t.Helper()
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake, r.Hero.HP = Shake{}, 0
	wait(g, continueAfter+2*frame)
	tap(t, g, textContinue)
}

// seen is the picture of the scene that is shown, empty if there is none.
func seen(g *Game) string {
	if s, ok := g.Screen.(*Story); ok {
		return s.Slide().Key
	}
	return ""
}

func TestTheFirstRunEndsAlone(t *testing.T) {
	g := NewGame(Options{})
	r := startMeadow(t, g)
	r.leave() // given up
	if seen(g) != "" {
		t.Error("a run that was given up ends with a scene")
	}
	lose(t, g, Areas[0])
	if seen(g) != "fist" {
		t.Fatalf("%T after the first run", g.Screen)
	}
	pastStory(t, g)
	beat(t, g, 0)
	g.Screen.(*Run).leave()
	if seen(g) == "fist" {
		t.Error("it is told twice")
	}
}

// Whoever has seen a scene before something was added to it sees that at the next start.
func TestAdditionsAreCaughtUp(t *testing.T) {
	for name, c := range map[string]struct {
		seen []string
		want []string
	}{
		"new":          {nil, nil},
		"first world":  {[]string{"ending"}, []string{"fist", "after_bidder"}},
		"side by side": {[]string{"ending", "duo", "dusk"}, []string{"fist", "after_bidder", "nudge"}},
		"at the fair":  {[]string{"ending", "duo", "six"}, []string{"fist", "after_bidder", "nudge", "whom"}},
		"all of it":    {[]string{"ending", "duo", "six", "bowls", "deep", "chairs", "basin"}, []string{"fist", "after_bidder", "nudge", "whom", "room", "after_successor", "quarrel", "thaw", "mud", "after_meadow_square"}},
		"told already": {[]string{"ending", "fist", "after_bidder", "duo", "nudge"}, nil},
	} {
		g := NewGame(Options{})
		g.Profile.Seen, g.Profile.Difficulty = append([]string{prologueKey, parryKey}, c.seen...), Easy
		g.Open()
		g.Update(Input{Confirm: true}, 0)
		var got []string
		if s, ok := g.Screen.(*Story); ok {
			for _, slide := range s.Slides {
				if !slices.Contains(got, slide.Key) {
					got = append(got, slide.Key)
				}
			}
			pastStory(t, g)
		}
		if !slices.Equal(got, c.want) {
			t.Errorf("%s: %q, want %q", name, got, c.want)
		}
		if left := g.Profile.missed(); len(left) > 0 {
			t.Errorf("%s: %d scenes come again", name, len(left))
		}
	}
}

// Between the quarrel and its end lies a run, also for whoever sees both late.
func TestTheQuarrelLastsForARun(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Seen = []string{prologueKey, "ending", "duo", "deep", chairs}
	g.Profile.Difficulty, g.Profile.Seen = Easy, append(g.Profile.Seen, parryKey)
	g.Open()
	g.Update(Input{Confirm: true}, 0)
	pastStory(t, g)
	if !g.Profile.shake().Averse || g.Profile.saw(promise) {
		t.Fatal("the quarrel is over at once")
	}
	lose(t, g, Areas[0])
	if seen(g) != "promise" {
		t.Fatalf("%T after the run", g.Screen)
	}
	pastStory(t, g)
	if g.Profile.shake().Averse {
		t.Error("they still do not look at each other")
	}
}

// Whoever plays it now sees both in their places and not again.
func TestAdditionsArePartsOfTheirScenes(t *testing.T) {
	g := NewGame(Options{})
	scenes := append(slices.Clone(visits), ending, partners, sixOpening, twoBowls)
	home := g.Screen
	g.tellOnce(scenes, func() { g.Screen = home })
	pastStory(t, g)
	for seen(g) != "" { // some wait for a deed
		wait(g, slideAfter+frame)
		g.Update(Input{Confirm: true}, 0)
	}
	for _, a := range append(slices.Clone(additions), lateMakeUp) {
		if a.Key != firstFist.Key && !a.Last && !g.Profile.saw(a.Scene) {
			t.Errorf("%s is not told with %s", a.Key, a.In)
		}
	}
}

// sleep plays a day that ends now and returns its two slides.
func sleep(t *testing.T, g *Game) (evening, morning Slide) {
	t.Helper()
	g.Profile.Day.Trips = TripsPerDay
	g.Profile.Raids.Quiet = -1 // nobody attacks tonight
	g.nightfall(g.goHome)
	s, ok := g.Screen.(*Story)
	if !ok || len(s.Slides) != 2 {
		t.Fatalf("%T instead of a night", g.Screen)
	}
	pastStory(t, g)
	return s.Slides[0], s.Slides[1]
}

// Every line comes once before one of them comes again, whatever the player has seen.
func TestNobodySaysTheSameEveryEvening(t *testing.T) {
	for i, w := range Worlds {
		for _, seen := range [][]string{nil, {"ending"}, {"ending", quarrel.Key}, {"ending", quarrel.Key, promise.Key}, {"ending", quarrel.Key, promise.Key, "sandwich"}} {
			later := slices.Contains(seen, "sandwich") // she has something on her mind
			if i > 0 && seen == nil || later && w.ID != "case" {
				continue
			}
			g := NewGame(Options{})
			g.Profile.Seen = append(seen, w.Arrival.Key)
			var said []string
			for range 60 {
				g.Profile.LostInARow = 0
				evening, morning := sleep(t, g)
				if evening.Key == "" {
					t.Errorf("%s: %+v, %+v", w.Name, evening, morning)
				}
				line := evening.Lines[0]
				if slices.Contains(said, line) {
					break
				}
				said = append(said, line)
			}
			averse := g.Profile.shake().Averse
			if want := map[bool]int{false: 12, true: 4}[averse]; len(said) < want && !later {
				t.Errorf("%s after %q: only %d evenings", w.Name, seen, len(said))
			}
			for _, line := range said {
				if l := evenings[slices.IndexFunc(evenings, func(l lineOfDay) bool { return l.Lines[0] == line })]; l.Averse != averse {
					t.Errorf("%s after %q: %q", w.Name, seen, line)
				}
			}
			if i == 0 && seen == nil && strings.Contains(strings.Join(said, ""), "Riva") {
				t.Error("nobody knows her yet")
			}
		}
	}
}

func TestLinesOfTheDayAreSound(t *testing.T) {
	keys := map[string]bool{}
	for _, l := range slices.Concat(evenings, mornings) {
		if keys[l.Key] || l.Key == "" || l.World != "" && !slices.ContainsFunc(Worlds, func(w World) bool { return w.ID == l.World }) {
			t.Errorf("%+v", l)
		}
		keys[l.Key] = true
	}
}

// The day ends after some trips or a lost one, and only then.
func TestADay(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Seen = []string{firstFist.Key}
	g.Profile.Challenges = []string{"basic/boss"}
	for i := range TripsPerDay {
		beat(t, g, 0)
		g.Profile.Pack, g.Profile.Loot = nil, "" // the tin of three trips
		g.Screen.(*Run).leave()
		if s, ok := g.Screen.(*Story); ok != (i+1 == TripsPerDay) {
			t.Fatalf("%T after trip %d", s, i+1)
		}
	}
	pastStory(t, g)
	if g.Profile.Day != (Day{}) || g.Profile.Supplies == 0 {
		t.Errorf("%+v in the morning, %d supplies", g.Profile.Day, g.Profile.Supplies)
	}
	lose(t, g, Areas[0])
	pastStory(t, g)
	g.startRun(Areas[0])
	g.Screen.(*Run).leave()
	if _, ok := g.Screen.(*Story); ok || g.Profile.Day.Trips > 0 {
		t.Error("a trip that was given up counts")
	}
}

// Nobody gets more supplies than the day took, but always one.
func TestSuppliesOfTheMorning(t *testing.T) {
	g := NewGame(Options{})
	for _, spent := range []int{0, 2, 9, 24} {
		least, most := 1000, 0
		for range 300 {
			g.Profile.Supplies, g.Profile.Day.Spent, g.Profile.LostInARow = 0, spent, 0
			_, morning := sleep(t, g)
			if line := morning.Lines[len(morning.Lines)-1]; strings.Contains(line, "%") || !strings.HasPrefix(line, "You found ") {
				t.Fatalf("%q", line)
			}
			least, most = min(least, g.Profile.Supplies), max(most, g.Profile.Supplies)
		}
		if least != 1 || most != 1+spent/2 {
			t.Errorf("%d spent: %d to %d", spent, least, most)
		}
	}
}

func TestThreeLostRunsBringTheRareEvening(t *testing.T) {
	g := NewGame(Options{})
	g.Profile.Seen = []string{firstFist.Key}
	for i, want := range []bool{false, false, true, false} {
		lose(t, g, Areas[0])
		if got := seen(g) == Worlds[0].Blanket.Key; got != want {
			t.Errorf("lost %d times: rare %v", i+1, got)
		}
		pastStory(t, g)
	}
	beat(t, g, 0)
	if g.Profile.LostInARow != 0 {
		t.Error("a victory does not count")
	}
	g.Profile.Seen = append(g.Profile.Seen, "ending", quarrel.Key)
	g.Profile.LostInARow = lostInARow
	if e, _ := sleep(t, g); e.Key != quarrel.Key {
		t.Errorf("%s during the quarrel", e.Key)
	}
}

// The greeting never keeps anybody waiting: a press ends it and counts.
func TestTheHandshake(t *testing.T) {
	g := NewGame(Options{})
	if startMeadow(t, g).Shake.On() {
		t.Fatal("he greets nobody")
	}
	g.Profile.Seen = []string{"ending", "duo", "nudge"}
	g.startRun(Areas[0])
	r := g.Screen.(*Run)
	if !r.Shake.On() || shakeLasts >= time.Second {
		t.Fatal("no greeting, or a long one")
	}
	wait(g, shakeLasts/2)
	if r.Time > 0 {
		t.Error("the fight goes on without them")
	}
	g.Update(Input{Key: KeyL}, frame)
	if r.Shake.On() || r.Hero.Bar.Move == nil {
		t.Error("a press does not begin the fight")
	}
	r.nextStage()
	if r.Shake.On() {
		t.Error("they greet each other before every foe")
	}
	g.startRun(goodNight)
	if g.Screen.(*Run).Shake.On() {
		t.Error("she is asleep")
	}
}

// In every area whose first foe says something they look at that foe, and greet each other
// afterwards.
func TestTheyLookAtWhoeverTalks(t *testing.T) {
	talks := 0
	for _, a := range Areas {
		g := NewGame(Options{})
		g.Profile.Seen = []string{"ending", "duo", "nudge"}
		g.startRun(a)
		r, ok := g.Screen.(*Run)
		if !ok || !r.Speaking() || !r.Shake.On() {
			continue
		}
		talks++
		if r.Greeting().On() {
			t.Errorf("%s: they turn away from whoever talks to them", a.ID)
		}
		r.skip()
		if !r.Speaking() && !r.Greeting().On() {
			t.Errorf("%s: they forgot to greet each other", a.ID)
		}
	}
	if talks < 5 {
		t.Errorf("only %d foes say anything before the greeting", talks)
	}
}

func TestGestures(t *testing.T) {
	his, hers := &Move{Big: true, Skill: SkillByID("basic_blade")}, &Move{Skill: SkillByID("basic_breather")}
	his.Effects = []Effect{{Do: doDamage, Amount: 1}}
	blow := &Move{Big: true, Skill: his.Skill, Effects: his.Effects}
	for name, c := range map[string]struct {
		set  func(r *Run)
		low  bool
		want Gesture
	}{
		"nothing": {func(r *Run) {}, true, NoGesture},
		"healed in need": {func(r *Run) {
			r.Hero.Last, r.Hero.Hits = Landing{Move: hers, Hers: true}, []Hit{{HP: 9}}
		}, true, Thanks},
		"healed": {func(r *Run) {
			r.Hero.Last, r.Hero.Hits = Landing{Move: hers, Hers: true}, []Hit{{HP: 9}}
		}, false, NoGesture},
		"shielded":  {func(r *Run) { r.Enemy.Last = Landing{Move: blow, Blocked: 3} }, false, Relief},
		"hit":       {func(r *Run) { r.Enemy.Last = Landing{Move: blow} }, false, NoGesture},
		"finished":  {func(r *Run) { r.Hero.Last, r.Enemy.HP = Landing{Move: his}, 0 }, false, Praise},
		"by poison": {func(r *Run) { r.Enemy.HP = 0 }, false, NoGesture},
		"close":     {func(r *Run) { r.Hero.Last, r.Hero.HP, r.Enemy.HP = Landing{Move: his}, narrowHP, 0 }, true, Rest},
	} {
		g := NewGame(Options{})
		g.Profile.Seen = []string{"ending", "duo"}
		g.startRun(Areas[0])
		r := g.Screen.(*Run)
		c.set(r)
		if r.react(c.low, frame); r.Moment.Gesture != c.want {
			t.Errorf("%s: %v, want %v", name, r.Moment.Gesture, c.want)
		}
		r.Moment, r.Hero.Duo = Moment{}, false
		if r.react(c.low, frame); r.Moment.Gesture != NoGesture {
			t.Errorf("%s: a gesture for nobody", name)
		}
	}
}

func TestTheGalleyFillsUp(t *testing.T) {
	for i, s := range Souvenirs {
		var p Profile // an act may bring several at once
		if s.AtHome(&p) {
			t.Errorf("%q is there from the start", s.Key)
		}
		if s.Kept != "" {
			p.Answers = []string{answer(keptKey, s.Kept)}
		}
		p.Seen = append(p.Seen, s.After)
		if !s.AtHome(&p) {
			t.Errorf("%q (%d) never comes", s.Key, i)
		}
	}
}

// Before she comes on board nothing in the morning may tell that somebody will.
func TestTheMorningKeepsTheSecret(t *testing.T) {
	for _, duo := range []bool{false, true} {
		g := NewGame(Options{})
		if duo {
			g.Profile.Seen = append(g.Profile.Seen, ending.Key)
		}
		g.Profile.Day.Trips = TripsPerDay
		g.nightfall(func() {})
		slides, want := g.Screen.(*Story).Slides, "basket"
		if g.Profile.Duo() {
			want = "basket_two"
		}
		if duo != g.Profile.Duo() || slides[len(slides)-1].Key != want {
			t.Errorf("duo %v: %q", duo, slides[len(slides)-1].Key)
		}
	}
}
