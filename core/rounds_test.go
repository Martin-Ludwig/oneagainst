package core

import (
	"fmt"
	"slices"
	"testing"
	"time"
)

// onTheRounds is a player who has just landed there.
func onTheRounds() *Game {
	g := inWhitecap()
	p := &g.Profile
	for _, a := range august.places() {
		p.Challenges = append(p.Challenges, a.ID+"/"+bossKey)
	}
	for _, q := range augustTale[:3] {
		p.Told = append(p.Told, q.Key)
	}
	p.Seen = append(p.Seen, august.Ending.Key, boardParcel.Key, rounds.Arrival.Key, underTheMill.Key, feastKey)
	p.Rank, p.Supplies = rounds.Rank, 99
	return g
}

func TestTheOvenGetsHotAndCoolsDown(t *testing.T) {
	r := started(onTheRounds(), roundsAreas[0])
	hero, foe := &r.Hero, &r.Enemy
	foe.MaxHP, foe.HP = 9999, 9999
	o := foe.Oven
	if o == nil || foe.factor(hero) >= float64(foe.Power)/100 {
		t.Fatal("it is hot from the start")
	}
	for range 200 {
		o.glow(100 * time.Millisecond)
	}
	if o.Heat != OvenHeat || foe.factor(hero) <= float64(foe.Power)/100 {
		t.Errorf("heat %v, factor %v", o.Heat, foe.factor(hero))
	}

	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 1, Hits: 3}}})
	if strike(r, shoes, false); o.Heat != OvenHeat {
		t.Error("it cools down with its door shut")
	}
	loads(foe, "oven_steam", time.Second)
	foe.Bar.Move = nil
	foe.land(foe.charging, hero, false)
	if o.Open != OvenOpen {
		t.Fatal("the door stays shut")
	}
	if strike(r, shoes, false); o.Heat != OvenHeat-1 {
		t.Errorf("three hits of one move leave %v", o.Heat)
	}
	striker(r, Move{Energy: -1, Effects: []Effect{{Do: doDamage, Amount: 1}}})
	for range 9 {
		hero.Energy = 9
		strike(r, shoes, false)
	}
	if o.Heat != 0 || hero.Deeds.Cooled != 1 {
		t.Errorf("heat %v, cooled down %d times", o.Heat, hero.Deeds.Cooled)
	}
	o.vent()
	if strike(r, shoes, false); o.Heat != 0 {
		t.Errorf("colder than cold: %v", o.Heat)
	}
}

func TestAnInterruptedOvenStaysShut(t *testing.T) {
	r := started(onTheRounds(), roundsAreas[0])
	striker(r, Move{Energy: -2, Effects: []Effect{{Do: doInterrupt}}})
	loads(&r.Enemy, "oven_steam", time.Second)
	if strike(r, shoes, false); r.Enemy.Bar.Move != nil || r.Enemy.Oven.Open > 0 {
		t.Error("the door opens")
	}
}

// Its cooling counts from run to run.
func TestCoolingAddsUp(t *testing.T) {
	g := onTheRounds()
	for n := range 3 {
		r := started(g, roundsAreas[0])
		if slices.Contains(g.Profile.Challenges, "kitchen/cool") {
			t.Fatalf("reached after %d", n)
		}
		r.Hero.Deeds.Cooled++
		r.watch(false)
	}
	if g.Profile.Cooled != 3 || !slices.Contains(g.Profile.Challenges, "kitchen/cool") {
		t.Errorf("%d times, %v", g.Profile.Cooled, g.Profile.Challenges)
	}
}

// listening brings the echo to the moment in which its ears go up.
func listening(t *testing.T) *Run {
	t.Helper()
	r := started(onTheRounds(), roundsAreas[1])
	r.Hero.MaxHP, r.Hero.HP, r.Enemy.MaxHP, r.Enemy.HP = 9999, 9999, 9999, 9999
	s := r.Enemy.Ears
	if i := r.Enemy.choose(&r.Hero, r.game.rng); r.Enemy.Chains[i].Skill.ID != "echo_first" {
		t.Fatalf("it opens with %s", r.Enemy.Chains[i].Skill.Name)
	}
	r.Enemy.Bar.Move = nil
	for range 200 {
		if s.Up {
			return r
		}
		r.Enemy.listen(frame, &r.Hero)
	}
	t.Fatal("it never listens")
	return nil
}

// after lets only the ears work until something has come back.
func after(t *testing.T, r *Run) {
	t.Helper()
	for n := r.Enemy.Ears.Spoken(); r.Enemy.Ears.Spoken() == n; {
		if r.Enemy.Ears.age > echoEvery-2*frame {
			t.Fatal("no answer")
		}
		r.Enemy.listen(frame, &r.Hero)
	}
}

func TestTheEchoGivesBackTheLastMove(t *testing.T) {
	r := listening(t)
	hero, foe := &r.Hero, &r.Enemy
	for _, n := range []int{10, 100} {
		striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: n}}})
		strike(r, shoes, false)
	}
	said := hero.Last.Damage
	after(t, r)
	if want := 9999 - (said*echoShare+50)/100; hero.HP != want {
		t.Errorf("%d HP, want %d", hero.HP, want)
	}
	// its own answer is no move of the hero, so nothing of it comes back
	for foe.Ears.age < echoEvery-2*frame {
		foe.listen(frame, hero)
	}
	if foe.Ears.Spoken() != 1 || len(foe.Ears.Held) > 0 {
		t.Errorf("%d answers, holds %v", foe.Ears.Spoken(), foe.Ears.Held)
	}
}

func TestTheEchoHealsAndShieldsItself(t *testing.T) {
	r := listening(t)
	foe := &r.Enemy
	foe.HP -= 1000 // not below half
	before := foe.HP
	striker(r, Move{Energy: 1, Cast: true, Effects: []Effect{{Do: doHeal, Amount: 50}, {Do: doApply, Status: Shield, Amount: 20, To: bySelf}, {Do: doApply, Status: Slow, Amount: 3, To: byFoe}}})
	foe.drop(Slow)
	strike(r, shoes, false)
	after(t, r)
	if foe.HP != before+15 || foe.Has(Shield) != 6 || r.Hero.HP != 9999 || r.Hero.Has(Slow) > 0 {
		t.Errorf("%d HP more, shield %d, hero %d HP", foe.HP-before, foe.Has(Shield), r.Hero.HP)
	}
}

func TestSilenceIsAnswered(t *testing.T) {
	r := listening(t)
	after(t, r)
	if want := 9999 - r.Enemy.powered(echoCall); r.Hero.HP != want {
		t.Errorf("%d HP, want %d", r.Hero.HP, want)
	}
}

func TestBelowHalfItRemembersTwo(t *testing.T) {
	r := listening(t)
	r.Enemy.HP = 1000
	for _, n := range []int{10, 100, 200} {
		striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: n}}})
		strike(r, shoes, false)
	}
	after(t, r)
	first := r.Enemy.Ears.Last.Damage
	after(t, r)
	if second := r.Enemy.Ears.Last.Damage; first >= second || r.Enemy.Ears.Spoken() != 2 {
		t.Errorf("%d and then %d", first, second)
	}
}

// Nothing comes back once somebody has won.
func TestTheFightEndsWithAnAnswerOnItsWay(t *testing.T) {
	r := listening(t)
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 50}}})
	strike(r, shoes, false)
	r.Enemy.HP = 1
	strike(r, shoes, false)
	hp := r.Hero.HP
	wait(r.game, 4*time.Second)
	if r.Outcome != Won || r.Hero.HP < hp {
		t.Errorf("outcome %v, %d HP after %d", r.Outcome, r.Hero.HP, hp)
	}
}

func TestAnAnswerCanEndTheFight(t *testing.T) {
	r := listening(t)
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 100}}})
	strike(r, shoes, false)
	r.Enemy.wait = time.Hour
	r.Hero.Chains, r.Hero.Tireless = r.Hero.Chains[:1], false
	r.Hero.HP = 1
	wait(r.game, 5*time.Second)
	if r.Outcome != Lost {
		t.Errorf("outcome %v with %d HP", r.Outcome, r.Hero.HP)
	}
}

func deliver(g *Game, area string) {
	g.Profile.Challenges = append(g.Profile.Challenges, area+"/"+bossKey)
	for _, s := range g.Profile.untold(g.Profile.visits()) {
		g.Profile.Seen = append(g.Profile.Seen, s.Key)
	}
}

// The parcel depends on how many crates are home, never on which.
func TestBothOrdersOfTheRounds(t *testing.T) {
	for _, order := range [][2]string{{"kitchen", "crystal"}, {"crystal", "kitchen"}} {
		g := onTheRounds()
		p := &g.Profile
		if p.Aim() != rounds.Aims.Find || p.next(&rounds) == nil {
			t.Fatalf("aim %q", p.Aim())
		}
		deliver(g, order[0])
		his, hers := p.Outfits()
		if (his == "hero_holder") != (order[0] == "kitchen") || (hers == "partner_cave") != (order[0] == "crystal") {
			t.Errorf("%v: they wear %s and %s", order, his, hers)
		}
		if !p.saw(deliveries[0]) || p.saw(deliveries[1]) || p.won(&rounds) || p.Aim() != rounds.Aims.Last || p.next(&rounds).Key != order[1] {
			t.Errorf("%v: after the first one the aim is %q", order, p.Aim())
		}
		deliver(g, order[1])
		if his, hers := p.Outfits(); his != "hero_holder" || hers != "partner_cave" {
			t.Errorf("%v: they wear %s and %s", order, his, hers)
		}
		if !p.saw(deliveries[1]) || !p.won(&rounds) || p.Aim() != fmt.Sprintf(textRankOpens, bay.Rank, bay.Name) && p.Aim() != bay.Aims.Fly {
			t.Errorf("%v: in the end the aim is %q", order, p.Aim())
		}
	}
}

func TestListeningIsAsGoodAsWinning(t *testing.T) {
	g := onTheRounds()
	p := &g.Profile
	deliver(g, "kitchen")
	for i, key := range []string{"entrance", "water", "deep"} {
		if p.won(&rounds) {
			t.Fatalf("done after %d places", i)
		}
		g.showMap(key)
		m := g.Screen.(*Map)
		if m.Spot().Key != key {
			m.focus(m.index(key))
		}
		m.look()
		if m.Quiet == 0 || p.Spot(m.Spot()) == SpotFound {
			t.Fatal("it is not quiet")
		}
		wait(g, listenTime+2*frame)
		if p.Spot(m.Spot()) != SpotFound || m.Quiet != 0 {
			t.Fatalf("%s: nothing to hear", key)
		}
	}
	if !p.won(&rounds) || !slices.Contains(p.Finished, rounds.ID) || !slices.Contains(p.Challenges, "crystal/listen") {
		t.Errorf("%v %v", p.Finished, p.Challenges)
	}
	if p.next(&rounds).Key != "crystal" { // the next world still waits for the rank
		t.Errorf("the crate is forgotten: %q", p.Aim())
	}
}

// An area that comes with a later version must not shut what was open.
func TestAWorldWithoutAFinaleStaysWon(t *testing.T) {
	p := Profile{Finished: []string{"new"}}
	w := World{ID: "new", Areas: []Area{{Set: &Set{ID: "later"}}}}
	if !p.won(&w) {
		t.Error("it is open again")
	}
	if p.Finished = nil; p.won(&w) {
		t.Error("it was never won")
	}
}

func TestTheScarfNeedsTheOven(t *testing.T) {
	g := onTheRounds()
	p := &g.Profile
	if e := p.hosts(&Worlds[slices.IndexFunc(Worlds, func(w World) bool { return w.ID == august.ID })]); e == nil || e.Key != "scarf" || e.Done() {
		t.Fatalf("%+v", e)
	}
	p.advance("crystal", deed{won: true})
	if p.Host["scarf"] != 0 {
		t.Error("the caves count as well")
	}
	p.advance("kitchen", deed{won: true})
	if p.Host["scarf"] != 1 {
		t.Error("it cannot be finished")
	}
}

func TestRoundsLinesFit(t *testing.T) {
	scenes := append(slices.Clone(roundsVisits), deliveries...)
	for _, s := range append(scenes, rounds.Arrival, ovenArrival, echoArrival) {
		for _, slide := range s.Slides {
			for _, l := range slide.Lines {
				if len(l) > 53 {
					t.Errorf("%s: %q has %d characters", slide.Key, l, len(l))
				}
			}
		}
	}
	seen := map[string]bool{}
	for i := range Worlds {
		for _, s := range stops(&Worlds[i]) {
			if seen[s.Key] {
				t.Errorf("two stops are called %q", s.Key)
			}
			seen[s.Key] = true
		}
	}
}
