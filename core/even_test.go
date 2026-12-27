package core

import (
	"slices"
	"testing"
	"time"
)

// inEvenfield starts the fight with the boss of a place that nobody has to be told about.
func inEvenfield(t *testing.T, id string) (*Game, *Run) {
	t.Helper()
	g := NewGame(Options{Store: &memStore{}})
	a := areaByID(id)
	a.Words, a.Stages = nil, 1
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake = Shake{}
	r.Hero.HP, r.Hero.MaxHP, r.Hero.Traits, r.Hero.Tireless = 9999, 9999, nil, false
	r.Enemy.HP, r.Enemy.MaxHP = 9999, 9999
	return g, r
}

func TestTheSameSkillGetsNods(t *testing.T) {
	_, r := inEvenfield(t, "plot")
	h, e := &r.Hero, &r.Enemy
	h.Might = 0
	e.Hedge = nil
	s, other := pricey(20, 0, 0), pricey(20, 0, 0)
	free := &Skill{ID: "test_free", Slot: Free, Stages: []Move{{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 8}}}}}
	free.link()
	hit := func(s *Skill) int {
		hp := e.HP
		lands(h, &e.Fighter, s, false)
		passes(r, 2*frame)
		return hp - e.HP
	}
	for i, want := range []int{20, 20, 23, 26} { // the first one is only noticed
		if got := hit(s); got != want {
			t.Errorf("hit %d takes %d, want %d", i+1, got, want)
		}
		hit(free) // does not count and gets nothing
	}
	if h.Applause.Nods != 3 {
		t.Fatalf("%d nods", h.Applause.Nods)
	}
	if got := hit(other); got != 20 || h.Applause.Nods != 0 || h.Deeds.Switched != 1 {
		t.Errorf("another skill takes %d with %d nods, switched %d times", got, h.Applause.Nods, h.Deeds.Switched)
	}
	for range 4 {
		hit(other)
	}
	if !e.Rises() || h.Applause.Nods != 0 {
		t.Errorf("the foe does not rise after the fourth nod, %d are left", h.Applause.Nods)
	}
}

func TestNodsGoOnButOnlyThere(t *testing.T) {
	for _, w := range Worlds {
		for _, a := range w.places() {
			if Agree(a.Set) != (w.ID == "evenfield") {
				t.Errorf("%s agrees %v", a.ID, Agree(a.Set))
			}
		}
	}
	_, r := inEvenfield(t, "plot")
	p := r.Hero.Applause
	lands(&r.Hero, &r.Enemy.Fighter, pricey(5, 0, 0), false)
	r.meet()
	if r.Hero.Applause != p || p.Skill == nil {
		t.Error("the next foe has not watched")
	}
}

func TestTheTopiaryGetsStuck(t *testing.T) {
	_, r := inEvenfield(t, "plot")
	h, e := &r.Hero, &r.Enemy
	turn := func(to Shape) {
		for i := 0; e.Hedge.Shape != to; i++ {
			if r.advance(frame); i > 1000 {
				t.Fatalf("it never becomes %d", to)
			}
		}
	}
	turn(Turning)
	lands(h, &e.Fighter, pricey(5, 0, 0), false)
	r.advance(frame)
	if e.Hedge.Stuck == 0 || e.Bar.Move != nil {
		t.Error("a costly hit does not stop it while it turns")
	}
	turn(Teapot)
	for i := range 2 {
		if e.Hedge.Stuck > 0 {
			t.Errorf("stuck after %d hits", i)
		}
		lands(h, &e.Fighter, pricey(5, 0, 0), false)
		r.advance(frame)
	}
	if e.Hedge.Stuck == 0 {
		t.Error("two hits on the teapot do nothing")
	}
}

func TestTheTwinsPullASleeveOver(t *testing.T) {
	_, r := inEvenfield(t, "hedge")
	h, e := &r.Hero, &r.Enemy
	passes(r, sleeveTakes-time.Second)
	lands(h, &e.Fighter, pricey(5, 0, 0), false)
	if load := e.Sweater.Load(); load > 0.7 {
		t.Errorf("a costly hit leaves the sleeve at %.2f", load)
	}
	passes(r, sleeveTakes)
	if e.Sweater.HP == 0 {
		t.Fatal("no sleeve")
	}
	hp := e.HP
	e.Sweater.HP = 6
	lands(h, &e.Fighter, pricey(20, 0, 0), false)
	passes(r, 2*frame)
	if e.HP != hp || e.Sweater.HP != 0 || h.Deeds.Sleeves != 1 {
		t.Errorf("took %d, sleeve %d, broken %d", hp-e.HP, e.Sweater.HP, h.Deeds.Sleeves)
	}
}

func TestThreeNoesLeaveHerSpeechless(t *testing.T) {
	_, r := inEvenfield(t, "hall")
	h, e := &r.Hero, &r.Enemy
	i := slices.IndexFunc(e.Chains, func(c Chain) bool { return c.Skill == motionCarried })
	raise := func() {
		m := e.Chains[i].Next()
		e.charging = i
		e.Bar.start(m, m.Time)
	}
	raise()
	if !e.Voting() {
		t.Fatal("nobody raises a hand")
	}
	lands(h, &e.Fighter, pricey(5, 0, 0), true)
	r.advance(frame)
	if e.Votes.Noes != 1 {
		t.Fatalf("a perfect move is %d noes", e.Votes.Noes)
	}
	for range 2 {
		e.Bar.Move = nil
		for range 2 {
			lands(h, &e.Fighter, pricey(5, 0, 0), false)
		}
		if !e.Votes.Ready {
			t.Error("two costly hits are no no")
		}
		raise()
		r.advance(frame)
	}
	if !e.Votes.Glad() || h.Deeds.Noes != 3 || e.Bar.Move != nil {
		t.Errorf("glad %v after %d noes", e.Votes.Glad(), h.Deeds.Noes)
	}
	hp := e.HP
	lands(h, &e.Fighter, &Skill{ID: "x", Slot: Free, Stages: []Move{{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 20}}, Skill: &Skill{}}}}, false)
	if hp-e.HP <= 20 {
		t.Errorf("speechless she takes %d", hp-e.HP)
	}
}

func TestTheNodCannotNodAtEverything(t *testing.T) {
	_, r := inEvenfield(t, "gate")
	h, e := &r.Hero, &r.Enemy
	e.MaxHP, e.HP, e.floor = 300, 200, 60
	r.advance(frame)
	if e.Nodder.Helps != 1 || h.Has(Shield) == 0 {
		t.Error("nobody helps")
	}
	n := e.Nodder
	for i := range h.Chains {
		n.landed[i] = 5
	}
	n.landed[3] = 1
	e.hurt(150, 1)
	if e.HP <= 0 {
		t.Fatal("he falls before anybody has asked")
	}
	passes(r, rivaSees+3*frame)
	if !n.told || !h.Chains[3].Free || h.Chains[0].Free {
		t.Fatalf("told %v, the rare skill is free %v, %d of %d HP, asks %v", n.told, h.Chains[3].Free, e.HP, e.MaxHP, n.asks)
	}
	n.hear(0, false)
	hp := e.HP
	passes(r, 2*frame)
	if e.HP <= hp || n.Healed != 1 {
		t.Error("he does not nod himself better")
	}
	n.hear(3, false)
	r.advance(frame)
	if e.Alive() || !h.Deeds.Refused {
		t.Error("the skill he has hardly seen does nothing")
	}
}

func TestEvenfield(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	const runs = 60
	many := manyLoadouts(false)
	for _, a := range slices.Concat(evenAreas, []Area{secondGate}) {
		for _, way := range []string{"easy", "hard", "mixed", "geared", "night0", "night1"} {
			if a.ID == "gate" && (way == "hard" || way == "night0" || way == "night1") {
				continue
			}
			for _, b := range bots {
				t.Run("", func(t *testing.T) {
					t.Parallel()
					b := b
					b.beaten, b.drifts = append(before(a), a), way == "hard"
					var won, hp, atBoss, atBossLost, ran int
					var boss time.Duration
					var d Deeds
					ovations, heals := 0, 0
					for seed := uint64(0); ran < runs && seed < 600; seed++ {
						l := defaultLoadout
						if way == "mixed" {
							l = many[int(seed)%min(20, len(many))]
						}
						rose, wanted := false, true
						boss0 := boss
						r := b.run(a, l, seed, func(r *Run) {
							if way == "geared" {
								for slot := range r.Hero.Traits {
									r.Hero.Traits[slot] = Pieces[slot].trait(3, 1)
								}
							}
							if r.Enemy.Rises() && !rose {
								ovations++
							}
							if rose = r.Enemy.Rises(); r.Enemy.Boss {
								boss += frame
							}
						})
						night := ""
						if r.Night != nil {
							night = "night1"
							if r.Night.Name == nights[a.ID][0].Name {
								night = "night0"
							}
						}
						if way == "night0" || way == "night1" {
							wanted = night == way
						} else {
							wanted = night == ""
						}
						if !wanted {
							boss = boss0
							continue
						}
						ran++
						atBoss += one(boss > boss0)
						d.Switched, d.Sleeves, d.Noes = d.Switched+r.Hero.Deeds.Switched, d.Sleeves+r.Hero.Deeds.Sleeves, d.Noes+r.Hero.Deeds.Noes
						if n := r.Enemy.Nodder; n != nil {
							heals += n.Healed
						}
						if r.Outcome == Won {
							won++
							hp += r.Hero.HP * 100 / r.Hero.MaxHP
						} else if boss > boss0 {
							atBossLost++
						}
					}
					per := func(n int) float64 { return float64(n) / float64(max(ran, 1)) }
					t.Logf("%-6s %-7s %-7s won %2d of %d (%d lost at the boss), %2d%% HP, boss %.0f s, ovations %.1f, switched %.1f, sleeves %.1f, noes %.1f, healed %.1f",
						a.ID, way, b.name, won, ran, atBossLost, hp/max(won, 1), boss.Seconds()/float64(max(atBoss, 1)), per(ovations), per(d.Switched), per(d.Sleeves), per(d.Noes), per(heals))
				})
			}
		}
	}
}
