package core

import (
	"slices"
	"testing"
	"time"
)

// atThePostOffice is a player who has just come there.
func atThePostOffice() *Game {
	g := atTheHouse()
	p := &g.Profile
	p.Challenges = append(p.Challenges, "house/"+bossKey)
	p.Told = append(p.Told, "cups")
	p.Seen = append(p.Seen, houseEnd.Key, postArrival.Key)
	p.Rank = post.Rank
	return g
}

// begins lets the enemy start its next move and returns how long that takes.
func begins(t *testing.T, r *Run) time.Duration {
	t.Helper()
	e := &r.Enemy
	for range 200 {
		if e.act(frame, &r.Hero, r.game.rng); e.Bar.Move != nil {
			return e.Bar.Time
		}
	}
	t.Fatal("the enemy waits for ever")
	return 0
}

// tough makes both last, so that only the rule counts.
func tough(r *Run) {
	r.Hero.MaxHP, r.Hero.HP, r.Hero.Energy = 99999, 99999, MaxEnergy
	for i := range r.Enemy.Chains[1:] {
		r.Enemy.Chains[i+1].Cooldown = time.Hour
	}
}

func dear(r *Run) int {
	return slices.IndexFunc(r.Hero.Chains, func(c Chain) bool { m := c.Next(); return m.Energy < 0 && c.Skill.Kind() == Elite })
}

func TestNightMailGetsFasterAndBrakes(t *testing.T) {
	r := started(atThePostOffice(), postAreas[0])
	tough(r)
	e := &r.Enemy
	for _, half := range []bool{false, true} {
		if half {
			e.HP = e.MaxHP / 3
		}
		want := []int{100, 90, 80, 70, 200, 100}
		if half {
			want = []int{85, 70, 55, 200, 100, 85}
		}
		for i, share := range want {
			if got, full := begins(t, r), e.Bar.Move.Time; got != full*time.Duration(share)/100 {
				t.Errorf("move %d, half %v: %v of %v, want %d%%", i+1, half, got, full, share)
			}
			if e.Rails.Curves() != (share == 200) {
				t.Errorf("move %d: in the curve %v", i+1, e.Rails.Curves())
			}
			e.land(e.charging, &r.Hero, false)
			e.Bar.Move = nil
		}
	}
}

func TestACostlyMoveInTheCurveDerails(t *testing.T) {
	for _, c := range []struct {
		name    string
		at      int
		costs   bool
		derails bool
	}{{"basic hit", 4, false, false}, {"costly on the straight", 3, true, false}, {"costly in the curve", 4, true, true}} {
		r := started(atThePostOffice(), postAreas[0])
		tough(r)
		e := &r.Enemy
		e.Rails.At = c.at - 1
		begins(t, r)
		i := 0
		if c.costs {
			i = dear(r)
		}
		strike(r, i, false)
		hp := e.HP
		e.act(frame, &r.Hero, r.game.rng)
		if off := e.Rails.Off(); off != c.derails || (hp-e.HP == derailHurts) != off || (e.Bar.Move == nil) != off || r.Hero.Deeds.Derailed != one(off) {
			t.Errorf("%s: %+v, %d HP", c.name, *e.Rails, hp-e.HP)
		}
		if e.Interrupted = 0; c.derails {
			if got := begins(t, r); got != e.Bar.Move.Time || e.Rails.At != 0 {
				t.Errorf("he starts with %v of %v", got, e.Bar.Move.Time)
			}
		}
	}
}

func TestTheEndsTakeTurns(t *testing.T) {
	r := started(atThePostOffice(), postAreas[1])
	tough(r)
	e := &r.Enemy
	half := e.MaxHP / 2
	for i, end := range []int{1, 0, 1, 0} {
		if begins(t, r); e.Ends.Active != end || e.Bar.Move.Big != (end == 1) || e.Bar.Time != e.Bar.Move.Time {
			t.Errorf("move %d: end %d, %v", i, e.Ends.Active, e.Bar.Time)
		}
		e.land(0, &r.Hero, false)
		e.Bar.Move = nil
	}
	// The slow one is hit, so the quick one gets faster.
	begins(t, r)
	e.lose(half/2, noStatus)
	if e.Ends.HP != [2]int{e.MaxHP - half, half - half/2} || e.HP != e.Ends.HP[0]+e.Ends.HP[1] {
		t.Errorf("%v of %d", e.Ends.HP, e.HP)
	}
	e.land(0, &r.Hero, false)
	e.Bar.Move = nil
	if got := begins(t, r); got != e.Bar.Move.Time*(100-endHurries)/100 {
		t.Errorf("the quick end takes %v", got)
	}
	// What is too much for one end goes to the other, which fights on alone.
	e.lose(e.Ends.HP[0]+10, noStatus)
	if e.Ends.HP != [2]int{0, half - half/2 - 10} || !e.Alive() {
		t.Errorf("%v", e.Ends.HP)
	}
	for range 3 {
		e.land(0, &r.Hero, false)
		e.Bar.Move = nil
		if begins(t, r); e.Ends.Active != 1 {
			t.Error("the empty end swings")
		}
	}
	if !slices.Contains(e.said, textOtherEnd) || !e.Ends.Alone() {
		t.Error("nobody says that one end is left")
	}
	if e.lose(half, noStatus); e.Alive() || e.Ends.HP != [2]int{} {
		t.Errorf("%d HP, %v", e.HP, e.Ends.HP)
	}
}

func TestBothEndsCanBeStopped(t *testing.T) {
	r := started(atThePostOffice(), postAreas[1])
	tough(r)
	goal := stopBothEnds()
	i := dear(r)
	for n := range 2 {
		if goal.reached(r) {
			t.Errorf("reached after %d", n)
		}
		begins(t, r)
		r.Hero.Energy = MaxEnergy
		strike(r, 0, false)
		strike(r, i, false)
		r.Enemy.Bar.Move = nil
	}
	if !goal.reached(r) {
		t.Errorf("not reached: %b", r.Hero.Deeds.Ends)
	}
}

func TestTheFirstBossTeachesHaste(t *testing.T) {
	p := &atThePostOffice().Profile
	sleeps := func() bool { return !SkillByID("post_horn").ready(p.lore()) }
	if !sleeps() {
		t.Error("the horn works before")
	}
	p.Challenges = append(p.Challenges, "post/"+bossKey)
	if sleeps() || p.MayEnter(postAreas[1]) {
		t.Error("the horn still sleeps, or the letters do not matter")
	}
}

func TestTheParcelWaitsForTheDoor(t *testing.T) {
	g := atThePostOffice()
	p := &g.Profile
	p.Stops = append(p.Stops, "counter")
	if p.next(&post).Key != "post" || p.Aim() != post.Aims.Find {
		t.Errorf("it goes on at %v, aim %q", p.next(&post).Key, p.Aim())
	}
	p.Challenges = append(p.Challenges, "post/"+bossKey, "waiting/"+bossKey)
	p.Told = append(p.Told, "flying")
	if p.home() != nil || p.won(&post) || p.past("postoffice") || p.Aim() != post.Aims.Find || p.next(&post).Key != "waiting" {
		t.Errorf("over without the door: aim %q, next %v", p.Aim(), p.next(&post).Key)
	}
	noted := func() bool {
		return slices.ContainsFunc(p.spots(&post), func(s *Spot) bool { return s.Key == "note" })
	}
	if p.Told = append(p.Told, "door"); noted() {
		t.Error("the note is there too early")
	}
	g.showMap("waiting")
	tap(t, g, textVisit)
	s := g.Screen.(*Story)
	for g.Screen == Screen(s) {
		wait(g, slideAfter+3*frame)
		switch slide := s.Slide(); {
		case len(slide.Choices) > 0:
			if s.skip(); g.Screen != Screen(s) {
				t.Fatal("the question can be skipped")
			}
			s.press(Input{Tap: middle(s.Buttons[2].Area)})
		default:
			s.press(Input{Tap: middle(s.Buttons[0].Area)})
		}
	}
	if p.Answered(closedKey) != "the cinnamon one" || !noted() || !p.won(&post) || p.home() != nil {
		t.Errorf("answer %q, note %v", p.Answered(closedKey), noted())
	}
	if his, hers := p.Outfits(); hers != "partner_parcel" || his == "" {
		t.Errorf("Riva wears %s", hers)
	}
}

func middle(r Rect) *Point { return &Point{r.X + r.W/2, r.Y + r.H/2} }

func TestTheParcelGetsASender(t *testing.T) {
	g := atThePostOffice()
	p := &g.Profile
	gold := p.Gold
	g.showMap("blank")
	m := g.Screen.(*Map)
	m.Focus = m.index("blank")
	m.look()
	wait(g, slideAfter+3*frame)
	s := g.Screen.(*Story)
	s.press(Input{Tap: middle(s.Buttons[1].Area)})
	m = g.Screen.(*Map)
	if p.Answered(senderKey) != "your neighbour" || p.Gold != gold+130 || m.Sight() != "On the parcel: From Your neighbour" {
		t.Errorf("%q, %d gold, %q", p.Answered(senderKey), p.Gold-gold, m.Sight())
	}
	if len(p.Answers) != 1 {
		t.Errorf("%v", p.Answers)
	}
}

func TestPostLinesFit(t *testing.T) {
	for _, s := range []Scene{postArrival, waitingOpening, postEnding, postFinds[0].Before} {
		for _, slide := range s.Slides {
			for _, l := range slide.Lines {
				if len(l) > 53 {
					t.Errorf("%s: %q has %d characters", slide.Key, l, len(l))
				}
			}
		}
	}
}

// TestPost measures the act on both roads, at every night and with improved pieces:
//
//	go test ./core -run TestPost$ -search -v
func TestPost(t *testing.T) {
	measure(t, postAreas)
}

// measure plays areas on both roads, at every night and with improved pieces.
func measure(t *testing.T, areas []Area) {
	if !*search {
		t.Skip("only with -search")
	}
	const runs = 180
	for _, a := range areas {
		for _, geared := range []bool{false, true} {
			for _, b := range bots {
				for _, drifts := range []bool{false, true} {
					t.Run("", func(t *testing.T) {
						t.Parallel()
						b := b
						b.beaten, b.drifts = append(before(a), a), drifts
						type sum struct {
							runs, won, hp, off, atBoss int
							boss                       time.Duration
						}
						all := map[string]*sum{}
						for seed := range uint64(runs) {
							var boss time.Duration
							r := b.run(a, defaultLoadout, seed, func(r *Run) {
								for slot := range r.Hero.Traits { // three improvements and a tier, as after a while
									if geared {
										r.Hero.Traits[slot] = Pieces[slot].trait(3, 1)
									}
								}
								if r.Enemy.Boss {
									boss += frame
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
							s.off += r.Hero.Deeds.Derailed
							s.atBoss += one(boss > 0)
							s.boss += boss
							if r.Outcome == Won {
								s.won++
								s.hp += r.Hero.HP * 100 / r.Hero.MaxHP
							}
						}
						for name, s := range all {
							t.Logf("%-12s geared %-5v %-8s hard road %-5v %-13s won %2d of %d, %2d%% HP left, boss %.0f s, derailed %.1f",
								a.Place, geared, b.name, drifts, name, s.won, s.runs, s.hp/max(s.won, 1), s.boss.Seconds()/float64(max(s.atBoss, 1)), float64(s.off)/float64(max(s.atBoss, 1)))
						}
					})
				}
			}
		}
	}
}
