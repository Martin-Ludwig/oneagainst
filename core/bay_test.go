package core

import (
	"slices"
	"testing"
	"time"
)

// atMarrowBay is a player who has just landed there.
func atMarrowBay() *Game {
	g := onTheRounds()
	deliver(g, "kitchen")
	deliver(g, "crystal")
	p := &g.Profile
	p.Seen = append(p.Seen, bayArrival.Key)
	p.Stops = append(p.Stops, "townsteps")
	p.Rank, p.Supplies = bay.Rank, 99
	return g
}

// coated is a fight with the painter right after he has painted himself.
func coated(t *testing.T) *Run {
	t.Helper()
	r := started(atMarrowBay(), bayAreas[0])
	e := &r.Enemy
	r.Hero.MaxHP, r.Hero.HP, e.MaxHP, e.HP = 9999, 5000, 9999, 9000
	loads(e, "painter_coat", time.Second)
	e.Bar.Move = nil
	e.land(e.charging, &r.Hero, false)
	if e.Paint.Wet != PaintWet || e.Paint.Coats != 1 {
		t.Fatalf("still dry: %+v", *e.Paint)
	}
	return r
}

func TestWetPaintHealsHim(t *testing.T) {
	r := coated(t)
	e := &r.Enemy
	for range 100 {
		e.dry(50*time.Millisecond, &r.Hero)
	}
	if want := 9000 + paintHeals*int(PaintWet/time.Second); e.HP != want || e.Paint.Wet != 0 {
		t.Errorf("%d HP, want %d", e.HP, want)
	}
}

func TestWetPaintComesOff(t *testing.T) {
	r := coated(t)
	hero := &r.Hero
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 1, Hits: 3}}})
	if strike(r, shoes, false); hero.HP != 5000+rubHeals || hero.Deeds.Rubbed != 1 {
		t.Errorf("three hits of one move: %d HP, %d times", hero.HP, hero.Deeds.Rubbed)
	}
	r.Enemy.Paint.Wet = 0
	if strike(r, shoes, false); hero.HP != 5000+rubHeals || hero.Deeds.Rubbed != 1 {
		t.Error("dry paint comes off")
	}
}

func TestAnInterruptedPainterStaysDry(t *testing.T) {
	r := started(atMarrowBay(), bayAreas[0])
	striker(r, Move{Energy: -2, Effects: []Effect{{Do: doInterrupt}}})
	loads(&r.Enemy, "painter_coat", time.Second)
	if strike(r, shoes, false); r.Enemy.Bar.Move != nil || r.Enemy.Paint.Wet > 0 {
		t.Error("he is wet")
	}
}

func underTheFlag() *Run {
	r := started(atMarrowBay(), bayAreas[1])
	r.Enemy.MaxHP, r.Enemy.HP = 9999, 9000
	return r
}

func TestOnlyABigMoveLowersTheFlag(t *testing.T) {
	hurts := []Effect{{Do: doDamage, Amount: 1}}
	for name, c := range map[string]struct {
		move  Move
		blind bool
		want  bool
	}{
		"big":    {Move{Energy: -3, Big: true, Effects: hurts}, false, true},
		"small":  {Move{Energy: -3, Effects: hurts}, false, false},
		"free":   {Move{Energy: 1, Big: true, Effects: hurts}, false, false},
		"missed": {Move{Energy: -3, Big: true, Effects: hurts}, true, false},
	} {
		r := underTheFlag()
		striker(r, c.move)
		r.Hero.Energy = MaxEnergy
		if c.blind {
			r.Hero.give(Blind, 1, &r.Enemy.Fighter)
		}
		strike(r, shoes, false)
		if down := r.Enemy.Flag.Down > 0; down != c.want || r.Hero.Deeds.Lowered != one(c.want) {
			t.Errorf("%s: down %v, want %v", name, down, c.want)
		}
	}
}

func TestTheFlagHealsUntilItIsDown(t *testing.T) {
	r := underTheFlag()
	hero, e := &r.Hero, &r.Enemy
	before := e.factor(hero)
	for range 40 {
		e.fly(50*time.Millisecond, hero)
	}
	if e.HP != 9000+2*flagHeals {
		t.Errorf("%d HP after two seconds", e.HP)
	}
	striker(r, Move{Energy: -1, Big: true, Effects: []Effect{{Do: doInterrupt}}})
	strike(r, shoes, false)
	if after := e.factor(hero); after >= before {
		t.Errorf("he hits as hard as before: %v", after)
	}
	hp := e.HP
	for range 60 {
		e.fly(50*time.Millisecond, hero)
	}
	left := e.Flag.Down
	strike(r, shoes, false)
	if e.HP != hp || e.Flag.Down != left || hero.Deeds.Lowered != 1 {
		t.Errorf("%d HP more, %v left, lowered %d times", e.HP-hp, e.Flag.Down, hero.Deeds.Lowered)
	}
}

func onTheQuay() *Run {
	r := started(atMarrowBay(), twoSkies)
	r.Hero.MaxHP, r.Hero.HP, r.Enemy.MaxHP, r.Enemy.HP = 9999, 5000, 9999, 9000
	return r
}

func TestTheWaveGoesToWhoeverHitLast(t *testing.T) {
	r := onTheQuay()
	hero, e := &r.Hero, &r.Enemy
	wave := func() {
		for n := e.Slosh.Waves; e.Slosh.Waves == n; {
			e.slosh(100*time.Millisecond, hero)
		}
	}
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 1}}})
	strike(r, shoes, false)
	wave()
	if hero.HP < 5000+waveHeals || hero.Deeds.Waves != 1 || hero.Deeds.Heals != 0 {
		t.Errorf("hero at %d HP after %d waves, %d healing moves", hero.HP, hero.Deeds.Waves, hero.Deeds.Heals)
	}
	e.land(0, hero, false)
	hp := hero.HP
	wave()
	if hero.HP != hp || e.Slosh.Mine || hero.Deeds.Waves != 1 {
		t.Error("the wave after his hit is not his")
	}
}

// Nothing comes back once the last hit has landed.
func TestAWaveCannotUndoTheLastHit(t *testing.T) {
	r := onTheQuay()
	r.Enemy.HP, r.Enemy.Slosh.Since = 1, WaveEvery-frame
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 5}}})
	strike(r, shoes, false)
	wait(r.game, 4*time.Second)
	if r.Outcome != Won || r.Enemy.Alive() {
		t.Errorf("outcome %v, he has %d HP", r.Outcome, r.Enemy.HP)
	}
}

func TestOldBlueOnlyShrinks(t *testing.T) {
	r := onTheQuay()
	e := &r.Enemy
	for _, c := range [...]struct{ hp, small int }{{9000, 0}, {6600, 1}, {7000, 1}, {3300, 2}, {9000, 2}} {
		e.HP = c.hp
		if e.slosh(frame, &r.Hero); e.Slosh.Small != c.small {
			t.Errorf("at %d HP he shrank %d times, want %d", c.hp, e.Slosh.Small, c.small)
		}
	}
	if !slices.Equal(e.said, textSmaller[:]) {
		t.Errorf("he said %q", e.said)
	}
}

// What the first boss teaches comes as a surprise, so no foe on the way has it.
func TestTheBeachKeepsRegenForItself(t *testing.T) {
	g := atMarrowBay()
	k := kindOf("shore", "drip")
	for _, known := range []bool{false, true} {
		if known {
			g.Profile.Challenges = append(g.Profile.Challenges, "shore/"+bossKey)
		}
		r := started(g, bayAreas[0])
		r.Enemy = newEnemy(k, 1, false)
		r.meet()
		heal := r.Enemy.Chains[1].Skill
		if heals := slices.ContainsFunc(heal.Stages[0].Effects, func(e Effect) bool { return e.Status == Regen }); heals != known {
			t.Errorf("known %v, but Drip has it: %v", known, heals)
		}
	}
}

func TestTheFenceCountsMoves(t *testing.T) {
	g := atMarrowBay()
	p := &g.Profile
	p.Challenges = append(p.Challenges, "shore/"+bossKey)
	p.Told = append(p.Told, "ripples")
	r := started(g, bayAreas[1])
	r.Enemy.MaxHP, r.Enemy.HP = 9999, 9999
	striker(r, Move{Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 1}}})
	strike(r, shoes, false)
	strike(r, shoes, true)
	r.watch(false)
	r.watch(false)
	if p.Host["fence"] != 3 {
		t.Errorf("%d points, want 3", p.Host["fence"])
	}
}

func TestTheLineRises(t *testing.T) {
	g := atMarrowBay()
	p := &g.Profile
	p.Stops = append(p.Stops, "paintline")
	g.showMap("paintline")
	m := g.Screen.(*Map)
	m.focus(m.index("paintline"))
	if len(m.more(m.Spot())) != 0 {
		t.Fatal("it is higher from the start")
	}
	for range lineRises {
		started(g, bayAreas[0])
	}
	if p.Trips["shore"] != lineRises || len(m.more(m.Spot())) != 1 {
		t.Errorf("%d trips, but it is where it was", p.Trips["shore"])
	}
}

func TestBayLinesFit(t *testing.T) {
	for _, s := range []Scene{bayArrival, shoreOpening, paintOpening, saidNo, bayEnding} {
		for _, slide := range s.Slides {
			for _, l := range slide.Lines {
				if len(l) > 53 {
					t.Errorf("%s: %q has %d characters", slide.Key, l, len(l))
				}
			}
		}
	}
}

func TestTheSkyIsForEverybody(t *testing.T) {
	const runs = 60
	for i, least := range []int{48, 57, 57} {
		b := &bots[i]
		won, hp, waves := 0, 0, 0
		var fight time.Duration
		for seed := range uint64(runs) {
			r := b.run(twoSkies, defaultLoadout, seed)
			won += one(r.Outcome == Won)
			hp += r.Hero.HP * 100 / r.Hero.MaxHP
			waves += r.Hero.Deeds.Waves
			fight += r.Time
		}
		t.Logf("%-8s won %d of %d in %.1f s with %d%% HP left, %.1f waves", b.name, won, runs, fight.Seconds()/runs, hp/runs, float64(waves)/runs)
		if won < least {
			t.Errorf("the %s player won only %d", b.name, won)
		}
	}
}

// The map of the coast follows the story, and its last evening is not blue.
func TestCoastLooks(t *testing.T) {
	p := Profile{Trips: map[string]int{}}
	see := func(want int) {
		t.Helper()
		if got := p.Coast(); got != want || got > CoastLooks {
			t.Errorf("the coast looks like %d, want %d", got, want)
		}
	}
	see(0)
	p.Trips["shore"] = lineRises
	see(1)
	for i, place := range []string{"shore", "paint", "skies"} {
		p.Challenges = append(p.Challenges, place+"/"+bossKey)
		see(2 + i)
	}
	p.Day.Trips = TripsPerDay - 1
	see(5)
}
