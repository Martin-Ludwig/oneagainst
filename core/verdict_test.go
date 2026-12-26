package core

import (
	"slices"
	"strings"
	"testing"
	"time"
)

// withRing opens the last finale for one test.
func withRing(t *testing.T) *World {
	t.Helper()
	w := &Worlds[3]
	if w.Finale.Set != nil {
		t.Fatal("the finale is open for everybody, so preview can go")
	}
	old := *w
	openRing()
	t.Cleanup(func() {
		*w = old
		w.spot(nowServing.ID).Soon = true
	})
	return w
}

// caseClosed is a player who has done all of the fourth world but its finale.
func caseClosed() *Game {
	g := NewGame(Options{})
	p := &g.Profile
	p.Rank = Worlds[3].Rank
	for i := range Worlds {
		w := &Worlds[i]
		for _, a := range w.Areas {
			p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
		}
		if i < 3 {
			p.Challenges = append(p.Challenges, w.Finale.ID+"/"+bossKey)
			p.Seen = append(p.Seen, w.Ending.Key)
		}
		for _, q := range w.Host {
			p.Told = append(p.Told, q.Key)
		}
		p.Seen = append(p.Seen, w.Arrival.Key)
		if host := w.HostTown(); host != nil {
			p.Stops = append(p.Stops, host.Key)
		}
	}
	return g
}

func TestTheRingWaitsForThreeThings(t *testing.T) {
	w := withRing(t)
	g := caseClosed()
	p := &g.Profile
	if !p.MayEnter(w.Finale) || p.next(w).Key != nowServing.ID || p.Serving(w) != 400 || p.Aim() != w.Aims.Fight {
		t.Errorf("open %v, next %v, serving %d, %q", p.MayEnter(w.Finale), p.next(w), p.Serving(w), p.Aim())
	}
	p.Told = p.Told[:len(p.Told)-1]
	if p.MayEnter(w.Finale) {
		t.Error("it does not wait for the quest")
	}
}

// through presses on until the story is over, with the first button or, where there are
// two, with the other one. It returns the keys of what was seen.
func through(t *testing.T, g *Game, other bool) (keys []string) {
	t.Helper()
	for range 100 {
		s, ok := g.Screen.(*Story)
		if !ok {
			return keys
		}
		if key := s.Slide().Key; !slices.Contains(keys, key) {
			keys = append(keys, key)
		}
		wait(g, max(slideAfter, s.Slide().Stands)+frame)
		i := 0
		if other && s.Slide().Other != "" {
			i = 1
		}
		s.Buttons[i].Do()
	}
	t.Fatal("the story never ends")
	return nil
}

func TestTheVerdictTakesHerAway(t *testing.T) {
	w := withRing(t)
	g := caseClosed()
	p := &g.Profile
	if !p.Duo() {
		t.Fatal("they are not together")
	}
	p.Answers = append(p.Answers, answer("window", HeroName))
	g.enter(w.Finale)
	through(t, g, false)
	r := g.Screen.(*Run)
	if r.Hero.Duo || !p.Duo() {
		t.Error("one champion for each side, and she watches")
	}
	for r.Speaking() {
		r.hear()
	}
	r.Enemy.HP = 0
	for range 60 * 20 {
		if g.Screen != Screen(r) {
			break
		}
		g.Update(Input{Confirm: true}, frame)
	}
	s, ok := g.Screen.(*Story)
	if !ok {
		t.Fatalf("no ending but %T", g.Screen)
	}
	if last := s.Slides[len(s.Slides)-1].Key; last != "light_tau" {
		t.Errorf("the last picture is %q", last)
	}
	through(t, g, true)
	if !p.Gone() || p.Duo() || p.hero(p.Loadout).Duo {
		t.Error("she is still there")
	}
	for i := range Worlds {
		for _, s := range Worlds[i].Spots {
			if s.Town() && g.saying(&s)[0] != textGone {
				t.Errorf("%s says %q", s.Name, g.saying(&s))
			}
		}
	}
	if len(p.introductions()) == 0 {
		t.Error("whoever knew her has forgotten her")
	}
	if p.Aim() != w.Aims.Done && p.Ahead() == nil {
		t.Errorf("the aim is %q", p.Aim())
	}
}

func TestAStoryAsks(t *testing.T) {
	g := NewGame(Options{})
	slide := Slide{Key: "a", Lines: []string{"x"}, Button: "Sign", Other: "Read", Reply: []string{"y"}}
	g.showStory([]Slide{slide, {Key: "b", Button: "Tau", Other: "Riva", Asks: "bed"}, {Key: "c"}}, g.showTown)
	s := g.Screen.(*Story)
	if len(s.Buttons) != 2 {
		t.Fatalf("%d buttons", len(s.Buttons))
	}
	s.Buttons[1].Do()
	if s.Slide().Lines[0] != "y" || len(s.Buttons) != 1 || s.Now != 0 {
		t.Errorf("after reading: %+v", s.Slide())
	}
	s.Buttons[0].Do()
	s.Buttons[1].Do()
	if got := g.Profile.Answered("bed"); got != "riva" {
		t.Errorf("saved %q", got)
	}
	if key := g.Profile.told(Slide{Key: "light", After: "bed"}).Key; key != "light_riva" {
		t.Errorf("the picture is %q", key)
	}
	for key := range firstAnswers {
		if key != strings.ToLower(key) || g.Profile.told(Slide{Key: "light", After: key}).Key == "light_" {
			t.Errorf("no picture for whoever was never asked %q", key)
		}
	}
}

// What has to be quiet can neither be tapped away nor skipped.
func TestASlideStands(t *testing.T) {
	g := NewGame(Options{})
	g.showStory([]Slide{{Key: "a"}, {Key: "b", Stands: slideAfter * 3}, {Key: "c"}}, g.showTown)
	s := g.Screen.(*Story)
	wait(g, slideAfter+frame)
	g.Update(Input{Back: true}, 0)
	if s.Slide().Key != "b" {
		t.Fatalf("skipped to %q", s.Slide().Key)
	}
	wait(g, slideAfter*2)
	g.Update(Input{Back: true}, 0)
	g.Update(Input{Confirm: true}, 0)
	if s.Slide().Key != "b" {
		t.Error("it did not stand")
	}
	wait(g, slideAfter*2)
	g.Update(Input{Confirm: true}, 0)
	if s.Slide().Key != "c" {
		t.Error("it does not go on")
	}
}

func TestStampSkillsAreSound(t *testing.T) {
	for _, s := range stampSkills {
		if err := s.check(); err != nil {
			t.Errorf("%s: %v", s.ID, err)
		}
	}
}

// Slow players win here at least as often as in the areas before.
func TestTheRingCanBeWon(t *testing.T) {
	withRing(t)
	const runs = 40
	for i, least := range []int{28, 38, 40} {
		wins, objections, stops, hp := 0, 0, 0, 0
		var took time.Duration
		for seed := range uint64(runs) {
			r := bots[i].run(nowServing, defaultLoadout, seed)
			if r.won() {
				wins++
			}
			objections += r.Hero.Deeds.Objections
			stops += r.bossStops
			hp += r.Hero.HP * 100 / r.Hero.MaxHP
			took += r.Time
		}
		t.Logf("%-8s won %d of %d, %.1f s, %.1f objections, %.1f stops, %d%% HP", bots[i].name, wins, runs, took.Seconds()/runs, float64(objections)/runs, float64(stops)/runs, hp/runs)
		if wins < least {
			t.Errorf("the %s player won only %d", bots[i].name, wins)
		}
	}
}

// While she is away nobody on board may speak for her.
func TestEveningsWithoutHer(t *testing.T) {
	withRing(t)
	p := Profile{Seen: []string{ending.Key, duskArrival.Key, lowArrival.Key, caseArrival.Key, "sandwich", verdict.Key}, LostInARow: lostInARow}
	if p.Here() != &Worlds[3] {
		t.Fatal("not in the fourth world")
	}
	if e := p.evening(); e.Key != lightLeftOn.Key {
		t.Errorf("evening shows %q", e.Key)
	}
	for range 2 * len(mornings) {
		if l := p.lineOf(mornings); strings.Contains(strings.Join(l.Lines, " "), PartnerName) {
			t.Errorf("%q in the morning", l.Key)
		}
	}
	if p.shake().On() || len(p.afterwards()) > 0 {
		t.Error("somebody greets him, or he hears the door for the first time")
	}
}
