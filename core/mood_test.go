package core

import (
	"slices"
	"testing"
	"time"
)

// inGuffaw is a player who has just landed there.
func inGuffaw() *Game {
	g := afterTheHill()
	p := &g.Profile
	p.Told = append(p.Told, picnicTale[0].Key)
	p.Seen = append(p.Seen, guffawArrival.Key, moodsKey)
	p.Stops = append(p.Stops, "booth")
	p.Rank, p.Supplies = guffaw.Rank, 99
	return g
}

var (
	smallHit  = Move{Time: time.Second, Energy: 1, Effects: []Effect{{Do: doDamage, Amount: 10}}}
	costlyHit = Move{Time: time.Second, Energy: -2, Effects: []Effect{{Do: doDamage, Amount: 10}}}
	costlyAid = Move{Time: time.Second, Energy: -2, Effects: []Effect{{Do: doHeal, Amount: 10}}}
)

// amused is a fight against a usual foe there.
func amused() *Run {
	g := inGuffaw()
	a := guffawAreas[0]
	a.Words = nil
	g.startRun(a)
	r := g.Screen.(*Run)
	r.Shake.Lasts = 0
	r.Hero.Energy = 9
	r.Enemy.MaxHP, r.Enemy.HP = 9999, 9999
	return r
}

// facing is a fight against the boss of an area there.
func facing(a Area) *Run {
	r := started(inGuffaw(), a)
	r.Hero.Energy, r.Hero.MaxHP, r.Hero.HP = 9, 9999, 5000
	r.Enemy.MaxHP, r.Enemy.HP = 9999, 9999
	return r
}

// does lets the hero land m.
func does(r *Run, m Move, early bool) {
	r.Hero.Energy = 9
	striker(r, m)
	strike(r, shoes, early)
}

func TestGuffawComesAfterTheKings(t *testing.T) {
	g := afterTheHill()
	p := &g.Profile
	p.Rank = guffaw.Rank
	if w := p.Ahead(); w != nil {
		t.Fatalf("%s is next before the last wish of the king", w.Name)
	}
	p.Told = append(p.Told, picnicTale[0].Key)
	if w := p.Ahead(); w == nil || w.ID != guffaw.ID || p.Aim() != guffaw.Aims.Fly {
		t.Fatalf("next is %v, aim %q", w, p.Aim())
	}
	p = &inGuffaw().Profile
	if !p.MayEnter(guffawAreas[0]) || p.MayEnter(guffawAreas[1]) || p.Aim() != guffaw.Aims.Find {
		t.Errorf("aim %q", p.Aim())
	}
	p.Challenges = append(p.Challenges, "fair/"+bossKey)
	if p.MayEnter(guffawAreas[1]) {
		t.Error("the alley is open before the pies are tested")
	}
	p.Told = append(p.Told, "pies")
	if !p.MayEnter(guffawAreas[1]) || p.won(&guffaw) {
		t.Error("the alley is shut")
	}
	p.Challenges = append(p.Challenges, "jokes/"+bossKey)
	if !p.won(&guffaw) || !slices.ContainsFunc(p.visits(), func(s Scene) bool { return s.Key == guffawEnding.Key }) {
		t.Error("the town does not laugh")
	}
}

func TestMoods(t *testing.T) {
	type hit struct {
		Move
		early bool
	}
	small, perfect, costly, aid := hit{smallHit, false}, hit{smallHit, true}, hit{costlyHit, false}, hit{costlyAid, false}
	for name, c := range map[string]struct {
		hits []hit
		want Mood
	}{
		"one small hit":      {[]hit{small}, Calm},
		"two":                {[]hit{small, small}, Glad},
		"a perfect":          {[]hit{perfect}, Glad},
		"a costly one":       {[]hit{small, small, costly}, Cross},
		"one between":        {[]hit{costly, small, costly, small}, Cross},
		"healing in between": {[]hit{small, aid, small}, Glad},
		"back again":         {[]hit{costly, small, small}, Glad},
	} {
		r := amused()
		for _, h := range c.hits {
			does(r, h.Move, h.early)
		}
		if got := r.Enemy.Temper.Mood; got != c.want {
			t.Errorf("%s: %v, want %v", name, got, c.want)
		}
	}
	r := amused()
	if does(r, smallHit, false); !r.Enemy.Temper.Half() {
		t.Error("nothing shows that one more is enough")
	}
}

func TestACrossFoeIsEasierToHurt(t *testing.T) {
	r := amused()
	r.Enemy.give(Shield, 9, &r.Hero)
	does(r, costlyHit, false)
	before := r.Hero.Last.Damage
	wait(r.game, 2*frame)
	if r.Enemy.Has(Shield) > 0 {
		t.Error("it keeps its shield")
	}
	if does(r, costlyHit, false); r.Hero.Last.Damage != before*12/10 {
		t.Errorf("%d damage, %d before", r.Hero.Last.Damage, before)
	}
}

// The next foe takes over the mood, and a glad one pays double.
func TestMoodsAreCatching(t *testing.T) {
	for _, c := range []struct {
		mood Mood
		pays int
	}{{Glad, 2}, {Cross, 1}} {
		r := amused()
		r.Enemy.Temper.Mood = c.mood
		r.Enemy.HP = 0
		r.cleared()
		if want := guffawAreas[0].Gold * c.pays; r.gold != want {
			t.Errorf("mood %v pays %d, want %d", c.mood, r.gold, want)
		}
		if r.nextStage(); r.Enemy.Temper.Mood != c.mood {
			t.Errorf("the next one is %v, want %v", r.Enemy.Temper.Mood, c.mood)
		}
		if d := r.Hero.Deeds; d.Merry != one(c.mood == Glad) || d.Cheered != d.Merry {
			t.Errorf("%+v", d)
		}
	}
	if r := started(onTheHill(), picnicAreas[0]); r.Enemy.Temper != nil {
		t.Error("somebody has moods on the hill")
	}
}

func TestTheQuestionNeedsAnAnswer(t *testing.T) {
	for name, c := range map[string]struct {
		move  *Move
		reply Reply
		foe   int // so much HP it loses at least
		hero  int
	}{
		"a small move":  {&smallHit, SmallReply, 1, 0},
		"a costly move": {&costlyHit, CostlyReply, topples, 0},
		"healing":       {&costlyAid, CostlyReply, topples, 0},
		"silence":       {nil, Silence, 0, silenceHurts},
	} {
		r := facing(guffawAreas[0])
		e := &r.Enemy
		e.Asking.Asks, e.Asking.Clock = true, 0
		loads(e, "straight_bow", time.Minute)
		e.Bar.Charged = 30 * time.Second
		wait(r.game, frame) // the basic attack is no answer
		if r.Hero.Tireless = c.move == nil; !r.Hero.Tireless {
			does(r, *c.move, false)
			wait(r.game, 2*frame)
		} else {
			wait(r.game, answerIn+2*frame)
		}
		if e.Asking.Reply != c.reply || e.Asking.Asks {
			t.Fatalf("%s: %+v", name, *e.Asking)
		}
		if lost := 9999 - e.HP; lost < c.foe {
			t.Errorf("%s: it costs him %d", name, lost)
		}
		if c.hero > 0 && r.Hero.HP > 5000-c.hero {
			t.Errorf("%s: it costs the hero %d", name, 5000-r.Hero.HP)
		}
		switch c.reply {
		case SmallReply:
			if e.Bar.Move == nil || e.Bar.Charged > time.Second {
				t.Errorf("%s: he goes on at %v", name, e.Bar.Charged)
			}
		case CostlyReply:
			if e.Bar.Move != nil {
				t.Errorf("%s: he goes on", name)
			}
		}
		if r.Hero.Deeds.Answers != one(c.move != nil) {
			t.Errorf("%s: %d answers", name, r.Hero.Deeds.Answers)
		}
	}
}

func TestTheQuestionComesAgain(t *testing.T) {
	r := facing(guffawAreas[0])
	e := &r.Enemy
	asked, asks := 0, false
	for range int(time.Minute / frame) {
		wait(r.game, frame)
		if e.Asking.Asks && !asks {
			asked++
		}
		if asks = e.Asking.Asks; e.Telling() > 1 || e.Asking.Waits() > 1 || e.Asking.Waits() < 0 {
			t.Fatalf("telling %v, waits %v", e.Telling(), e.Asking.Waits())
		}
		r.Hero.HP = 5000
	}
	if asked < 7 || asked > 9 {
		t.Errorf("%d questions in a minute", asked)
	}
}

func TestTheOldLaughTurnsAround(t *testing.T) {
	r := facing(guffawAreas[1])
	e := &r.Enemy
	for range 2 {
		does(r, smallHit, false)
	}
	if e.Temper.Mood != Calm {
		t.Error("two hits are enough for him")
	}
	if does(r, smallHit, false); e.Temper.Mood != Glad {
		t.Error("three are not")
	}
	e.HP, r.Hero.HP = 9000, 5000
	for range 100 {
		e.brood(20*time.Millisecond, &r.Hero)
	}
	if e.HP != 9000+2*gladHeals || r.Hero.HP != 5000+2*gladHeals {
		t.Errorf("a good mood heals him to %d and the hero to %d", e.HP, r.Hero.HP)
	}
	does(r, costlyHit, false)
	if e.Temper.Mood != Cross || e.Temper.loud() != crossTakes || e.Temper.sore() != crossTakes {
		t.Error("a costly hit does not annoy him")
	}
	e.HP = 4000
	wait(r.game, 2*frame)
	if !e.Temper.Reversed {
		t.Fatal("nothing turns around")
	}
	if does(r, costlyHit, false); e.Temper.Mood != Glad {
		t.Error("a costly hit still annoys him")
	}
	for range 3 {
		does(r, smallHit, false)
	}
	if e.Temper.Mood != Cross {
		t.Error("small hits still cheer him up")
	}
}

func TestGuffawLinesFit(t *testing.T) {
	for _, s := range []Scene{guffawArrival, fairOpening, jokesOpening, guffawEnding} {
		for _, slide := range s.Slides {
			for _, l := range slide.Lines {
				if len(l) > 53 {
					t.Errorf("%s: %q has %d characters", slide.Key, l, len(l))
				}
			}
		}
	}
}
