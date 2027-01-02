package core

import (
	"math/rand/v2"
	"testing"
	"time"
)

// complete gives the player everything there is to do in the first world.
func (p *Profile) complete(w *World) {
	for _, a := range w.places() {
		for _, c := range a.Challenges {
			p.Challenges = append(p.Challenges, a.ID+"/"+c.Key)
		}
		for _, s := range Skills {
			if s.Set == a.ID {
				p.Skills = append(p.Skills, s.ID)
			}
		}
	}
	p.Tallies[w.ID] = Tally{Foes: 100000, Perfects: 100000, Narrow: 1}
	p.learn()
}

func TestRushOpens(t *testing.T) {
	store := &memStore{}
	g := NewGame(Options{Store: store})
	w := &Worlds[0]
	g.showTrophies(w, w.Spots[0].Key)
	if n := len(g.Screen.(*Menu).Buttons); n != 1 {
		t.Errorf("a new player sees %d buttons", n)
	}
	for _, a := range w.places() {
		g.Profile.Challenges = append(g.Profile.Challenges, a.ID+"/"+bossKey)
	}
	g.showTrophies(w, w.Spots[0].Key)
	if b := g.Screen.(*Menu).Buttons[1]; !b.Disabled || b.Why == "" {
		t.Errorf("after the finale: %+v", b)
	}
	g.Profile.complete(w)
	g.Profile.award(w)
	if !g.Profile.MayRush(w) {
		t.Fatalf("shut with %d %%", g.Profile.Completion(w))
	}
	g.Profile.Skills = g.Profile.Skills[:4] // as if a later release had more of them
	g.save()
	g = NewGame(Options{Store: store})
	g.showTrophies(w, w.Spots[0].Key)
	tap(t, g, TextRush)
	if m, ok := g.Screen.(*Rush); !ok || m.Trial {
		t.Error("the bosses do not come")
	}
}

func TestRush(t *testing.T) {
	g := NewGame(Options{})
	w, p := &Worlds[0], &g.Profile
	p.complete(w)
	for i := range Worlds {
		for _, a := range Worlds[i].places() {
			p.Seen = append(p.Seen, wordsKey(a))
		}
	}
	p.award(w)
	gold, scouts := p.Gold, len(p.Scouts)
	g.showRush(w, false, g.showTown)
	m := g.Screen.(*Rush)
	win := func(took time.Duration) {
		t.Helper()
		tap(t, g, m.Buttons[0].Label)
		for i, a := range m.Bosses {
			r := g.Screen.(*Run)
			if r.Enemy.Name != a.Boss.Name || !r.Enemy.Boss || r.Level != rushLevel {
				t.Fatalf("fight %d is with %s", i, r.Enemy.Name)
			}
			if stages, stage := r.Way(); stages != len(m.Bosses) || stage != i+1 {
				t.Errorf("%d of %d", stage, stages)
			}
			if i > 0 && r.Hero.HP != 10+r.Hero.MaxHP*m.Rule.Heals/100 {
				t.Errorf("%d HP in fight %d", r.Hero.HP, i)
			}
			r.Hero.HP, r.Enemy.HP, r.Time = 10, 0, took
			wait(g, backAfter+4*frame)
		}
		if g.Screen != Screen(m) || m.Outcome != Won || m.Beaten != len(m.Bosses) {
			t.Fatalf("it ends with %T, %d beaten", g.Screen, m.Beaten)
		}
	}
	win(20 * time.Second)
	best := p.BestRush(w, m.Rule)
	if !m.First || !m.Record || best < 20*7*time.Second || p.Gold != gold+RushGold {
		t.Errorf("first win: %+v, best %v, %d gold", m, best, p.Gold-gold)
	}
	win(30 * time.Second)
	if m.Record || p.BestRush(w, m.Rule) != best || p.Gold != gold+RushGold {
		t.Errorf("a slow win: record %t, best %v", m.Record, p.BestRush(w, m.Rule))
	}
	win(10 * time.Second)
	if m.First || !m.Record || p.BestRush(w, m.Rule) >= best {
		t.Errorf("a fast win: %+v", m)
	}
	if len(p.Scouts) != scouts || p.Pack != nil {
		t.Error("it brings something for the scouts")
	}
	tap(t, g, textAgain)
	g.Screen.(*Run).Hero.HP = 0
	wait(g, backAfter+4*frame)
	if m.Outcome != Lost || m.Beaten != 0 || g.Screen != Screen(m) {
		t.Errorf("after a defeat: %+v", m)
	}
	m.Trial = true
	before := p.BestRush(w, m.Rule)
	win(time.Second)
	if p.BestRush(w, m.Rule) != before {
		t.Error("a trial counts")
	}
}

// The rules that the player may choose, each with a best time of its own.
func TestRushRules(t *testing.T) {
	g := NewGame(Options{})
	w, p := &Worlds[0], &g.Profile
	p.complete(w)
	for _, a := range w.places() {
		p.Seen = append(p.Seen, wordsKey(a))
	}
	p.award(w)
	g.showRush(w, false, g.showTown)
	m := g.Screen.(*Rush)
	fight := func() *Run {
		r := g.Screen.(*Run)
		r.Enemy.HP = 0
		wait(g, backAfter+4*frame)
		return g.Screen.(*Run)
	}

	tap(t, g, "Tired Arms")
	tap(t, g, textStart)
	r := g.Screen.(*Run)
	r.Hero.Chains[0].uses, r.Hero.Chains[1].uses, r.Hero.Chains[2].uses = 9, 2, 5
	for i := range r.Hero.Chains {
		if r.Hero.Chains[i].Rests {
			t.Errorf("skill %d rests in the first fight", i)
		}
	}
	if r = fight(); !r.Hero.Chains[2].Rests || r.Hero.CanPress(2) || r.Hero.Chains[1].Rests || r.Twist.Text == "" {
		t.Error("the skill used most does not rest")
	}
	r.Enemy.MaxHP, r.Enemy.HP = 300, 220
	g.Update(Input{}, frame)
	if r.Hero.Chains[2].Rests {
		t.Error("it still rests at 75 % HP")
	}
	if r = fight(); r.Hero.Chains[2].Rests {
		t.Error("it rests for a second fight")
	}

	m.end(Lost)
	tap(t, g, "Calm Nerves")
	tap(t, g, textStart)
	r = g.Screen.(*Run)
	r.Hero.HP = 50
	r.Hero.Deeds.Perfects = 2
	g.Update(Input{}, frame)
	if r.Hero.HP != 66 {
		t.Errorf("two perfects heal to %d HP", r.Hero.HP)
	}
	if r = fight(); r.Hero.HP != 66 {
		t.Errorf("%d HP after the first boss", r.Hero.HP)
	}

	m.Beaten, m.Time = len(m.Bosses)-1, time.Minute
	m.over(&Run{Outcome: Won, Hero: r.Hero})
	if p.BestRush(w, m.Rule) != time.Minute || p.BestRush(w, &RushRules[0]) != 0 || p.Gold < RushGold {
		t.Errorf("best times: %v", p.Rushes)
	}
}

// How hard all bosses in a row are on Normal. Look at it after every change to strengths.
func TestRushBalance(t *testing.T) {
	if !*search {
		t.Skip("only with -search")
	}
	for i := range Worlds {
		w := &Worlds[i]
		if len(w.places()) == len(w.Areas) {
			continue
		}
		for k := range 3 * len(RushRules) {
			b, rule := []bot{casual, bots[1], bots[2]}[k%3], &RushRules[k/3]
			const tries = 30
			won, took, fell := 0, time.Duration(0), 0
			for seed := range uint64(tries) {
				b := b.fresh(seed)
				b.knows = true
				g := NewGame(Options{})
				g.Profile.Difficulty = Normal
				g.rng = rand.New(rand.NewPCG(seed, 5))
				for j := range Worlds[:i+1] {
					g.Profile.complete(&Worlds[j])
					for _, a := range Worlds[j].places() {
						g.Profile.Seen = append(g.Profile.Seen, wordsKey(a))
					}
				}
				g.showRush(w, false, g.showTown)
				m := g.Screen.(*Rush)
				m.Rule = rule
				m.start()
				for range 60 * 60 * 20 {
					r, ok := g.Screen.(*Run)
					if !ok {
						break
					}
					in := Input{}
					if r.Outcome == Fighting && !r.Between() {
						in = b.press(r)
					}
					g.Update(in, frame)
				}
				took += m.Time
				if fell += m.Beaten; m.Outcome == Won {
					won++
				}
			}
			t.Logf("%-12s %-12s %-8s wins %2d of %d, %.1f of %d bosses, %v", w.Name, rule.Name, b.name, won, tries, float64(fell)/tries, len(w.places()), (took / tries).Round(time.Second))
		}
	}
}
